"""Conditional finite-bound update and explicit degree/defect branches.

Assumes the new eleven-label saturated-branch certificate establishes W11 <=246.
This script does not check that certificate or run a solver. The historical
finite_bound_transfer.py is reused for its exact source formula and star bound.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from math import comb
from pathlib import Path

from finite_bound_transfer import LOCAL_FULL_W, minimum_star_count, reported_ordinary_bound


def count_relaxation(eleven_bound: int, maximum_n: int = 20) -> list[dict]:
    ordinary = {n: reported_ordinary_bound(n) for n in range(3, 14)}
    full = {**LOCAL_FULL_W, 10: 185, 11: eleven_bound}
    rows = []
    for n in range(12, maximum_n + 1):
        if n > 13:
            ordinary[n] = min(comb(n, k) * b // comb(n - 3, k - 3)
                              for k, b in ordinary.items() if k < n)
        target = 5 * n**3 // 27 + 1
        best = -1
        improving = []
        for a in range(comb(n, 2) + 1):
            t_upper = min(ordinary[n], comb(n, 3) - minimum_star_count(n, a))
            for k, bound in full.items():
                if k >= 3:
                    t_upper = min(t_upper, (comb(n, k) * bound - comb(n - 2, k - 2) * a)
                                  // (2 * comb(n - 3, k - 3)))
            if t_upper < 0:
                continue
            best = max(best, a + 2 * t_upper)
            for t in range(max(0, -(-(target - a) // 2)), t_upper + 1):
                improving.append({"A": a, "T": t, "W": a + 2 * t})
        full[n] = best
        rows.append({"n": n, "ordinary_T_bound": ordinary[n], "full_W_bound": best,
                     "full_K_bound": 3 * best, "first_counterexample_W": target,
                     "counterexample_excluded": best < target,
                     "counterexample_count_pair_count": len(improving),
                     "counterexample_count_pairs": improving if n <= 13 else None})
    return rows


def degree_profiles(n: int, total_a: int, star_limit: int) -> list[list[int]]:
    profiles = []

    def visit(prefix: list[int], left: int, total: int, stars: int, lower: int) -> None:
        if not left:
            if total == 0 and stars <= star_limit:
                profiles.append(prefix)
            return
        if total < left * lower or total > left * (n - 1):
            return
        q, r = divmod(total, left)
        if stars + left * comb(q, 2) + r * q > star_limit:
            return
        for degree in range(lower, min(n - 1, total // left) + 1):
            visit(prefix + [degree], left - 1, total - degree,
                  stars + comb(degree, 2), degree)

    visit([], n, total_a, 0, 0)
    return sorted(profiles, key=lambda ds: (star_limit - sum(comb(d, 2) for d in ds), ds))


def vertex_filter(degrees: list[int], t: int, ordinary_prior: int, full_prior: int) -> dict:
    n, a = len(degrees), sum(degrees)
    stars = sum(comb(d, 2) for d in degrees)
    delta = comb(n, 3) - t - stars
    ordinary_cap = comb(n - 1, 2) - t + ordinary_prior
    full_cap = 2 * comb(n - 1, 2) - a - 2 * t + full_prior
    capacity = {0: 0}
    for vertex, degree in enumerate(degrees):
        candidates = sorted(d - 1 for i, d in enumerate(degrees) if i != vertex and d > 0)
        options = []
        incoming_contribution = 0
        for incoming in range(min(n - 1 - degree, len(candidates)) + 1):
            if incoming:
                incoming_contribution += candidates[incoming - 1]
            h_min = comb(degree, 2) + incoming_contribution
            extra_capacity = min(delta, ordinary_cap - h_min,
                                 (full_cap + degree + incoming) // 2 - h_min)
            if extra_capacity >= 0:
                options.append((incoming, extra_capacity))
        following = {}
        for total_incoming, value in capacity.items():
            for incoming, extra_capacity in options:
                if total_incoming + incoming <= a:
                    following[total_incoming + incoming] = max(
                        following.get(total_incoming + incoming, -1), value + extra_capacity)
        capacity = following
    maximum_extra_incidence = capacity.get(a, -1)
    return {"ordinary_vertex_cap": ordinary_cap, "full_vertex_cap": full_cap,
            "maximum_extra_incidence_capacity": maximum_extra_incidence,
            "required_extra_incidence": 3 * delta,
            "survives": maximum_extra_incidence >= 3 * delta}


def branch_family(n: int, a: int, t: int, ordinary_prior: int, full_prior: int) -> dict:
    profiles = []
    for i, degrees in enumerate(degree_profiles(n, a, comb(n, 3) - t), 1):
        stars = sum(comb(d, 2) for d in degrees)
        delta = comb(n, 3) - t - stars
        checked = vertex_filter(degrees, t, ordinary_prior, full_prior)
        profiles.append({"id": f"n{n}-a{a}-t{t}-p{i:02d}", "n": n,
                         "A": a, "T": t, "W": a + 2 * t, "K": 3 * (a + 2 * t),
                         "outdegrees": degrees,
                         "degree_multiplicity": dict(sorted(Counter(degrees).items())),
                         "star_count": stars, "extra_missing_triples": delta,
                         "vertex_filter": checked,
                         "ready_for_solver": checked["survives"]})
    survivors = [p for p in profiles if p["ready_for_solver"]]
    return {"n": n, "A": a, "T": t, "W": a + 2 * t,
            "ordinary_previous_bound": ordinary_prior, "full_previous_W_bound": full_prior,
            "profile_count_before_filter": len(profiles), "profile_count_after_filter": len(survivors),
            "surviving_defect_histogram": dict(sorted(Counter(p["extra_missing_triples"] for p in survivors).items())),
            "profiles": profiles}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rows = count_relaxation(246)
    families = [branch_family(11, a, t, 75, 185)
                for a, t in [(42, 102), (43, 101), (41, 102)]]
    families.extend(branch_family(12, a, t, 102, 246)
                    for a, t in [(49, 136), (50, 136), (51, 135)])
    families.extend(branch_family(13, a, t, 136, 322)
                    for a, t in [(59, 174), (60, 174)])
    assert rows[0]["counterexample_count_pairs"] == [
        {"A": 49, "T": 136, "W": 321}, {"A": 50, "T": 136, "W": 322},
        {"A": 51, "T": 135, "W": 321}]
    assert [(f["profile_count_before_filter"], f["profile_count_after_filter"]) for f in families] == [
        (8, 8), (2, 2), (31, 30), (50, 50), (14, 13), (3, 3), (41, 40), (6, 6)]
    result = {
        "method": "exact integer relaxation and sorted degree-profile enumeration; no native solver",
        "conditional_input": {"full_uniform_eleven_W_at_most": 246,
                              "certificate": "eleven-label/eleven-sym.json",
                              "certificate_review_required": True,
                              "certificate_replayed_by_this_script": False},
        "ordinary_bound_source": "finite-bound-transfer.md",
        "current_bound_rows": rows,
        "degree_branch_family": families,
        "eleven_solver_priority": ["n11-a42-t102", "n11-a43-t101", "n11-a41-t102"],
        "conditional_stronger_scenario": {
            "if_eleven_W_at_most_245": count_relaxation(245),
            "if_eleven_W_at_most_244": count_relaxation(244),
            "these_stronger_inputs_are_not_established_by_this_scan": True},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
