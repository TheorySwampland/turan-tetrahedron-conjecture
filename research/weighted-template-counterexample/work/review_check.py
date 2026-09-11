"""Independent ordinary-vertex audits of acceptance and baseline repair.

Run with ``uv run --no-project python work/review_check.py`` from the unit.
No dependency beyond the standard library is required.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from math import factorial

from baseline_neighborhood import run
from template import blowup_count, inspect, validate


def ordinary_obstructions(m):
    """Derive template clauses by projecting actual ordinary quadruples."""
    labels = tuple(v for v in range(m) for _ in range(2))
    clauses = set()
    for quad in combinations(range(len(labels)), 4):
        clause = frozenset(
            tuple(sorted(labels[v] for v in triple))
            for triple in combinations(quad, 3)
        )
        if all(len(set(edge)) > 1 for edge in clause):
            clauses.add(clause)
    return clauses


def acceptance_audit():
    alphabet = tuple(
        t for t in combinations_with_replacement(range(4), 3)
        if len(set(t)) > 1
    )
    index = {edge: i for i, edge in enumerate(alphabet)}
    obstructions = {
        sum(1 << index[edge] for edge in clause)
        for clause in ordinary_obstructions(4)
    }
    weights = (1, 2, 3, 4)
    vertices = tuple(v for v, z in enumerate(weights) for _ in range(z))
    ordinary = [0] * len(alphabet)
    ordered = [0] * len(alphabet)
    for triple in combinations(range(10), 3):
        i = index.get(tuple(sorted(vertices[v] for v in triple)))
        if i is not None:
            ordinary[i] += 1
    for triple in product(range(10), repeat=3):
        i = index.get(tuple(sorted(vertices[v] for v in triple)))
        if i is not None:
            ordered[i] += 1
    legal = 0
    for mask in range(1 << len(alphabet)):
        active = [i for i in range(len(alphabet)) if mask >> i & 1]
        certificate = {
            "weights": list(weights),
            "edges": [list(alphabet[i]) for i in active],
        }
        report = inspect(certificate)
        ground_valid = not any(mask & q == q for q in obstructions)
        assert report["valid"] == ground_valid, mask
        assert report["K"] == sum(ordered[i] for i in active), mask
        assert blowup_count(certificate, 1)["edge_count"] == sum(
            ordinary[i] for i in active
        ), mask
        assert report["checked_four_label_multisets"] == 35
        for scale in (1, 2, 7):
            actual = blowup_count(certificate, scale)["edge_count"]
            assert 6 * actual == (
                report["K"] * scale**3
                - 3 * report["double_edge_correction_L"] * scale**2
            ), (mask, scale)
        legal += ground_valid
    assert (legal, len(obstructions)) == (5689, 19)
    return {"four_label_edge_sets": 65536, "legal_edge_sets": legal}


def baseline_repair_audit():
    r = 2
    record = run(r)
    types = [tuple(e) for e in record["edge_index"]]
    macro = {(0, 0, 1), (0, 1, 2), (0, 2, 2), (1, 1, 2)}
    present = {e for e in types if tuple(i // r for i in e) in macro}
    requirements = ordinary_obstructions(3 * r)
    weight = lambda edge: 6 if len(set(edge)) == 3 else 3
    checked = 0
    for index, kind, delta, _ in record["move"]:
        if kind == "delete":
            continue
        inserted = types[index]
        fresh = present | {inserted}
        clauses = [clause - {inserted} for clause in requirements if clause <= fresh]
        relevant = sorted(set().union(*clauses))
        minimum = None
        for mask in range(1 << len(relevant)):
            deletion = {edge for i, edge in enumerate(relevant) if mask >> i & 1}
            cost = sum(weight(edge) for edge in deletion)
            if minimum is not None and cost >= minimum:
                continue
            candidate = fresh - deletion
            if validate({"weights": [1] * (3 * r),
                         "edges": [list(edge) for edge in candidate]})["valid"]:
                minimum = cost
        assert minimum == weight(inserted) - delta, (inserted, minimum, delta)
        checked += 1
    assert checked == 24
    return {"baseline_r": r, "retained_insertions_with_bruteforce_repair": checked}


def four_label_classification_audit():
    positions = [e for e in combinations_with_replacement(range(4), 3)
                 if len(set(e)) > 1]
    index = {e: i for i, e in enumerate(positions)}
    clauses = [sum(1 << index[e] for e in clause)
               for clause in ordinary_obstructions(4)]
    legal = {mask for mask in range(1 << 16)
             if not any(mask & clause == clause for clause in clauses)}
    maximal = {mask for mask in legal if all(
        mask & (1 << i) or mask | (1 << i) not in legal
        for i in range(16)
    )}
    maps = [[index[tuple(sorted(p[v] for v in e))] for e in positions]
            for p in permutations(range(4))]
    remaining = set(maximal)
    orbits = []
    while remaining:
        representative = min(remaining)
        active = [i for i in range(16) if representative >> i & 1]
        orbit = {sum(1 << mapping[i] for i in active) for mapping in maps}
        assert orbit <= remaining
        remaining -= orbit
        orbits.append((representative, len(orbit)))
    expected = [(504, 4), (1992, 12), (2033, 12), (5089, 24),
                (5096, 24), (7578, 24), (7624, 24), (7649, 24),
                (14785, 12), (17927, 24), (18005, 8),
                (18289, 24), (18314, 8)]
    assert (len(legal), len(maximal)) == (5689, 224)
    assert orbits == expected
    return {"inclusion_maximal": len(maximal), "canonical_mask_and_orbit_size": orbits}


def four_label_coefficient_audit():
    """Use direct multinomial coefficients, not the falling-numerator routine."""
    positions = [e for e in combinations_with_replacement(range(4), 3)
                 if len(set(e)) > 1]

    def multinomial(n, alpha):
        denominator = 1
        for a in alpha:
            denominator *= factorial(a)
        return factorial(n) // denominator

    results = []
    for mask, degree, expected in ((5089, 13, Fraction(79, 143)),
                                   (5096, 12, Fraction(6, 11)),
                                   (7624, 12, Fraction(6, 11))):
        edges = [e for i, e in enumerate(positions) if mask >> i & 1]
        monomials = [(tuple(e.count(i) for i in range(4)),
                      6 if len(set(e)) == 3 else 3) for e in edges]
        values = []
        for a in range(degree + 1):
            for b in range(degree - a + 1):
                for c in range(degree - a - b + 1):
                    alpha = (a, b, c, degree - a - b - c)
                    coefficient = 0
                    for exponent, multiplier in monomials:
                        diff = tuple(u - v for u, v in zip(alpha, exponent))
                        if min(diff) >= 0:
                            coefficient += multiplier * multinomial(degree - 3, diff)
                    values.append(Fraction(coefficient, multinomial(degree, alpha)))
        assert max(values) == expected
        results.append({"mask": mask, "degree": degree,
                        "coefficient_count": len(values), "max_ratio": str(max(values))})
    return results


def minimum_subtraction_audit():
    """Expand deficits with a separate sparse polynomial implementation."""
    def add(*polys):
        result = {}
        for poly in polys:
            for exponent, coefficient in poly.items():
                result[exponent] = result.get(exponent, 0) + coefficient
        return {e: c for e, c in result.items() if c}

    def scale(poly, factor):
        return {e: c * factor for e, c in poly.items() if c * factor}

    def multiply(left, right):
        result = {}
        for le, lc in left.items():
            for re, rc in right.items():
                exponent = tuple(a + b for a, b in zip(le, re))
                result[exponent] = result.get(exponent, 0) + lc * rc
        return {e: c for e, c in result.items() if c}

    def cube(poly):
        return multiply(multiply(poly, poly), poly)

    positions = [e for e in combinations_with_replacement(range(4), 3)
                 if len(set(e)) > 1]
    edges = [e for i, e in enumerate(positions) if 7649 >> i & 1]

    def deficit(weights):
        density = add(*(scale(multiply(multiply(weights[i], weights[j]), weights[k]),
                              3 if i == j or j == k else 6) for i, j, k in edges))
        return add(scale(cube(add(*weights)), 5), scale(density, -9))

    r, x, y, z = ({tuple(int(i == j) for i in range(4)): 1} for j in range(4))
    r01 = {(2, 0, 0, 0): 23, (1, 1, 0, 0): 24, (1, 0, 1, 0): 24,
           (1, 0, 0, 1): -3, (0, 2, 0, 0): 33, (0, 0, 2, 0): 6,
           (0, 0, 0, 2): 33, (0, 1, 1, 0): 12, (0, 1, 0, 1): -42,
           (0, 0, 1, 1): 12}
    r2 = {**r01, (0, 0, 2, 0): 33, (0, 0, 1, 1): -42}
    r3 = {**r01, (1, 0, 0, 1): 24, (0, 0, 2, 0): 33,
          (0, 0, 0, 2): 6, (0, 1, 0, 1): 12}
    for minimum, expected in enumerate((r01, r01, r2, r3)):
        weights, boundary = [r] * 4, [{}] * 4
        for i, delta in zip((i for i in range(4) if i != minimum), (x, y, z)):
            weights[i], boundary[i] = add(r, delta), delta
        difference = add(deficit(weights), scale(deficit(boundary), -1))
        assert all(e[0] >= 1 for e in difference)
        quotient = {(e[0] - 1,) + e[1:]: c for e, c in difference.items()}
        assert quotient == expected, minimum
    return {"mask": 7649, "minimum_label_expansions": 4}


if __name__ == "__main__":
    print(json.dumps({
        "status": "passed",
        "acceptance": acceptance_audit(),
        "baseline_repair": baseline_repair_audit(),
        "four_label_classification": four_label_classification_audit(),
        "four_label_coefficient": four_label_coefficient_audit(),
        "minimum_subtraction": minimum_subtraction_audit(),
    }, indent=2))
