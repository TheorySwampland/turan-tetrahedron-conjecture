"""Verify the existing row-gradient proof under a separately revised checker allowance."""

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
    record_path = HERE / "row-mass-proof-recovery-result.json"
    with record_path.open("x") as stream:
        stream.write('{"status": "reserved"}\n')
    start_cpu, start_wall = time.process_time(), time.monotonic()
    child_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    record = {"status": "running", "native_solver_invocations": 0,
              "native_proof_checker_invocations": 0, "worker_count": 1,
              "prior_external_cpu_seconds_at_displayed_precision": "12.62",
              "initial_route_cpu_allocation_seconds": 16,
              "route_cpu_allocation_seconds": 26, "native_cpu_limit_seconds": 10,
              "recovery_cpu_watchdog_seconds": 11.5,
              "external_command_reserve_seconds": 1.88,
              "allocation_revision": "The lead raised the local route allocation from 16 to 26 solely to check an existing complete trace after the first checker was censored. No model generation or solver rerun is authorized.",
              "memory_allowance_bytes": 200000000}

    def stop(signum, frame):
        raise TimeoutError("parent CPU soft limit reached")

    try:
        archive = HERE / "row-mass-proof-recovery-snapshot.py"
        with archive.open("xb") as stream:
            stream.write(Path(__file__).read_bytes())
        record["source_sha256"] = digest(archive)
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (1, 12))
        pilot_path = HERE / "row-mass-pilot-run.json"
        pilot = json.loads(pilot_path.read_text())
        assert pilot["status"] == "UNSAT_UNCHECKED" and pilot["trace_complete"]
        assert pilot["proof_check"]["returncode"] == -signal.SIGXCPU
        pinned = {
            "row-mass-pilot-run.json": "60017999e783fcefd4f8982e54ab4c4047c4680c4d5d26b4c018e7b640b8b4a7",
            "row-link-pilot-runner.py": "f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe",
            "constructive-cayley.py": "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b",
            "row-mass-pilot.cnf": "5b133c8c8fb5a704d851063505efce4da88b9f83cfb85f46aa77bc3facc51118",
            "row-mass-pilot.drat": "e1606121f1dc9e6e3544268de18ca357b159a16e2c3208a40f932af493224d37",
        }
        for filename, expected in pinned.items():
            assert digest(HERE / filename) == expected, filename
        record["input_sha256"] = {**pinned, pilot_path.name: digest(pilot_path)}
        runner = load("row_link_archived_runner", HERE / "row-link-pilot-runner.py")
        helper = load("row_link_resource_helper", HERE / "constructive-cayley.py")
        checker = Path.home() / ".local/bin/drat-trim"
        record["checker_binary_sha256"] = digest(checker)
        assert record["checker_binary_sha256"] == pilot["checker_binary_sha256"]
        checklog = HERE / "row-mass-proof-recovery.log"
        if checklog.exists():
            raise FileExistsError(checklog)
        command = [str(checker), str(HERE / "row-mass-pilot.cnf"),
                   str(HERE / "row-mass-pilot.drat"), "-t", "10"]
        # The frozen runner trips at 9.5 elapsed CPU seconds. Adding two to its
        # baseline makes this recovery trip at 11.5, including monitor children.
        budget_start = start_cpu + child_start.ru_utime + child_start.ru_stime + 2
        runner.run_native(SimpleNamespace(helper=helper), command, checklog, 10, 11,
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
