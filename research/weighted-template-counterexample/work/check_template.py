"""Adversarial semantic verification of the exact reception checker."""

from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction
from math import comb
import json

from template import blowup_count, inspect, unpack, validate


def reduced_valid(edges):
    arcs = {(a, c) if a == b else (b, a) for a, b, c in edges if a == b or b == c}
    simple = {edge for edge in edges if len(set(edge)) == 3}
    if any((b, a) in arcs for a, b in arcs):
        return False
    for edge in simple:
        if any(all((a, b) in arcs for b in edge if b != a) for a in edge):
            return False
    labels = set(v for edge in edges for v in edge)
    return all(not all(t in simple for t in combinations(q, 3)) for q in combinations(sorted(labels), 4))


def expanded_check(template, scale):
    weights, edges = unpack(template)
    labels = [v for v, z in enumerate(weights) for _ in range(scale * z)]
    actual = {t for t in combinations(range(len(labels)), 3) if tuple(sorted(labels[v] for v in t)) in edges}
    valid = all(not all(t in actual for t in combinations(q, 3)) for q in combinations(range(len(labels)), 4))
    return len(actual), valid


def main():
    alphabet = [t for t in combinations_with_replacement(range(3), 3) if t[0] != t[2]]
    checked = 0
    for mask in range(1 << len(alphabet)):
        edges = [list(t) for i, t in enumerate(alphabet) if mask >> i & 1]
        template = {"weights": [2, 2, 2], "edges": edges}
        report = inspect(template)
        assert report["valid"] == reduced_valid({tuple(t) for t in edges})
        actual_count, actual_valid = expanded_check(template, 1)
        assert actual_valid == report["valid"]
        assert actual_count == blowup_count(template, 1)["edge_count"]
        weighted_count = sum(tuple(sorted(t)) in {tuple(e) for e in edges} for t in product(range(3), repeat=3))
        assert Fraction(report["K"], report["Q"] ** 3) == Fraction(weighted_count, 27)
        checked += 1

    fixtures = [
        ([[0, 0, 1], [0, 1, 1]], [0, 0, 1, 1]),
        ([[0, 0, 1], [0, 0, 2], [0, 1, 2]], [0, 0, 1, 2]),
        ([[0, 1, 1], [1, 1, 2], [0, 1, 2]], [0, 1, 1, 2]),
        ([[0, 2, 2], [1, 2, 2], [0, 1, 2]], [0, 1, 2, 2]),
        ([list(t) for t in combinations(range(4), 3)], [0, 1, 2, 3]),
    ]
    for edges, witness in fixtures:
        template = {"weights": [2] * (max(witness) + 1), "edges": edges}
        assert validate(template)["first_violation"] == witness
        assert not expanded_check(template, 1)[1]

    baseline = {"weights": [1, 1, 1], "edges": [[0, 0, 1], [0, 1, 2], [0, 2, 2], [1, 1, 2]]}
    assert inspect(baseline)["density"] == "5/9"
    assert not inspect(baseline)["counterexample"]
    for scale in (1, 2, 3, 10, 100):
        actual = blowup_count(baseline, scale)
        assert actual["edge_count"] == (5 * scale**3 - 3 * scale**2) // 2
        if scale <= 3:
            assert expanded_check(baseline, scale) == (actual["edge_count"], True)
    assert blowup_count(baseline, 1)["finite_density"] == "1"
    huge = {**baseline, "weights": [10**30] * 3}
    assert inspect(huge)["margin_9K_minus_5Q3"] == 0
    zero = {"weights": [1, 0], "edges": [[0, 0, 1], [0, 1, 1]]}
    assert not inspect(zero)["valid"]
    bad = [
        {"weights": [0], "edges": []},
        {"weights": [True], "edges": []},
        {"weights": [1.0], "edges": []},
        {"weights": [-1, 2], "edges": []},
        {"weights": [1], "edges": [[0, 0, 0]]},
        {"weights": [1, 1], "edges": [[1, 0, 0]]},
        {"weights": [1, 1], "edges": [[0, 0, 2]]},
        {"weights": [1, 1], "edges": [[0, 0, 1], [0, 0, 1]]},
    ]
    for template in bad:
        try:
            inspect(template)
        except ValueError:
            pass
        else:
            raise AssertionError(f"malformed certificate accepted: {template}")
    print(json.dumps({"status": "passed", "all_three_label_edge_sets": checked, "invalidity_fixture": len(fixtures), "malformed_fixture": len(bad), "explicit_blowup_and_independent_ordered_label_score": True}, indent=2))


if __name__ == "__main__":
    main()
