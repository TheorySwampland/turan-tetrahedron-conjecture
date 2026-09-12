"""One prescribed delta preflight for the diagonal/star frontier.

Import defines helpers only. The previous passing preflight and certified
history are pinned premises, not arithmetic suites to replay. Synthetic
controls assign signed threshold meanings only. Four successful completion
calls and one rejected input exercise the changed diagonal guard; only the
one new final receives a support certificate check. A positive
result is received exactly and retained, never presumed to be a safe cone.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-frontier-model.py": "7619ab7fea190da73da913cb6022349cf77e21f3103d32ed2de2bccc309ac232",
    "row-frontier-history.py": "c96ea990fc6e379eda3024a22968f11efe8bd55b97cfcf82953a8337fd1a2ed3",
    "row-geometry-model.py": "1d7ad19fe17ec0bb27bd2c12205d4625a7bdfc0cb99bcb725a6941c0b1bf9a60",
    "row-cone-model.py": "88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9",
    "row-cone-certificate.py": "211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702",
    "row-star-frontier.md": "ebb11ecbe4fa910f973ee1cfe4f44fb1f77e74e7dd988f3dfa7958a5d8e982bb",
    "row-star-frontier-review.md": "6cc52715a7cee938f2b4fb612ec6c849d4e1761a3b25a06bec90545c43c0052e",
    "row-low-diagonal.md": "c631044c62c387be43ee38285ed1248855abaaa0112a9a22d2fbcc633571ef23",
    "row-low-diagonal-review.md": "cb034b2d885b6a8eb0ce2d194f5ef9bb9a58cabd4dcb66939b0c315274aa3c43",
    "row-geometry-preflight.py": "c5b96246aa3bef140392953f03c807f03d85a56fb9bb3e14edec79184046b6cb",
    "row-geometry-preflight-result.json": "e6c6ccb9aa50f58b81b49eebd57fd9f4f7e0de239cba36604a8e476cba33aa1d",
    "row-geometry-preflight-run.json": "9508a2d88c358285990c7f39e9fb9131bb2f7e2737ecf9a0f00392ffc91671e4",
    "row-geometry-source.json": "99dcee6e1f026d169ec1a53aa41a1a2adc4354c26277be56206f2fb36bcf326f",
    "row-geometry-source-review.md": "5c8f16ba7e0c02dd5bb6ef555b02bf6cdc527457f2b5ded8772f28ec148b95b8",
    "row-geometry-ledger.json": "1a60d417ae66152ab65215833f2bff12f93fb8f2a10c5cb3659d6756a358f8a0",
    "row-geometry-pilot-profiles.jsonl": "543319a870c611e91e26918dc8887110adcd925037009651f8a42054060ea9b2",
    "row-geometry-pilot-base.cnf": "995ec36109c63916ef5227c8e401f80b19490f390af589a0e6b8777ce9bead46",
    "row-completion-pilot-profiles.jsonl": "e2480669b3d76d0f9b8fb3d845d2a08f3ff974e9798278e38d5b24819e5feecf",
    "row-completion-preflight.py": "87bf82c3022009868236bc88e1f278b2de28a87910e9fe245afa2b513ed7dc75",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def literal(lit, values):
    return values[abs(lit)] if lit > 0 else not values[abs(lit)]


def holds(clauses, values):
    return all(any(literal(lit, values) for lit in clause) for clause in clauses)


def actual_primary(primary):
    return type(primary) is list and len(primary) == 78 and all(type(v) is bool for v in primary)


def direct_matrix(pairs, primary):
    """Recount via a symmetric 12x12 link, not incremental row updates."""
    link = [[False] * 12 for _ in range(12)]
    for (i, j), chosen in zip(pairs, primary):
        link[i][j] = link[j][i] = chosen
    return [[sum(link[i][j] for i in range(3 * r, 3 * r + 3)
                 for j in range(3 * s, 3 * s + 3))
             for s in range(4)] for r in range(4)]


def threshold_values(instance, matrix):
    """Assign semantic thresholds, without claiming a full CNF assignment."""
    values = {}
    for (r, s, minimum), lit in instance["thresholds"].items():
        predicate = matrix[r][s] >= minimum
        value = predicate if lit > 0 else not predicate
        require(abs(lit) not in values or values[abs(lit)] == value,
                "inconsistent aliased threshold meaning")
        values[abs(lit)] = value
    return values


def expected_frontier(instance):
    # Deficits from (5,5,5,5) sum to four: these are the five partitions.
    diagonals = sorted({p for shape in ((1, 5, 5, 5), (2, 4, 5, 5), (3, 3, 5, 5),
                                       (3, 4, 4, 5), (4, 4, 4, 4))
                        for p in permutations(shape)})
    thresholds = instance["thresholds"]
    diagonal_clauses = tuple(tuple(-thresholds[r, r, minimum]
                                  for r, minimum in enumerate(counts)) for counts in diagonals)
    star_specs = []
    for support in combinations(range(4), 3):
        for center in support:
            if support == (0, 1, 2) and center == 0:
                continue
            leaves = [r for r in support if r != center]
            keys = tuple((r, r, 4) for r in support)
            keys += tuple((*sorted((center, leaf)), 6) for leaf in leaves)
            keys += ((leaves[0], leaves[1], 5),)
            star_specs.append((support, center, keys))
    star_clauses = tuple(tuple(-thresholds[key] for key in keys)
                         for _, _, keys in star_specs)
    require(len(diagonals) == 35 and len(star_specs) == 11, "prescribed suffix count changed")
    return diagonal_clauses, diagonals, star_clauses, star_specs


def stream_records(filename):
    payload = (HERE / filename).read_bytes()
    records = [json.loads(line) for line in payload.splitlines()]
    require(payload.endswith(b"\n") and len(records) == 128, "historical stream shape changed")
    require([item["profile"] for item in records] == list(range(1, 129)),
            "historical profile order changed")
    return records


def expect_value_error(call, message):
    try:
        call()
    except ValueError as error:
        return str(error)
    raise AssertionError(message)


def run_preflight(output):
    started = time.process_time()
    with Path(output).open("x", encoding="utf-8") as stream:
        for filename, expected in DEPENDENCIES.items():
            require(digest(HERE / filename) == expected, "changed dependency: " + filename)
        old_result = json.loads((HERE / "row-geometry-preflight-result.json").read_text())
        old_run = json.loads((HERE / "row-geometry-preflight-run.json").read_text())
        require(old_result["status"] == old_run["status"] == "PASS", "old preflight is not PASS")
        require(old_run["final_resource_guard_pass"] is True
                and old_run["result_sha256"] == DEPENDENCIES["row-geometry-preflight-result.json"]
                and old_run["source_manifest_sha256"] == DEPENDENCIES["row-geometry-source.json"]
                and old_result["source_sha256"] == DEPENDENCIES["row-geometry-preflight.py"],
                "old passing prerequisite linkage changed")
        frontier = load("row_frontier_delta_model", "row-frontier-model.py")
        history = load("row_frontier_delta_history", "row-frontier-history.py")
        model = load("row_frontier_delta_frozen_model", "row-cone-model.py")
        checker = load("row_frontier_delta_checker", "row-cone-certificate.py")
        instance = frontier.formula()
        require(instance["variables"] == 1188 and len(instance["clauses"]) == 4121,
                "unexpected frontier formula dimensions")
        old_base = (HERE / "row-geometry-pilot-base.cnf").read_text().splitlines()
        require(old_base == ["p cnf 1188 4075"] +
                [" ".join(map(str, c)) + " 0" for c in instance["clauses"][:4075]],
                "the retained 4075-clause prefix changed")
        diagonal_clauses, diagonal_specs, star_clauses, star_specs = expected_frontier(instance)
        clauses = diagonal_clauses + star_clauses
        require(tuple(instance["clauses"][4075:]) == clauses
                and tuple(instance["frontier_diagonal_clauses"]) == diagonal_clauses
                and tuple(instance["frontier_star_clauses"]) == star_clauses
                and tuple(instance["frontier_clauses"]) == clauses,
                "frontier suffix differs from the independent specification")

        diagonal_controls = []
        samples = [(list(counts), None, [index]) for index, counts in enumerate(diagonal_specs)]
        for counts in diagonal_specs:
            for r in range(4):
                lowered = list(counts)
                lowered[r] -= 1
                samples.append((lowered, r, []))
        samples += [([0, 0, 0, 0], None, []), ([5, 5, 5, 5], None, list(range(35)))]
        for counts, lowered, expected_failures in samples:
            matrix = [[0] * 4 for _ in range(4)]
            for r, value in enumerate(counts):
                matrix[r][r] = value
            values = threshold_values(instance, matrix)
            failures = [i for i, clause in enumerate(clauses) if not holds((clause,), values)]
            require(failures == expected_failures, "diagonal boundary/index/sign mismatch")
            expected_reasons = ([] if sum(counts) <= 15 else
                                [{"kind": "diagonal_sum", "value": sum(counts), "bound": 15}])
            require(frontier.integer_guard_reasons(matrix) == expected_reasons,
                    "completion diagonal guard disagrees with its integer boundary oracle")
            require(frontier.structural_reasons(matrix) == expected_reasons,
                    "structural diagonal predicate disagrees with its boundary oracle")
            diagonal_controls.append({"diagonals": counts, "lowered_coordinate": lowered,
                                      "failed_clause_indices": failures, "guard_reasons": expected_reasons})
        star_controls = []
        for index, (support, center, keys) in enumerate(star_specs):
            for lowered in (None, *range(6)):
                matrix = [[0] * 4 for _ in range(4)]
                for j, (r, s, minimum) in enumerate(keys):
                    matrix[r][s] = matrix[s][r] = minimum - (j == lowered)
                values = threshold_values(instance, matrix)
                failures = [i for i, clause in enumerate(clauses) if not holds((clause,), values)]
                require(failures == ([35 + index] if lowered is None else []),
                        "remaining-star premise/index/sign mismatch")
                expected_reasons = ([] if lowered is not None else
                                    [{"kind": "star", "rows": list(support), "center": center,
                                      "values": [4, 4, 4, 6, 6, 5],
                                      "minimum": [4, 4, 4, 6, 6, 5]}])
                require(frontier.structural_reasons(matrix) == expected_reasons,
                        "direct star predicate disagrees with its independent boundary oracle")
                star_controls.append({"support": list(support), "center": center,
                                      "lowered_premise": lowered, "row_matrix": matrix,
                                      "failed_clause_indices": failures, "structural_reasons": expected_reasons})
        require(len(diagonal_controls) == 177 and len(star_controls) == 77, "control scope changed")

        retained = history.load_history(instance)
        completion_profiles = stream_records("row-completion-pilot-profiles.jsonl")
        geometry_profiles = stream_records("row-geometry-pilot-profiles.jsonl")
        profiles = completion_profiles + geometry_profiles
        seeds = [tuple(item["cut"]["clause"]) for item in profiles]
        require([tuple(c) for c in retained["clauses"]] == seeds and len(seeds) == 256,
                "history loader changed the ordered 256 seed clauses")
        for record, clause in zip(profiles, seeds):
            require(record["kind"] == "verified_cone"
                    and record["verification"]["status"] == "CONE_VERIFIED",
                    "cached premise is not independently verified")
            mapped = tuple(instance["thresholds"][part["rows"][0], part["rows"][1], part["minimum"]]
                           for part in record["verification"]["clause_specification"])
            require(mapped == clause, "cached signed threshold mapping changed")

        negative = completion_profiles[19]["certificate"]
        primary = negative["primary"]
        require(actual_primary(primary), "negative fixture primary type changed")
        matrix = direct_matrix(instance["pairs"], primary)
        require(matrix == negative["row_matrix"] and [matrix[r][r] for r in range(4)] == [3, 4, 5, 4],
                "negative fixture is not the prescribed diagonal-16 old anchor")
        values = model.canonical(instance, primary)
        old_instance = dict(instance, clauses=instance["clauses"][:4075])
        require(model.checked_primary(old_instance, values, seeds[:19]) == primary,
                "negative anchor no longer satisfies its old base and historical prefix")
        negative_reason = {"kind": "diagonal_sum", "value": 16, "bound": 15}
        require(frontier.integer_guard_reasons(matrix) == [negative_reason], "negative guard reason changed")
        cnf_error = expect_value_error(lambda: model.checked_primary(instance, values, seeds[:19]),
                                      "new CNF accepted the diagonal-16 anchor")
        completion_error = expect_value_error(lambda: frontier.complete(instance, primary, seeds[:19]),
                                             "new completion accepted a diagonal-16 initial anchor")
        negative_control = {"source_profile": 20, "prior_cone_count": 19, "primary": primary,
                            "row_matrix": matrix, "old_base_accepted": True,
                            "new_cnf_error": cnf_error, "completion_error": completion_error,
                            "guard_reasons": [negative_reason], "cached_certificate_replayed": False}

        controls = [
            ("completion_final_1", completion_profiles[0]["certificate"]["primary"], seeds[:0],
             completion_profiles[0]["certificate"]),
            ("geometry_final_1", geometry_profiles[0]["certificate"]["primary"], seeds[:128],
             geometry_profiles[0]["certificate"]),
            ("geometry_final_128", geometry_profiles[127]["certificate"]["primary"], seeds[:255],
             geometry_profiles[127]["certificate"]),
            ("completion_raw_3", completion_profiles[2]["completion"]["initial_primary"], seeds[:2], None),
        ]
        completion_controls, strict_candidates = [], []
        positive_calls = receiver_calls = 0
        boundary_checks = []
        for name, initial, prefix, cached in controls:
            require(actual_primary(initial), name + ": invalid initial primary")
            initial_matrix = direct_matrix(instance["pairs"], initial)
            raw_values = model.canonical(instance, initial)
            require(model.checked_primary(instance, raw_values, prefix) == initial, name + ": initial CNF failed")
            completed = frontier.complete(instance, initial, extra_clauses=prefix)
            require(completed["schema"] == "row-completion-v1"
                    and completed["strategy"] == "lexicographic-greedy-upward-v1",
                    name + ": completion schema changed")
            final = completed["final_primary"]
            require(actual_primary(final) and completed["initial_primary"] == initial,
                    name + ": primary provenance failed")
            additions, attempts = completed["accepted_additions"], completed["attempts"]
            require(all(type(i) is int and 0 <= i < 78 for i in additions)
                    and additions == sorted(set(additions)), name + ": malformed additions")
            require([a["index"] for a in attempts] == [i for i, v in enumerate(initial) if not v]
                    and all(type(a["index"]) is int and type(a["accepted"]) is bool for a in attempts)
                    and [a["index"] for a in attempts if a["accepted"]] == additions,
                    name + ": attempt order or accepted-index provenance failed")
            rebuilt = list(initial)
            for attempt in attempts:
                index = attempt["index"]
                require(attempt["pair"] == list(instance["pairs"][index])
                        and bool(attempt["reasons"]) != attempt["accepted"],
                        name + ": attempt pair or reason provenance failed")
                trial = list(rebuilt)
                trial[index] = True
                trial_matrix = direct_matrix(instance["pairs"], trial)
                require(type(attempt["trial_unit_score"]) is int
                        and attempt["trial_unit_score"] == sum(map(sum, trial_matrix)),
                        name + ": trial score provenance failed")
                if cached is None and index in (1, 2, 12):
                    expected = index == 1
                    trial_diagonal = {1: 15, 2: 17, 12: 16}[index]
                    require(attempt["accepted"] == expected
                            and attempt["pair"] == {1: [0, 1], 2: [0, 2], 12: [1, 1]}[index]
                            and sum(trial_matrix[r][r] for r in range(4)) == trial_diagonal,
                            "new raw control failed the prescribed real 15/17/16 boundary")
                    if not expected:
                        require({"kind": "diagonal_sum", "value": trial_diagonal, "bound": 15}
                                in attempt["reasons"],
                                "new rejection omitted diagonal bound 15")
                    trial_values = model.canonical(instance, trial)
                    require(holds(prefix, trial_values)
                            and holds(instance["clauses"], trial_values) == expected,
                            "real boundary trial disagrees with full canonical CNF")
                    boundary_checks.append({"index": index, "accepted": expected,
                                            "diagonal_sum": trial_diagonal})
                if attempt["accepted"]:
                    rebuilt = trial
            require(rebuilt == final and all(not a or b for a, b in zip(initial, final)),
                    name + ": upward addition replay failed")
            for field, expected in (
                    ("attempted_count", len(attempts)), ("accepted_count", len(additions)),
                    ("rejected_count", len(attempts) - len(additions)),
                    ("skipped_initial_true_count", sum(initial)), ("extra_clause_count", len(prefix)),
                    ("canonical_audits", 2), ("per_addition_canonical_audits", 0)):
                require(type(completed[field]) is int and completed[field] == expected,
                        name + ": completion counter mismatch " + field)
            final_matrix = direct_matrix(instance["pairs"], final)
            require(completed["initial_row_matrix"] == initial_matrix
                    and completed["final_row_matrix"] == final_matrix
                    and completed["initial_unit_score"] == sum(map(sum, initial_matrix))
                    and completed["final_unit_score"] == sum(map(sum, final_matrix))
                    and sum(final_matrix[r][r] for r in range(4)) <= 15
                    and all(initial_matrix[r][s] <= final_matrix[r][s] for r in range(4) for s in range(4)),
                    name + ": matrix, score, new bound, or dominance mismatch")
            final_values = model.canonical(instance, final)
            require(model.checked_primary(instance, final_values, prefix) == final, name + ": final CNF failed")
            item = {"name": name, "prior_cone_count": len(prefix), "completion": completed}
            if cached is not None:
                require(final == initial and additions == [] and cached["primary"] == final
                        and cached["row_matrix"] == final_matrix, name + ": retained maximal final changed")
                if name == "completion_final_1":
                    require([final_matrix[r][r] for r in range(4)] == [4, 1, 5, 5],
                            "diagonal-15 compatibility fixture changed")
                item.update({"kind": "cached_verified_cone", "cached_certificate_replayed": False})
            else:
                require([initial_matrix[r][r] for r in range(4)] == [0, 3, 5, 5]
                        and completed["initial_unit_score"] == 47 and 1 in additions and 2 not in additions,
                        "new raw fixture or changed-guard behavior drifted")
                certificate = model.support_record(instance, final)
                item["certificate"] = certificate
                try:
                    verified = checker.verify_certificate(certificate)
                except checker.PositiveSupportError as positive:
                    positive_calls += 1
                    received = model.strict_candidate(instance, final_values, prefix)
                    receiver_calls += 1
                    require(received is not None
                            and received["strict_extension"]["inspection"]["valid"]
                            and received["strict_extension"]["inspection"]["counterexample"],
                            "new positive final failed exact candidate reception")
                    item.update({"kind": "positive_support", "verification": positive.details})
                    strict_candidates.append({"control": name, "candidate": received})
                else:
                    require(verified["status"] == "CONE_VERIFIED", "new final independent check failed")
                    clause = model.clause_above(instance, final_matrix)
                    expected = tuple(instance["thresholds"][part["rows"][0], part["rows"][1], part["minimum"]]
                                     for part in verified["clause_specification"])
                    require(clause == expected and not holds((clause,), raw_values)
                            and not holds((clause,), final_values), "new cone fails raw/final dominance")
                    item.update({"kind": "verified_cone", "verification": verified, "clause": list(clause)})
            completion_controls.append(item)
        require(len(boundary_checks) == 3, "real accepted/rejected boundary controls were not reached")

        report = {
            "status": "PASS", "source_sha256": digest(__file__), "dependency_sha256": DEPENDENCIES,
            "old_preflight_prerequisite": "PASS", "old_preflight_replays": 0,
            "full_formula_generations": 1, "cnf_variables": 1188, "cnf_clauses": 4121,
            "unchanged_prefix_clauses": 4075, "new_diagonal_clauses": 35, "new_star_clauses": 11,
            "synthetic_diagonal_controls": diagonal_controls, "synthetic_star_controls": star_controls,
            "synthetic_clause_truth_checks": (177 + 77) * 46,
            "direct_diagonal_guard_checks": 177, "structural_predicate_checks": 177 + 77,
            "synthetic_scope": "Signed threshold semantics only; no legal-candidate or full-CNF claim.",
            "history_loader_calls": 2, "frontier_history_loader_calls": 1, "inherited_history_loader_calls": 1,
            "history": retained["summary"], "historical_seed_clauses": 256,
            "historical_seed_threshold_mappings_checked": 256, "warm_start_clause_count": 4377,
            "completion_calls": 5, "successful_completion_calls": 4, "rejected_initial_completion_calls": 1,
            "retained_final_noop_controls": 3, "new_raw_completion_controls": 1,
            "negative_diagonal16_control": negative_control, "real_boundary_controls": boundary_checks,
            "completion_controls": completion_controls, "independent_endpoint_canonical_checks": 9,
            "independent_real_boundary_canonical_checks": 3, "old_omitted_addition_checks": 0,
            "direct_support_record_calls": 1, "support_arithmetic_checker_calls": 1,
            "historical_cone_certificate_replays": 0, "strict_candidates": strict_candidates,
            "positive_template_decoder_invocations": positive_calls, "literal_receiver_invocations": receiver_calls,
            "native_solver_instances": 0, "native_solve_calls": 0, "native_proof_checker_invocations": 0,
            "process_cpu_seconds_before_export": time.process_time() - started,
        }
        json.dump(report, stream, indent=2)
        stream.write("\n")
        return report
