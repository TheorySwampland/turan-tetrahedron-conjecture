"""One focused preflight of the exact-anchor suffix, with no old-suite replay.

The frozen passing frontier preflight is a pinned prerequisite. Generate the
new formula once, compare its complete base against the saved 4121-clause CNF,
and independently specify 72 targets by choosing the positions of their
zero row, other count-seven endpoint, count-four leaf, and count-three leaf.
Synthetic tests assign threshold meanings and
selectors only: they make no legal-primary or full-CNF satisfiability claim.
Exact target arithmetic is checked directly; no historical support certificate,
cached cone, native solver, or literal candidate receiver is invoked.

The copied architecture does not supply an execution prerequisite: only the
retained frontier PASS below is used. T1 and T2 differ in one diagonal, so 48
one-count shifts become another target. These still must fail exactly the
original selected target's boundary, and this adjacency is checked explicitly.
No T3 one-count shift is another target. All proper principal minors are
positive in these three targets. Their final integer masses have Cw=-lambda*1,
with lambda two for T1/T2 and three for T3; the margin formula retains that
tag-specific positive integer rather than rescaling the prescribed masses.

Import defines helpers only. The controller owns the one authorized invocation
and all process/resource guards. The exclusive output retains FAIL details if
an exception occurs; a failure is re-raised after the report is written.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
ARCHITECTURE_SOURCE_SHA256 = "32e01400663032d8939ebae40409aeffa6d00e1b10178bd3e3d0a7851d2b327d"
DEPENDENCIES = {
    "row-b35-anchor-model.py": "59fb5265924deea496996b46adf74ef025fecb094ee12fa682feb7592e5cc4d0",
    "row-frontier-model.py": "7619ab7fea190da73da913cb6022349cf77e21f3103d32ed2de2bccc309ac232",
    "row-frontier-preflight.py": "7382a0c39f0b63ea349dd4705a860d1024dfc75b299ba938f3580baca0dd1be6",
    "row-frontier-preflight-result.json": "6de72bb0f559a7d8b57cbeada2a1a2d344853a1ff93bd28f7a4d1b044e1820b0",
    "row-frontier-preflight-run.json": "b99550202702322a67e588eefadcb116d498def6f19607cb6365173044c00e45",
    "row-frontier-source.json": "b5078b2fb86ddf8b9369dfbfc017415f50f4bd7a63d0330b009e425cb549060b",
    "row-frontier-pilot-base.cnf": "8021e3ebb2da4691dbca6d5f93b8d78574bce65f3458b37e12c82b259f565d8c",
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def independent_profiles():
    """Construct row roles directly, without the model's matrix-permutation loop."""
    result = []
    configurations = (
        ("T1", 2, 2, (6, 10, 20, 12), 2, (145, 1693728, 427)),
        ("T2", 1, 2, (36, 50, 130, 82), 2, (895, 398287728, 2677)),
        ("T3", 2, 3, (17, 21, 32, 46), 3, (349, 23616324, 4171)),
    )
    for tag, endpoint_count, four_role, masses, witness_lambda, constants in configurations:
        group = []
        for zero in range(4):
            for endpoint in range(4):
                if endpoint == zero:
                    continue
                remaining = [r for r in range(4) if r not in (zero, endpoint)]
                for four in remaining:
                    three = next(r for r in remaining if r != four)
                    leaf_two, leaf_three = (four, three) if four_role == 2 else (three, four)
                    matrix = [[5] * 4 for _ in range(4)]
                    for r in range(4):
                        matrix[r][r] = (0 if r == zero else endpoint_count if r == endpoint
                                        else 4 if r == four else 3)
                    for r, s, count in ((zero, endpoint, 7), (zero, leaf_three, 6),
                                        (endpoint, leaf_two, 6), (four, three, 6)):
                        matrix[r][s] = matrix[s][r] = count
                    permutation, weights = [None] * 4, [None] * 4
                    for role, physical_row in enumerate((zero, endpoint, leaf_two, leaf_three)):
                        permutation[physical_row] = role
                        weights[physical_row] = masses[role]
                    group.append({"tag": tag, "matrix": tuple(map(tuple, matrix)),
                                  "permutation": tuple(permutation), "old_row_weights": tuple(weights),
                                  "witness_lambda": witness_lambda,
                                  "expected_Q": constants[0], "expected_K": constants[1],
                                  "expected_margin": constants[2]})
        result.extend(sorted(group, key=lambda item: item["permutation"]))
    return tuple(result)


def semantic_values(base, matrix):
    """Only semantic thresholds, not a circuit or a primary SAT assignment."""
    values = {}
    for (r, s, minimum), literal in base["thresholds"].items():
        truth = matrix[r][s] >= minimum
        value = truth if literal > 0 else not truth
        require(abs(literal) not in values or values[abs(literal)] == value,
                "inconsistent meanings for shared signed thresholds")
        values[abs(literal)] = value
    return values


def failed_clauses(clauses, values):
    return [index for index, clause in enumerate(clauses)
            if not any(values[abs(lit)] if lit > 0 else not values[abs(lit)] for lit in clause)]


def determinant(matrix):
    dimension = len(matrix)
    total = 0
    for permutation in permutations(range(dimension)):
        inversions = sum(permutation[i] > permutation[j] for i in range(dimension)
                         for j in range(i + 1, dimension))
        term = -1 if inversions % 2 else 1
        for r in range(dimension):
            term *= matrix[r][permutation[r]]
        total += term
    return total


def run_preflight(output):
    started = time.process_time()
    report = {"status": "FAIL", "source_sha256": digest(__file__),
              "dependency_sha256": dict(DEPENDENCIES),
              "model_source_sha256": DEPENDENCIES["row-b35-anchor-model.py"],
              "formula_generation_count": 0, "old_preflight_replays": 0,
              "historical_certificate_replays": 0, "candidate_decoder_invocations": 0,
              "literal_receiver_invocations": 0, "native_solver_invocations": 0,
              "native_proof_checker_invocations": 0, "strict_candidates": []}
    with Path(output).open("x", encoding="utf-8") as stream:
        try:
            for filename, expected in DEPENDENCIES.items():
                require(digest(HERE / filename) == expected, "changed dependency: " + filename)
            old_result = json.loads((HERE / "row-frontier-preflight-result.json").read_text())
            old_run = json.loads((HERE / "row-frontier-preflight-run.json").read_text())
            require(old_result["status"] == old_run["status"] == "PASS", "old preflight is not PASS")
            require(old_run["final_resource_guard_pass"] is True
                    and old_run["result_sha256"] == DEPENDENCIES["row-frontier-preflight-result.json"]
                    and old_run["source_manifest_sha256"] == DEPENDENCIES["row-frontier-source.json"]
                    and old_result["source_sha256"] == DEPENDENCIES["row-frontier-preflight.py"]
                    and old_result["dependency_sha256"]["row-frontier-model.py"]
                    == DEPENDENCIES["row-frontier-model.py"], "old passing prerequisite linkage changed")
            spec = spec_from_file_location("row_b35_anchor_delta_model", HERE / "row-b35-anchor-model.py")
            model = module_from_spec(spec)
            spec.loader.exec_module(model)
            report["formula_generation_count"] += 1
            instance = model.formula()
            base = instance["base"]
            require(base["variables"] == 1188 and len(base["clauses"]) == 4121
                    and instance["variables"] == 1260 and len(instance["clauses"]) == 5490,
                    "unexpected base or extended dimensions")
            require(instance["clauses"] is not base["clauses"]
                    and instance["clauses"][:4121] == base["clauses"]
                    and base["circuit"].variables == 1188, "base instance was mutated")
            saved = (HERE / "row-frontier-pilot-base.cnf").read_text().splitlines()
            require(saved == ["p cnf 1188 4121"] +
                    [" ".join(map(str, clause)) + " 0" for clause in base["clauses"]],
                    "complete pinned base CNF changed")
            targets = independent_profiles()
            require(len(targets) == len({target["matrix"] for target in targets}) == 72
                    and instance["profiles"] == targets, "independent profile/permutation maps disagree")
            require([sum(target["tag"] == tag for target in targets) for tag in ("T1", "T2", "T3")]
                    == [24, 24, 24], "independent tag multiplicities disagree")
            selectors = tuple(range(1189, 1261))
            require(instance["selectors"] == selectors, "selector allocation changed")
            entries = [(r, s) for r in range(4) for s in range(r, 4)]
            expected = [selectors]
            boundary_index = {}
            for index, (selector, target) in enumerate(zip(selectors, targets)):
                require(sum(target["matrix"][r][s] == 0 for r, s in entries) == 1,
                        "unexpected number of zero counts for this tag")
                for r, s in entries:
                    count = target["matrix"][r][s]
                    if count > 0:
                        lower = base["thresholds"][r, s, count]
                        require(type(lower) is int and 1 <= abs(lower) <= 1188
                                and abs(lower) != abs(base["circuit"].true),
                                "nonconstant positive lower threshold premise failed")
                        boundary_index[index, r, s, -1] = len(expected)
                        expected.append((-selector, lower))
                    upper = base["thresholds"][r, s, count + 1]
                    require(type(upper) is int and 1 <= abs(upper) <= 1188
                            and abs(upper) != abs(base["circuit"].true),
                            "nonconstant upper threshold premise failed")
                    boundary_index[index, r, s, 1] = len(expected)
                    expected.append((-selector, -upper))
            require(len(expected) == 1369 and len(boundary_index) == 1368
                    and tuple(expected) == instance["anchor_clauses"]
                    and instance["clauses"][4121:] == expected,
                    "new suffix differs from independent exact-count specification")

            positives, shifts, wrong_selectors, arithmetic, adjacent_shifts = [], [], 0, [], []
            matrix_to_index = {target["matrix"]: index for index, target in enumerate(targets)}
            for index, target in enumerate(targets):
                matrix, weights = target["matrix"], target["old_row_weights"]
                semantic = semantic_values(base, matrix)
                values = dict(semantic)
                values.update({selector: i == index for i, selector in enumerate(selectors)})
                require(failed_clauses(expected, values) == [], "synthetic positive suffix control failed")
                positives.append(index)
                no_selector = dict(semantic)
                no_selector.update({selector: False for selector in selectors})
                require(failed_clauses(expected, no_selector) == [0], "at-least-one control failed")
                for wrong in range(72):
                    if wrong == index:
                        continue
                    wrong_values = dict(semantic)
                    wrong_values.update({selector: i == wrong for i, selector in enumerate(selectors)})
                    require(bool(failed_clauses(expected, wrong_values)), "wrong profile selector accepted")
                    wrong_selectors += 1
                for r, s in entries:
                    for delta in ((1,) if matrix[r][s] == 0 else (-1, 1)):
                        shifted = [list(row) for row in matrix]
                        shifted[r][s] += delta
                        shifted[s][r] = shifted[r][s]
                        shifted_values = semantic_values(base, shifted)
                        shifted_values.update({selector: i == index for i, selector in enumerate(selectors)})
                        failed = failed_clauses(expected, shifted_values)
                        require(failed == [boundary_index[index, r, s, delta]],
                                "one-count shift failed the wrong exact bound")
                        adjacent = matrix_to_index.get(tuple(map(tuple, shifted)))
                        if adjacent is not None:
                            require(r == s and {target["tag"], targets[adjacent]["tag"]} == {"T1", "T2"}
                                    and target["permutation"] == targets[adjacent]["permutation"]
                                    and target["permutation"][r] == 1
                                    and matrix[r][r] == (1 if delta == 1 else 2),
                                    "unexpected adjacency between exact targets")
                            adjacent_shifts.append({"profile": index, "adjacent_profile": adjacent,
                                                    "entry": [r, s], "delta": delta})
                        shifts.append({"profile": index, "entry": [r, s], "delta": delta,
                                       "failed_clause": failed[0]})
                deficit = [[5 - matrix[r][s] for s in range(4)] for r in range(4)]
                witness_lambda = target["witness_lambda"]
                require(type(witness_lambda) is int and witness_lambda > 0
                        and all(type(weight) is int and weight > 0 for weight in weights),
                        "formal witness must have positive integer masses and lambda")
                cw = [sum(deficit[r][s] * weights[s] for s in range(4)) for r in range(4)]
                total = sum(weights)
                weighted = sum(matrix[r][s] * weights[r] * weights[s] for r in range(4) for s in range(4))
                old_weights = [value for value in weights for _ in range(3)]
                q = sum(old_weights) + 1
                k = 15 * total**3 + 3 * weighted
                pair_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                               for support in combinations(range(4), 2)]
                triple_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                                 for support in combinations(range(4), 3)]
                expected_arithmetic = {
                    "T1": (-5, 48, 11616, [1, 2, 5, 6, 9, 11], [1, 4, 6, 19]),
                    "T2": (-1, 298, 444616, [1, 3, 5, 8, 9, 16], [2, 4, 11, 28]),
                    "T3": (-3, 116, 67628, [1, 3, 4, 5, 10, 11], [2, 3, 8, 17]),
                }[target["tag"]]
                require(cw == [-witness_lambda] * 4 and determinant(deficit) == expected_arithmetic[0]
                        and total == expected_arithmetic[1] and weighted == expected_arithmetic[2]
                        and weighted - 5 * total**2 == witness_lambda * total
                        and q == target["expected_Q"] and k == target["expected_K"]
                        and 9 * k - 5 * q**3 == target["expected_margin"]
                        == (27 * witness_lambda - 45) * total - 5
                        and all(deficit[r][r] > 0 for r in range(4))
                        and all(value > 0 for value in pair_minors + triple_minors)
                        and sorted(pair_minors) == expected_arithmetic[3]
                        and sorted(triple_minors) == expected_arithmetic[4],
                        "formal anchor exact arithmetic changed")
                arithmetic.append({"profile": index, "permutation": list(target["permutation"]),
                                   "tag": target["tag"], "old_row_weights": list(weights), "Cw": cw,
                                   "witness_lambda": witness_lambda,
                                   "determinant": expected_arithmetic[0],
                                   "row_matrix": [list(row) for row in matrix], "W": weighted,
                                   "pair_minors": pair_minors, "triple_minors": triple_minors,
                                   "formal_weights": old_weights + [1], "Q": q, "K": k,
                                   "margin": target["expected_margin"]})
            require(len(positives) == 72 and len(shifts) == 1368 and wrong_selectors == 5112
                    and len(arithmetic) == 72 and len(adjacent_shifts) == 48,
                    "focused control counts changed")
            require([sum(targets[item["profile"]]["tag"] == tag for item in adjacent_shifts)
                     for tag in ("T1", "T2", "T3")] == [24, 24, 0],
                    "cross-tag adjacency directions changed")
            cached = old_result["negative_diagonal16_control"]
            cached_matrix = cached["row_matrix"]
            require(cached["source_profile"] == 20 and cached["old_base_accepted"] is True
                    and tuple(map(tuple, cached_matrix)) not in {target["matrix"] for target in targets},
                    "cached old legal anchor unexpectedly matches a target")
            report.update({"status": "PASS", "old_preflight_prerequisite": "PASS",
                           "cnf_variables": 1260, "cnf_clauses": 5490,
                           "unchanged_prefix_clauses": 4121, "new_selector_variables": 72,
                           "new_suffix_clauses": 1369, "synthetic_positive_profiles": positives,
                           "synthetic_one_count_shifts": shifts, "wrong_selector_controls": wrong_selectors,
                           "all_false_selector_controls": 72, "formal_arithmetic_controls": arithmetic,
                           "cross_target_one_count_shifts": adjacent_shifts,
                           "cached_profile_mismatch": {"source_profile": 20, "row_matrix": cached_matrix,
                               "metadata_only": True, "certificate_replayed": False},
                           "synthetic_scope": "New suffix under semantic thresholds only; no legal SAT candidate asserted."})
        except BaseException as error:
            report["error_type"] = type(error).__name__
            report["error"] = str(error)
            raise
        finally:
            report["process_cpu_seconds_before_export"] = time.process_time() - started
            json.dump(report, stream, indent=2)
            stream.write("\n")
    return report
