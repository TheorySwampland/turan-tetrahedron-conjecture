#!/usr/bin/env python3
"""Exact finite coefficient certificates and polynomial identities for A/B/C.

Run: UV_CACHE_DIR=/private/tmp/weighted-template-uv uv run --offline python \
    research/weighted-template-counterexample/work/four-label-hard-check.py
"""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from math import comb


EDGES = {
    "A": [(0, 0, 1), (0, 1, 3), (0, 2, 2), (0, 2, 3), (0, 3, 3), (1, 1, 2), (1, 2, 3)],
    "B": [(0, 1, 1), (0, 1, 3), (0, 2, 2), (0, 2, 3), (0, 3, 3), (1, 1, 2), (1, 2, 3)],
    "C": [(0, 0, 2), (0, 1, 1), (0, 1, 2), (0, 2, 3), (0, 3, 3), (1, 1, 3), (1, 2, 2), (1, 2, 3)],
}


def falling_numerator(edges, x):
    total = 0
    for i, j, k in edges:
        if i == j:
            total += 3 * x[i] * (x[i] - 1) * x[k]
        elif j == k:
            total += 3 * x[j] * (x[j] - 1) * x[i]
        else:
            total += 6 * x[i] * x[j] * x[k]
    return total


def coefficient_certificate(name, degree, expected_maximum):
    count = 0
    maximum = -1
    argmax = None
    for a in range(degree + 1):
        for b in range(degree - a + 1):
            for c in range(degree - a - b + 1):
                x = (a, b, c, degree - a - b - c)
                value = falling_numerator(EDGES[name], x)
                count += 1
                if value > maximum:
                    maximum, argmax = value, x
    denominator = degree * (degree - 1) * (degree - 2)
    assert count == comb(degree + 3, 3)
    assert maximum == expected_maximum
    assert 9 * maximum < 5 * denominator
    return {
        "template": name,
        "degree": degree,
        "coefficient_count": count,
        "maximum_falling_numerator": maximum,
        "argmax": argmax,
        "global_density_upper_bound": str(Fraction(maximum, denominator)),
        "threshold_integer_gap": 5 * denominator - 9 * maximum,
    }


class Polynomial:
    """Small exact four-variable polynomial ring over the integers."""

    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(0, 0, 0, 0): terms}
        self.terms = {e: c for e, c in terms.items() if c}

    def __add__(self, other):
        if isinstance(other, int):
            other = Polynomial(other)
        terms = defaultdict(int, self.terms)
        for exponent, coefficient in other.terms.items():
            terms[exponent] += coefficient
        return Polynomial(terms)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, int):
            other = Polynomial(other)
        terms = defaultdict(int)
        for (e, c), (f, d) in product(self.terms.items(), other.terms.items()):
            terms[tuple(x + y for x, y in zip(e, f))] += c * d
        return Polynomial(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = Polynomial(1)
        for _ in range(exponent):
            result = result * self
        return result


def density_polynomial(edges, weights):
    result = Polynomial(0)
    for i, j, k in edges:
        multiplier = 3 if i == j or j == k else 6
        result += multiplier * weights[i] * weights[j] * weights[k]
    return result


def T(s, b, c):
    return 3 * (s**2 * c + s * b**2 + b * c**2 + 2 * s * b * c)


def P(s, b, c):
    return 5 * (s + b + c)**3 - 9 * T(s, b, c)


def identity_certificate():
    variables = [Polynomial({tuple(int(i == j) for i in range(4)): 1}) for j in range(4)]
    a, b, c, d = variables
    t, u, v = a, b, d
    identities = {
        "ternary_cyclic_invariance": P(a, b, c) - P(b, c, a),
        "strengthening_b_ge_c": P(c + t, c + u, c) - 4 * t**3
        - (18 * c * (t**2 - t * u + u**2) + t**3 + u * (15 * t**2 - 12 * t * u + 5 * u**2)),
        "positive_quadratic": 5 * (15 * t**2 - 12 * t * u + 5 * u**2)
        - (3 * (5 * t - 2 * u)**2 + 13 * u**2),
        "strengthening_b_lt_c": P(b + v + t, b, b + v) - 4 * t**3
        - (18 * b * (t**2 + t * v + v**2) + t**3 + 3 * t**2 * v + 6 * t * v**2 + 13 * v**3),
        "C_merge": density_polynomial(EDGES["C"], variables) - T(a + d, b, c) - 3 * d**2 * (a - c),
        "C_remaining_factorization": 4 * (t + d)**3 - 27 * d**2 * t - (2 * t - d)**2 * (t + 4 * d),
    }
    for name, residual in identities.items():
        assert residual.terms == {}, (name, residual.terms)
    # Check the claimed equality point after homogeneous scaling by 3.
    point = (1, 1, 1, 0)
    value = sum((3 if i == j or j == k else 6) * point[i] * point[j] * point[k] for i, j, k in EDGES["C"])
    assert 9 * value == 5 * sum(point)**3
    return {"zero_polynomial_identities": list(identities), "C_equality_weight_numerator": point, "C_density": "5/9"}


def main():
    result = {
        "method": "integer coefficient enumeration and exact polynomial expansion",
        "coefficient_certificate": [coefficient_certificate("A", 13, 948), coefficient_certificate("B", 12, 720)],
        "algebraic_certificate": identity_certificate(),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
