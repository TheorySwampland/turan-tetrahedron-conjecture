"""Exact first-derivative target for changing the old colored-row masses."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("row_mass_frozen_link", HERE / "row-link-model.py")
original = module_from_spec(spec)
spec.loader.exec_module(original)
digest, helper = original.digest, original.helper
assert digest(HERE / "row-link-model.py") == "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17"
emit_cnf = original.emit_cnf


def base():
    return original.seed([0, 1, 0, 1], [1, 1, 1, 1])


def row_matrix(pairs, values):
    matrix = [[0] * 4 for _ in range(4)]
    for (i, j), chosen in zip(pairs, values):
        if not chosen:
            continue
        r, s = i // 3, j // 3
        if r == s:
            matrix[r][r] += 1 if i == j else 2
        else:
            matrix[r][s] += 1
            matrix[s][r] += 1
    return matrix


def row_coefficients(pairs, row):
    return [int(i // 3 == row) if i == j else int(i // 3 == row) + int(j // 3 == row)
            for i, j in pairs]


def guarded_lower(instance, coefficients, minimum, selector):
    clauses, count, merges = helper.weighted_upper_formula(coefficients, sum(coefficients) - minimum)
    size = len(coefficients)
    mapping = {i: i for i in range(1, size + 1)}
    mapping.update({i: instance["variables"] + i - size for i in range(size + 1, count + 1)})
    instance["variables"] += count - size

    def remap(literal):
        return mapping[abs(literal)] * (1 if literal > 0 else -1)

    instance["clauses"].extend(tuple([-selector] + [remap(lit) for lit in clause]) for clause in clauses)
    instance["merges"].extend(tuple([remap(lit) for lit in node] for node in merge) for merge in merges)


def formula(candidate, row_minimum=21):
    instance = original.formula(candidate, 80)
    instance["link_variables"] = instance["variables"]
    instance["link_clauses"] = len(instance["clauses"])
    selectors = list(range(instance["variables"] + 1, instance["variables"] + 5))
    instance["variables"] += 4
    instance["selectors"] = selectors
    instance["clauses"].append(tuple(selectors))
    for row, selector in enumerate(selectors):
        coefficients = row_coefficients(instance["pairs"], row)
        assert sum(coefficients) == 36
        guarded_lower(instance, coefficients, row_minimum, selector)
    return instance


def strict_extension(candidate, primary):
    pairs, _, legality = original.pair_data(candidate)
    assert len(primary) == 78 and helper.clauses_hold(legality, [False] + primary)
    matrix = row_matrix(pairs, primary)
    row_sums = [sum(row) for row in matrix]
    unit_score = sum(row_sums)
    assert unit_score == 80
    row = next(r for r in range(4) if row_sums[r] >= 21)
    masses = [5 if r == row else 4 for r in range(4)]
    weighted = original.seed([0, 1, 0, 1], masses)
    score = original.link_numerator(weighted, primary)
    gap = score - 1445
    assert gap == 8 * (row_sums[row] - 20) + matrix[row][row] - 5 and gap >= 3
    actual = original.extend(weighted, primary, 10)
    received = original.inspect(actual)
    assert received["valid"] and received["counterexample"]
    assert received["Q"] == 511
    assert received["K"] == 73695000 + 300 * score
    assert received["margin_9K_minus_5Q3"] == 2700 * gap - 7655 >= 445
    return {"row_matrix": matrix, "row_sum": row_sums, "increased_row": row,
            "old_row_masses_before_multiplier": masses, "weighted_link_score": score,
            "weighted_link_gap": gap, "certificate": actual, "inspection": received}


def preflight(output):
    started = time.process_time()
    candidate = base()
    strict, relaxed = formula(candidate), formula(candidate, 20)
    assert len(strict["pairs"]) == 78 and len(strict["legality"]) == 184
    clone_controls = []
    for vertex in (0, 3, 6, 9):
        primary = original.clone_link(candidate, vertex)
        matrix = row_matrix(strict["pairs"], primary)
        assert matrix == [[5] * 4 for _ in range(4)]
        assert original.link_numerator(candidate, primary) == 80
        for row in range(4):
            assert sum(c * v for c, v in zip(row_coefficients(strict["pairs"], row), primary)) == 20
            for instance, expected in ((strict, False), (relaxed, True)):
                values = [False] * (instance["variables"] + 1)
                values[1:79] = primary
                values[instance["selectors"][row]] = True
                values = helper.canonical_extension(values, instance["merges"], instance["variables"])
                assert helper.clauses_hold(instance["clauses"], values) == expected
        clone_controls.append({"vertex": vertex, "row_matrix": matrix})
    guards = 0
    for row in range(4):
        coefficients = row_coefficients(strict["pairs"], row)
        for score in (20, 21, 22):
            remaining, primary = score, []
            for c in coefficients:
                take = c > 0 and c <= remaining
                primary.append(take)
                remaining -= c if take else 0
            assert remaining == 0 and sum(row_matrix(strict["pairs"], primary)[row]) == score
            for active in (False, True):
                test = {"variables": 79, "clauses": [], "merges": []}
                guarded_lower(test, coefficients, 21, 79)
                values = helper.canonical_extension([False] + primary + [active], test["merges"], test["variables"])
                assert helper.clauses_hold(test["clauses"], values) == (not active or score >= 21)
                guards += 1
    primary = original.clone_link(candidate, 0)
    weighted = original.seed([0, 1, 0, 1], [5, 4, 4, 4])
    actual = original.extend(weighted, primary, 10)
    received = original.inspect(actual)
    assert received["valid"] and received["Q"] == 511
    assert original.link_numerator(weighted, primary) == 1445
    assert received["K"] == 74128500 and received["margin_9K_minus_5Q3"] == -7655
    assert guards == 24
    result = {"status": "PASS", "source_sha256": digest(__file__),
              "dependency_sha256": {name: digest(HERE / name) for name in
                                    ["row-link-model.py", "constructive-cayley.py", "template.py"]},
              "cnf_variables": strict["variables"], "cnf_clauses": len(strict["clauses"]),
              "retained_link_variables": strict["link_variables"], "retained_link_clauses": strict["link_clauses"],
              "selectors": strict["selectors"], "guarded_row_controls": guards,
              "clone_matrix_controls": clone_controls, "clone_selector_threshold_controls": 32,
              "receiver_objects": 1, "receiver_four_multisets": received["checked_four_label_multisets"],
              "fixture": {"certificate": actual, "inspection": received},
              "native_solver_invocations": 0, "process_cpu_seconds_before_export": time.process_time() - started}
    Path(output).write_text(json.dumps(result, indent=2) + "\n")
    return result
