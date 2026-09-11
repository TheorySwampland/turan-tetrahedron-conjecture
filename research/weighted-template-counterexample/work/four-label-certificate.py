#!/usr/bin/env python3
"""Reproduce the exact exclusion of all weighted templates on four labels.

Only Python's standard library is used. The proof of nonnegativity is in
four-label-bound.md; this checks its exhaustive classification and identities.
"""

from fractions import Fraction
from itertools import combinations
import json
from math import comb
from pathlib import Path
import runpy

from enumerate_uniform import direct_edge_subset_audit, full_multiset_check


HERE = Path(__file__).resolve().parent
HARD = runpy.run_path(str(HERE / "four-label-hard-check.py"))
Polynomial = HARD["Polynomial"]
density_polynomial = HARD["density_polynomial"]


def merger_check(edges, pair):
    """The quadratic redistribution coefficient is coefficientwise positive."""
    i, j = pair
    edge_set = set(map(tuple, edges))
    assert tuple(sorted((i, i, j))) not in edge_set
    assert tuple(sorted((i, j, j))) not in edge_set
    for k in range(4):
        if k in pair:
            continue
        quadratic_coefficient = 3 * (
            (tuple(sorted((i, i, k))) in edge_set)
            + (tuple(sorted((j, j, k))) in edge_set)
        ) - 6 * (tuple(sorted((i, j, k))) in edge_set)
        assert quadratic_coefficient >= 0


def bernstein_check(edges, degree, expected_maximum):
    maximum, count, witness = -1, 0, None
    for a in range(degree + 1):
        for b in range(degree - a + 1):
            for c in range(degree - a - b + 1):
                alpha = (a, b, c, degree - a - b - c)
                value = HARD["falling_numerator"](edges, alpha)
                count += 1
                if value > maximum:
                    maximum, witness = value, alpha
    denominator = degree * (degree - 1) * (degree - 2)
    assert count == comb(degree + 3, 3)
    assert maximum == expected_maximum
    assert 9 * maximum < 5 * denominator
    return {"degree": degree, "coefficient_count": count,
            "maximum_numerator": maximum, "argmax": witness,
            "density_upper_bound": str(Fraction(maximum, denominator))}


def minimum_subtraction_check(edges):
    """Check all four minimum-variable identities for class 7649."""
    r, x, y, z = [Polynomial({tuple(int(i == j) for i in range(4)): 1})
                  for j in range(4)]
    R01 = (23 * r**2 + 24 * r * (x + y) - 3 * r * z
           + 33 * x**2 + 6 * y**2 + 33 * z**2
           + 12 * x * y - 42 * x * z + 12 * y * z)
    R2 = (23 * r**2 + 24 * r * (x + y) - 3 * r * z
          + 33 * (x**2 + y**2 + z**2)
          + 12 * x * y - 42 * z * (x + y))
    R3 = (23 * r**2 + 24 * r * (x + y + z)
          + 33 * x**2 + 33 * y**2 + 6 * z**2
          + 12 * (x * y + x * z + y * z))
    identity_residual = []
    for minimum, remainder in enumerate((R01, R01, R2, R3)):
        rest = [i for i in range(4) if i != minimum]
        weights = [r] * 4
        boundary = [Polynomial(0)] * 4
        for i, delta in zip(rest, (x, y, z)):
            weights[i], boundary[i] = r + delta, delta
        deficit = 5 * sum(weights)**3 - 9 * density_polynomial(edges, weights)
        restricted = 5 * sum(boundary)**3 - 9 * density_polynomial(edges, boundary)
        identity_residual.append(deficit - restricted - r * remainder)
    identity_residual.append(4 * R01 - (
        84 * (x - z)**2 + 48 * x**2 + 24 * y**2
        + 48 * x * y + 48 * y * z + (6 * r - z)**2
        + 56 * r**2 + 47 * z**2 + 96 * r * (x + y)))
    identity_residual.append(52 * R2 - (
        702 * (x - y)**2 + 6 * (13 * x + 13 * y - 14 * z)**2
        + 13 * (6 * r - z)**2 + 728 * r**2 + 527 * z**2
        + 1248 * r * (x + y)))
    assert all(not residual.terms for residual in identity_residual)
    assert all(value >= 0 for value in R3.terms.values())
    return {"zero_polynomial_identity_count": len(identity_residual),
            "last_remainder_coefficients_nonnegative": True}


def main():
    # Re-enumerate only m=4, not the much larger uniform m=6 calculation.
    audit = direct_edge_subset_audit(4)
    assert audit["admissible_labeled_template_count"] == 5689
    assert audit["inclusion_maximal_labeled_template_count"] == 224
    assert audit["inclusion_maximal_isomorphism_class_count"] == 13
    stored = next(result for result in json.loads(
        (HERE / "uniform-result.json").read_text())["results"] if result["m"] == 4)
    canonical_representatives = json.loads(json.dumps(
        audit["inclusion_maximal_isomorphism_representatives"]))
    assert canonical_representatives == stored[
        "independent_direct_edge_subset_audit"]["inclusion_maximal_isomorphism_representatives"]
    representatives = {item["canonical_edge_position_mask"]: item["edges"]
                       for item in canonical_representatives}
    merge = {504: (1, 2), 1992: (2, 3), 2033: (2, 3), 14785: (2, 3)}
    bernstein = {5089: (13, 948), 5096: (12, 720), 7624: (12, 720)}
    tournament = {17927, 18005, 18289, 18314}
    special = {7578, 7649}
    assert set(representatives) == set(merge) | set(bernstein) | tournament | special
    assert len(merge) + len(bernstein) + len(tournament) + len(special) == 13
    for edges in representatives.values():
        assert full_multiset_check(4, set(map(tuple, edges)))
    for mask, pair in merge.items():
        merger_check(representatives[mask], pair)
    coefficients = {mask: bernstein_check(representatives[mask], *parameters)
                    for mask, parameters in bernstein.items()}
    for mask in tournament:
        edges = set(map(tuple, representatives[mask]))
        for i, j in combinations(range(4), 2):
            assert sum(tuple(sorted(edge)) in edges
                       for edge in ((i, i, j), (i, j, j))) == 1
    for mask, name in ((5089, "A"), (5096, "B"), (7578, "C")):
        assert representatives[mask] == [list(edge) for edge in HARD["EDGES"][name]]
    result = {
        "status": "all 13 maximal four-label classes have exact density bounds at most 5/9",
        "scope": "all nonnegative real weights; arbitrary subtemplates included by monotonicity",
        "classification": {key: audit[key] for key in (
            "raw_edge_subset_count", "admissible_labeled_template_count",
            "inclusion_maximal_labeled_template_count", "inclusion_maximal_isomorphism_class_count")},
        "merge_pair_by_mask": merge,
        "bernstein_certificate_by_mask": coefficients,
        "tournament_masks": sorted(tournament),
        "mask_7578": HARD["identity_certificate"](),
        "mask_7649": minimum_subtraction_check(representatives[7649]),
        "analytic_dependency": "structure.md support-at-most-three and weighted-tournament theorems",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
