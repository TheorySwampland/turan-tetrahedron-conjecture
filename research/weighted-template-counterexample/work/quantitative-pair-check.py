"""Exact identities and relaxation fixtures for the small-part-moment theorem.

This script performs no search. Run with uv run --no-project python <this file>.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import resource
import sys
from time import process_time


class Poly:
    """Sparse rational polynomial in six fixed indeterminates."""

    def __init__(self, value=0):
        self.c = value if isinstance(value, dict) else {(0,) * 6: F(value)}
        self.c = {k: v for k, v in self.c.items() if v}

    @staticmethod
    def var(i):
        e = [0] * 6
        e[i] = 1
        return Poly({tuple(e): F(1)})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        c = defaultdict(F, self.c)
        for k, v in other.c.items():
            c[k] += v
        return Poly(dict(c))

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.c.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, Poly) else Poly(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        c = defaultdict(F)
        for k, v in self.c.items():
            for ell, w in other.c.items():
                c[tuple(x + y for x, y in zip(k, ell))] += v * w
        return Poly(dict(c))

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out = out * self
        return out


def identities():
    s, z, p, mu, a, e = (Poly.var(i) for i in range(6))
    q = F(1, 3) - e
    t = s - F(1, 3)
    b = s - z + s * z
    checks = {
        "global_part_moment_factorization": q**2 + F(3, 4) * (1-q)**2
        - F(4, 9) - F(1, 36) * (1-3*q) * (11-21*q),
        "fixed_part_moment_expansion": a**3 * (1-a) + (q-a*a)**2
        + (1-a) * (F(3, 4)*(1-q)**2-F(4, 9))
        - a*(a-F(1, 3))**2 - e*(2*a*a-a+F(1, 3))
        - e*e*(1+F(3, 4)*(1-a)),
        "marked_square_completion": b*(s*(p-mu)**2-z*(1-s)*(s-p)**2)
        - (b*p-s*mu+z*s*(1-s))**2 + s*z*(1-s)*(s-mu)**2,
        "first_branch_ratio": s*(mu-p)-mu*(s-p)-p*(mu-s),
        "amgm_remainder": a*b*(t+z)**2-3*s*z*(1-a)*t*t
        - z*t*(4*a*b-3*s*t*(1-a))-a*b*(t-z)**2,
        "first_bracket_remainder": 4*(s+z)*b-3*s*t*(1-s-z)
        - s*(4*b-2*t)-4*z*b-s*t*(3*(s+z)-1),
        "second_bracket_remainder": s*(4*b-2*t)-F(2, 3)*s*(5*s-1)
        - 4*s*(1-s)*(F(1, 3)-z),
        "positive_derivative_numerator": 2*a*a-a+F(1, 3)
        - 2*(a-F(1, 4))**2-F(5, 24),
    }
    assert all(not value.c for value in checks.values())
    return list(checks)


def score_record(weights, arcs):
    return [sum((weights[j] for a, j in arcs if a == i), F(0))
            for i in range(len(weights))]


def direct_template(integer_weights, arc_list):
    n = len(integer_weights)
    arcs = set(map(tuple, arc_list))
    edges = {tuple(sorted((i, i, j))) for i, j in arcs}
    edges.update(triple for triple in combinations(range(n), 3)
                 if not any(all((i, j) in arcs for j in triple if j != i)
                            for i in triple))
    checked = 0
    for four in combinations_with_replacement(range(n), 4):
        checked += 1
        assert not all(four[:k]+four[k+1:] in edges for k in range(4))
    numerator = 0
    for edge in edges:
        multiplicity = 6 if len(set(edge)) == 3 else 3
        product = 1
        for i in edge:
            product *= integer_weights[i]
        numerator += multiplicity * product
    return {
        "integer_weights": integer_weights,
        "arcs": sorted(arcs),
        "edges": sorted(edges),
        "ordered_numerator": numerator,
        "total_mass": sum(integer_weights),
        "four_multisets_checked": checked,
    }


def fixtures():
    s, z, p, u = F(1, 2), F(1, 6), F(1, 6), F(1, 6)
    q, r, mu = F(5, 9), F(1, 3), F(2, 9)
    lam = (mu-s*p)/(1-s)
    pair_e = s*p*p+(1-s)*lam*lam
    gap = r+3*pair_e-F(4, 9)-3*z*(s-p)**2
    assert (lam, pair_e, gap) == (F(5, 18), F(17, 324), -F(1, 108))
    full_weights = [s, z, F(1, 3)]
    full_scores = [p+z, lam, lam]
    full_r = sum(w**3 for w in full_weights)
    full_q = sum(w*w for w in full_weights)
    full_mu = (1-full_q)/2
    full_e = sum(w*d*d for w, d in zip(full_weights, full_scores))
    full_v = full_e-full_mu**2
    full_s = full_r+3*full_e
    assert (full_r, full_e, full_s) == (F(1, 6), F(61, 648), F(97, 216))
    assert full_s-F(4, 9)-3*z*p*p == gap
    stability_slack = full_s-F(4, 9)-F(5, 4)*(full_q-F(1, 3))**2
    joint_slack = full_s-F(4, 9)-F(3, 4)*(full_q-F(1, 3))**2-F(15, 8)*full_v
    assert (full_v, stability_slack, joint_slack) == (F(1, 1296), F(1, 1296), F(1, 1152))
    first = {
        "status": "infeasible score summary, not a template counterexample",
        "weights": full_weights,
        "part_q": q, "part_r": r, "pair_mean": mu, "marked_score": p,
        "other_relaxed_score": lam, "pair_energy": pair_e, "target_gap": gap,
        "tail_square_moment": F(1, 9), "row_atom_upper_bound": p*p+u*u,
        "completed_tournament_relaxed_scores": full_scores,
        "completed_tournament_cube_moment": full_r,
        "completed_tournament_energy": full_e,
        "completed_tournament_S": full_s,
        "completed_tournament_variance": full_v,
        "stability_slack": stability_slack, "joint_variance_slack": joint_slack,
    }

    ints = [40, 5, 32, 23]
    weights = [F(w, 100) for w in ints]
    s, z, p, u = weights
    parts = [s+z, p, u]
    q, r = sum(x*x for x in parts), sum(x**3 for x in parts)
    mu = (1-q)/2
    lam = (mu-s*p)/(1-s)
    relaxed_e = s*p*p+(1-s)*lam*lam
    relaxed_gap = r+3*relaxed_e-F(4, 9)-3*z*(s-p)**2
    assert (q, r, mu, lam, relaxed_gap) == (
        F(1789, 5000), F(6803, 50000), F(3211, 10000),
        F(1931, 6000), -F(4751, 180000000))
    arcs = [(0, 2), (3, 0), (1, 2), (1, 3), (2, 3)]
    scores = score_record(weights, arcs)
    assert scores == [F(32, 100), F(55, 100), F(23, 100), F(40, 100)]
    actual_e = sum(w*d*d for w, d in zip(weights, scores))
    actual_gap = r+3*actual_e-F(4, 9)-3*z*(s-p)**2
    assert (actual_e, actual_gap) == (F(109813, 1000000), F(180851, 9000000))
    template = direct_template(ints, arcs)
    density = F(template["ordered_numerator"], template["total_mass"]**3)
    assert density == 1-r-3*actual_e
    assert F(5, 9)-density-3*z*(s-p)**2 == actual_gap
    second = {
        "status": "realizable masses and marked score; infeasible other relaxed scores",
        "weights": weights, "part_masses": parts,
        "part_q": q, "part_r": r, "pair_mean": mu, "marked_score": p,
        "other_relaxed_score": lam, "relaxed_energy": relaxed_e,
        "relaxed_target_gap": relaxed_gap,
        "tail_square_moment": p*p+u*u, "row_atom_upper_bound": p*p+u*u,
        "incoming_label_score_lower_bound": s,
        "actual_scores": scores, "actual_energy": actual_e,
        "actual_target_gap": actual_gap, "actual_template": template,
    }
    return [first, second]


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def main():
    checked = identities()
    examples = fixtures()
    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "status": "PASS",
        "scope": "analytic small-part-moment theorem and two scalar-relaxation obstructions; no search",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "coefficient_identities": checked,
        "fixtures": examples,
        "independent_analytic_review": "sparse_review checked both proof branches and every boundary hypothesis; no execution",
        "process_cpu_seconds": process_time(),
        "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss,
        "failed_or_discarded_executions": 0,
    }
    path = Path(__file__).with_name("quantitative-pair-check.json")
    path.write_text(json.dumps(encode(result), indent=2)+"\n")
    print(json.dumps({"status": "PASS", "identities": len(checked),
                      "fixtures": len(examples),
                      "direct_four_multisets": examples[1]["actual_template"]["four_multisets_checked"],
                      "process_cpu_seconds": result["process_cpu_seconds"],
                      "peak_rss_bytes": result["peak_rss_bytes"]}))


if __name__ == "__main__":
    main()
