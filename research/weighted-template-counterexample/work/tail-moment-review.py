"""Independent exact identities and fixtures for sharp moments and stability."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import random
import resource
import sys
import time


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for term, value in polynomial.items():
            result[term] = result.get(term, 0) + value
    return {term: value for term, value in result.items() if value}


def scale(polynomial, scalar):
    return {term: value * scalar for term, value in polynomial.items() if value * scalar}


def multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            term = tuple(i + j for i, j in zip(a, b))
            result[term] = result.get(term, 0) + x * y
    return {term: value for term, value in result.items() if value}


def power(polynomial, n):
    result = {(0, 0, 0): F(1)}
    for _ in range(n):
        result = multiply(result, polynomial)
    return result


ONE = {(0, 0, 0): F(1)}
A, B, T = ({tuple(int(i == j) for i in range(3)): F(1)} for j in range(3))


def identities():
    t_squared = add(scale(multiply(add(A, scale(B, -1)), T), 2), scale(power(T, 2), -3))
    shifted_b, shifted_a = add(B, T), add(A, scale(T, -2))
    assert not add(scale(power(shifted_b, 2), 2), scale(t_squared, 2), power(shifted_a, 2),
                   scale(power(B, 2), -2), scale(power(A, 2), -1))
    delta = add(scale(power(shifted_b, 3), 2), scale(multiply(shifted_b, t_squared), 6),
                power(shifted_a, 3), scale(power(B, 3), -2), scale(power(A, 3), -1))
    expected = scale(multiply(T, power(add(A, scale(B, -1), scale(T, -2)), 2)), -6)
    assert not add(delta, scale(expected, -1))
    branch_identities = 0
    for k in range(1, 65):
        h, q, r = add(scale(A, k), B), add(scale(power(A, 2), k), power(B, 2)), add(scale(power(A, 3), k), power(B, 3))
        gap = add(A, scale(B, -1))
        assert not add(scale(q, k + 1), scale(power(h, 2), -1), scale(power(gap, 2), -k))
        assert not add(scale(r, (k + 1) ** 2), scale(multiply(h, q), -3 * (k + 1)),
                       scale(power(h, 3), 2), scale(power(gap, 3), k * (k - 1)))
        assert not add(scale(r, k * (k + 1)), scale(multiply(h, q), -(2 * k + 1)), power(h, 3),
                       scale(multiply(B, power(gap, 2)), -k * (k - 1)))
        branch_identities += 3
    q = A
    target = add(scale(ONE, F(4, 9)), scale(power(add(q, scale(ONE, F(-1, 3))), 2), F(3, 4)))
    small_residual = add(power(q, 2), scale(power(add(ONE, scale(q, -1)), 2), F(3, 4)), scale(target, -1))
    assert not add(small_residual, scale(multiply(add(q, scale(ONE, F(-1, 3))), add(q, scale(ONE, F(-2, 3)))), -1))
    assert not add(B, scale(power(add(ONE, scale(q, -1)), 2), F(3, 4)), scale(target, -1),
                   scale(B, -1), q, scale(ONE, F(-2, 9)))
    a, b = add(A, scale(ONE, F(1, 3))), add(B, scale(ONE, F(1, 3)))
    c = add(scale(ONE, F(1, 3)), scale(A, -1), scale(B, -1))
    h_numerator = add(multiply(add(ONE, scale(a, -1)),
                              add(power(a, 3), power(b, 3), power(c, 3), scale(multiply(a, power(b, 2)), 3), scale(ONE, F(-4, 9)))),
                      scale(multiply(power(c, 2), power(add(a, b), 2)), 3))
    rhs = add(scale(power(add(A, B), 4), 3), scale(multiply(power(A, 3), B), 3),
              multiply(power(B, 2), add(ONE, scale(A, 3), scale(B, 2))))
    assert not add(h_numerator, scale(rhs, -1))
    return {'perturbation_identity_count': 2, 'branch_identity_count': branch_identities,
            'stability_identity_count': 3}


def fixtures():
    rng = random.Random(20260916)
    moment_cases = tournament_cases = two_heavy_cases = 0
    for _ in range(1000):
        weights = [rng.randrange(13) for _ in range(rng.randrange(1, 25))]
        if not any(weights):
            weights[0] = 1
        h, q, r = sum(weights), sum(w * w for w in weights), sum(w ** 3 for w in weights)
        k = h * h // q
        discriminant = (k + 1) * q - h * h
        assert discriminant >= 0
        radical_numerator = 3 * (k + 1) * h * q - 2 * h ** 3 - (k + 1) ** 2 * r
        if radical_numerator > 0:
            assert k * radical_numerator ** 2 <= (k - 1) ** 2 * discriminant ** 3
        assert k * (k + 1) * r >= (2 * k + 1) * h * q - h ** 3
        for other in range(1, 25):
            assert other * (other + 1) * r >= (2 * other + 1) * h * q - h ** 3
        assert 3 * h * (h * h - q) - 2 * (h ** 3 - r) == 6 * sum(a * b * c for a, b, c in combinations(weights, 3))
        moment_cases += 1
    for n in range(1, 10):
        for _ in range(40):
            weights = [rng.randrange(9) for _ in range(n)]
            if not any(weights):
                weights[0] = 1
            scores = [0] * n
            for i, j in combinations(range(n), 2):
                if rng.randrange(2):
                    scores[i] += weights[j]
                else:
                    scores[j] += weights[i]
            h, q = sum(weights), sum(w * w for w in weights)
            total = sum(w ** 3 + 3 * w * d * d for w, d in zip(weights, scores))
            slack = 36 * h * total - 16 * h ** 4 - 3 * (3 * q - h * h) ** 2
            assert slack >= 0
            if slack == 0:
                positive = [i for i, w in enumerate(weights) if w]
                assert len(positive) == 3 and all(3 * weights[i] == h and 3 * scores[i] == h for i in positive)
            if 3 * q > h * h and sum(3 * w > h for w in weights) == 2:
                assert 72 * h * total - 32 * h ** 4 - 9 * (3 * q - h * h) ** 2 >= 0
                two_heavy_cases += 1
            tournament_cases += 1
    return {'moment_fixture_count': moment_cases, 'global_line_fixture_count': 24 * moment_cases,
            'tournament_fixture_count': tournament_cases, 'two_heavy_fixture_count': two_heavy_cases}


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    start = time.process_time()
    result = {'status': 'passed', 'scope': 'Exact identities and fixtures; formal arguments are in the review note',
              **identities(), **fixtures(), 'cpu_seconds': time.process_time() - start,
              'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 250000000
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
