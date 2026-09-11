#!/usr/bin/env python3
"""Exact algebra and bounded fixtures for the tournament joint variance bound."""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import resource
import time


def joint_lower(h, q, variance):
    """Return the rational joint bound; callers supply feasible tournament data."""
    h, q, variance = map(F, (h, q, variance))
    if h < 0 or q < 0 or q > h * h or variance < 0:
        raise ValueError("Require h >= 0, 0 <= q <= h^2, and variance >= 0")
    if not h:
        if variance:
            raise ValueError("A zero total requires zero variance")
        return F(0)
    return 4 * h**3 / 9 + 3 * (q - h * h / 3)**2 / (4 * h) + 15 * variance / 8


# Polynomials in six independent variables, with exact rational coefficients.
ZERO = (0,) * 6


def constant(value):
    return {ZERO: F(value)} if value else {}


def variable(index):
    key = list(ZERO)
    key[index] = 1
    return {tuple(key): F(1)}


def add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, F(0)) + value
    return {key: value for key, value in result.items() if value}


def scale(term, scalar):
    return {key: value * scalar for key, value in term.items() if value * scalar}


def multiply(*terms):
    result = constant(1)
    for term in terms:
        updated = {}
        for key, value in result.items():
            for other_key, other_value in term.items():
                exponent = tuple(a + b for a, b in zip(key, other_key))
                updated[exponent] = updated.get(exponent, F(0)) + value * other_value
        result = {key: value for key, value in updated.items() if value}
    return result


def power(term, exponent):
    return multiply(*([term] * exponent))


def difference(a, b):
    return add(a, scale(b, -1))


def identities():
    found = []

    def check(name, polynomial):
        assert not polynomial, (name, polynomial)
        found.append(name)

    x, y, z, e, r, q = map(variable, range(6))
    one = constant(1)
    mu = scale(difference(one, q), F(1, 2))
    variance = difference(e, power(mu, 2))
    c_term = add(r, scale(q, -1), constant(F(2, 9)))
    delta = add(q, constant(F(-1, 3)))
    check("energy decomposition", add(r, scale(e, 3), constant(F(-4, 9)),
          scale(c_term, -1), scale(power(delta, 2), F(-3, 4)), scale(variance, -3)))
    check("small moment factorization", difference(add(power(q, 2), scale(q, -1),
          constant(F(2, 9))), multiply(add(q, constant(F(-1, 3))),
          add(q, constant(F(-2, 3))))))
    f = lambda t: difference(power(t, 2), power(t, 3))
    check("one-heavy capped packing", add(f(x), f(constant(F(1, 3))),
          f(add(constant(F(2, 3)), scale(x, -1))), constant(F(-2, 9))))
    c = add(x, y, z)
    qt = add(power(x, 2), power(y, 2), power(z, 2))
    rt = add(power(x, 3), power(y, 3), power(z, 3))
    check("tail moment merge", add(scale(multiply(c, difference(power(c, 2), qt)), F(3, 2)),
          scale(difference(power(c, 3), rt), -1), scale(multiply(x, y, z), -3)))
    a, b = add(x, constant(F(1, 3))), add(y, constant(F(1, 3)))
    c = add(constant(F(1, 3)), scale(x, -1), scale(y, -1))
    q0 = add(power(a, 2), power(b, 2), power(c, 2))
    r0 = add(power(a, 3), power(b, 3), power(c, 3))
    check("two-heavy cubic deficit", add(r0, scale(q0, -1), constant(F(2, 9)),
          scale(multiply(x, y, add(x, y)), 3)))
    check("two-heavy second moment", difference(add(q0, constant(F(-1, 3))),
          scale(add(power(x, 2), multiply(x, y), power(y, 2)), 2)))
    # Variables x,y,z,e,r stand for s,u,d,m_I,mu in this identity.
    check("two-group variance completion", difference(add(
          multiply(add(x, y), x, power(difference(z, r), 2)),
          multiply(add(x, y), y, power(difference(e, r), 2)),
          scale(multiply(x, y, power(difference(e, z), 2)), -1)),
          power(add(multiply(add(x, y), r), scale(multiply(x, z), -1),
          scale(multiply(y, e), -1)), 2)))
    # Variables x,y,z,e,r stand for d,u,delta,B,C_tail.
    s = add(x, z)

    def energy(mark):
        return add(power(mark, 3), scale(multiply(y, power(mark, 2)), 3),
                   scale(multiply(add(power(x, 2), scale(e, 2)), mark), 3), r)

    actual_gap = add(energy(s), scale(power(add(s, x, y), 3), F(-4, 9)),
                     scale(power(z, 3), F(-5, 9)))
    p0 = add(energy(x), scale(power(add(scale(x, 2), y), 3), F(-4, 9)))
    claimed_gap = add(p0, multiply(add(scale(e, 6),
                      scale(multiply(add(x, scale(y, 2)), difference(x, y)), F(2, 3))), z),
                      scale(multiply(add(x, scale(y, 5)), power(z, 2)), F(1, 3)))
    check("marked shift quadratic", difference(actual_gap, claimed_gap))
    assert F(15, 16) - F(5, 9) == F(55, 144)
    return found


def tournament_fixture(weight, mask):
    count = len(weight)
    weight = list(map(F, weight))
    h = sum(weight)
    score = [F(0)] * count
    incoming = [[] for _ in weight]
    for bit, (i, j) in enumerate(combinations(range(count), 2)):
        source, target = (i, j) if mask >> bit & 1 else (j, i)
        score[source] += weight[target]
        incoming[target].append(source)
    q = sum(w * w for w in weight)
    cubic = sum(w**3 for w in weight)
    energy = sum(w * d * d for w, d in zip(weight, score))
    if not h:
        assert joint_lower(h, q, energy) == 0
        return 0, 0, 0
    mu = (h * h - q) / (2 * h)
    variance = energy - h * mu * mu
    total = cubic + 3 * energy
    bound = joint_lower(h, q, variance)
    assert total >= bound, (weight, mask, total, bound)
    equal = total == bound
    if equal:
        support = [i for i, w in enumerate(weight) if w]
        assert len(support) == 3
        assert all(weight[i] == h / 3 and score[i] == h / 3 for i in support)
    incoming_checks = 0
    marked_checks = 0
    for mark, s in enumerate(weight):
        d = score[mark]
        u = h - s - d
        gap = max(s - d, F(0))
        assert total >= 4 * h**3 / 9 + 5 * gap**3 / 9
        marked_checks += 1
        if u >= s and gap > 0:
            mean_incoming = sum(weight[i] * score[i] for i in incoming[mark]) / u
            assert mean_incoming >= s
            lower = s * u * (mean_incoming - d)**2 / (s + u)
            assert variance >= lower >= gap**3 / 2
            assert total >= 4 * h**3 / 9 + 15 * gap**3 / 16
            incoming_checks += 1
    return int(equal), incoming_checks, marked_checks


def run():
    started = time.process_time()
    names = identities()
    count = equality = incoming_checks = marked_checks = 0
    for size in range(1, 6):
        lists = [tuple([1] * size), tuple(range(1, size + 1)),
                 tuple([size + 1] + [1] * (size - 1))]
        if size > 1:
            lists.append(tuple([0] + list(range(1, size))))
        for weights in lists:
            for mask in range(1 << (size * (size - 1) // 2)):
                eq, inc, marks = tournament_fixture(weights, mask)
                equality += eq
                incoming_checks += inc
                marked_checks += marks
                count += 1
    assert joint_lower(0, 0, 0) == 0
    for bad in [(-1, 0, 0), (1, 2, 0), (1, 0, -1), (0, 0, 1)]:
        try:
            joint_lower(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError(("invalid argument accepted", bad))
    source = Path(__file__)
    result = {
        "status": "PASS",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "polynomial_identity_count": len(names),
        "polynomial_identities": names,
        "tournament_fixture_count": count,
        "joint_equality_fixture_count": equality,
        "incoming_branch_fixture_count": incoming_checks,
        "marked_inequality_fixture_count": marked_checks,
        "invalid_argument_checks": 4,
        "scope": "Exact identities and bounded deterministic fixtures; analytic proof is in marked-variance.md",
        "process_cpu_seconds": time.process_time() - started,
        "max_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    destination = source.with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
