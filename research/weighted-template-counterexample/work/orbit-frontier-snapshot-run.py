"""One compact frontier pilot, with preserved source and failure/resource records.

Invoke under /usr/bin/time so the complete invocation, including failures and
interpreter startup, retains an external resource measurement.
"""

import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import subprocess
import sys
import time
import traceback

HERE = Path(__file__).resolve().parent
MEMORY_LIMIT = 200_000_000
CPU_BUDGET = 20
SOLVER_CPU = 8
CHECKER_CPU = 3
SEED = 2026091202


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cpu():
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    return time.process_time()+usage.ru_utime+usage.ru_stime


def timed_cpu(path):
    values = {}
    for line in path.read_text().splitlines():
        pieces = line.split()
        if len(pieces) == 2 and pieces[0] in ("user", "sys", "real"):
            values[pieces[0]] = float(pieces[1])
    if not {"user", "sys"} <= values.keys():
        raise ValueError("missing POSIX user/sys external time records")
    return values["user"]+values["sys"]


def limits(seconds):
    def apply():
        resource.setrlimit(resource.RLIMIT_CPU, (seconds, seconds))
        resource.setrlimit(resource.RLIMIT_FSIZE, (50_000_000, 50_000_000))
        # macOS rejects the advisory RSS rlimit on this host. Poll actual RSS.
    return apply


def native(command, log_path, seconds, aggregate_start, prior_cpu):
    began = time.monotonic()
    before = resource.getrusage(resource.RUSAGE_CHILDREN)
    process = None
    result = {"command": command, "started": False, "returncode": None,
              "cpu_limit_seconds": seconds, "outer_wall_limit_seconds": seconds+1,
              "censor_reason": None, "error": None, "maximum_polled_rss_bytes": 0}
    try:
        with log_path.open("x") as stream:
            process = subprocess.Popen(command, stdout=stream, stderr=subprocess.STDOUT,
                                       preexec_fn=limits(seconds))
            result["started"] = True
            while process.poll() is None:
                if time.monotonic()-began > seconds+1:
                    result["censor_reason"] = "outer wall limit"
                    break
                sample = subprocess.run(["/bin/ps", "-o", "rss=,time=", "-p", str(process.pid)],
                                        capture_output=True, text=True, timeout=1)
                if sample.stdout.strip():
                    rss, process_time = sample.stdout.strip().split()
                    active_rss = int(rss)*1024
                    result["maximum_polled_rss_bytes"] = max(result["maximum_polled_rss_bytes"], active_rss)
                    parts = [float(v) for v in process_time.split(":")]
                    active_cpu = sum(v*60**i for i, v in enumerate(reversed(parts)))
                    if prior_cpu+cpu()-aggregate_start+active_cpu > CPU_BUDGET-1:
                        result["censor_reason"] = "aggregate CPU watchdog with one-second reserve"
                        break
                    if active_rss+resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > MEMORY_LIMIT:
                        result["censor_reason"] = "combined producer/native RSS boundary"
                        break
                try:
                    process.wait(timeout=0.04)
                except subprocess.TimeoutExpired:
                    pass
    except BaseException:
        result["error"] = traceback.format_exc()
        result["censor_reason"] = "native launch or monitor exception"
    finally:
        if process is not None:
            if process.poll() is None:
                process.kill()
            result["returncode"] = process.wait()
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        result["wrapper_wall_seconds"] = time.monotonic()-began
        result["measured_children_cpu_seconds_including_monitor"] = after.ru_utime+after.ru_stime-before.ru_utime-before.ru_stime
        result["maximum_child_rss_bytes"] = after.ru_maxrss
    return result


def main():
    result_path = HERE / "orbit-frontier-result.json"
    with result_path.open("x") as stream:
        json.dump({"status": "PREPARING", "run_source_sha256": sha(Path(__file__))}, stream)
        stream.write("\n")
    started = cpu()
    wall_started = time.monotonic()
    record = {"status": "PREPARING", "native_search_invocations": 0,
              "proof_checker_invocations": 0, "seed": SEED,
              "budget": {"aggregate_cpu_seconds": CPU_BUDGET, "solver_cpu_seconds": SOLVER_CPU,
                         "checker_cpu_seconds": CHECKER_CPU, "memory_bytes": MEMORY_LIMIT, "solver_workers": 1},
              "external_time_record": "orbit-frontier-pilot.time",
              "external_time_scope": "Authoritative whole-invocation resource output is written by /usr/bin/time after this process exits."}
    prior_cpu = None
    try:
        audit_path = HERE / "orbit-frontier-audit.json"
        audit = json.loads(audit_path.read_text())
        required = {"model_source_sha256": HERE / "orbit-frontier-model.py",
                    "audit_source_sha256": HERE / "orbit-frontier-audit.py",
                    "receiver_source_sha256": HERE / "template.py",
                    "run_source_sha256": Path(__file__)}
        assert audit["status"] == "PASS"
        assert all(audit[key] == sha(path) for key, path in required.items())
        prior_cpu = timed_cpu(HERE / "orbit-frontier-preflight.time")
        diagnostic = HERE / "orbit-frontier-time-probe.time"
        if diagnostic.exists():
            prior_cpu += timed_cpu(diagnostic)
        record["prior_timed_cpu_seconds"] = prior_cpu
        assert prior_cpu <= 2, "preflight resource budget was exceeded"
        snapshot = {}
        for label, path in [("model", required["model_source_sha256"]),
                            ("audit", required["audit_source_sha256"]),
                            ("run", Path(__file__)), ("template", required["receiver_source_sha256"])]:
            target = HERE / ("orbit-frontier-snapshot-"+label+".py")
            with target.open("xb") as stream:
                stream.write(path.read_bytes())
            snapshot[label] = {"file": target.name, "sha256": sha(target)}
        audit_snapshot = HERE / "orbit-frontier-snapshot-audit.json"
        with audit_snapshot.open("xb") as stream:
            stream.write(audit_path.read_bytes())
        record.update(source_snapshot=snapshot, audit_record_sha256=sha(audit_snapshot))
        model = load_module(required["model_source_sha256"], "orbit_frontier_model")
        receiver = load_module(required["receiver_source_sha256"], "orbit_frontier_receiver")
        instance = model.model()
        cnf = HERE / "orbit-frontier.cnf"
        with cnf.open("x") as stream:
            stream.write(f"p cnf {instance['variables']} {len(instance['clauses'])}\n")
            for clause in instance["clauses"]:
                stream.write(" ".join(map(str, clause))+" 0\n")
        record.update(cnf_file=cnf.name, cnf_sha256=sha(cnf), variables=instance["variables"],
                      clauses=len(instance["clauses"]), arc_variables=44, selector=instance["selector"],
                      row_degrees=list(instance["degrees"]), deleted_row="0 or 1, selected jointly",
                      expected_K=963, expected_margin=27, expected_density="107/192")
        solver = Path("/opt/homebrew/bin/cadical")
        record["solver_binary_sha256"] = sha(solver)
        previous = json.loads((HERE / "constructive-cayley-pilot-corrected.json").read_text())
        record["solver_version"] = previous["solver_version"] if record["solver_binary_sha256"] == previous["solver_binary_sha256"] else None
        proof = HERE / "orbit-frontier.drat"
        command = [str(solver), "--seed="+str(SEED), "--sat", "-t", str(SOLVER_CPU), str(cnf), str(proof)]
        record["status"] = "SOLVER_PENDING"
        result_path.write_text(json.dumps(record, indent=2)+"\n")
        if prior_cpu+cpu()-started > CPU_BUDGET-SOLVER_CPU-CHECKER_CPU-1:
            raise RuntimeError("insufficient remaining aggregate budget")
        record["solver"] = native(command, HERE / "orbit-frontier-native.log", SOLVER_CPU, started, prior_cpu)
        record["native_search_invocations"] = int(record["solver"]["started"])
        code = record["solver"]["returncode"]
        record["status"] = "SAT_PENDING_RECEPTION" if code == 10 else "UNSAT_UNCHECKED" if code == 20 else "UNKNOWN"
        if code == 10:
            log = (HERE / "orbit-frontier-native.log").read_text()
            literals = {int(v) for line in log.splitlines() if line.startswith("v ") for v in line.split()[1:]}
            assert all(v in literals or -v in literals for v in range(1, instance["variables"]+1))
            values = [False]+[v in literals for v in range(1, instance["variables"]+1)]
            assert model.satisfies(instance["clauses"], values)
            arcs = {v for v in range(1, 45) if values[v]}
            deleted = model.selected_row(instance, values[instance["selector"]])
            candidate = model.decode(arcs, deleted)
            check = receiver.inspect(candidate)
            record.update(chosen_arc_variables=sorted(arcs), deleted_row=deleted, reception=check)
            assert check["valid"] and check["K"] == 963 and check["counterexample"], check
            candidate_path = HERE / "orbit-frontier-candidate.json"
            candidate_path.write_text(json.dumps(candidate, indent=2)+"\n")
            record.update(status="SAT_EXACT_CANDIDATE", candidate_file=candidate_path.name,
                          candidate_sha256=sha(candidate_path))
        elif code == 20:
            if prior_cpu+cpu()-started+CHECKER_CPU < CPU_BUDGET-1:
                checker = Path.home()/".local/bin/drat-trim"
                record["checker_binary_sha256"] = sha(checker)
                check_command = [str(checker), str(cnf), str(proof), "-t", str(CHECKER_CPU)]
                record["checker"] = native(check_command, HERE / "orbit-frontier-proof-check.log", CHECKER_CPU, started, prior_cpu)
                record["proof_checker_invocations"] = int(record["checker"]["started"])
                proof_log = (HERE / "orbit-frontier-proof-check.log").read_text()
                if record["checker"]["returncode"] == 0 and "s VERIFIED" in proof_log:
                    record["status"] = "UNSAT_VERIFIED_FIXED_ACTION"
            else:
                record["proof_check_skip_reason"] = "insufficient remaining aggregate budget"
        if proof.exists():
            record.update(proof_file=proof.name, proof_sha256=sha(proof), proof_bytes=proof.stat().st_size,
                          proof_complete=code == 20)
    except BaseException:
        record["status"] = "FAILED"
        record["error"] = traceback.format_exc()
    finally:
        record["measured_controller_and_children_cpu_seconds"] = cpu()-started
        record["measured_controller_wall_seconds"] = time.monotonic()-wall_started
        record["maximum_producer_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        child_peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
        record["combined_peak_rss_upper_bytes"] = record["maximum_producer_rss_bytes"]+child_peak
        record["within_monitored_memory_boundary"] = record["combined_peak_rss_upper_bytes"] <= MEMORY_LIMIT
        record["accounted_cpu_before_external_time"] = None if prior_cpu is None else prior_cpu+record["measured_controller_and_children_cpu_seconds"]
        record["scope"] = "Complete strict uniform twelve-label diagonal C3 frontier, modulo row permutations, conditional on the accepted finite count reduction."
        result_path.write_text(json.dumps(record, indent=2)+"\n")
        print(json.dumps({key: record[key] for key in ("status", "native_search_invocations", "proof_checker_invocations",
                                                       "measured_controller_and_children_cpu_seconds", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
