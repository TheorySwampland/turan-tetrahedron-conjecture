"""Archive and bound the exact B34 boundary preflight and native pilot.

One preflight, one CaDiCaL call, and at most one DRAT check are permitted.
All outputs are reserved exclusively. The pinned frozen native wrapper owns
child limits, polling, kill/reap cleanup, and the sampled CPU watchdog.
Its 9.5-second comparison uses baseline+9-prior_preflight_body, so the two
stage bodies together have an 18.5-second watchdog within the 20-second route.
Complete-command external timers include startup/export omitted by body
samples; overlapping timers are never added to those samples.

The final RSS bound is controller peak plus twice the largest reaped child
peak, covering one native child and one ps monitor. Frozen live polling
covers controller/native RSS only. Outer uv/time/shell launchers are outside
this explicit process scope. This module imports no model until main().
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
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "row-b34-boundary-source.json"
NEW_SOURCES = ("row-b34-boundary-model.py", "row-b34-boundary-preflight.py",
               "row-b34-boundary-run.py")
RUNNER_HASH = "f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe"
HELPER_HASH = "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b"
FILE_LIMIT, MEMORY_LIMIT = 20_000_000, 200_000_000
ROUTE_CPU, WATCHDOG_CPU, SEED = 20, 18.5, 6091601
SOLVER = Path("/opt/homebrew/bin/cadical")
CHECKER = Path.home() / ".local/bin/drat-trim"

EXPECTED_KEYS = ("expected_Q", "expected_K", "expected_margin")
TARGET_COUNTS = {"F01": 12, "F02": 24, "F03": 12, "F04": 24, "F05": 12, "F06": 12, "F07": 12,
                 "A01": 12, "A02": 12, "A03": 12, "A04": 24, "A05": 24, "A06": 24,
                 "A07": 24, "A08": 24, "A09": 24, "A10": 24, "A11": 24, "A12": 12, "A13": 24,
                 "D01": 24, "D02": 24, "D03": 24, "D04": 24}
FAMILY_COUNTS = {"one_four": 108, "adjacent_fives": 264, "disjoint_fives": 96}


def require(condition, message):
    if not condition:
        raise ValueError(message)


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


def reserve(path):
    """Reserve a native-owned output before its frozen writer opens it."""
    with Path(path).open("xb"):
        pass


def write_json(path, value):
    with Path(path).open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def checked_preflight(result, manifest):
    require(result["status"] == "PASS", "prescribed preflight did not pass")
    require(result["source_sha256"] == manifest["source_sha256"]["row-b34-boundary-preflight.py"],
            "preflight source differs from manifest")
    require(result["model_source_sha256"] == manifest["source_sha256"]["row-b34-boundary-model.py"],
            "preflight model differs from manifest")
    for filename, expected in result["dependency_sha256"].items():
        require(manifest["source_sha256"].get(filename) == expected,
                "preflight dependency differs from manifest: " + filename)
    expected = {"formula_generation_count": 1, "cnf_variables": 1656, "cnf_clauses": 13314,
                "unchanged_prefix_clauses": 4121, "new_selector_variables": 468,
                "new_suffix_clauses": 9193, "binary_exact_bounds": 9192,
                "omitted_zero_lower_bounds": 168, "normalized_type_count": 24,
                "synthetic_positive_controls": 468, "all_false_selector_controls": 468,
                "wrong_selector_controls": 218556, "one_count_shift_controls": 9192,
                "formal_arithmetic_controls": 468, "singular_profile_controls": 72,
                "candidate_decoder_invocations": 0, "literal_receiver_invocations": 0,
                "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
                "historical_certificate_replays": 0, "old_preflight_replays": 0}
    require(all(type(result[key]) is int and result[key] == value for key, value in expected.items()),
            "prescribed preflight scope changed")
    require(result["strict_candidates"] == [], "preflight reported a candidate; pilot is forbidden")
    require(result["family_profile_counts"] == FAMILY_COUNTS
            and result["shift_suffix_clause_extent"] == [1, 9192]
            and len(result["normalized_controls"]) == 24
            and {item["tag"]: item["placements"] for item in result["normalized_controls"]} == TARGET_COUNTS,
            "prescribed normalized families or compact controls changed")


def checked_reception(instance, candidate, preflight):
    """Link the canonical selected profile to the independent literal result."""
    checked, received = candidate["assignment_check"], candidate["inspection"]
    index = checked["profile_index"]
    require(type(index) is int and 0 <= index < len(instance["profiles"]),
            "candidate profile index is invalid")
    profile = instance["profiles"][index]
    tag = checked["tag"]
    require(tag in TARGET_COUNTS and tag == profile["tag"]
            and checked["canonical_base_checked"] is True
            and checked["full_native_assignment_checked"] is True
            and tuple(checked["permutation"]) == profile["permutation"]
            and tuple(map(tuple, checked["row_matrix"])) == profile["matrix"]
            and tuple(checked["row_weights"]) == profile["old_row_weights"]
            and tuple(checked["raw_row_weights"]) == profile["raw_row_weights"]
            and checked["raw_gap"] == profile["raw_gap"]
            and checked["old_scale"] == profile["old_scale"]
            and checked["family"] == profile["family"]
            and tuple(checked["deficits"]) == profile["deficits"]
            and checked["literal_old_edges_checked"] is True
            and checked["literal_old_edge_count"] == 184
            and checked["literal_old_triple_positions"] == 364,
            "candidate provenance differs from its canonical selected profile")
    control = next(item for item in preflight["normalized_controls"] if item["tag"] == tag)
    expected = tuple(control[key] for key in EXPECTED_KEYS)
    require(tuple(checked[key] for key in EXPECTED_KEYS) == expected
            and tuple(profile[key] for key in EXPECTED_KEYS) == expected
            and profile["raw_gap"] == control["raw_gap"]
            and profile["old_scale"] == control["old_scale"]
            and profile["family"] == control["family"]
            and profile["deficits"] == tuple(control["deficits"])
            and profile["raw_row_weights"] == tuple(control["raw_row_weights"][role]
                                                    for role in profile["permutation"])
            and profile["old_row_weights"] == tuple(control["old_row_weights"][role]
                                                    for role in profile["permutation"]),
            "candidate target values differ from the prescribed tag")
    require(received["valid"] is True and received["counterexample"] is True
            and (received["Q"], received["K"], received["margin_9K_minus_5Q3"]) == expected
            and received["checked_four_label_multisets"] == 1820,
            "exact candidate reception disagrees with the prescribed anchor")
    return checked, received


def assignment_from_log(path, maximum):
    """Parse only complete, consistent DIMACS witness lines."""
    values = {}
    with Path(path).open(encoding="utf-8") as stream:
        for line in stream:
            if not line.startswith("v "):
                continue
            for token in line.split()[1:]:
                literal = int(token)
                if literal == 0:
                    continue
                require(1 <= abs(literal) <= maximum, "SAT witness literal is out of range")
                variable, value = abs(literal), literal > 0
                require(variable not in values or values[variable] == value,
                        "SAT witness contains contradictory literals")
                values[variable] = value
    require(set(values) == set(range(1, maximum + 1)), "SAT witness is incomplete")
    return values


def clean(sample, code):
    return (sample["returncode"] == code and sample["censor_reason"] is None
            and "exception" not in sample)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("preflight", "pilot"))
    stage = parser.parse_args().stage
    prefix = "row-b34-boundary-" + stage
    record_path = HERE / (prefix + "-run.json")
    write_json(record_path, {"status": "RESERVED", "stage": stage})
    start, wall = time.process_time(), time.monotonic()
    initial_children = resource.getrusage(resource.RUSAGE_CHILDREN)
    baseline = start + initial_children.ru_utime + initial_children.ru_stime
    record = {"status": "RUNNING", "stage": stage, "source_archive": [],
              "native_solver_invocations": 0, "native_proof_checker_invocations": 0,
              "native_solver_launch_attempts": 0, "native_proof_checker_launch_attempts": 0,
              "formula_generation_attempts": 0, "formula_generation_count": 0,
              "candidate_decoder_invocations": 0, "literal_receiver_invocations": 0,
              "route_cpu_allocation_seconds": ROUTE_CPU,
              "combined_body_cpu_watchdog_seconds": WATCHDOG_CPU,
              "prior_preflight_body_cpu_seconds": 0,
              "memory_allowance_bytes": MEMORY_LIMIT, "file_limit_bytes": FILE_LIMIT,
              "worker_limit": 1, "solver_cpu_seconds": 5, "solver_wall_seconds": 6,
              "checker_cpu_seconds": 5, "checker_wall_seconds": 6,
              "seed": SEED, "invocation": sys.argv, "python": sys.version}
    outputs = []
    proof = HERE / (prefix + ".drat")
    cnf = HERE / (prefix + ".cnf")
    trace_complete = False

    def stop(signum, frame):
        raise TimeoutError("controller CPU soft limit reached")

    def body_cpu():
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        return time.process_time() + children.ru_utime + children.ru_stime - baseline

    def guard(phase):
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        own = body_cpu()
        total = own + record["prior_preflight_body_cpu_seconds"]
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss + 2 * children.ru_maxrss
        record.setdefault("boundary", []).append(
            {"phase": phase, "stage_body_cpu_seconds": own, "combined_body_cpu_seconds": total,
             "combined_peak_rss_upper_bytes": rss})
        if rss > MEMORY_LIMIT:
            raise MemoryError("controller plus native/monitor RSS bound exceeded")
        if total > (WATCHDOG_CPU if stage == "pilot" else 5):
            raise TimeoutError("stage CPU boundary exceeded")
        for path in outputs:
            if path.exists() and path.stat().st_size > FILE_LIMIT:
                raise OSError("artifact exceeds the file allowance: " + path.name)
        return total

    try:
        require(__debug__ and sys.platform == "darwin",
                "requires assertions and macOS RSS byte accounting")
        signal.signal(signal.SIGXCPU, stop)
        resource.setrlimit(resource.RLIMIT_CPU, (4, 5) if stage == "preflight" else (2, 20))
        resource.setrlimit(resource.RLIMIT_FSIZE, (FILE_LIMIT, FILE_LIMIT))
        manifest = json.loads(MANIFEST.read_text())
        record["source_manifest_sha256"] = digest(MANIFEST)
        require(tuple(manifest["archive_source"]) == NEW_SOURCES, "archive source contract changed")
        require(manifest["seed"] == SEED, "native seed differs from fixed route")
        required = set(NEW_SOURCES) | {"row-link-run.py", "constructive-cayley.py", "template.py"}
        require(required <= set(manifest["source_sha256"]), "manifest omits a required source")
        for filename, expected in manifest["source_sha256"].items():
            require(Path(filename).name == filename and digest(HERE / filename) == expected,
                    "changed or invalid source: " + filename)
        require(manifest["source_sha256"]["row-link-run.py"] == RUNNER_HASH
                and manifest["source_sha256"]["constructive-cayley.py"] == HELPER_HASH,
                "frozen native wrapper or limits helper changed")
        runtime = {"python_executable": str(Path(sys.executable).resolve()),
                   "python_sha256": digest(sys.executable), "python_version": sys.version}
        require(runtime == manifest["runtime"], "Python runtime differs from frozen manifest")
        record["runtime"] = runtime
        binaries = {"cadical": digest(SOLVER), "drat-trim": digest(CHECKER)}
        require(binaries == manifest["native_binary_sha256"], "native binaries changed")
        record["native_binary_sha256"] = binaries
        manifest_archive = HERE / (prefix + "-source.json")
        outputs.append(manifest_archive)
        with manifest_archive.open("xb") as stream:
            stream.write(MANIFEST.read_bytes())
        require(digest(manifest_archive) == record["source_manifest_sha256"],
                "manifest changed while archiving")
        for filename in NEW_SOURCES:
            archive = HERE / (prefix + "-" + filename.removeprefix("row-b34-boundary-"))
            outputs.append(archive)
            with archive.open("xb") as stream:
                stream.write((HERE / filename).read_bytes())
            expected = manifest["source_sha256"][filename]
            require(digest(archive) == expected, "source changed while archiving")
            record["source_archive"].append({"source": filename, "file": archive.name, "sha256": expected})
        guard("sources, runtime, binaries and archives checked")

        if stage == "preflight":
            output = HERE / (prefix + "-result.json")
            outputs.append(output)
            require(not output.exists(), "preflight output already exists")
            preflight = load("row_b34_boundary_prescribed_preflight", "row-b34-boundary-preflight.py")
            record["formula_generation_attempts"] = None
            record["formula_generation_count"] = None
            result = preflight.run_preflight(output)
            checked_preflight(result, manifest)
            record.update({"status": "PASS", "result_file": output.name,
                           "formula_generation_attempts": 1, "formula_generation_count": 1,
                           "result_sha256": digest(output)})
            guard("preflight completed")
            return

        prior_path = HERE / "row-b34-boundary-preflight-run.json"
        prior = json.loads(prior_path.read_text())
        result_path = HERE / "row-b34-boundary-preflight-result.json"
        require(prior["status"] == "PASS" and prior["stage"] == "preflight"
                and prior["final_resource_guard_pass"] is True
                and prior["source_manifest_sha256"] == record["source_manifest_sha256"]
                and prior["result_file"] == result_path.name
                and prior["result_sha256"] == digest(result_path)
                and prior["native_solver_invocations"] == 0
                and prior["native_proof_checker_invocations"] == 0,
                "pilot requires the unchanged, clean, resource-passing preflight")
        preflight_result = json.loads(result_path.read_text())
        checked_preflight(preflight_result, manifest)
        require(len(prior["source_archive"]) == 3, "preflight source archives are incomplete")
        for item in prior["source_archive"]:
            require(Path(item["file"]).name == item["file"]
                    and item["sha256"] == manifest["source_sha256"][item["source"]]
                    and digest(HERE / item["file"]) == item["sha256"],
                    "preflight source archive changed")
        previous_cpu = prior["aggregate_cpu_seconds_before_export"]
        require(type(previous_cpu) in (int, float) and 0 <= previous_cpu <= 5,
                "invalid preflight body CPU measurement")
        record["prior_preflight_body_cpu_seconds"] = previous_cpu
        record["preflight_run_sha256"] = digest(prior_path)
        guard("preflight admission checked")
        model = load("row_b34_boundary_pilot_model", "row-b34-boundary-model.py")
        native = load("row_b34_boundary_native_wrapper", "row-link-run.py")
        helper = load("row_b34_boundary_native_limits", "constructive-cayley.py")
        native_model = SimpleNamespace(helper=helper)
        record["formula_generation_attempts"] = 1
        instance = model.formula()
        record["formula_generation_count"] = 1
        require(instance["variables"] == 1656 and len(instance["clauses"]) == 13314
                and instance["base"]["variables"] == 1188
                and len(instance["base"]["clauses"]) == 4121
                and tuple(instance["selectors"]) == tuple(range(1189, 1657))
                and len(instance["profiles"]) == 468, "unexpected exact-boundary instance")
        require({tag: sum(profile["tag"] == tag for profile in instance["profiles"])
                 for tag in TARGET_COUNTS} == TARGET_COUNTS
                and {family: sum(profile["family"] == family for profile in instance["profiles"])
                     for family in FAMILY_COUNTS} == FAMILY_COUNTS, "prescribed boundary union changed")
        fingerprint = sha256()
        for profile in instance["profiles"]:
            fingerprint.update(json.dumps(profile, sort_keys=True, separators=(",", ":")).encode())
            fingerprint.update(b"\n")
        require(fingerprint.hexdigest() == preflight_result["profile_sha256"],
                "pilot profiles or witnesses differ from the passing independent preflight")
        outputs.append(cnf)
        model.emit_cnf(instance, cnf)
        record.update({"cnf_file": cnf.name, "cnf_sha256": digest(cnf),
                       "cnf_variables": 1656, "cnf_clauses": 13314,
                       "base_variables": 1188, "base_clauses": 4121,
                       "anchor_profile_count": 468, "anchor_tag_counts": TARGET_COUNTS,
                       "family_profile_counts": FAMILY_COUNTS, "profile_sha256": fingerprint.hexdigest(),
                       "selectors": list(instance["selectors"]),
                       "profiles": instance["profiles"], "formula_generation_count": 1})
        log = HERE / (prefix + ".log")
        for path in (proof, log):
            reserve(path)
            outputs.append(path)
        require(digest(SOLVER) == binaries["cadical"], "native solver changed before launch")
        if guard("immediately before solver") > 6:
            record.update({"status": "UNKNOWN", "solver_skip_reason": "combined body admission exceeds six CPU seconds"})
            return
        budget_start = baseline + 9 - previous_cpu
        record["native_watchdog_budget_start"] = budget_start
        native.run_native(native_model,
                          [str(SOLVER), "--seed=" + str(SEED), "-t", "5", str(cnf), str(proof)],
                          log, 5, 6, budget_start, record, "solver")
        sample = record["solver"]
        trace_complete = clean(sample, 20) and proof.is_file()
        record["status"] = ("SAT_UNVERIFIED" if clean(sample, 10) else
                            "UNSAT_UNCHECKED" if trace_complete else "UNKNOWN")
        guard("native solver reaped")

        if clean(sample, 10):
            values = assignment_from_log(log, instance["variables"])
            record["candidate_decoder_invocations"] = 1
            record["literal_receiver_invocations"] = None
            candidate = model.decode_candidate(instance, values)
            checked, received = checked_reception(instance, candidate, preflight_result)
            candidate_path = HERE / (prefix + "-candidate.json")
            outputs.append(candidate_path)
            write_json(candidate_path, candidate)
            record.update({"candidate_file": candidate_path.name, "candidate_sha256": digest(candidate_path),
                           "assignment_check": checked,
                           "literal_inspection": received, "candidate_decoder_invocations": 1,
                           "literal_receiver_invocations": 1, "status": "EXACT_STRICT_CANDIDATE"})
        elif trace_complete:
            record["solver_trace_sha256"] = digest(proof)
            require(digest(cnf) == record["cnf_sha256"], "CNF changed before proof checking")
            require(digest(CHECKER) == binaries["drat-trim"], "proof checker changed before launch")
            check_log = HERE / (prefix + "-check.log")
            if guard("checker admission after input hashing") <= 11:
                reserve(check_log)
                outputs.append(check_log)
                if guard("immediately before checker") <= 11:
                    native.run_native(native_model,
                                      [str(CHECKER), str(cnf), str(proof), "-t", "5"],
                                      check_log, 5, 6, budget_start, record, "proof_check")
                    verified = False
                    with check_log.open(encoding="utf-8") as stream:
                        verified = any(line.rstrip("\r\n") == "s VERIFIED" for line in stream)
                    require(digest(cnf) == record["cnf_sha256"]
                            and digest(proof) == record["solver_trace_sha256"],
                            "checker inputs changed during verification")
                    if clean(record["proof_check"], 0) and verified:
                        record["status"] = "UNSAT_VERIFIED"
                else:
                    record["checker_skip_reason"] = "admission changed during checker setup"
            else:
                record["checker_skip_reason"] = "combined body admission exceeds eleven CPU seconds"
        guard("pilot completed")
    except BaseException as error:
        record.update({"status": "UNKNOWN" if isinstance(error, (TimeoutError, MemoryError, KeyboardInterrupt))
                       else "FAILED", "exception": f"{type(error).__name__}: {error}",
                       "traceback": traceback.format_exc()})
        raise
    finally:
        retained = []
        for path in outputs:
            try:
                if path.exists():
                    retained.append({"file": path.name, "bytes": path.stat().st_size,
                                     "sha256": digest(path)})
            except BaseException as error:
                record.setdefault("finalization_errors", []).append(
                    {"file": path.name, "error": f"{type(error).__name__}: {error}"})
        record["retained_output"] = retained
        record["trace_complete"] = trace_complete
        children = resource.getrusage(resource.RUSAGE_CHILDREN)
        record["producer_cpu_seconds_before_export"] = time.process_time() - start
        record["reaped_child_cpu_seconds"] = (children.ru_utime + children.ru_stime
                                             - initial_children.ru_utime - initial_children.ru_stime)
        own = record["producer_cpu_seconds_before_export"] + record["reaped_child_cpu_seconds"]
        record["aggregate_cpu_seconds_before_export"] = own
        record["combined_stage_body_cpu_seconds_before_export"] = own + record["prior_preflight_body_cpu_seconds"]
        record["wall_seconds_before_export"] = time.monotonic() - wall
        record["producer_peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        record["maximum_reaped_child_rss_bytes"] = children.ru_maxrss
        record["combined_peak_rss_upper_bytes"] = record["producer_peak_rss_bytes"] + 2 * children.ru_maxrss
        record["final_resource_guard_pass"] = (
            record["combined_peak_rss_upper_bytes"] <= MEMORY_LIMIT
            and not record.get("finalization_errors")
            and all(item["bytes"] <= FILE_LIMIT for item in retained)
            and record["combined_stage_body_cpu_seconds_before_export"] <= ROUTE_CPU
            and (stage != "preflight" or own <= 5))
        if not record["final_resource_guard_pass"]:
            record["status_before_resource_guard"] = record["status"]
            record["status"] = "RESOURCE_LIMIT"
        record["measurement_scope"] = (
            "Stage body through final artifact hashes and samples, excluding initial interpreter/import work "
            "and final JSON export/teardown. Root's external command timers include those intervals and overlap "
            "these samples. RSS bound covers controller, one native child and one ps monitor; outer launchers "
            "are excluded. The frozen live watchdog is sampled, not a hard aggregate CPU limit.")
        record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({key: record[key] for key in
                          ("status", "combined_stage_body_cpu_seconds_before_export", "combined_peak_rss_upper_bytes")}))


if __name__ == "__main__":
    main()
