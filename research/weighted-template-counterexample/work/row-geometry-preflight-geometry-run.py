"""One geometry delta preflight and one bounded pilot with 128 cached cones.

The source manifest is frozen before execution. MiniSat runs in a separately
limited worker; all complete cone records are rechecked in the controller.
An incremental UNSAT answer remains provisional until an exported CNF and
an independently checked native DRAT proof support it.
"""

import argparse
from hashlib import sha256
from importlib.metadata import version
from importlib.util import find_spec, module_from_spec, spec_from_file_location
import json
from pathlib import Path
import resource
import signal
import sys
import time
import traceback
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "row-geometry-source.json"
FILE_LIMIT = 20_000_000
MEMORY_LIMIT = 200_000_000


def digest(path):
    value = sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            value.update(chunk)
    return value.hexdigest()


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("preflight", "pilot"))
    stage = parser.parse_args().stage
    prefix = "row-geometry-" + stage
    record_path = HERE / (prefix + "-run.json")
    with record_path.open("x") as stream:
        stream.write('{"status":"reserved"}\n')
    start = time.process_time()
    wall = time.monotonic()
    initial_children = resource.getrusage(resource.RUSAGE_CHILDREN)
    baseline = start + initial_children.ru_utime + initial_children.ru_stime
    record = {"status": "RUNNING", "stage": stage, "source_archive": [],
              "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
              "route_cpu_allocation_seconds": 40, "pilot_cpu_watchdog_seconds": 30.5,
              "memory_allowance_bytes": MEMORY_LIMIT, "file_limit_bytes": FILE_LIMIT,
              "worker_limit": 1, "profile_limit": 128,
              "worker_cpu_limit_seconds": 15, "worker_wall_limit_seconds": 16,
              "invocation": sys.argv, "python": sys.version}

    def stop(signum, frame):
        raise TimeoutError("controller CPU soft limit reached")

    def guard(phase):
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        cpu = time.process_time() + children.ru_utime + children.ru_stime - baseline
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss + children.ru_maxrss
        record.setdefault("boundary", []).append({"phase": phase, "cpu_seconds": cpu,
                                                  "combined_peak_rss_upper_bytes": rss})
        if rss > MEMORY_LIMIT:
            raise MemoryError("combined controller/child RSS boundary exceeded")
        if stage == "pilot" and cpu > 30.5:
            raise TimeoutError("pilot aggregate CPU boundary exceeded")
        return cpu

    try:
        if not __debug__ or sys.platform != "darwin":
            raise RuntimeError("requires assertions and macOS RSS byte accounting")
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (4, 5) if stage == "preflight" else (6, 40))
        resource.setrlimit(resource.RLIMIT_FSIZE, (FILE_LIMIT, FILE_LIMIT))
        manifest = json.loads(MANIFEST.read_text())
        record["source_manifest_sha256"] = digest(MANIFEST)
        for filename, expected in manifest["source_sha256"].items():
            if Path(filename).name != filename or digest(HERE / filename) != expected:
                raise ValueError("changed or invalid source: " + filename)
        for filename in manifest["archive_source"]:
            archive = HERE / (prefix + "-" + filename.removeprefix("row-"))
            with archive.open("xb") as stream:
                stream.write((HERE / filename).read_bytes())
            record["source_archive"].append({"file": archive.name, "sha256": digest(archive)})
        runtime = {"python-sat": version("python-sat"), "six": version("six"),
                   "pysolvers_sha256": digest(find_spec("pysolvers").origin),
                   "solvers_source_sha256": digest(Path(find_spec("pysat").origin).parent / "solvers.py")}
        if runtime != manifest["runtime"]:
            raise ValueError("changed incremental solver environment")
        record["runtime"] = runtime
        guard("sources checked")
        if stage == "preflight":
            result_path = HERE / "row-geometry-preflight-result.json"
            if result_path.exists():
                raise FileExistsError(result_path)
            preflight = load("row_cone_prescribed_preflight", "row-geometry-preflight.py")
            result = preflight.run_preflight(result_path)
            if result["status"] != "PASS":
                raise ValueError("prescribed preflight failed")
            guard("preflight completed")
            record.update({"status": "EXACT_STRICT_CANDIDATE" if result.get("strict_candidates") else "PASS",
                           "strict_control_candidates": result.get("strict_candidates", []),
                           "result_file": result_path.name,
                           "result_sha256": digest(result_path)})
            return
        prior_path = HERE / "row-geometry-preflight-run.json"
        prior = json.loads(prior_path.read_text())
        if (prior["status"] != "PASS" or prior["source_manifest_sha256"] != digest(MANIFEST)
                or prior["result_sha256"] != digest(HERE / prior["result_file"])):
            raise ValueError("missing, changed, or failed preflight")
        record["preflight_run_sha256"] = digest(prior_path)
        record["prior_preflight_body_cpu_seconds"] = prior["aggregate_cpu_seconds_before_export"]
        model = load("row_cone_controller_model", "row-cone-model.py")
        checker = load("row_cone_controller_checker", "row-cone-certificate.py")
        completion = load("row_completion_controller_helper", "row-geometry-model.py")
        native = load("row_cone_native_wrapper", "row-link-run.py")
        native_model = SimpleNamespace(helper=model.cofactor.helper)
        # Frozen native wrapper compares CPU with 9.5 seconds relative to
        # its baseline; +21 yields this pilot's 30.5-second watchdog.
        budget_start = baseline + 21
        command = [sys.executable, "-u", str(HERE / "row-geometry-worker.py")]
        native_log = HERE / "row-geometry-pilot-worker.log"
        if native_log.exists():
            raise FileExistsError(native_log)
        native.run_native(native_model, command, native_log, 15, 16,
                          budget_start, record, "solver")
        record["worker_process"] = record.pop("solver")
        guard("worker reaped")
        state_path = HERE / "row-geometry-pilot-state.json"
        state = json.loads(state_path.read_text())
        record["worker_state"] = state
        record["worker_state_sha256"] = digest(state_path)
        for filename, value in state.get("source_sha256", {}).items():
            if manifest["source_sha256"].get(filename) != value:
                raise ValueError("worker source differs from frozen manifest")
        instance = completion.formula()
        history = load("row_geometry_controller_history", "row-geometry-history.py").load_history(instance)
        seed_cuts = history["clauses"]
        record["history_summary"] = history["summary"]
        record["cached_seed_cones"] = len(seed_cuts)
        initial_path = HERE / "row-geometry-pilot-initial.cnf"
        expected_initial = [f"p cnf {instance['variables']} {len(instance['clauses']) + len(seed_cuts)}"]
        expected_initial.extend(" ".join(map(str, c)) + " 0" for c in instance["clauses"] + seed_cuts)
        if initial_path.read_text().splitlines() != expected_initial:
            raise ValueError("initial CNF differs from structural base plus cached cones")
        if (state["history_summary"] != history["summary"]
                or state["seed_cone_count"] != len(seed_cuts)
                or state["initial_cnf_clauses"] != len(instance["clauses"]) + len(seed_cuts)
                or state["initial_cnf"]["sha256"] != digest(initial_path)):
            raise ValueError("worker cached-cone provenance differs from controller")
        record["initial_cnf_clauses"] = len(instance["clauses"]) + len(seed_cuts)
        record["initial_cnf_sha256"] = digest(initial_path)
        profiles_path = HERE / "row-geometry-pilot-profiles.jsonl"
        payload = profiles_path.read_bytes()
        record["profile_stream_sha256"] = sha256(payload).hexdigest()
        lines = payload.splitlines(keepends=True)
        complete_lines = [line for line in lines if line.endswith(b"\n")]
        record["incomplete_profile_tail"] = bool(lines and not lines[-1].endswith(b"\n"))
        cuts = []
        matrices = []
        completion_metrics = []
        positive_primary = None
        for index, line in enumerate(complete_lines):
            item = json.loads(line)
            if item["profile"] != index + 1:
                raise ValueError("profile sequence is not consecutive")
            certificate = item["certificate"]
            completed = item["completion"]
            if (completed["schema"] != "row-completion-v1"
                    or completed["strategy"] != "lexicographic-greedy-upward-v1"):
                raise ValueError("unknown completion record schema or strategy")
            raw_primary = completed["initial_primary"]
            final_primary = completed["final_primary"]
            if (len(raw_primary) != 78 or len(final_primary) != 78
                    or any(type(v) is not bool for v in raw_primary + final_primary)
                    or final_primary != certificate["primary"]):
                raise ValueError("completion primary shape or final certificate mismatch")
            additions = completed["accepted_additions"]
            if (any(type(v) is not int or not 0 <= v < 78 for v in additions)
                    or additions != sorted(set(additions))):
                raise ValueError("invalid completion addition indices")
            rebuilt = list(raw_primary)
            for added in additions:
                if rebuilt[added]:
                    raise ValueError("completion added an already selected pair")
                rebuilt[added] = True
            if rebuilt != final_primary:
                raise ValueError("completion addition provenance does not reconstruct final link")
            attempts = completed["attempts"]
            expected_counts = {"attempted_count": 78 - sum(raw_primary),
                               "accepted_count": len(additions),
                               "rejected_count": 78 - sum(raw_primary) - len(additions),
                               "skipped_initial_true_count": sum(raw_primary),
                               "extra_clause_count": len(seed_cuts) + len(cuts),
                               "canonical_audits": 2, "per_addition_canonical_audits": 0}
            if any(type(completed[key]) is not int or completed[key] != value
                   for key, value in expected_counts.items()):
                raise ValueError("completion counters disagree with retained provenance")
            if (any(type(attempt["index"]) is not int for attempt in attempts)
                    or [attempt["index"] for attempt in attempts]
                    != [j for j, selected in enumerate(raw_primary) if not selected]
                    or [attempt["index"] for attempt in attempts if attempt["accepted"]] != additions
                    or any(type(attempt["accepted"]) is not bool for attempt in attempts)
                    or any(attempt["pair"] != list(instance["pairs"][attempt["index"]])
                           for attempt in attempts)):
                raise ValueError("completion attempt log has inconsistent structural provenance")
            raw_matrix = model.reconstructed_matrix(instance, raw_primary)
            final_matrix = model.reconstructed_matrix(instance, final_primary)
            raw_score, final_score = sum(map(sum, raw_matrix)), sum(map(sum, final_matrix))
            if (type(completed["initial_unit_score"]) is not int
                    or type(completed["final_unit_score"]) is not int
                    or completed["initial_row_matrix"] != raw_matrix
                    or completed["final_row_matrix"] != final_matrix
                    or completed["initial_unit_score"] != raw_score
                    or completed["final_unit_score"] != final_score
                    or any(raw_matrix[r][s] > final_matrix[r][s] for r in range(4) for s in range(4))):
                raise ValueError("completion count/provenance mismatch")
            model.checked_primary(instance, model.canonical(instance, raw_primary), seed_cuts + cuts)
            model.checked_primary(instance, model.canonical(instance, final_primary), seed_cuts + cuts)
            completion_metrics.append({"initial_unit_score": raw_score, "final_unit_score": final_score,
                                       "added_pairs": len(additions)})
            # Final legality, exact support arithmetic, and monotone provenance
            # suffice. Rejection reasons and maximality are not cone premises.
            try:
                checked = checker.verify_certificate(certificate)
            except checker.PositiveSupportError as positive:
                if (item["kind"] != "positive_support" or item["verification"] != positive.details
                        or index + 1 != len(complete_lines)):
                    raise ValueError("invalid or misplaced positive-support record")
                positive_primary = certificate["primary"]
                model.checked_primary(instance, model.canonical(instance, positive_primary), seed_cuts + cuts)
                continue
            if checked["status"] != "CONE_VERIFIED":
                raise ValueError("uncertified retained cone")
            matrix = certificate["row_matrix"]
            clause = model.clause_above(instance, matrix)
            if (item["kind"] != "verified_cone" or item["verification"] != checked
                    or item["cut"]["clause"] != list(clause)
                    or item["cut"]["specification"] != checked["clause_specification"]):
                raise ValueError("retained cut differs from exact threshold clause")
            primary = certificate["primary"]
            model.checked_primary(instance, model.canonical(instance, primary), seed_cuts + cuts)
            cuts.append(clause)
            matrices.append(matrix)
        record.update({"audited_completion_profiles": len(completion_metrics),
                       "completion_metrics": completion_metrics,
                       "accepted_completion_additions": sum(m["added_pairs"] for m in completion_metrics),
                       "strictly_increased_scores": sum(m["final_unit_score"] > m["initial_unit_score"] for m in completion_metrics),
                       "audited_cone_profiles": len(cuts),
                       "total_retained_cones": len(seed_cuts) + len(cuts),
                       "cnf_variables": instance["variables"],
                       "base_cnf_clauses": len(instance["clauses"]),
                       "threshold_keys": len(instance["thresholds"]),
                       "unit_score_histogram": {str(score): sum(sum(map(sum, A)) == score for A in matrices)
                                                for score in sorted({sum(map(sum, A)) for A in matrices})}})
        guard("all retained cone certificates audited")
        worker_ok = record["worker_process"]["returncode"] == 0 and record["worker_process"]["censor_reason"] is None
        if worker_ok:
            if (state["status"] not in ("PROFILE_LIMIT", "UNSAT_UNCHECKED", "SAT_CANDIDATE")
                    or record["incomplete_profile_tail"]
                    or state["cuts_logged"] != len(cuts) or state["cuts_added"] != len(cuts)
                    or state["completion_calls_started"] != len(complete_lines)
                    or state["completion_calls_completed"] != len(complete_lines)
                    or state["accepted_completion_additions"] != record["accepted_completion_additions"]
                    or state["checked_profiles"] != len(complete_lines)
                    or state["returned_profiles"] != len(complete_lines)):
                raise ValueError("clean worker state disagrees with retained profile stream")
            expected_calls = len(complete_lines) + int(state["status"] == "UNSAT_UNCHECKED")
            if (state["native_solver_instances_started"] != 1
                    or state["native_solver_instances_completed"] != 1 or not state["native_solver_closed"]
                    or state["native_solve_calls_started"] != expected_calls
                    or state["native_solve_calls_completed"] != expected_calls
                    or state["cut_additions_started"] != len(cuts)
                    or state["verified_cone_profiles"] != len(cuts)
                    or (state["status"] == "PROFILE_LIMIT" and state["returned_profiles"] != 128)
                    or (state["status"] == "SAT_CANDIDATE" and positive_primary is None)):
                raise ValueError("clean worker counters disagree with its terminal status")
        record["status"] = state["status"] if worker_ok else "UNKNOWN"
        replay_path = HERE / "row-geometry-pilot-replay.cnf"
        if replay_path.exists():
            raise FileExistsError(replay_path)
        replay = {"variables": instance["variables"], "clauses": instance["clauses"] + seed_cuts + cuts}
        model.emit_cnf(replay, replay_path)
        record["replay_cnf_sha256"] = digest(replay_path)
        if worker_ok and state["status"] == "UNSAT_UNCHECKED":
            if record["incomplete_profile_tail"] or digest(HERE / "row-geometry-pilot-final.cnf") != digest(replay_path):
                raise ValueError("incremental UNSAT CNF does not match audited cones")
            if guard("proof admission") <= 14:
                executable = "/opt/homebrew/bin/cadical"
                proof = HERE / "row-geometry-pilot-final.drat"
                log = HERE / "row-geometry-pilot-final.log"
                if proof.exists() or log.exists():
                    raise FileExistsError("native final proof output already exists")
                record["solver_binary_sha256"] = digest(executable)
                if record["solver_binary_sha256"] != manifest["native_binary_sha256"]["cadical"]:
                    raise ValueError("changed final native solver")
                if guard("immediately before final solver") > 14:
                    raise TimeoutError("final proof admission changed during setup")
                native.run_native(native_model, [executable, "--seed=6091210", "-t", "6", str(replay_path), str(proof)],
                                  log, 6, 7, budget_start, record, "solver")
                record["final_solver"] = record.pop("solver")
                finished = record["final_solver"]["returncode"] == 20 and record["final_solver"]["censor_reason"] is None
                record["final_trace_complete"] = finished
                if finished and guard("checker admission") <= 22:
                    executable = Path.home() / ".local/bin/drat-trim"
                    record["checker_binary_sha256"] = digest(executable)
                    if record["checker_binary_sha256"] != manifest["native_binary_sha256"]["drat-trim"]:
                        raise ValueError("changed proof checker")
                    if guard("immediately before final checker") > 22:
                        raise TimeoutError("checker admission changed during setup")
                    check_log = HERE / "row-geometry-pilot-final-check.log"
                    if check_log.exists():
                        raise FileExistsError(check_log)
                    native.run_native(native_model, [str(executable), str(replay_path), str(proof), "-t", "8"],
                                      check_log, 8, 9, budget_start, record, "proof_check")
                    if (record["proof_check"]["returncode"] == 0 and record["proof_check"]["censor_reason"] is None
                            and "s VERIFIED" in check_log.read_text().splitlines()):
                        record["status"] = "UNSAT_VERIFIED_WITH_CERTIFIED_CONES"
            else:
                record["proof_skip_reason"] = "insufficient remaining pilot allocation"
        if positive_primary is not None:
            candidate_path = HERE / "row-geometry-pilot-candidate.json"
            repeated = model.strict_candidate(instance, model.canonical(instance, positive_primary), seed_cuts + cuts)
            if repeated is None:
                raise ValueError("independently positive support has no exact candidate")
            if candidate_path.exists():
                try:
                    worker_candidate = json.loads(candidate_path.read_text())
                except (json.JSONDecodeError, UnicodeError) as error:
                    record["partial_candidate_export"] = f"{type(error).__name__}: {error}"
                else:
                    if worker_candidate != repeated:
                        raise ValueError("exported candidate differs from exact independent controller reconstruction")
            recovered = HERE / "row-geometry-pilot-controller-candidate.json"
            with recovered.open("x") as stream:
                json.dump(repeated, stream, indent=2)
                stream.write("\n")
            record["candidate_file"] = recovered.name
            record["candidate_sha256"] = digest(recovered)
            record["status"] = "EXACT_STRICT_CANDIDATE"
        elif state["status"] == "SAT_CANDIDATE":
            raise ValueError("candidate state has no independently positive support record")
        guard("pilot completed")
    except BaseException as error:
        record.update({"status": "FAILED", "exception": f"{type(error).__name__}: {error}",
                       "traceback": traceback.format_exc()})
        raise
    finally:
        retained = []
        if stage == "pilot":
            names = ["-worker.log", "-state.json", "-profiles.jsonl", "-base.cnf", "-initial.cnf", "-final.cnf",
                     "-replay.cnf", "-final.drat", "-final.log", "-final-check.log",
                     "-candidate.json", "-controller-candidate.json"]
            paths = [HERE / ("row-geometry-pilot" + name) for name in names]
            paths.extend(sorted(HERE.glob("row-geometry-pilot-state-*.tmp")))
            for path in paths:
                if path.exists():
                    retained.append({"file": path.name, "bytes": path.stat().st_size, "sha256": digest(path)})
        record["retained_output"] = retained
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        record["native_process_launches"] = record.pop("native_solver_invocations")
        record["producer_cpu_seconds_before_export"] = time.process_time() - start
        record["reaped_child_cpu_seconds"] = children.ru_utime + children.ru_stime - initial_children.ru_utime - initial_children.ru_stime
        record["aggregate_cpu_seconds_before_export"] = record["producer_cpu_seconds_before_export"] + record["reaped_child_cpu_seconds"]
        record["wall_seconds_before_export"] = time.monotonic() - wall
        record["combined_peak_rss_upper_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss + children.ru_maxrss
        record["final_resource_guard_pass"] = (record["combined_peak_rss_upper_bytes"] <= MEMORY_LIMIT
            and record["aggregate_cpu_seconds_before_export"] + record.get("prior_preflight_body_cpu_seconds", 0) <= 40
            and (stage != "pilot" or record["aggregate_cpu_seconds_before_export"] <= 30.5))
        if not record["final_resource_guard_pass"]:
            record["status_before_resource_guard"] = record["status"]
            record["status"] = "RESOURCE_LIMIT"
        record["measurement_scope"] = "Invocation body before final export; external command timers overlap this interval and are not additional CPU."
        record_path.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in ("status", "aggregate_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
