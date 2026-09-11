#!/usr/bin/env python3
"""Exact polynomial certificates for the complete sole-tail-type relaxation."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
import resource
import sys
import time

from template import inspect


HERE = Path(__file__).resolve().parent
ENERGY = HERE / 'adjacent-type-energy-check.py'
SPEC = spec_from_file_location('frozen_type_energy', ENERGY)
energy = module_from_spec(SPEC)
SPEC.loader.exec_module(energy)


class Poly:
    """Sparse rational polynomial in three named-by-position variables."""

    def __init__(self, terms=0):
        if isinstance(terms, Poly):
            self.terms = terms.terms.copy()
        elif isinstance(terms, dict):
            self.terms = {tuple(k): F(v) for k, v in terms.items() if v}
        else:
            self.terms = {(0, 0, 0): F(terms)} if terms else {}

    @staticmethod
    def var(index):
        powers = [0, 0, 0]
        powers[index] = 1
        return Poly({tuple(powers): 1})

    def __add__(self, other):
        out = self.terms.copy()
        for powers, value in Poly(other).terms.items():
            out[powers] = out.get(powers, F(0)) + value
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({powers: -value for powers, value in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        out = {}
        for left, a in self.terms.items():
            for right, b in Poly(other).terms.items():
                powers = tuple(x + y for x, y in zip(left, right))
                out[powers] = out.get(powers, F(0)) + a * b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        answer = Poly(1)
        for _ in range(exponent):
            answer *= self
        return answer

    def __eq__(self, other):
        return self.terms == Poly(other).terms

    def substitute(self, values):
        return sum(
            (coefficient * values[0] ** powers[0]
             * values[1] ** powers[1] * values[2] ** powers[2]
             for powers, coefficient in self.terms.items()),
            Poly(),
        )


l, t, r = [Poly.var(i) for i in range(3)]
G = (5 - 12 * l + 4 * l ** 2) * F(1, 9)


def f4(sigma, x, y, z, h, penalty=0):
    """Four-label density numerator, from eligible edges, with given repair."""
    bits = [(sigma >> (2 - i)) & 1 for i in range(3)]
    core = [x, y, z]
    ell = sum(core[i] for i in range(3) if not bits[i])
    return (
        3 * y ** 2 * z + 6 * x * y * z
        + 3 * h * sum(core[i] ** 2 for i in range(3) if bits[i])
        + 3 * h ** 2 * ell
        + 6 * h * (x * y * int(bits[0] or bits[1])
                   + x * z * int(bits[0] or bits[2])
                   + y * z * int(not bits[1] and bits[2]))
        - penalty
    )


def deficit(sigma, x, y, z, penalty=0):
    return 5 * (1 + x + y + z) ** 3 - 9 * (f4(sigma, x, y, z, 1, penalty) + G)


def bernstein(poly, degree_l, degree_t=0):
    """Bernstein coefficients on l in [0,1/2], t in [0,1], as polynomials in r."""
    assert all(a <= degree_l and b <= degree_t for a, b, _ in poly.terms)
    result = []
    for i in range(degree_l + 1):
        row = []
        for j in range(degree_t + 1):
            coefficients = {}
            for (a, b, c), value in poly.terms.items():
                if a <= i and b <= j:
                    coefficient = (value * F(1, 2) ** a
                                   * F(comb(i, a), comb(degree_l, a))
                                   * F(comb(j, b), comb(degree_t, b)))
                    coefficients[(0, 0, c)] = coefficients.get((0, 0, c), F(0)) + coefficient
            row.append(Poly(coefficients))
        result.append(row)
    # Reconstruct independently in the original coordinates.
    rebuilt = Poly()
    for i, row in enumerate(result):
        for j, coefficient in enumerate(row):
            rebuilt += (coefficient * comb(degree_l, i) * (2 * l) ** i
                        * (1 - 2 * l) ** (degree_l - i)
                        * comb(degree_t, j) * t ** j * (1 - t) ** (degree_t - j))
    assert rebuilt == poly
    return result


def cubic_tuple(poly):
    assert all(a == b == 0 and c <= 3 for a, b, c in poly.terms)
    return [poly.terms.get((0, 0, c), F(0)) for c in range(4)]


def positive_cubic(poly):
    """C+r(A+B*r+D*r²) is nonnegative on r>=0 under this sufficient certificate."""
    c, a, b, d = cubic_tuple(poly)
    assert c >= 0 and a > 0 and d > 0
    assert b >= 0 or b ** 2 < 4 * a * d
    return [str(value) for value in (c, a, b, d)]


def polynomial_certificates():
    counts = Counter()
    record = {}

    # 001: maximize over x with x+y=l, at x=0.
    full = deficit(1, l * t, l * (1 - t), r)
    reduced = deficit(1, Poly(0), l, r)
    assert full - reduced == 27 * r * l ** 2 * t ** 2
    rows = bernstein(reduced, 3)
    certificates = [positive_cubic(row[0]) for row in rows[:3]]
    assert rows[3][0] == (r - F(3, 5)) ** 2 * (5 * r + F(3, 2)) + F(567, 200)
    record['001'] = {
        'first_three_C_A_B_D': certificates,
        'last_factorization': '(r-3/5)^2*(5*r+3/2)+567/200',
    }
    counts['bernstein_coefficients'] += 4
    counts['cubic_positivity_checks'] += 3

    cases = [
        ('010', deficit(2, l * t, r, l * (1 - t)), 2),
        ('100', deficit(4, r, l * t, l * (1 - t)), 3),
    ]
    for name, poly, degree in cases:
        rows = bernstein(poly, 3, degree)
        record[name] = [[positive_cubic(coefficient) for coefficient in row] for row in rows]
        counts['bernstein_coefficients'] += 4 * (degree + 1)
        counts['cubic_positivity_checks'] += 4 * (degree + 1)

    # 011: split the y/(y+z) coordinate into its two halves.
    poly = deficit(3, l, r * t, r * (1 - t))
    record['011'] = {}
    for name, coordinate in [('first_half', t * F(1, 2)), ('second_half', (1 + t) * F(1, 2))]:
        rows = bernstein(poly.substitute([l, coordinate, r]), 3, 3)
        record['011'][name] = [[positive_cubic(coefficient) for coefficient in row] for row in rows]
        counts['bernstein_coefficients'] += 16
        counts['cubic_positivity_checks'] += 16

    # 110: exact maximization over x at fixed r=x+y.
    full = deficit(6, t, r - t, l)
    c = l ** 2 * (11 + 5 * l)
    assert full == (c + 15 * (1 + l) ** 2 * r - 12 * (1 + l) * r ** 2
                    + 5 * r ** 3 + 27 * l * (t ** 2 - 2 * t))
    a, b = 15 - 24 * l + 15 * l ** 2, -12 + 15 * l
    assert full.substitute([l, r, r]) == c + r * (a + b * r + 5 * r ** 2)
    assert 20 * a - b ** 2 == 75 * (l - F(4, 5)) ** 2 + 108
    assert 5 * r ** 2 - 12 * (1 + l) * r + 15 * (1 + l) ** 2 == (
        5 * (r - F(6, 5) * (1 + l)) ** 2 + F(39, 5) * (1 + l) ** 2
    )
    tail = (39 - 57 * l + 39 * l ** 2) * F(1, 5)
    assert tail - F(81, 20) == (F(1, 2) - l) * (F(15, 2) - F(39, 5) * l)
    record['110'] = {
        'r_le_one_discriminant': '20*A-B^2=75*(l-4/5)^2+108',
        'r_ge_one_lower_bound': 'l^2*(11+5*l)+81/20',
    }

    # 101, both endpoint ratios at most one: shared abc deletion is optimal.
    full_small = deficit(5, t, l, r, 6 * t * l * r)
    assert full_small == reduced.substitute([l, t, t + r]) + 27 * l ** 2 * t
    # If one endpoint is >=1, set it to 1+t. The smaller is r.
    record['101'] = {}
    for larger, x, z in [('x', 1 + t, r), ('z', r, 1 + t)]:
        full_large = deficit(5, x, l, z, 6 * l * r)
        # Bernstein only in l; retain t and r as unbounded nonnegative variables.
        coefficients = []
        for i in range(4):
            coefficients.append(sum(
                (value * F(1, 2) ** a * F(comb(i, a), comb(3, a))
                 * t ** b * r ** c
                 for (a, b, c), value in full_large.terms.items() if a <= i),
                Poly(),
            ))
        rebuilt = sum((coefficient * comb(3, i) * (2 * l) ** i * (1 - 2 * l) ** (3 - i)
                       for i, coefficient in enumerate(coefficients)), Poly())
        assert rebuilt == full_large
        # Remove a nonnegative square; the remaining monomial coefficients are positive.
        square_multipliers = [F(0), F(0), F(1), F(3)]
        for coefficient, multiplier in zip(coefficients, square_multipliers):
            residual = coefficient - multiplier * (t - r) ** 2
            assert residual.terms and all(value > 0 for value in residual.terms.values())
        record['101'][larger + '_larger'] = {
            'coefficients': [serialize_poly(coefficient) for coefficient in coefficients],
            'square_multipliers': list(map(str, square_multipliers)),
        }
        counts['bernstein_coefficients'] += 4
        counts['nonnegative_monomial_remainders'] += 4
    assert counts['bernstein_coefficients'] == 72
    return record, dict(counts)


def scalar_checks():
    # The only radical in the optimization is v0=sqrt(7/27).
    v0_squared = F(7, 27)
    assert F(1, 2) ** 2 < v0_squared < F(5, 9) ** 2
    assert F(7, 23) ** 2 < v0_squared  # v0/2 > 7/46.
    assert G - 3 * (l - F(1, 2)) ** 2 == F(23, 9) * (F(1, 2) - l) * (l - F(7, 46))
    count = 0
    for denominator in range(1, 25):
        for numerator in range(denominator + 1):
            v = F(numerator, denominator)
            actual = energy.type_bounds({0: F(1)}, {0: v}, {0: F(0)}, {})[0]['I']
            expected = (F(7, 4) * v ** 2 - F(3, 2) * v + F(3, 4) if v <= F(1, 3)
                        else F(4, 9) if v ** 2 <= v0_squared
                        else F(1, 4) + F(3, 4) * v ** 2)
            assert actual == expected
            count += 1
    return {'rational_I_branch_checks': count, 'radical_comparisons_exact': 3}


def four_label_checks():
    counts = Counter()
    for weights in product(range(1, 4), repeat=4):
        x, y, z, h = map(F, weights)
        for sigma in range(8):
            arcs = {(1, 2)}
            for i in range(3):
                arcs.add((i, 3) if sigma >> (2 - i) & 1 else (3, i))
            eligible = {edge for edge in combinations(range(4), 3)
                        if not any(all((i, j) in arcs for j in edge if i != j) for i in edge)}
            if sigma == 5:
                deleted = min(eligible, key=lambda edge: weights[edge[0]] * weights[edge[1]] * weights[edge[2]])
                eligible.remove(deleted)
            repeated = {tuple(sorted((i, i, j))) for i, j in arcs}
            checked = inspect({'weights': list(weights), 'edges': [list(edge) for edge in sorted(eligible | repeated)]})
            assert checked['valid'] and not checked['counterexample']
            penalty = 6 * min(x * y * z, min(x * y, x * z, y * z) * h) if sigma == 5 else F(0)
            base = f4(sigma, x, y, z, h, penalty)
            assert base == checked['K']
            ell = sum([x, y, z][i] for i in range(3) if not sigma >> (2 - i) & 1)
            p = [h * ((sigma >> (2 - i)) & 1) for i in range(3)]
            core_r = (x + y + z) ** 3 - 3 * y * z * (2 * x + y + z)
            core_energy = x * p[0] ** 2 + y * (z + p[1]) ** 2 + z * p[2] ** 2
            for v in [F(0), F(1, 3), F(1, 2), F(3, 5), F(1)]:
                q = h ** 2 * v
                row = energy.type_bounds({sigma: h}, {sigma: q}, {sigma: ell}, {})[sigma]
                bonus = h ** 3 - row['I'] - 3 * ell * (h ** 2 - q)
                assert row['B'] == row['I'] + 3 * h * ell ** 2 + 3 * ell * (h ** 2 - q)
                assert sum(weights) ** 3 - core_r - 3 * core_energy - row['B'] - penalty == base + bonus
                assert base + bonus <= F(5, 9) * sum(weights) ** 3
                counts['exact_translation_checks'] += 1
            counts['four_label_orientation_weight_cases'] += 1
            counts['full_multiset_checks'] += checked['checked_four_label_multisets']
    return dict(counts)


def serialize_poly(poly):
    return [{'powers': list(powers), 'coefficient': str(value)}
            for powers, value in sorted(poly.terms.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.process_time()
    certificates, polynomial_counts = polynomial_certificates()
    scalar = scalar_checks()
    fixtures = four_label_checks()
    dependencies = [
        Path(__file__), ENERGY, HERE / 'template.py',
        HERE / 'adjacent-flow-obstacle.md', HERE / 'four-label-bound.md',
        HERE / 'sink-template.md', HERE / 'missing-pair.md',
        HERE / 'adjacent-type-energy.md',
    ]
    result = {
        'status': 'PASS',
        'scope': 'Original assembled relaxation, one positive tail incidence type; all eight patterns.',
        'proof_method': 'Analytic piecewise scalar optimization and exact polynomial positivity certificates.',
        'finite_fixtures_prove_universal_bound': False,
        'stochastic_search_used': False,
        'native_solver_used': False,
        'counts': {**polynomial_counts, **scalar, **fixtures},
        'polynomial_certificates': certificates,
        'dependencies_sha256': {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in dependencies},
        'resource': {
            'cpu_seconds': time.process_time() - start,
            'peak_rss_mib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == 'darwin' else 1024),
            'python': sys.version.split()[0],
        },
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ['status', 'counts', 'resource']}, indent=2))


if __name__ == '__main__':
    main()
