"""Ordered colored-row seeds and an exact unrestricted new-vertex link model.

Pure model and fixed preflight only. Native execution belongs to a separate
launcher so changing process guards cannot change the mathematical source.
"""

from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import json
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from template import inspect

HELPER = HERE / "constructive-cayley.py"
spec = spec_from_file_location("row_link_frozen_totalizer", HELPER)
helper = module_from_spec(spec)
spec.loader.exec_module(helper)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def present(triple, colors):
    """Construction 2.1 on clone positions; row zero is highest, red is 0."""
    positions = sorted(triple, key=lambda v: (v // 3, v % 3))
    column = [v % 3 for v in positions]
    if len(set(column)) == 3:
        return True
    if len(set(column)) == 1:
        return colors[positions[0] // 3] != colors[positions[1] // 3]
    repeated_column = next(c for c in set(column) if column.count(c) == 2)
    pair = [v for v in positions if v % 3 == repeated_column]
    singleton = next(v for v in positions if v % 3 != repeated_column)
    high_pair_color = colors[pair[0] // 3]
    if high_pair_color == 0 and singleton % 3 == (repeated_column + 1) % 3:
        return False
    if high_pair_color == 1 and singleton % 3 == (repeated_column - 1) % 3:
        return False
    columns = set(column)
    left = next(c for c in columns if (c + 1) % 3 in columns)
    right = (left + 1) % 3
    high_left = next(v for v in positions if v % 3 == left)
    high_right = next(v for v in positions if v % 3 == right)
    if (colors[high_left // 3] == 1 and colors[high_right // 3] == 0
            and positions[1] % 3 == positions[2] % 3):
        return False
    return True


def seed(colors, row_weights):
    assert len(colors) == len(row_weights) and set(colors) <= {0, 1}
    assert all(type(w) is int and w > 0 for w in row_weights)
    weights = [w for w in row_weights for _ in range(3)]
    edges = [list(e) for e in combinations_with_replacement(range(len(weights)), 3)
             if present(e, colors)]
    return {"weights": weights, "edges": edges}


def pair_data(candidate):
    weights = candidate["weights"]
    pairs = list(combinations_with_replacement(range(len(weights)), 2))
    variables = {pair: i + 1 for i, pair in enumerate(pairs)}
    coefficients = [weights[a] * weights[b] * (1 if a == b else 2) for a, b in pairs]
    clauses = sorted({tuple(sorted({-variables[tuple(sorted((a, b)))],
                                  -variables[tuple(sorted((a, c)))],
                                  -variables[tuple(sorted((b, c)))]}))
                      for a, b, c in candidate["edges"]})
    return pairs, coefficients, clauses


def link_numerator(candidate, values):
    pairs, coefficients, _ = pair_data(candidate)
    assert len(values) == len(pairs)
    return sum(c for c, chosen in zip(coefficients, values) if chosen)


def clone_link(candidate, vertex):
    edges = {tuple(e) for e in candidate["edges"]}
    pairs, _, _ = pair_data(candidate)
    return [tuple(sorted((vertex, a, b))) in edges for a, b in pairs]


def extend(candidate, values, multiplier):
    pairs, _, _ = pair_data(candidate)
    new = len(candidate["weights"])
    edges = candidate["edges"] + [[a, b, new] for (a, b), chosen in zip(pairs, values) if chosen]
    return {"weights": [multiplier * z for z in candidate["weights"]] + [1], "edges": edges}


def strict_extension(candidate, values):
    old = inspect(candidate)
    q, k = old["Q"], old["K"]
    w = link_numerator(candidate, values)
    assert old["valid"] and 9 * k == 5 * q**3 and 9 * w > 5 * q*q
    coefficient = 27*w - 15*q*q
    multiplier = 1
    while coefficient * multiplier**2 - 15*q*multiplier - 5 <= 0:
        multiplier += 1
    actual = extend(candidate, values, multiplier)
    received = inspect(actual)
    expected = coefficient * multiplier**2 - 15*q*multiplier - 5
    assert received["margin_9K_minus_5Q3"] == expected
    assert received["counterexample"]
    return {"multiplier": multiplier, "link_numerator": w,
            "certificate": actual, "inspection": received}


def formula(candidate, minimum):
    pairs, coefficients, legality = pair_data(candidate)
    objective, count, merges = helper.weighted_upper_formula(coefficients, sum(coefficients) - minimum)
    return {"pairs": pairs, "coefficients": coefficients, "legality": legality,
            "clauses": legality + objective, "variables": count, "merges": merges,
            "minimum_link_numerator": minimum}


def emit_cnf(instance, path):
    with Path(path).open("w") as stream:
        stream.write(f"p cnf {instance['variables']} {len(instance['clauses'])}\n")
        for clause in instance["clauses"]:
            stream.write(" ".join(map(str, clause)) + " 0\n")


def fixed_preflight(output):
    started = time.process_time()
    rows = []
    for colors, weights in [([0, 0, 0, 0], [1, 1, 1, 1]),
                             ([0, 1, 0, 1], [1, 1, 1, 1]),
                             ([0, 1, 0], [1, 2, 1]),
                             ([0, 1, 0, 1], [1, 2, 1, 2])]:
        actual = seed(colors, weights)
        received = inspect(actual)
        q = received["Q"]
        assert received["valid"] and 9 * received["K"] == 5 * q**3
        distinct = sum(len(set(e)) == 3 for e in actual["edges"])
        repeated = len(actual["edges"]) - distinct
        pairs, coefficients, legality = pair_data(actual)
        target = Fraction(5 * q*q, 9)
        assert target.denominator == 1
        clone_scores = []
        for vertex in range(len(actual["weights"])):
            values = clone_link(actual, vertex)
            assert helper.clauses_hold(legality, [False] + values)
            w = link_numerator(actual, values)
            assert w == target
            clone_scores.append(w)
        lifted = extend(actual, clone_link(actual, 0), 2)
        lifted_received = inspect(lifted)
        assert lifted_received["valid"]
        assert lifted_received["K"] == 8 * received["K"] + 12 * clone_scores[0]
        rows.append({"colors": colors, "row_weights": weights, "certificate": actual,
                     "inspection": received, "distinct_edge_count": distinct,
                     "repeated_edge_count": repeated, "clone_link_numerators": clone_scores,
                     "extension": {"certificate": lifted, "inspection": lifted_received}})
    candidate = rows[1]["certificate"]
    control = formula(candidate, 80)
    strict = formula(candidate, 81)
    values = [False] + clone_link(candidate, 0)
    assert helper.clauses_hold(control["clauses"], helper.canonical_extension(values, control["merges"], control["variables"]))
    assert not helper.clauses_hold(strict["clauses"], helper.canonical_extension(values, strict["merges"], strict["variables"]))
    result = {"status": "PASS", "source_sha256": digest(__file__),
              "receiver_sha256": digest(HERE / "template.py"), "totalizer_source_sha256": digest(HELPER),
              "source_url": "https://arxiv.org/html/0806.4208v1", "fixture": rows,
              "strict_seed_fixture": 1, "link_variables": len(strict["pairs"]),
              "legality_clauses": len(strict["legality"]), "cnf_variables": strict["variables"],
              "cnf_clauses": len(strict["clauses"]), "strict_minimum_link_numerator": 81,
              "receiver_objects": len(rows)*2,
              "four_multisets": sum(r["inspection"]["checked_four_label_multisets"] + r["extension"]["inspection"]["checked_four_label_multisets"] for r in rows),
              "checking_cpu_seconds": time.process_time() - started,
              "process_cpu_seconds_before_export": time.process_time(),
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "native_solver_invocations": 0}
    Path(output).write_text(json.dumps(result, indent=2) + "\n")
    return result
