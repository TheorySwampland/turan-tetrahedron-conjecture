"""One focused preflight of the exact-anchor suffix, with no old-suite replay.

The frozen passing frontier preflight is a pinned prerequisite. Generate the
new formula once, compare its complete base against the saved 4121-clause CNF,
and independently specify 24 targets by choosing positions of the unique
count-zero and count-one rows and assigning both distinct count-three rows.
Synthetic tests assign threshold meanings and
selectors only: they make no legal-primary or full-CNF satisfiability claim.
Exact target arithmetic is checked directly; no historical support certificate,
cached cone, native solver, or literal candidate receiver is invoked.

The former row-four-anchor preflight was never run. Its copied architecture is
not a passing prerequisite; only the retained frontier PASS below is used.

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
ARCHITECTURE_SOURCE_SHA256 = "a5d91d01849e1e82c544a3ccd33ec1916460c80508cc0b16f3a5dd4605126d74"
DEPENDENCIES = {
    "row-large-anchor-model.py": "cdbe46e7287a0254d0789fd289aededf3929206f59c55e429632314a5786d065",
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
    """Place the unique zero/one rows and both assignments of the count-three rows."""
    result = []
    for zero in range(4):
        for one in range(4):
            if one == zero:
                continue
            remaining = [r for r in range(4) if r not in (zero, one)]
            for first_three in remaining:
                second_three = next(r for r in remaining if r != first_three)
                matrix = [[5] * 4 for _ in range(4)]
                for r in range(4):
                    matrix[r][r] = 0 if r == zero else 1 if r == one else 3
                for r, s, count in ((first_three, zero, 7), (second_three, one, 7),
                                    (first_three, one, 6), (second_three, zero, 6)):
                    matrix[r][s] = matrix[s][r] = count
                permutation = [None] * 4
                permutation[first_three], permutation[zero] = 0, 1
                permutation[second_three], permutation[one] = 2, 3
                vector = [None] * 4
                vector[first_three], vector[zero] = 57, 35
                vector[second_three], vector[one] = 62, 45
                result.append({"matrix": tuple(map(tuple, matrix)), "permutation": tuple(permutation),
                               "vector": tuple(vector)})
    return tuple(sorted(result, key=lambda item: item["permutation"]))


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
              "model_source_sha256": DEPENDENCIES["row-large-anchor-model.py"],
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
            spec = spec_from_file_location("row_large_anchor_delta_model", HERE / "row-large-anchor-model.py")
            model = module_from_spec(spec)
            spec.loader.exec_module(model)
            report["formula_generation_count"] += 1
            instance = model.formula()
            base = instance["base"]
            require(base["variables"] == 1188 and len(base["clauses"]) == 4121
                    and instance["variables"] == 1212 and len(instance["clauses"]) == 4578,
                    "unexpected base or extended dimensions")
            require(instance["clauses"] is not base["clauses"]
                    and instance["clauses"][:4121] == base["clauses"]
                    and base["circuit"].variables == 1188, "base instance was mutated")
            saved = (HERE / "row-frontier-pilot-base.cnf").read_text().splitlines()
            require(saved == ["p cnf 1188 4121"] +
                    [" ".join(map(str, clause)) + " 0" for clause in base["clauses"]],
                    "complete pinned base CNF changed")
            targets = independent_profiles()
            require(len(targets) == len({target["matrix"] for target in targets}) == 24
                    and instance["profiles"] == targets, "independent profile/permutation maps disagree")
            selectors = tuple(range(1189, 1213))
            require(instance["selectors"] == selectors, "selector allocation changed")
            entries = [(r, s) for r in range(4) for s in range(r, 4)]
            expected = [selectors]
            boundary_index = {}
            for index, (selector, target) in enumerate(zip(selectors, targets)):
                require(sum(target["matrix"][r][s] == 0 for r, s in entries) == 1,
                        "expected one zero count per target")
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
            require(len(expected) == 457 and len(boundary_index) == 456
                    and tuple(expected) == instance["anchor_clauses"]
                    and instance["clauses"][4121:] == expected,
                    "new suffix differs from independent nineteen-bound specification")

            positives, shifts, wrong_selectors, arithmetic = [], [], 0, []
            for index, target in enumerate(targets):
                matrix, vector = target["matrix"], target["vector"]
                semantic = semantic_values(base, matrix)
                values = dict(semantic)
                values.update({selector: i == index for i, selector in enumerate(selectors)})
                require(failed_clauses(expected, values) == [], "synthetic positive suffix control failed")
                positives.append(index)
                no_selector = dict(semantic)
                no_selector.update({selector: False for selector in selectors})
                require(failed_clauses(expected, no_selector) == [0], "at-least-one control failed")
                for wrong in range(24):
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
                        require(tuple(map(tuple, shifted)) not in {item["matrix"] for item in targets},
                                "shift unexpectedly equals another target")
                        shifts.append({"profile": index, "entry": [r, s], "delta": delta,
                                       "failed_clause": failed[0]})
                deficit = [[5 - matrix[r][s] for s in range(4)] for r in range(4)]
                cv = [sum(deficit[r][s] * vector[s] for s in range(4)) for r in range(4)]
                total = sum(vector)
                weighted = sum(matrix[r][s] * vector[r] * vector[s] for r in range(4) for s in range(4))
                old_weights = [2 * value for value in vector for _ in range(3)]
                q = sum(old_weights) + 1
                k = 15 * (2 * total)**3 + 3 * 4 * weighted
                pair_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                               for support in combinations(range(4), 2)]
                triple_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                                 for support in combinations(range(4), 3)]
                require(cv == [-1] * 4 and determinant(deficit) == -1 and total == 199
                        and weighted == 198204 and weighted - 5 * total**2 == 199
                        and q == 1195 and k == 948050328 and 9 * k - 5 * q**3 == 3577
                        and all(deficit[r][r] > 0 for r in range(4))
                        and sorted(pair_minors) == [4, 4, 6, 7, 9, 20]
                        and sorted(triple_minors) == [6, 10, 16, 19],
                        "formal anchor exact arithmetic changed")
                arithmetic.append({"profile": index, "permutation": list(target["permutation"]),
                                   "vector": list(vector), "Cv": cv, "determinant": -1,
                                   "row_matrix": [list(row) for row in matrix], "W": weighted,
                                   "pair_minors": pair_minors, "triple_minors": triple_minors,
                                   "formal_weights": old_weights + [1], "Q": q, "K": k, "margin": 3577})
            cached = old_result["negative_diagonal16_control"]
            cached_matrix = cached["row_matrix"]
            require(cached["source_profile"] == 20 and cached["old_base_accepted"] is True
                    and tuple(map(tuple, cached_matrix)) not in {target["matrix"] for target in targets},
                    "cached old legal anchor unexpectedly matches a target")
            report.update({"status": "PASS", "old_preflight_prerequisite": "PASS",
                           "cnf_variables": 1212, "cnf_clauses": 4578,
                           "unchanged_prefix_clauses": 4121, "new_selector_variables": 24,
                           "new_suffix_clauses": 457, "synthetic_positive_profiles": positives,
                           "synthetic_one_count_shifts": shifts, "wrong_selector_controls": wrong_selectors,
                           "all_false_selector_controls": 24, "formal_arithmetic_controls": arithmetic,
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
