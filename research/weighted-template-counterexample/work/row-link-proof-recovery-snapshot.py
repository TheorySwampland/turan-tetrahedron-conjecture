"""Check the retained complete proof once more, within the original route budget."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import signal
import time
import traceback
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    record_path = HERE / "row-link-proof-recovery-result.json"
    with record_path.open("x") as stream:
        stream.write('{"status": "reserved"}\n')
    start_cpu, start_wall = time.process_time(), time.monotonic()
    child_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    record = {"status": "running", "native_solver_invocations": 0,
              "native_proof_checker_invocations": 0, "worker_count": 1,
              "prior_external_cpu_seconds_at_displayed_precision": "5.65",
              "route_cpu_allocation_seconds": 12, "native_cpu_limit_seconds": 5,
              "recovery_cpu_watchdog_seconds": 6.0,
              "external_command_reserve_seconds": 0.35,
              "memory_allowance_bytes": 200000000}

    def stop(signum, frame):
        raise TimeoutError("parent CPU soft limit reached")

    try:
        archive = HERE / "row-link-proof-recovery-snapshot.py"
        with archive.open("xb") as stream:
            stream.write(Path(__file__).read_bytes())
        record["source_sha256"] = digest(archive)
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (1, 6))
        pilot_path = HERE / "row-link-pilot-run.json"
        pilot = json.loads(pilot_path.read_text())
        assert pilot["status"] == "UNSAT_UNCHECKED" and pilot["trace_complete"]
        assert pilot["proof_check"]["returncode"] == -signal.SIGXCPU
        pinned = {
            "row-link-pilot-runner.py": "f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe",
            "constructive-cayley.py": "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b",
            "row-link-pilot.cnf": "1887006378e874906ee168d199497b45903b947abb191ec34cef5d7a943a9355",
            "row-link-pilot.drat": "2a6f049a56a003f3b3f76dbe88a34d65d956e3a110a9db4c0a82696c06d50035",
        }
        for filename, expected in pinned.items():
            assert digest(HERE / filename) == expected, filename
        record["input_sha256"] = {**pinned, pilot_path.name: digest(pilot_path)}
        runner = load("row_link_archived_runner", HERE / "row-link-pilot-runner.py")
        helper = load("row_link_resource_helper", HERE / "constructive-cayley.py")
        checker = Path.home() / ".local/bin/drat-trim"
        record["checker_binary_sha256"] = digest(checker)
        assert record["checker_binary_sha256"] == pilot["checker_binary_sha256"]
        checklog = HERE / "row-link-proof-recovery.log"
        command = [str(checker), str(HERE / "row-link-pilot.cnf"),
                   str(HERE / "row-link-pilot.drat"), "-t", "5"]
        # The frozen runner trips at 9.5 elapsed CPU seconds. Offset its baseline
        # by 3.5 so this recovery trips at 6.0, including reaped ps monitors.
        budget_start = start_cpu + child_start.ru_utime + child_start.ru_stime - 3.5
        runner.run_native(SimpleNamespace(helper=helper), command, checklog, 5, 6,
                          budget_start, record, "proof_check")
        verified = record["proof_check"]["returncode"] == 0 and "s VERIFIED" in checklog.read_text()
        record["status"] = "UNSAT_VERIFIED" if verified else "UNSAT_UNCHECKED"
        record["proof_verified"] = verified
        record["log_sha256"] = digest(checklog)
        assert all(digest(HERE / name) == value for name, value in pinned.items())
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
        record["measurement_scope"] = "Invocation body before final export; full command is externally timed. No model generation or solver rerun."
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in ("status", "aggregate_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
