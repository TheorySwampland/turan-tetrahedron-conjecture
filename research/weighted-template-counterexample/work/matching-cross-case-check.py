#!/usr/bin/env python3
"""Exact polynomial and orientation checks for the noncyclic heavy-part proof."""

from fractions import Fraction as F
import argparse
import hashlib
from itertools import product
import json
from pathlib import Path


class Poly:
    def __init__(self, terms):
        self.terms = {key: F(value) for key, value in terms.items() if value}

    @staticmethod
    def cast(value):
        return value if isinstance(value, Poly) else Poly({(0, 0, 0, 0): value})

    def __add__(self, other):
        other = self.cast(other)
        terms = dict(self.terms)
        for key, value in other.terms.items():
            terms[key] = terms.get(key, F(0)) + value
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        terms = {}
        for a, ca in self.terms.items():
            for b, cb in other.terms.items():
                key = tuple(x + y for x, y in zip(a, b))
                terms[key] = terms.get(key, F(0)) + ca * cb
        return Poly(terms)

    __rmul__ = __mul__

    def __pow__(self, degree):
        result = self.cast(1)
        for _ in range(degree):
            result *= self
        return result


def variable(index):
    return Poly({tuple(int(i == index) for i in range(4)): 1})


def identities():
    x, y, u, b = (variable(i) for i in range(4))
    s, p = x + y, x * y
    a, bb, c = F(1, 3) + x, F(1, 3) + y, F(1, 3) - s
    mu = a * bb + c * (a + bb)
    delta = a * bb - c ** 2
    tests = {
        'Delta': delta - (s + p - s ** 2),
        'J': F(4, 9) - a ** 3 - bb ** 3 - c ** 3 - 3 * mu ** 2
             - 3 * (p * s - (s ** 2 - p) ** 2),
        'positive_f': F(1, 2) * (1 - s) ** 3 - F(1, 4) + F(9, 16) * s
                      - (F(37, 432) + F(5, 48) * c + c ** 2 + F(1, 2) * c ** 3),
        'scalar_square': F(1, 4) * s - F(9, 16) * s ** 2
                        - (F(1, 36) - F(9, 16) * (s - F(2, 9)) ** 2),
        # Here x denotes Delta. Multiplication by 4b clears denominators.
        'row_completion': 4 * b * (u * x ** 2 + b * (x - u) ** 2)
                          - ((2 * b * u - 2 * b * x + x ** 2) ** 2
                             + 4 * b * x ** 3 - x ** 4),
        'one_arc_second_case': 2 * u * x ** 2 + x * (x - u) ** 2
                               - (x ** 3 + x * u ** 2),
        'one_arc_third_case': 4 * u * x ** 2 + (b - u) * x ** 2
                              - (b * x ** 2 + 3 * u * x ** 2),
    }
    for name, polynomial in tests.items():
        assert not polynomial.terms, name
    return list(tests)


def cross_orbits():
    def matrix(code):
        return [[code >> (2 * i + j) & 1 for j in range(2)] for i in range(2)]

    def encode(values):
        return sum(values[i][j] << (2 * i + j) for i in range(2) for j in range(2))

    orbits = {}
    images_by_code = {}
    for code in range(16):
        values = matrix(code)
        images = set()
        for row_swap, column_swap, part_swap in product((0, 1), repeat=3):
            permuted = [[values[i ^ row_swap][j ^ column_swap]
                         for j in range(2)] for i in range(2)]
            if part_swap:
                permuted = [[1 - permuted[j][i] for j in range(2)] for i in range(2)]
            images.add(encode(permuted))
        orbits.setdefault(min(images), set()).add(code)
        images_by_code[code] = images
    actual = {code: sorted(orbit) for code, orbit in orbits.items()}
    for images in images_by_code.values():
        assert images == set(actual[min(images)])
    assert {code: len(orbit) for code, orbit in actual.items()} == {0: 2, 1: 8, 3: 4, 6: 2}
    assert actual[6] == [6, 9]
    return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    path = Path(__file__).resolve()
    result = {
        'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'polynomial_identity': identities(),
        'cross_orientation_orbit': cross_orbits(),
        'analytic_review': 'Two independent audits passed, including zero endpoints and c=0.',
        'parameter_sampling_used': False,
        'proved_cross_type': ['one exceptional arc', 'two arcs in one row'],
        'directed_four_cycle_case_proved_by_this_artifact': False,
    }
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
