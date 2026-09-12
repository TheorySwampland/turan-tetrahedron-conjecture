"""Archive and measure one fixed preflight or one new-vertex link SAT pilot."""

import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time
import traceback

HERE = Path(__file__).resolve().parent


def run_native(model, command, log_path, cpu_seconds, wall_seconds, budget_start, record, kind):
    """Retain child measurements and reap a live child on every caught exit."""
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    started = time.monotonic()
    process = None
    sample = {"command": command, "returncode": None, "censor_reason": None,
              "maximum_polled_rss_bytes": 0, "native_cpu_limit_seconds": cpu_seconds,
              "outer_wall_limit_seconds": wall_seconds}
    record[kind] = sample
    count_key = "native_solver_invocations" if kind == "solver" else "native_proof_checker_invocations"
    record[count_key.replace("invocations", "launch_attempts")] = 1
    try:
        with log_path.open("w") as log:
            process = subprocess.Popen(command, stdout=log, stderr=subprocess.STDOUT,
                                       preexec_fn=model.helper.subprocess_limit(cpu_seconds))
            record[count_key] += 1
            while process.poll() is None:
                if time.monotonic() - started > wall_seconds:
                    sample["censor_reason"] = "outer wall limit"
                    break
                usage = subprocess.run(["/bin/ps", "-o", "rss=,time=", "-p", str(process.pid)],
                                       text=True, capture_output=True, timeout=1)
                if usage.stdout.strip():
                    rss_text, cpu_text = usage.stdout.strip().split()
                    current = int(rss_text) * 1024
                    sample["maximum_polled_rss_bytes"] = max(sample["maximum_polled_rss_bytes"], current)
                    parts = [float(p) for p in cpu_text.split(":")]
                    live_cpu = sum(part * 60**j for j, part in enumerate(reversed(parts)))
                    if model.helper.measured_cpu() - budget_start + live_cpu > 9.5:
                        sample["censor_reason"] = "aggregate CPU watchdog with half-second reserve"
                        break
                    if current + resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 200000000:
                        sample["censor_reason"] = "combined producer/native RSS limit"
                        break
                try:
                    process.wait(timeout=0.05)
                except subprocess.TimeoutExpired:
                    pass
    except BaseException as error:
        sample["exception"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        if process is not None:
            if process.poll() is None:
                process.kill()
            sample["returncode"] = process.wait()
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        sample["wall_seconds"] = time.monotonic() - started
        sample["child_cpu_seconds_including_monitor"] = after.ru_utime + after.ru_stime - before.ru_utime - before.ru_stime
        sample["maximum_child_rss_bytes"] = after.ru_maxrss
    return sample


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("preflight", "pilot"))
    args = parser.parse_args()
    stage = args.stage
    prefix = "row-link-" + stage
    record_path = HERE / (prefix + "-run.json")
    with record_path.open("x") as stream:
        stream.write('{"status": "reserved"}\n')
    start_cpu, start_wall = time.process_time(), time.monotonic()
    child_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    record = {"status": "running", "stage": stage, "source_archive": [],
              "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
              "route_allocation_cpu_seconds": 12, "memory_allowance_bytes": 200000000,
              "worker_count": 1, "invocation": sys.argv, "python": sys.version}
    def stop(signum, frame):
        raise TimeoutError("parent CPU soft limit reached")
    try:
        for source, suffix in ((HERE / "row-link-model.py", "model"), (Path(__file__), "runner")):
            payload = source.read_bytes()
            archive = HERE / (prefix + "-" + suffix + ".py")
            with archive.open("xb") as stream:
                stream.write(payload)
            record["source_archive"].append({"file": archive.name, "sha256": sha256(payload).hexdigest()})
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (1, 2) if stage == "preflight" else (2, 12))
        spec = spec_from_file_location("row_link_current_model", HERE / "row-link-model.py")
        model = module_from_spec(spec)
        spec.loader.exec_module(model)
        record["model_source_sha256"] = model.digest(HERE / "row-link-model.py")
        record["receiver_source_sha256"] = model.digest(HERE / "template.py")
        record["frozen_helper_source_sha256"] = model.digest(model.HELPER)
        if stage == "preflight":
            output = HERE / "row-link-preflight-result.json"
            if output.exists():
                raise FileExistsError(output)
            result = model.fixed_preflight(output)
            record.update({"status": result["status"], "result_file": output.name,
                           "result_sha256": model.digest(output)})
            return
        preflight = json.loads((HERE / "row-link-preflight-result.json").read_text())
        assert preflight["status"] == "PASS"
        assert preflight["source_sha256"] == record["model_source_sha256"]
        assert preflight["receiver_sha256"] == record["receiver_source_sha256"]
        assert preflight["totalizer_source_sha256"] == record["frozen_helper_source_sha256"]
        candidate = model.seed([0, 1, 0, 1], [1, 1, 1, 1])
        instance = model.formula(candidate, 81)
        cnf = HERE / (prefix + ".cnf")
        proof = HERE / (prefix + ".drat")
        model.emit_cnf(instance, cnf)
        record.update({"seed_certificate": candidate, "cnf_file": cnf.name,
                       "cnf_sha256": model.digest(cnf), "cnf_variables": instance["variables"],
                       "cnf_clauses": len(instance["clauses"]), "minimum_link_numerator": 81,
                       "seed": 2026091203})
        budget_start = start_cpu + child_start.ru_utime + child_start.ru_stime
        executable = "/opt/homebrew/bin/cadical"
        record["solver_binary_sha256"] = model.digest(executable)
        command = [executable, "--seed=2026091203", "--sat", "-t", "6", str(cnf), str(proof)]
        log = HERE / (prefix + ".log")
        run_native(model, command, log, 6, 7, budget_start, record, "solver")
        code = record["solver"]["returncode"]
        record["status"] = "SAT_UNVERIFIED" if code == 10 else "UNSAT_UNCHECKED" if code == 20 else "UNKNOWN"
        if code == 10:
            literals = {int(token) for line in log.read_text().splitlines() if line.startswith("v ")
                        for token in line.split()[1:] if token != "0"}
            assert all((i in literals) != (-i in literals) for i in range(1, instance["variables"] + 1))
            assignment = [False] + [i in literals for i in range(1, instance["variables"] + 1)]
            assert model.helper.clauses_hold(instance["clauses"], assignment)
            values = assignment[1:len(instance["pairs"]) + 1]
            record["strict_extension"] = model.strict_extension(candidate, values)
            record["status"] = "EXACT_STRICT_CANDIDATE"
        elif code == 20 and model.helper.measured_cpu() - budget_start <= 7:
            checker = Path.home() / ".local/bin/drat-trim"
            record["checker_binary_sha256"] = model.digest(checker)
            checklog = HERE / (prefix + "-check.log")
            run_native(model, [str(checker), str(cnf), str(proof), "-t", "2"],
                       checklog, 2, 3, budget_start, record, "proof_check")
            if record["proof_check"]["returncode"] == 0 and "s VERIFIED" in checklog.read_text():
                record["status"] = "UNSAT_VERIFIED"
        if proof.exists():
            record.update({"trace_file": proof.name, "trace_sha256": model.digest(proof),
                           "trace_bytes": proof.stat().st_size, "trace_complete": code == 20})
    except BaseException as error:
        record["status"] = "FAILED"
        record["exception"] = f"{type(error).__name__}: {error}"
        record["traceback"] = traceback.format_exc()
        raise
    finally:
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        record["producer_cpu_seconds_before_export"] = time.process_time() - start_cpu
        record["reaped_child_cpu_seconds"] = children.ru_utime + children.ru_stime - child_start.ru_utime - child_start.ru_stime
        record["aggregate_cpu_seconds_before_export"] = record["producer_cpu_seconds_before_export"] + record["reaped_child_cpu_seconds"]
        record["wall_seconds_before_export"] = time.monotonic() - start_wall
        record["producer_peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        record["child_peak_rss_bytes"] = children.ru_maxrss
        record["combined_peak_rss_upper_bytes"] = record["producer_peak_rss_bytes"] + record["child_peak_rss_bytes"]
        record["measurement_scope"] = "Invocation body through final samples; initial interpreter/import work and final export/teardown are outside this interval. External time log records the complete command."
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in ("status", "aggregate_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
