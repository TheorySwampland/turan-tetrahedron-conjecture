"""Archive and limit one strengthened preflight or one frontier-constrained native pilot."""

import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import signal
import sys
import time
import traceback

HERE = Path(__file__).resolve().parent
RUNNER_HASH = "f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe"


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("preflight", "pilot"))
    stage = parser.parse_args().stage
    prefix = "paired-link-strengthened-" + stage
    record_path = HERE / (prefix + "-run.json")
    with record_path.open("x") as stream:
        stream.write('{"status": "reserved"}\n')
    start_cpu, start_wall = time.process_time(), time.monotonic()
    child_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    record = {"status": "running", "stage": stage, "source_archive": [],
              "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
              "route_cpu_allocation_seconds": 20, "pilot_cpu_watchdog_seconds": 12.5,
              "prior_complete_command_cpu_seconds": "6.31",
              "memory_allowance_bytes": 200000000, "workers": 1,
              "invocation": sys.argv, "python": sys.version}
    proof = HERE / (prefix + ".drat")
    code = None

    def stop(signum, frame):
        raise TimeoutError("parent CPU soft limit reached")

    try:
        for path, suffix in [(HERE / "paired-link-strengthened-model.py", "model"), (Path(__file__), "runner")]:
            payload = path.read_bytes()
            archive = HERE / (prefix + "-" + suffix + ".py")
            with archive.open("xb") as stream:
                stream.write(payload)
            record["source_archive"].append({"file": archive.name, "sha256": sha256(payload).hexdigest()})
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (1, 2) if stage == "preflight" else (2, 20))
        record["model_source_sha256"] = digest(HERE / "paired-link-strengthened-model.py")
        record["dependency_sha256"] = {name: digest(HERE / name) for name in
                                       ["paired-link-model.py", "row-link-model.py", "constructive-cayley.py", "template.py", "row-link-run.py"]}
        assert record["dependency_sha256"]["row-link-run.py"] == RUNNER_HASH
        record["analytic_premise_sha256"] = {name: digest(HERE / name) for name in
                                             ["paired-link-frontier.md", "paired-link-strengthening-review.md",
                                              "row-link-ledger.json", "finite-bound-transfer.md"]}
        model = load("paired_link_current", HERE / "paired-link-strengthened-model.py")
        if stage == "preflight":
            output = HERE / "paired-link-strengthened-preflight-result.json"
            if output.exists():
                raise FileExistsError(output)
            result = model.preflight(output)
            record.update({"status": result["status"], "result_file": output.name,
                           "result_sha256": digest(output)})
            return
        preflight = json.loads((HERE / "paired-link-strengthened-preflight-result.json").read_text())
        assert preflight["status"] == "PASS"
        assert preflight["source_sha256"] == record["model_source_sha256"]
        for name, expected in preflight["dependency_sha256"].items():
            assert record["dependency_sha256"][name] == expected, name
        native = load("paired_link_native_runner", HERE / "row-link-run.py")
        base = model.base()
        instance = model.formula(base)
        cnf = HERE / (prefix + ".cnf")
        model.emit_cnf(instance, cnf)
        record.update({"cnf_file": cnf.name, "cnf_sha256": digest(cnf),
                       "cnf_variables": instance["variables"], "cnf_clauses": len(instance["clauses"]),
                       "primary_edge_map": [list(e) for e in base["edge"]],
                       "minimum_link_score": 80, "minimum_b": 27,
                       "seed": 2026091205, "uses_finite_frontier_clauses": True,
                       "frontier_selector": instance["frontier_selector"],
                       "original_cnf_sha256": digest(HERE / "paired-link-pilot.cnf")})
        baseline = start_cpu + child_start.ru_utime + child_start.ru_stime
        # Frozen run_native trips at 9.5 relative to its baseline. Adding three
        # makes this pilot's aggregate watchdog 12.5 seconds, including monitors.
        budget_start = baseline + 3
        executable = "/opt/homebrew/bin/cadical"
        record["solver_binary_sha256"] = digest(executable)
        command = [executable, "--seed=2026091205", "--sat", "-t", "6", str(cnf), str(proof)]
        log = HERE / (prefix + ".log")
        native.run_native(model, command, log, 6, 7, budget_start, record, "solver")
        code = record["solver"]["returncode"]
        record["status"] = "SAT_UNVERIFIED" if code == 10 else "UNSAT_UNCHECKED" if code == 20 else "UNKNOWN"
        if code == 10:
            literals = {int(token) for line in log.read_text().splitlines() if line.startswith("v ")
                        for token in line.split()[1:] if token != "0"}
            assert all((i in literals) != (-i in literals) for i in range(1, instance["variables"] + 1))
            values = [False] + [i in literals for i in range(1, instance["variables"] + 1)]
            assert model.helper.clauses_hold(instance["clauses"], values)
            record["candidate"] = model.decode_strict(base, values[:193])
            record["status"] = "EXACT_STRICT_CANDIDATE"
        elif code == 20 and model.helper.measured_cpu() - baseline <= 7:
            checker = Path.home() / ".local/bin/drat-trim"
            record["checker_binary_sha256"] = digest(checker)
            checklog = HERE / (prefix + "-check.log")
            native.run_native(model, [str(checker), str(cnf), str(proof), "-t", "5"],
                              checklog, 5, 6, budget_start, record, "proof_check")
            if record["proof_check"]["returncode"] == 0 and "s VERIFIED" in checklog.read_text():
                record["status"] = "UNSAT_VERIFIED"
    except BaseException as error:
        record["status"] = "FAILED"
        record["exception"] = f"{type(error).__name__}: {error}"
        record["traceback"] = traceback.format_exc()
        raise
    finally:
        if proof.exists():
            record.update({"trace_file": proof.name, "trace_sha256": digest(proof),
                           "trace_bytes": proof.stat().st_size, "trace_complete": code == 20})
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        record["producer_cpu_seconds_before_export"] = time.process_time() - start_cpu
        record["reaped_child_cpu_seconds"] = children.ru_utime + children.ru_stime - child_start.ru_utime - child_start.ru_stime
        record["aggregate_cpu_seconds_before_export"] = record["producer_cpu_seconds_before_export"] + record["reaped_child_cpu_seconds"]
        record["wall_seconds_before_export"] = time.monotonic() - start_wall
        record["producer_peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        record["child_peak_rss_bytes"] = children.ru_maxrss
        record["combined_peak_rss_upper_bytes"] = record["producer_peak_rss_bytes"] + record["child_peak_rss_bytes"]
        record["measurement_scope"] = "Invocation body before final export; external time captures the complete command, including startup."
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in ("status", "aggregate_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
