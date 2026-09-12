"""One bounded row-geometry worker; the outer controller owns limits.

The 128-profile cap counts new returned SAT results. The initial formula
contains 128 cached certified cone premises, counted separately from new cuts.
Each raw primary is greedily completed within the proved geometry constraints
before exact support checking. Positive phases only guide MiniSat's heuristic.
Every new cone cut follows an independent certificate check and a flushed,
fsynced JSONL record. Native UNSAT is always unchecked.
An interrupted solve leaves durable started/completed counts; it proves no
result. Only complete JSONL lines are usable after interruption.

API reference: https://pysathq.github.io/docs/html/api/solvers.html
Reviewed against the installed PySAT 1.9.dev15 Minisat22 source. Ordinary
add_clause/solve is incremental; incr=True and proof logging are unsupported.
"""

from hashlib import sha256
from importlib.metadata import version
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import resource
import sys
import time
import traceback


HERE = Path(__file__).resolve().parent
PREFIX = "row-geometry-pilot"
PROFILE_LIMIT, CPU_BOUNDARY, RSS_BOUNDARY = 128, 13, 150_000_000
NATIVE_PIN = "fd8ef9f882ef51d27e6ed727574b1ddb361d798d2b4f37072f4b26a4233bf3d7"
SOLVERS_PIN = "253654d8efabae650a0d136ad2f2e6d30b57206b1fb70846c714197468a28f7e"
GEOMETRY_PIN = "1d7ad19fe17ec0bb27bd2c12205d4625a7bdfc0cb99bcb725a6941c0b1bf9a60"
HISTORY_PIN = "8e00c42a9bc6a1286a43ee98406526b2f1f83cb4122913e1ebaa5ca2877ef0eb"


def digest(path):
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


def flush(stream):
    stream.flush()
    os.fsync(stream.fileno())


def export_cnf(instance, cuts, path):
    with path.open("x") as stream:
        stream.write(f"p cnf {instance['variables']} {len(instance['clauses']) + len(cuts)}\n")
        for clauses in (instance["clauses"], cuts):
            for clause in clauses:
                stream.write(" ".join(map(str, clause)) + " 0\n")
        flush(stream)
    return {"file": path.name, "sha256": digest(path), "bytes": path.stat().st_size}


def main():
    started = time.monotonic()
    save_sequence, solver = 0, None
    state_path = HERE / (PREFIX + "-state.json")
    temporary = HERE / (PREFIX + "-state.tmp")
    profiles_path = HERE / (PREFIX + "-profiles.jsonl")
    base_path = HERE / (PREFIX + "-base.cnf")
    initial_path = HERE / (PREFIX + "-initial.cnf")
    final_path = HERE / (PREFIX + "-final.cnf")
    candidate_path = HERE / (PREFIX + "-candidate.json")
    state = {"status": "RUNNING", "native_solver_instances_started": 0,
             "native_solver_instances_completed": 0, "native_solver_closed": False,
             "native_solve_calls_started": 0, "native_solve_calls_completed": 0,
             "returned_profiles": 0, "checked_profiles": 0,
             "completion_calls_started": 0, "completion_calls_completed": 0,
             "accepted_completion_additions": 0,
             "returned_profiles_definition": "True solve results, including any model not yet extracted or checked",
             "seed_cone_count": 0, "new_cut_counter_scope": "New cones only; cached seeds excluded",
             "verified_cone_profiles": 0, "cuts_logged": 0, "cuts_added": 0,
             "cut_additions_started": 0, "profile_limit": PROFILE_LIMIT,
             "worker_cpu_boundary_seconds": CPU_BOUNDARY,
             "worker_rss_boundary_bytes": RSS_BOUNDARY, "workers": 1,
             "phase_preference": "positive primary literals; heuristic only",
             "proof_status": "none", "python": sys.version,
             "executable": sys.executable, "invocation": sys.argv}
    with state_path.open("x") as stream:
        json.dump({"status": "RESERVED"}, stream)
        flush(stream)

    def save(phase):
        nonlocal save_sequence
        save_sequence += 1
        state.update({"last_phase": phase, "process_cpu_seconds": time.process_time(),
                      "wall_seconds": time.monotonic() - started,
                      "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        checkpoint = HERE / (PREFIX + f"-state-{save_sequence}.tmp")
        with checkpoint.open("x") as stream:
            json.dump(state, stream, sort_keys=True)
            stream.write("\n")
            flush(stream)
        os.replace(checkpoint, state_path)

    def guard():
        if time.process_time() >= CPU_BOUNDARY:
            raise TimeoutError("worker process CPU boundary reached")
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > RSS_BOUNDARY:
            raise MemoryError("worker peak RSS boundary exceeded")

    def append_record(stream, record):
        stream.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
        flush(stream)

    try:
        if sys.platform != "darwin" or not __debug__:
            raise RuntimeError("worker requires macOS RSS units and enabled assertions")
        for path in (temporary, profiles_path, base_path, initial_path, final_path, candidate_path):
            if path.exists():
                raise FileExistsError(path)
        save("before source and package import")
        state["source_sha256"] = {name: digest(HERE / name) for name in
                                  ("row-geometry-worker.py", "row-geometry-model.py", "row-geometry-history.py",
                                   "row-completion.py", "row-cone-model.py", "row-cone-certificate.py")}
        if (state["source_sha256"]["row-geometry-model.py"] != GEOMETRY_PIN
                or state["source_sha256"]["row-geometry-history.py"] != HISTORY_PIN):
            raise RuntimeError("geometry model or history loader differs from its frozen source")
        from pysat.solvers import Minisat22
        import pysat.solvers as solvers
        import pysolvers
        state.update({"python_sat_version": version("python-sat"),
                      "native_pysolvers_file": str(Path(pysolvers.__file__).resolve()),
                      "native_pysolvers_sha256": digest(pysolvers.__file__),
                      "solvers_source_sha256": digest(solvers.__file__)})
        if (state["python_sat_version"] != "1.9.dev15"
                or state["native_pysolvers_sha256"] != NATIVE_PIN
                or state["solvers_source_sha256"] != SOLVERS_PIN):
            raise RuntimeError("PySAT package differs from the frozen environment")
        model = load("row_cone_worker_model", HERE / "row-cone-model.py")
        checker = load("row_cone_worker_certificate", HERE / "row-cone-certificate.py")
        geometry = load("row_geometry_worker_model", HERE / "row-geometry-model.py")
        history_loader = load("row_geometry_worker_history", HERE / "row-geometry-history.py")
        state["dependency_sha256"] = {name: digest(HERE / name) for name in model.DEPENDENCIES}
        guard()
        save("before base formula generation")
        instance = geometry.formula()
        cuts = []
        guard()
        state.update({"base_cnf": export_cnf(instance, cuts, base_path),
                      "cnf_variables": instance["variables"],
                      "base_cnf_clauses": len(instance["clauses"]),
                      "primary_pair_map": [list(pair) for pair in instance["pairs"]]})
        guard()
        save("before cached cone loading")
        history = history_loader.load_history(instance)
        seed_cuts = [tuple(clause) for clause in history["clauses"]]
        if len(seed_cuts) != 128 or len(instance["clauses"]) != 4075:
            raise ValueError("expected 128 cached cone premises and 4075 base clauses")
        state.update({"seed_cone_count": len(seed_cuts), "history_summary": history["summary"],
                      "initial_cnf": export_cnf(instance, seed_cuts, initial_path),
                      "initial_cnf_clauses": len(instance["clauses"]) + len(seed_cuts)})
        guard()
        save("cached cone premises and initial CNF retained")
        with profiles_path.open("x") as profiles:
            flush(profiles)
            guard()
            state["native_solver_instances_started"] += 1
            save("before native solver construction")
            with Minisat22(bootstrap_with=instance["clauses"] + seed_cuts) as solver:
                state["native_solver_instances_completed"] += 1
                save("after native solver construction")
                guard()
                save("before native phase preference")
                solver.set_phases(list(range(1, 79)))
                save("after native phase preference")
                while state["returned_profiles"] < PROFILE_LIMIT:
                    guard()
                    state["native_solve_calls_started"] += 1
                    save("before native solve")
                    outcome = solver.solve()
                    state["native_solve_calls_completed"] += 1
                    state["last_solve_result"] = outcome
                    if outcome is True:
                        state["returned_profiles"] += 1
                    save("after native solve")
                    guard()
                    if outcome is False:
                        state["final_cnf"] = export_cnf(instance, seed_cuts + cuts, final_path)
                        state["status"] = "UNSAT_UNCHECKED"
                        break
                    if outcome is not True:
                        raise RuntimeError("unexpected non-Boolean native solve result")
                    save("before native model extraction")
                    native_values = solver.get_model()
                    save("after native model extraction")
                    guard()
                    raw_primary = model.checked_primary(instance, native_values, extra_clauses=seed_cuts + cuts)
                    state["completion_calls_started"] += 1
                    save("before greedy completion")
                    completed = geometry.complete(instance, raw_primary, extra_clauses=seed_cuts + cuts)
                    state["completion_calls_completed"] += 1
                    state["accepted_completion_additions"] += len(completed["accepted_additions"])
                    save("after greedy completion")
                    guard()
                    primary = completed["final_primary"]
                    final_values = model.canonical(instance, primary)
                    model.checked_primary(instance, final_values, extra_clauses=seed_cuts + cuts)
                    certificate = model.support_record(instance, primary)
                    state["checked_profiles"] += 1
                    record = {"profile": state["returned_profiles"], "certificate": certificate,
                              "completion": completed}
                    try:
                        verified = checker.verify_certificate(certificate)
                    except checker.PositiveSupportError as positive:
                        record.update({"kind": "positive_support", "verification": positive.details})
                        append_record(profiles, record)
                        save("positive support certificate durable")
                        guard()
                        candidate = model.strict_candidate(instance, final_values, extra_clauses=seed_cuts + cuts)
                        if (candidate is None
                                or not candidate["strict_extension"]["inspection"]["valid"]
                                or not candidate["strict_extension"]["inspection"]["counterexample"]):
                            raise ValueError("positive support did not produce a received strict candidate")
                        with candidate_path.open("x") as stream:
                            json.dump(candidate, stream, sort_keys=True)
                            stream.write("\n")
                            flush(stream)
                        state["candidate"] = {"file": candidate_path.name, "sha256": digest(candidate_path)}
                        state["status"] = "SAT_CANDIDATE"
                        break
                    if verified["status"] != "CONE_VERIFIED":
                        raise ValueError("independent checker did not authorize a cone cut")
                    guard()
                    clause = model.clause_above(instance, certificate["row_matrix"])
                    expected = tuple(instance["thresholds"][tuple(item["rows"]) + (item["minimum"],)]
                                     for item in verified["clause_specification"])
                    native_literals = set(native_values)
                    if (tuple(clause) != expected
                            or any(model.literal_value(lit, final_values) for lit in clause)
                            or any(lit in native_literals for lit in clause)):
                        raise ValueError("cone clause mismatches its certificate or fails to remove a completed/raw anchor")
                    record.update({"kind": "verified_cone", "verification": verified,
                                   "cut": {"clause": list(clause),
                                           "specification": verified["clause_specification"]}})
                    append_record(profiles, record)
                    state["verified_cone_profiles"] += 1
                    state["cuts_logged"] += 1
                    save("verified certificate and cone cut durable")
                    guard()
                    state["cut_additions_started"] += 1
                    save("before native cone cut addition")
                    solver.add_clause(clause)
                    cuts.append(clause)
                    state["cuts_added"] += 1
                    save("after native cone cut addition")
                else:
                    state["status"] = "PROFILE_LIMIT"
                save("before native solver deletion")
            state["native_solver_closed"] = True
        guard()
        state["profiles"] = {"file": profiles_path.name, "sha256": digest(profiles_path),
                             "bytes": profiles_path.stat().st_size}
        guard()
        save("worker complete")
    except BaseException as error:
        if solver is not None:
            state["native_solver_closed"] = solver.minisat is None
        state.update({"status": "FAILED", "exception": f"{type(error).__name__}: {error}",
                      "traceback": traceback.format_exc()})
        try:
            save("worker failed")
        except BaseException:
            traceback.print_exc()
        raise


if __name__ == "__main__":
    main()

