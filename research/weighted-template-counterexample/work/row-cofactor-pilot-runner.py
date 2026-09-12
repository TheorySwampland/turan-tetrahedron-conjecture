"""Archive and bound one row-cofactor preflight and one native SAT pilot.

Each stage reserves its record exclusively before doing mathematical work.
A failed or interrupted stage is retained and cannot be rerun through this
launcher.  Source archives, command logs, proof traces, and body measurements
remain available for review.  External command timing must also be retained.
"""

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
FILE_LIMIT = 20_000_000
MEMORY_LIMIT = 200_000_000
SEED = 6091207
DEPENDENCY_PINS = {
    "row-cofactor-circuit.py": "1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a",
    "row-link-model.py": "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17",
    "constructive-cayley.py": "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b",
    "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db",
    "row-link-run.py": "f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe",
}
ANALYTIC_PINS = {
    "row-cofactor-preflight.md": "abf6f92e8c035e79246fc6db075fbdc9443c0d5f83581da57cc33e62ab579871",
    "row-mass-ledger.json": "18f189c3351934be9ae0ff6c0c98207a646b8f9c37142d7c8b85d527e3aeb2cb",
}


def digest(path):
    """Hash in bounded chunks, including large completed or partial traces."""
    result = sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            result.update(chunk)
    return result.hexdigest()


def load(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def require_absent(*paths):
    for path in paths:
        if path.exists():
            raise FileExistsError(path)


def require_preflight_sources(result, record):
    if result["status"] != "PASS":
        raise ValueError("the prescribed preflight did not pass")
    if result["source_sha256"] != record["model_source_sha256"]:
        raise ValueError("model source differs from the prescribed preflight")
    dependencies = result["dependency_sha256"]
    for name in ("row-cofactor-circuit.py", "row-link-model.py",
                 "constructive-cayley.py", "template.py"):
        if dependencies.get(name) != record["dependency_sha256"][name]:
            raise ValueError(f"missing or changed preflight dependency: {name}")
    for name, expected in dependencies.items():
        if record["dependency_sha256"].get(name) != expected:
            raise ValueError(f"changed preflight dependency: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("preflight", "pilot"))
    stage = parser.parse_args().stage
    prefix = "row-cofactor-" + stage
    record_path = HERE / (prefix + "-run.json")
    with record_path.open("x") as stream:
        stream.write('{"status": "reserved"}\n')
    start_cpu, start_wall = time.process_time(), time.monotonic()
    child_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    baseline = start_cpu + child_start.ru_utime + child_start.ru_stime
    record = {
        "status": "running", "stage": stage, "source_archive": [],
        "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
        "route_cpu_allocation_seconds": 30, "pilot_cpu_watchdog_seconds": 24.5,
        "preflight_parent_cpu_limits_seconds": [4, 5],
        "pilot_parent_cpu_limits_seconds": [5, 30],
        "solver_cpu_limit_seconds": 15, "solver_wall_limit_seconds": 16,
        "checker_cpu_limit_seconds": 8, "checker_wall_limit_seconds": 9,
        "checker_maximum_consumed_pilot_cpu_seconds": 15.5,
        "native_file_size_limit_bytes": FILE_LIMIT,
        "parent_file_size_limit_bytes": FILE_LIMIT,
        "memory_allowance_bytes": MEMORY_LIMIT, "workers": 1,
        "memory_guard_scope": "Producer peak plus sampled native RSS while live; combined peak upper bound at boundaries.",
        "invocation": sys.argv, "python": sys.version,
    }
    cnf = HERE / (prefix + ".cnf")
    proof = HERE / (prefix + ".drat")
    log = HERE / (prefix + ".log")
    checklog = HERE / (prefix + "-check.log")
    code = None
    trace_complete = False

    def stop(signum, frame):
        raise TimeoutError("parent CPU soft limit reached")

    def guard(phase):
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        consumed = time.process_time() + children.ru_utime + children.ru_stime - baseline
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss + children.ru_maxrss
        record.setdefault("resource_boundary", []).append(
            {"phase": phase, "aggregate_cpu_seconds": consumed,
             "combined_peak_rss_upper_bytes": peak})
        if peak > MEMORY_LIMIT:
            raise MemoryError("combined producer/child peak RSS guard exceeded")
        if stage == "pilot" and consumed > 24.5:
            raise TimeoutError("pilot aggregate CPU guard exceeded")
        return consumed

    try:
        if sys.platform != "darwin":
            raise RuntimeError("this frozen RSS accounting expects macOS byte units")
        if not __debug__:
            raise RuntimeError("optimized Python disables mathematical assertions")
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU,
                           (4, 5) if stage == "preflight" else (5, 30))
        resource.setrlimit(resource.RLIMIT_FSIZE, (FILE_LIMIT, FILE_LIMIT))
        require_absent(cnf, proof, log, checklog)
        for source, suffix in ((HERE / "row-cofactor-model.py", "model"),
                               (HERE / "row-cofactor-circuit.py", "circuit"),
                               (Path(__file__), "runner")):
            payload = source.read_bytes()
            archive = HERE / (prefix + "-" + suffix + ".py")
            with archive.open("xb") as stream:
                stream.write(payload)
            record["source_archive"].append(
                {"file": archive.name, "sha256": sha256(payload).hexdigest()})
        record["model_source_sha256"] = digest(HERE / "row-cofactor-model.py")
        if record["model_source_sha256"] != record["source_archive"][0]["sha256"]:
            raise ValueError("model source changed while being archived")
        record["dependency_sha256"] = {name: digest(HERE / name)
                                       for name in DEPENDENCY_PINS}
        if record["dependency_sha256"] != DEPENDENCY_PINS:
            raise ValueError("a frozen source dependency changed")
        record["analytic_premise_sha256"] = {name: digest(HERE / name)
                                             for name in ANALYTIC_PINS}
        if record["analytic_premise_sha256"] != ANALYTIC_PINS:
            raise ValueError("a frozen analytic premise changed")
        guard("before model import")
        model = load("row_cofactor_current", HERE / "row-cofactor-model.py")
        guard("after model import")
        if stage == "preflight":
            output = HERE / "row-cofactor-preflight-result.json"
            require_absent(output)
            result = model.preflight(output)
            require_preflight_sources(result, record)
            guard("after prescribed preflight")
            record.update({"status": result["status"], "result_file": output.name,
                           "result_sha256": digest(output)})
            return

        preflight_path = HERE / "row-cofactor-preflight-result.json"
        preflight = json.loads(preflight_path.read_text())
        require_preflight_sources(preflight, record)
        preflight_run_path = HERE / "row-cofactor-preflight-run.json"
        preflight_run = json.loads(preflight_run_path.read_text())
        if (preflight_run["status"] != "PASS"
                or preflight_run["result_sha256"] != digest(preflight_path)
                or preflight_run["analytic_premise_sha256"] != ANALYTIC_PINS):
            raise ValueError("preflight execution record is incomplete or changed")
        prior_archives = {item["file"]: item["sha256"]
                          for item in preflight_run["source_archive"]}
        if prior_archives.get("row-cofactor-preflight-runner.py") != digest(__file__):
            raise ValueError("launcher differs from the preflight launcher")
        record["preflight_result_sha256"] = digest(preflight_path)
        record["preflight_run_sha256"] = digest(preflight_run_path)
        record["prior_preflight_body_cpu_seconds"] = preflight_run["aggregate_cpu_seconds_before_export"]
        native = load("row_cofactor_native_runner", HERE / "row-link-run.py")
        guard("before formula generation")
        base = model.base()
        instance = model.formula(base)
        guard("after formula generation")
        if len(instance["pairs"]) != 78:
            raise ValueError("expected exactly 78 primary old-pair variables")
        selectors, supports = instance["selectors"], instance["supports"]
        if (len(selectors) != 5 or len(supports) != 5
                or len(set(selectors)) != 5):
            raise ValueError("expected five distinct support selectors")
        model.emit_cnf(instance, cnf)
        if cnf.stat().st_size > FILE_LIMIT:
            raise ValueError("generated CNF exceeds its file-size limit")
        record.update({
            "cnf_file": cnf.name, "cnf_sha256": digest(cnf),
            "cnf_bytes": cnf.stat().st_size,
            "cnf_variables": instance["variables"],
            "cnf_clauses": len(instance["clauses"]),
            "circuit_gates": len(instance["circuit"].gates),
            "primary_pair_map": [list(pair) for pair in instance["pairs"]],
            "support_selectors": selectors, "supports": supports, "seed": SEED,
            "uses_finite_frontier_clauses": False,
        })
        # Frozen run_native trips at 9.5 relative to its supplied baseline.
        # Adding 15 makes the pilot watchdog 24.5, including monitor children.
        budget_start = baseline + 15
        executable = "/opt/homebrew/bin/cadical"
        record["solver_binary_sha256"] = digest(executable)
        command = [executable, f"--seed={SEED}", "--sat", "-t", "15",
                   str(cnf), str(proof)]
        guard("before solver")
        native.run_native(model, command, log, 15, 16, budget_start, record, "solver")
        code = record["solver"]["returncode"]
        clean_solver = record["solver"]["censor_reason"] is None
        trace_complete = code == 20 and clean_solver and proof.is_file()
        guard("after solver")
        record["status"] = ("SAT_UNVERIFIED" if code == 10 and clean_solver else
                            "UNSAT_UNCHECKED" if trace_complete else "UNKNOWN")
        if code == 10 and clean_solver:
            literals = {int(token)
                        for line in log.read_text().splitlines() if line.startswith("v ")
                        for token in line.split()[1:] if token != "0"}
            count = instance["variables"]
            if (any(not 1 <= abs(literal) <= count for literal in literals)
                    or not all((i in literals) != (-i in literals)
                               for i in range(1, count + 1))):
                raise ValueError("solver assignment is incomplete or inconsistent")
            values = [False] + [i in literals for i in range(1, count + 1)]
            if not model.helper.clauses_hold(instance["clauses"], values):
                raise ValueError("solver assignment does not satisfy every CNF clause")
            active = [index for index, selector in enumerate(selectors) if values[selector]]
            if len(active) != 1:
                raise ValueError("solver assignment must select exactly one support")
            support = supports[active[0]]
            record["selected_support"] = support
            record["candidate"] = model.strict_extension(base, values[1:79], support)
            guard("after exact candidate decoding")
            record["status"] = "EXACT_STRICT_CANDIDATE"
        elif trace_complete:
            consumed = guard("before proof-check eligibility")
            if consumed <= 15.5:
                checker = Path.home() / ".local/bin/drat-trim"
                record["checker_binary_sha256"] = digest(checker)
                consumed = guard("immediately before proof checker")
                if consumed <= 15.5:
                    native.run_native(model, [str(checker), str(cnf), str(proof), "-t", "8"],
                                      checklog, 8, 9, budget_start, record, "proof_check")
                    guard("after proof checker")
                    checked = record["proof_check"]
                    if (checked["returncode"] == 0 and checked["censor_reason"] is None
                            and "s VERIFIED" in checklog.read_text().splitlines()):
                        record["status"] = "UNSAT_VERIFIED"
            if consumed > 15.5:
                record["proof_check_skip_reason"] = "pilot CPU consumed exceeds 15.5 seconds"
    except BaseException as error:
        record["status"] = "FAILED"
        record["exception"] = f"{type(error).__name__}: {error}"
        record["traceback"] = traceback.format_exc()
        raise
    finally:
        if proof.exists():
            record.update({"trace_file": proof.name, "trace_sha256": digest(proof),
                           "trace_bytes": proof.stat().st_size,
                           "trace_complete": trace_complete})
        record["retained_native_output"] = [
            {"file": path.name, "bytes": path.stat().st_size, "sha256": digest(path)}
            for path in (log, checklog) if path.exists()
        ]
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        record["producer_cpu_seconds_before_export"] = time.process_time() - start_cpu
        record["reaped_child_cpu_seconds"] = (children.ru_utime + children.ru_stime
                                              - child_start.ru_utime - child_start.ru_stime)
        record["aggregate_cpu_seconds_before_export"] = (
            record["producer_cpu_seconds_before_export"] + record["reaped_child_cpu_seconds"])
        record["wall_seconds_before_export"] = time.monotonic() - start_wall
        record["producer_peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        record["child_peak_rss_bytes"] = children.ru_maxrss
        record["combined_peak_rss_upper_bytes"] = (
            record["producer_peak_rss_bytes"] + record["child_peak_rss_bytes"])
        record["route_body_cpu_seconds_before_export"] = (
            record.get("prior_preflight_body_cpu_seconds", 0)
            + record["aggregate_cpu_seconds_before_export"])
        record["final_resource_guard_pass"] = (
            record["combined_peak_rss_upper_bytes"] <= MEMORY_LIMIT
            and record["route_body_cpu_seconds_before_export"] <= 30
            and (stage != "pilot" or record["aggregate_cpu_seconds_before_export"] <= 24.5))
        if not record["final_resource_guard_pass"]:
            record["status_before_final_resource_guard"] = record["status"]
            record["status"] = "RESOURCE_LIMIT"
        record["measurement_scope"] = (
            "Invocation body before final export; external time captures the complete command, "
            "including startup. Body and external intervals overlap and must not be added.")
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in (
            "status", "aggregate_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
