#!/usr/bin/env python3
"""Exact algebra and deterministic fixtures for the marked tournament theorem.

The finite fixtures check an implementation, not the arbitrary-support theorem.
No numerical optimization or tournament search is performed.
"""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path
import platform
import resource
import sys
import time
from fractions import Fraction as F

HERE = Path(__file__).resolve().parent


class Poly:
    """Small exact polynomial ring in five indeterminates."""

    def __init__(self, value=0):
        self.terms = value if isinstance(value, dict) else ({(0,) * 5: F(value)} if value else {})

    @classmethod
    def variable(cls, index):
        exponents = [0] * 5
        exponents[index] = 1
        return cls({tuple(exponents): F(1)})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        terms = dict(self.terms)
        for monomial, value in other.terms.items():
            terms[monomial] = terms.get(monomial, F(0)) + value
            if not terms[monomial]:
                del terms[monomial]
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other) if not isinstance(other, Poly) else self + -other

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        terms = {}
        for first, a in self.terms.items():
            for second, b in other.terms.items():
                monomial = tuple(x + y for x, y in zip(first, second))
                terms[monomial] = terms.get(monomial, F(0)) + a * b
        return Poly({key: value for key, value in terms.items() if value})

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        answer = Poly(1)
        for _ in range(exponent):
            answer = answer * self
        return answer


def algebra_checks():
    d, u, j, delta, constant = [Poly.variable(i) for i in range(5)]

    def energy(t):
        return t**3 + 3 * u * t**2 + 3 * (d**2 + 2 * j) * t + constant

    p0 = energy(d) - F(4, 9) * (u + 2 * d)**3
    left = energy(d + delta) - F(4, 9) * (u + 2 * d + delta)**3 - F(5, 9) * delta**3
    right = p0 + (6 * j + F(2, 3) * (d + 2 * u) * (d - u)) * delta + F(1, 3) * (d + 5 * u) * delta**2
    identities = {"marked_weight_shift": left - right}
    epsilon = u - d
    identities["negative_linear_branch_basepoint"] = (
        F(2, 3) * (d + 2 * u) * (d - u)
        + F(1, 3) * (d + 5 * u) * epsilon
        - F(1, 3) * epsilon**2
    )
    s, u, d, mean_incoming, mu = [Poly.variable(i) for i in range(5)]
    identities["two_group_variance"] = (
        (s + u) * (s * (d - mu)**2 + u * (mean_incoming - mu)**2)
        - s * u * (mean_incoming - d)**2
        - (s * (d - mu) + u * (mean_incoming - mu))**2
    )
    q, r, variance, _, _ = [Poly.variable(i) for i in range(5)]
    identities["normalized_energy_decomposition"] = (
        r + 3 * (variance + F(1, 4) * (1 - q)**2) - F(4, 9)
        - (r - q + F(2, 9) + 3 * variance + F(3, 4) * (q - F(1, 3))**2)
    )
    for name, polynomial in identities.items():
        assert not polynomial.terms, (name, polynomial.terms)
    return list(identities)


def scores(weights, arcs):
    return [sum(weights[j] for j in targets) for targets in arcs]


def energy(weights, arcs):
    outgoing = scores(weights, arcs)
    return sum(w**3 for w in weights) + 3 * sum(w * d**2 for w, d in zip(weights, outgoing))


def profiles(n):
    answer = {(1,) * n, tuple(range(1, n + 1)), tuple(range(n, 0, -1)), (0,) * n}
    for index in range(n):
        answer.add(tuple(1 if i == index else 0 for i in range(n)))
        answer.add(tuple(0 if i == index else 1 for i in range(n)))
        answer.add(tuple(0 if i == index else i + 1 for i in range(n)))
    return sorted(answer)


def expected_equality(weights, outgoing, mark):
    positive = [i for i, weight in enumerate(weights) if weight > 0]
    if not positive:
        return True
    if len(positive) == 1:
        return positive[0] == mark
    return (
        len(positive) == 3
        and len({weights[i] for i in positive}) == 1
        and all(outgoing[i] == weights[i] for i in positive)
    )


def fixture_checks():
    counts = {
        "orientations": 0,
        "weighted_tournaments": 0,
        "marked_fixtures": 0,
        "positive_deficit": 0,
        "incoming_branch": 0,
        "shift_branch": 0,
        "shift_nonnegative_linear": 0,
        "shift_negative_linear": 0,
        "zero_mark": 0,
        "zero_total": 0,
        "equality": 0,
        "equality_balanced_cycle": 0,
        "equality_marked_singleton": 0,
        "equality_zero_total": 0,
        "zero_mark_balanced_cycle": 0,
    }
    per_support = {}
    for n in range(1, 6):
        pairs = list(itertools.combinations(range(n), 2))
        nprofiles = profiles(n)
        per_support[str(n)] = {
            "orientations": 1 << len(pairs),
            "weight_profiles": len(nprofiles),
            "marked_fixtures": (1 << len(pairs)) * len(nprofiles) * n,
        }
        for mask in range(1 << len(pairs)):
            arcs = [[] for _ in range(n)]
            for bit, (i, j) in enumerate(pairs):
                source, target = (i, j) if mask >> bit & 1 else (j, i)
                arcs[source].append(target)
            counts["orientations"] += 1
            for weights in nprofiles:
                counts["weighted_tournaments"] += 1
                outgoing = scores(weights, arcs)
                total = sum(weights)
                q = sum(w * w for w in weights)
                r = sum(w**3 for w in weights)
                e = sum(w * d * d for w, d in zip(weights, outgoing))
                full_energy = r + 3 * e
                assert 2 * sum(w * d for w, d in zip(weights, outgoing)) == total**2 - q
                assert 9 * full_energy >= 4 * total**3
                if total:
                    variance_numerator = 4 * total * e - (total**2 - q)**2
                    assert variance_numerator >= 0
                    # Multiply S - 4N^3/9 >= (15/8)V by 288N.
                    assert 288 * total * full_energy - 128 * total**4 >= 135 * variance_numerator
                for mark in range(n):
                    counts["marked_fixtures"] += 1
                    s = weights[mark]
                    d = outgoing[mark]
                    u = total - s - d
                    delta = s - d
                    gap = 9 * full_energy - 4 * total**3 - 5 * max(delta, 0)**3
                    assert gap >= 0, (n, mask, weights, mark, gap)
                    assert (gap == 0) == expected_equality(weights, outgoing, mark), (n, mask, weights, mark, gap)
                    if s == 0:
                        counts["zero_mark"] += 1
                    if total == 0:
                        counts["zero_total"] += 1
                    if gap == 0:
                        counts["equality"] += 1
                        positive_count = sum(w > 0 for w in weights)
                        if positive_count == 0:
                            counts["equality_zero_total"] += 1
                        elif positive_count == 1:
                            counts["equality_marked_singleton"] += 1
                        else:
                            counts["equality_balanced_cycle"] += 1
                            if s == 0:
                                counts["zero_mark_balanced_cycle"] += 1

                    incoming = [i for i in range(n) if mark in arcs[i]]
                    assert sum(weights[i] for i in incoming) == u
                    j = sum(weights[i] * (outgoing[i] - s) for i in incoming)
                    assert j >= 0
                    tail_weights = tuple(0 if i == mark else w for i, w in enumerate(weights))
                    constant = energy(tail_weights, arcs)
                    assert full_energy == s**3 + 3 * u * s**2 + 3 * (d**2 + 2 * j) * s + constant
                    reference = tuple(d if i == mark else w for i, w in enumerate(weights))
                    p9 = 9 * energy(reference, arcs) - 4 * (u + 2 * d)**3
                    assert p9 >= 0
                    assert 9 * full_energy - 4 * total**3 - 5 * delta**3 == (
                        p9 + (54 * j + 6 * (d + 2 * u) * (d - u)) * delta + 3 * (d + 5 * u) * delta**2
                    )
                    if delta <= 0:
                        continue
                    counts["positive_deficit"] += 1
                    if u >= s:
                        counts["incoming_branch"] += 1
                        assert total > 0
                        assert variance_numerator >= 2 * total * delta**3
                        assert gap > 0
                    else:
                        counts["shift_branch"] += 1
                        if d >= u:
                            counts["shift_nonnegative_linear"] += 1
                        else:
                            counts["shift_negative_linear"] += 1
                            assert delta >= u - d > 0
                            assert gap > 0
    assert counts["positive_deficit"] == counts["incoming_branch"] + counts["shift_branch"]
    assert counts["shift_branch"] == counts["shift_nonnegative_linear"] + counts["shift_negative_linear"]
    return counts, per_support


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    started = time.process_time()
    identities = algebra_checks()
    counts, support = fixture_checks()
    cpu = time.process_time() - started
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_mib = peak / (1024**2 if sys.platform == "darwin" else 1024)
    dependencies = ["structure.md", "marked-variance.md"]
    result = {
        "status": "PASS",
        "scope": "Exact polynomial identities and deterministic implementation fixtures; the universal theorem is analytic.",
        "identities": identities,
        "fixture_counts": counts,
        "support_profiles": support,
        "resource": {
            "cpu_seconds_before_json_export": round(cpu, 6),
            "peak_rss_mib_before_json_export": round(peak_mib, 6),
            "python": platform.python_version(),
            "cpu_limit_seconds": 20,
            "memory_limit_mib": 250,
        },
        "sha256": {Path(__file__).name: sha256(Path(__file__)), **{name: sha256(HERE / name) for name in dependencies}},
    }
    assert cpu < 20 and peak_mib < 250
    destination = HERE / "marked-tournament-result.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
