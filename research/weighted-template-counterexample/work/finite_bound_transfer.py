"""Transfer reported finite ordinary bounds to uniform weighted templates.

All arithmetic is exact and uses only the Python standard library. This is a
relaxation over edge counts, not an enumeration of realizable templates. The
ordinary bounds for 10 through 13 vertices are literature inputs, not locally
reproduced certificates. Existing unit results supply the full bounds through 9.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from math import comb
from pathlib import Path


SOURCE = "https://arxiv.org/html/0806.4208v1"
LOCAL_FULL_W = {1: 0, 2: 1, 3: 5, 4: 11, 5: 22, 6: 40, 7: 62, 8: 93, 9: 135}


def reported_ordinary_bound(n: int) -> int:
    """Frohmader, Conjecture 1.2; the following text reports proof for n <= 13."""
    k, remainder = divmod(n, 3)
    numerator = (5 * k**3 - 3 * k**2 if remainder == 0 else
                 5 * k**3 + 2 * k**2 - k if remainder == 1 else
                 5 * k**3 + 7 * k**2 + 2 * k)
    assert numerator % 2 == 0
    return numerator // 2


def minimum_star_count(n: int, a: int) -> int:
    q, r = divmod(a, n)
    return n * comb(q, 2) + r * q


def check_star_minimum(n: int) -> int:
    """Independently minimize over bounded integer degree vectors by DP."""
    maximum_a = comb(n, 2)
    infinity = n * comb(n, 2) + 1
    costs = [0] + [infinity] * maximum_a
    for _ in range(n):
        following = [infinity] * (maximum_a + 1)
        for total, value in enumerate(costs):
            if value == infinity:
                continue
            for degree in range(min(n - 1, maximum_a - total) + 1):
                following[total + degree] = min(following[total + degree], value + comb(degree, 2))
        costs = following
    for a, value in enumerate(costs):
        assert value == minimum_star_count(n, a), (n, a, value)
    return len(costs)


def scan(maximum_n: int = 20) -> dict:
    if maximum_n < 10:
        raise ValueError("maximum_n must be at least 10")
    ordinary = {n: reported_ordinary_bound(n) for n in range(3, 14)}
    assert {n: ordinary[n] for n in range(10, 14)} == {10: 75, 11: 102, 12: 136, 13: 174}
    full_w = dict(LOCAL_FULL_W)
    rows = []
    checked_degree_sums = 0
    for n in range(10, maximum_n + 1):
        checked_degree_sums += check_star_minimum(n)
        ordinary_restrictions = [
            {"restriction_size": k,
             "bound": comb(n, k) * bound // comb(n - 3, k - 3)}
            for k, bound in sorted(ordinary.items()) if k < n
        ]
        if n > 13:
            ordinary[n] = min(item["bound"] for item in ordinary_restrictions)
        else:
            # A valid inherited upper bound cannot contradict the reported
            # exact value used as a literature premise.
            assert all(item["bound"] >= ordinary[n] for item in ordinary_restrictions)
        threshold_w = 5 * n**3 // 27 + 1
        possibilities = []
        improving_pairs = []
        for a in range(comb(n, 2) + 1):
            stars = minimum_star_count(n, a)
            t_upper = min(ordinary[n], comb(n, 3) - stars)
            for k, bound in sorted(full_w.items()):
                if k < 3:
                    continue  # The two-label inequality is a <= binom(n, 2).
                # Each repeated edge survives binom(n-2,k-2) restrictions;
                # each distinct edge survives binom(n-3,k-3) restrictions.
                inherited = (comb(n, k) * bound - comb(n - 2, k - 2) * a) // (
                    2 * comb(n - 3, k - 3))
                t_upper = min(t_upper, inherited)
            if t_upper < 0:
                continue
            possibilities.append({"A": a, "T": t_upper, "W": a + 2 * t_upper,
                                  "minimum_star_count": stars})
            first_improving_t = max(0, -(-(threshold_w - a) // 2))
            for t in range(first_improving_t, t_upper + 1):
                improving_pairs.append({"A": a, "T": t, "W": a + 2 * t})
        optimum = max(item["W"] for item in possibilities)
        full_w[n] = optimum
        rows.append({
            "n": n,
            "ordinary_T_bound": ordinary[n],
            "ordinary_bound_basis": "reported finite theorem" if n <= 13 else "restriction averaging",
            "ordinary_averaging_minimizers": [item["restriction_size"] for item in ordinary_restrictions
                                              if item["bound"] == ordinary[n]],
            "full_restriction_sizes_used": list(range(3, n)),
            "full_W_bound": optimum,
            "full_K_bound": 3 * optimum,
            "density_upper_bound": str(Fraction(3 * optimum, n**3)),
            "first_counterexample_W": threshold_w,
            "upper_margin_9K_minus_5n3": 27 * optimum - 5 * n**3,
            "counterexample_excluded": optimum < threshold_w,
            "maximizing_count_pairs": [item for item in possibilities if item["W"] == optimum],
            "counterexample_count_pair_count": len(improving_pairs),
            "first_counterexample_count_pairs": improving_pairs[:5],
            "counterexample_count_pair_list_truncated": len(improving_pairs) > 5,
        })
    result = {
        "method": "exact integer edge-count relaxation; no template existence claim",
        "source": {"url": SOURCE, "location": "Section 1, Conjecture 1.2 and paragraph after Theorem 1.3",
                   "premise": "The displayed ordinary finite bound is verified for n <= 13.",
                   "original_finite_proof_locally_reproduced": False},
        "local_full_W_seed": LOCAL_FULL_W,
        "local_full_seed_reference": "exact-solver-review.md and enumeration.md",
        "reported_ordinary_T_seed": {n: ordinary[n] for n in range(10, 14)},
        "maximum_n": maximum_n,
        "independent_degree_dp_checked_sums": checked_degree_sums,
        "rows": rows,
        "new_uniform_exclusion_sizes": [item["n"] for item in rows if item["counterexample_excluded"]],
        "rational_denominator_exclusion": {"Q_at_most": 10,
                                           "literature_dependent_increment": [10],
                                           "locally_replayed_DRAT_and_elementary_scope": 9},
    }
    if maximum_n >= 11:
        eleven = next(item for item in rows if item["n"] == 11)
        assert eleven["counterexample_count_pair_count"] == 1
        assert eleven["first_counterexample_count_pairs"] == [{"A": 43, "T": 102, "W": 247}]
        assert minimum_star_count(11, 43) == comb(11, 3) - 102 == 63
        result["eleven_label_necessary_branch"] = {
            "A": 43, "T": 102, "W": 247, "K": 741,
            "sorted_outdegrees": [3] + [4] * 10,
            "star_count": 63,
            "every_absent_distinct_triple_is_an_outgoing_two_star": True,
            "realizability": "unresolved; these are necessary conditions only",
        }
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=20)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = scan(args.max_n)
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
