"""Exact polynomial checks for the directed-cycle matching bound."""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time


class Polynomial:
    """Small exact polynomial ring in three independent variables."""

    def __init__(self, terms):
        self.terms = {e: Fraction(c) for e, c in terms.items() if c}

    @staticmethod
    def constant(value):
        return Polynomial({(0, 0, 0): value})

    @staticmethod
    def variable(index):
        exponent = [0, 0, 0]
        exponent[index] = 1
        return Polynomial({tuple(exponent): 1})

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            other = self.constant(other)
        terms = dict(self.terms)
        for exponent, coefficient in other.terms.items():
            terms[exponent] = terms.get(exponent, 0) + coefficient
        return Polynomial(terms)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            other = self.constant(other)
        terms = {}
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                exponent = tuple(x + y for x, y in zip(e, f))
                terms[exponent] = terms.get(exponent, 0) + c * d
        return Polynomial(terms)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert type(exponent) is int and exponent >= 0
        result = self.constant(1)
        for _ in range(exponent):
            result = result * self
        return result

    def derivative(self, index):
        terms = {}
        for e, c in self.terms.items():
            if e[index]:
                exponent = list(e)
                exponent[index] -= 1
                terms[tuple(exponent)] = c * e[index]
        return Polynomial(terms)

    def substitute(self, index, value):
        result = self.constant(0)
        for e, c in self.terms.items():
            term = self.constant(c)
            for j, power in enumerate(e):
                term = term * (value if j == index else self.variable(j)) ** power
            result = result + term
        return result


def check():
    s, p, m = [Polynomial.variable(i) for i in range(3)]
    h = s**2 - p
    delta = s - h
    gap = 3 * (p * s - h**2)
    gap_p = gap.derivative(1)
    identities = {
        "ratio_square_derivative": (gap_p * delta - 2 * gap,
                                    3 * s * (s + s**2 - 3 * p)),
        "ratio_cube_derivative": (gap_p * delta - 3 * gap,
                                  3 * (s**2 + s**3 - 4 * p * s + h**2)),
        "square_ratio_endpoint": ((delta**2 - 8 * gap).substitute(1, Fraction(1, 4) * s**2),
                                  Fraction(1, 16) * s**2 * (15 * s - 4)**2),
        "cube_ratio_endpoint": ((Fraction(3, 4) * delta**3 - gap).substitute(1, Fraction(1, 4) * s**2),
                                Fraction(81, 256) * s**5 * (4 - s)),
        "middle_case_square": ((s - m)**2 + Fraction(1, 3) * m - Fraction(3, 4) * s**2,
                               (m - Fraction(1, 2) * s)**2 + m * (Fraction(1, 3) - s)),
    }
    result = []
    for name, (left, right) in identities.items():
        assert not (left - right).terms, name
        result.append({"identity": name, "coefficient_count": len(left.terms),
                       "exact_coefficient_equality": True})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.process_time()
    identities = check()
    here = Path(__file__).resolve().parent
    result = {
        "method": "exact rational polynomial coefficient comparison; no sampling",
        "identity": identities,
        "scope": "polynomial identities only; inequality domains and template application require analytic review",
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "dependency_sha256": {name: hashlib.sha256((here / name).read_bytes()).hexdigest()
                              for name in ["matching-bound.py", "missing_pair_search.py"]},
        "cpu_seconds": time.process_time() - started,
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
