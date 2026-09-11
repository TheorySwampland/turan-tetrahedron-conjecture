"""Optimal stability and exact high-moment frontier for weighted tournaments.

Every public lower bound uses Fraction arithmetic. The exact frontier is exposed
as algebraic parameters and as a square-only comparison; rational tangents give
a drop-in internal-energy lower bound without floating square roots.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import resource
import sys
import time


TANGENT_ANCHORS = (F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(9, 10), F(1))


def moments(h, q):
    h, q = F(h), F(q)
    assert h >= 0 and 0 <= q <= h * h
    return h, q


def moment_lower(h, q):
    h, q = moments(h, q)
    if not q:
        return F(0)
    k = int(h * h // q)
    return ((2 * k + 1) * h * q - h ** 3) / (k * (k + 1))


def stability_lower(h, q):
    h, q = moments(h, q)
    return F(0) if not h else 4 * h ** 3 / 9 + 5 * (q - h * h / 3) ** 2 / (4 * h)


def frontier_parameters(h, q):
    """Return base, coefficient, radicand for the exact high-q minimum."""
    h, q = moments(h, q)
    assert h > 0 and 5 * q >= 3 * h * h
    return (h ** 3 + 3 * h * q) / 4, 3 * (h * h - q) / 4, 2 * q - h * h


def frontier_accepts(h, q, energy):
    """Exact decision: energy >= base - coefficient*sqrt(radicand)."""
    base, coefficient, radicand = frontier_parameters(h, q)
    difference = base - F(energy)
    return difference <= 0 or difference ** 2 <= coefficient ** 2 * radicand


def frontier_equal(h, q, energy):
    base, coefficient, radicand = frontier_parameters(h, q)
    difference = base - F(energy)
    return difference >= 0 and difference ** 2 == coefficient ** 2 * radicand


def frontier_tangent(h, q, u):
    """A rational supporting line at normalized q0=(1+u^2)/2."""
    h, q = moments(h, q)
    u = F(u)
    assert h > 0 and 5 * q >= 3 * h * h and F(1, 5) <= u * u and 0 < u <= 1
    anchor = (1 + u * u) / 2
    value = (5 + 3 * u * u - 3 * u + 3 * u ** 3) / 8
    slope = 3 * (3 * u * u + 2 * u - 1) / (8 * u)
    return h ** 3 * value + h * (q - h * h * anchor) * slope


def internal_lower(h, q, anchors=TANGENT_ANCHORS):
    """Exact rational replacement for the old internal-energy lower bound.

    h>0,q=0 uses the continuous closure value, not a finite realization.
    The high-q frontier itself is exact; a finite set of its tangents supplies
    a possibly weaker rational value for this Fraction-returning interface.
    """
    h, q = moments(h, q)
    if not h:
        return F(0)
    answer = max(moment_lower(h, q) + 3 * (h * h - q) ** 2 / (4 * h), stability_lower(h, q))
    if 5 * q >= 3 * h * h:
        answer = max([answer] + [frontier_tangent(h, q, u) for u in anchors])
    return answer


def old_internal_lower(h, q):
    h, q = moments(h, q)
    if not h:
        return F(0)
    return max(moment_lower(h, q) + 3 * (h * h - q) ** 2 / (4 * h),
               4 * h ** 3 / 9 + 3 * (q - h * h / 3) ** 2 / (4 * h))


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for term, value in polynomial.items():
            result[term] = result.get(term, 0) + value
    return {term: value for term, value in result.items() if value}


def scale(polynomial, scalar):
    return {term: value * scalar for term, value in polynomial.items() if value * scalar}


def mul(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            term = tuple(i + j for i, j in zip(a, b))
            result[term] = result.get(term, 0) + x * y
    return {term: value for term, value in result.items() if value}


def power(polynomial, n):
    answer = {(0, 0, 0, 0): F(1)}
    for _ in range(n):
        answer = mul(answer, polynomial)
    return answer


def derivative(polynomial, coordinate):
    result = {}
    for term, value in polynomial.items():
        if term[coordinate]:
            new = list(term)
            new[coordinate] -= 1
            result[tuple(new)] = term[coordinate] * value
    return result


ONE = {(0, 0, 0, 0): F(1)}
A, B, C, D = ({tuple(int(i == j) for i in range(4)): F(1)} for j in range(4))


def symbolic_checks():
    count = 0
    def equal(left, right):
        nonlocal count
        assert not add(left, scale(right, -1))
        count += 1
    # Source flip, with C and D the original outgoing scores.
    flip = scale(add(mul(A, add(power(add(C, B), 2), scale(power(C, 2), -1))),
                     mul(B, add(power(add(D, scale(A, -1)), 2), scale(power(D, 2), -1)))), 3)
    equal(flip, scale(mul(mul(A, B), add(scale(C, 2), scale(D, -2), A, B)), 3))
    # Small second moment.
    target = add(scale(ONE, F(4, 9)), scale(power(add(A, scale(ONE, F(-1, 3))), 2), F(5, 4)))
    equal(add(power(A, 2), scale(power(add(ONE, scale(A, -1)), 2), F(3, 4)), scale(target, -1)),
          scale(mul(add(A, scale(ONE, F(-1, 3))), add(A, scale(ONE, -1))), F(1, 2)))
    # Small-heavy variance: x=A, delta=B.
    a, b, s = add(A, scale(ONE, F(1, 3))), add(scale(ONE, F(1, 3)), scale(A, -1)), scale(B, F(1, 2))
    capital_b = add(b, s)
    equal(add(mul(a, power(capital_b, 2)), scale(power(B, 2), F(-1, 6))),
          mul(b, add(mul(a, b), mul(s, add(scale(a, 2), scale(s, -1))))))
    equal(add(power(add(A, scale(ONE, F(1, 2))), 2), scale(a, F(-2, 3))),
          power(add(A, scale(ONE, F(1, 6))), 2))
    # Two-heavy cubic-moment comparison.
    a, b, c = add(A, scale(ONE, F(1, 3))), add(B, scale(ONE, F(1, 3))), add(scale(ONE, F(1, 3)), scale(A, -1), scale(B, -1))
    equal(add(power(a, 3), power(b, 3), power(c, 3), scale(power(a, 2), -1),
              scale(power(b, 2), -1), scale(power(c, 2), -1), scale(ONE, F(2, 9))),
          scale(mul(mul(A, B), add(A, B)), -3))
    # Source large-mass stability polynomial.
    c, a = A, add(ONE, scale(A, -1))
    qmax = add(power(a, 2), power(c, 2))
    source = add(power(a, 3), scale(mul(a, power(c, 2)), 3), scale(power(c, 3), F(4, 9)))
    stability = add(scale(ONE, F(4, 9)), scale(power(add(qmax, scale(ONE, F(-1, 3))), 2), F(5, 4)))
    bracket = add(scale(ONE, 3), scale(c, -21), scale(power(c, 2), 58), scale(power(c, 3), -45))
    equal(add(source, scale(stability, -1)), scale(mul(c, bracket), F(1, 9)))
    remainder = add(ONE, scale(c, -3))
    equal(bracket, add(scale(power(remainder, 3), 3), scale(mul(c, power(remainder, 2)), 6),
                       scale(mul(power(c, 2), remainder), 13), scale(power(c, 3), 21)))
    # High-q derivative, clearing its positive denominator 4c^2.
    a, q, c = A, B, add(ONE, scale(A, -1))
    t = add(q, scale(power(a, 2), -1))
    numerator = add(scale(mul(c, add(power(a, 3), scale(mul(a, power(c, 2)), 3))), 4),
                    power(c, 4), scale(power(t, 2), 3))
    equal(add(mul(c, derivative(numerator, 0)), numerator),
          add(scale(mul(power(a, 2), power(c, 2)), 12), scale(mul(a, power(c, 3)), -24),
              scale(power(c, 4), 9), scale(mul(mul(a, t), c), -12), scale(power(t, 2), 3)))
    # Derivative comparison with u=C.
    u = C
    deriv = add(scale(power(a, 2), 3), scale(mul(a, c), -6), scale(power(c, 2), F(9, 4)),
                scale(mul(a, u), -3), scale(power(u, 2), F(3, 4)))
    lower = scale(add(power(a, 2), scale(mul(a, c), -3), power(c, 2)), 3)
    equal(add(deriv, scale(lower, -1)), mul(add(c, scale(u, -1)), add(scale(a, 3), scale(add(c, u), F(-3, 4)))))
    return count


def energy(weights, arcs):
    return sum(w ** 3 + 3 * w * sum(weights[j] for j in range(len(weights)) if (i, j) in arcs) ** 2
               for i, w in enumerate(weights))


def fixtures():
    cases = frontier_cases = equality_cases = 0
    for n in range(1, 7):
        pairs = tuple(combinations(range(n), 2))
        profiles = {tuple([1] * n), tuple(range(1, n + 1)), tuple([20] + [1] * (n - 1))}
        if n > 1:
            profiles.update((tuple([7, 3] + [1] * (n - 2)), tuple([10, 10] + [1] * (n - 2))))
        codes = range(1 << len(pairs)) if n <= 5 else (i * 137 % (1 << len(pairs)) for i in range(128))
        for code in codes:
            arcs = {(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(pairs)}
            for weights in profiles:
                h, q = sum(weights), sum(w * w for w in weights)
                value = energy(weights, arcs)
                slack = 36 * h * value - 16 * h ** 4 - 5 * (3 * q - h * h) ** 2
                assert slack >= 0
                if not slack:
                    assert n == 1 or (n == 3 and len(set(weights)) == 1 and all(sum(a == i for a, _ in arcs) == 1 for i in range(3)))
                    equality_cases += 1
                assert value >= internal_lower(h, q) >= old_internal_lower(h, q)
                if 5 * q >= 3 * h * h:
                    assert frontier_accepts(h, q, value)
                    if frontier_equal(h, q, value):
                        assert n == 1 or (n == 2 and max(weights) > min(weights)
                                          and (weights.index(max(weights)), weights.index(min(weights))) in arcs)
                    frontier_cases += 1
                cases += 1
    tangent_cases = 0
    for j in range(45, 101):
        u = F(j, 100)
        q = (1 + u * u) / 2
        exact = (5 + 3 * u * u - 3 * u + 3 * u ** 3) / 8
        assert frontier_equal(1, q, exact)
        for anchor in TANGENT_ANCHORS:
            assert frontier_tangent(1, q, anchor) <= exact
            tangent_cases += 1
    assert internal_lower(0, 0) == 0 and internal_lower(1, 0) == F(3, 4)
    assert internal_lower(1, 1, anchors=()) == 1
    # Explicit attained failure of extending the two-atom formula to q=29/50.
    triple = (135, 52, 3)
    triple_s = F(energy(triple, {(0, 1), (0, 2), (1, 2)}), 190 ** 3)
    pair_s = F(energy((7, 3), {(0, 1)}), 10 ** 3)
    assert F(sum(w * w for w in triple), 190 ** 2) == F(29, 50)
    assert pair_s == F(559, 1000) and triple_s == F(3827539, 6859000)
    assert pair_s - triple_s == F(6642, 6859000) > 0
    return {'weighted_tournament_fixtures': cases, 'high_q_frontier_fixtures': frontier_cases,
            'stability_equality_fixtures': equality_cases, 'rational_tangent_fixtures': tangent_cases,
            'below_threshold_obstruction': {'q': '29/50', 'pair_weights': [7, 3], 'pair_energy': str(pair_s),
                'transitive_weights': list(triple), 'transitive_energy': str(triple_s),
                'energy_decrease': str(pair_s - triple_s)}}


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (15, 15))
    started = time.process_time()
    result = {'status': 'passed', 'symbolic_identity_count': symbolic_checks(), **fixtures(),
              'optimal_stability_coefficient': '5/4', 'exact_frontier_interval': ['3/5', '1'],
              'full_frontier_below_three_fifths_claimed': False,
              'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 200000000
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
