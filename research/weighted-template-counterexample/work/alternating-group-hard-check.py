#!/usr/bin/env python3
"""Exact polynomial identities for the alternating-group atom and moment bounds."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
from time import process_time


class Polynomial:
    """Five-variable integer polynomials; no external algebra dependency."""

    def __init__(self, terms):
        if isinstance(terms, int):
            terms = {(0, 0, 0, 0, 0): terms}
        self.terms = {e: c for e, c in terms.items() if c}

    def __add__(self, other):
        if isinstance(other, int):
            other = Polynomial(other)
        result = defaultdict(int, self.terms)
        for exponent, coefficient in other.terms.items():
            result[exponent] += coefficient
        return Polynomial(result)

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
        result = defaultdict(int)
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                result[tuple(x + y for x, y in zip(e, f))] += c * d
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        result = Polynomial(1)
        for _ in range(exponent):
            result *= self
        return result


def check():
    start = process_time()
    variables = [Polynomial({tuple(int(i == j) for i in range(5)): 1}) for j in range(5)]
    p, r, v, z, A = variables
    s, u = p + r, p + v
    t, N, L = u + p, s + z + u + p, r + v + z
    common_score_sum = u * s + p * z + u * p
    fixed_term = s**3 + z**3 + u**3 + p**3 + 3 * s * (z + p)**2 + 3 * z * u**2
    gap_numerator = 9 * t * (fixed_term - 3 * z * p**2) + 27 * common_score_sum**2 - 4 * t * N**3
    ternary_gap = 5 * L**3 - 27 * (r**2 * z + r * v**2 + v * z**2 + 2 * r * v * z)
    h, Q, R, b = p, r, v, z
    identities = {
        "atom_crossflow_completed_square":
            p * t * (u * s + A)**2 + u * t * (p * (z + u) - A)**2
            - u * p * common_score_sum**2 - (t * A - u * p * (z + u - s))**2,
        "atom_strip_gap": gap_numerator - (
            t * ternary_gap + 9 * p * (p - v) * L**2 + 54 * p * v * r * (v + z)
        ),
        "group_moment_comparison":
            4 * h * R + 3 * (2 * h * b + h**2 - Q)**2 - 4 * h**4 - 12 * h**2 * b**2
            - (2 * h * (h**3 - 3 * h * Q + 2 * R)
               + (12 * h * b - 6 * h**2) * (h**2 - Q) + 3 * (h**2 - Q)**2),
    }
    for name, residual in identities.items():
        assert not residual.terms, (name, residual.terms)
    cpu_seconds = process_time() - start
    return {
        "method": "exact integer polynomial expansion; no numerical search or grid",
        "verified_identity": list(identities),
        "identity_check_cpu_seconds": cpu_seconds,
        "prior_expansion_helper_cpu_seconds": [0.007324, 0.007700],
        "total_recorded_route_cpu_seconds": cpu_seconds + 0.015024,
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = check()
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
