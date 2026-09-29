#!/usr/bin/env python3
"""Bounded exact-integer coordinate search on 32 actual seven-label templates.

The templates represent all 84 members of the accepted old-repeat reduction.
Floating roots propose integer moves; every accepted objective change is exact.
A completed search is a finite diagnostic, never a global density certificate.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations, combinations_with_replacement, product
import json
import math
from pathlib import Path
import random
import resource
import sys
import time


Q = 30030
MINIMUM = 1
SEED = 20260913
RESTARTS = 12
SWEEPS = 12
CPU_LIMIT = 40.0
WALL_LIMIT = 90.0
RSS_LIMIT = 256 * 1024 * 1024


class BudgetStop(Exception):
    pass


def rss_bytes():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(value if sys.platform == "darwin" else value * 1024)


def build_edges(profile, direction):
    """Labels are T0,T1,T2,B0,B1,B2,x; every returned triple is sorted."""
    selected = set()

    def add(*labels):
        selected.add(tuple(sorted(labels)))

    for labels in product(*[(i, i + 3) for i in range(3)]):
        add(*labels)
    for i in range(3):
        nxt, prev = (i + 1) % 3, (i - 1) % 3
        for target in (nxt, nxt + 3):
            add(i, i + 3, target)
        add(i + 3, i + 3, 3 + (i + direction) % 3)
        targets = {
            "F": (nxt, nxt + 3),
            "R": (prev, i + 3),
            "Z": (i + 3, prev + 3),
            "f": (nxt + 3,),
        }[profile[i]]
        for target in targets:
            add(i, i, target)
        add(6, i + 3, i + 3)
        add(6, 6, i)
        for j in range(3):
            add(6, i, j + 3)
    return sorted(selected)


def profiles():
    return [p for p in product(("F", "R", "Z", "f"), repeat=3)
            if p.count("f") <= 1
            and all(not (p[i] == "F" and p[(i + 1) % 3] == "R")
                    for i in range(3))]


def representative(profile):
    return min(profile[i:] + profile[:i] for i in range(3))


def legal(edges):
    chosen = set(edges)
    if any(a == c for a, _, c in chosen):
        return False
    return all(any(quad[:i] + quad[i + 1:] not in chosen for i in range(4))
               for quad in combinations_with_replacement(range(7), 4))


def score(edges, weights):
    return sum((6 if a < b < c else 3) * weights[a] * weights[b] * weights[c]
               for a, b, c in edges)


def integer_weights(raw):
    free = Q - 7 * MINIMUM
    total = sum(raw)
    weights = [MINIMUM + free * value // total for value in raw]
    for i in range(Q - sum(weights)):
        weights[i] += 1
    assert min(weights) >= MINIMUM and sum(weights) == Q
    return weights


def initial_weights(restart, rng):
    if restart == 0:
        raw = [1] * 7
    elif restart == 1:
        raw = [1, 1, 1, 3, 1, 2, 4]
    elif restart == 2:
        raw = [1, 1, 1, 1, 1, 1, 12]
    else:
        raw = [rng.randrange(1, 1001) ** (1 + restart % 3) for _ in range(7)]
    return integer_weights(raw)


def pair_data(edges):
    """Precompute affected monomials, without changing the actual polynomial."""
    return [(i, j, [(6 if a < b < c else 3, (a, b, c))
                    for a, b, c in edges if i in (a, b, c) or j in (a, b, c)])
            for i, j in combinations(range(7), 2)]


def ascend(edges, pairs, initial, guard):
    weights = list(initial)
    current = score(edges, weights)
    improvements = 0
    for sweep in range(SWEEPS):
        changed = False
        for i, j, affected in pairs:
            guard()

            def local(shift):
                total = 0
                for coefficient, labels in affected:
                    value = coefficient
                    for label in labels:
                        value *= weights[label] + (shift if label == i else
                                                   -shift if label == j else 0)
                    total += value
                return total

            y0, yp, ym, y2 = (local(shift) for shift in (0, 1, -1, 2))
            assert (y2 - 3 * yp + 3 * y0 - ym) % 6 == 0
            assert (yp + ym - 2 * y0) % 2 == 0
            assert (yp - ym) % 2 == 0
            a = (y2 - 3 * yp + 3 * y0 - ym) // 6
            b = (yp + ym - 2 * y0) // 2
            c = (yp - ym) // 2 - a
            lower, upper = MINIMUM - weights[i], weights[j] - MINIMUM
            proposals = {lower, 0, upper}
            roots = []
            if a:
                discriminant = 4 * b * b - 12 * a * c
                if discriminant >= 0:
                    root = math.sqrt(discriminant)
                    roots = [(-2 * b + root) / (6 * a), (-2 * b - root) / (6 * a)]
            elif b:
                roots = [-c / (2 * b)]
            for root in roots:
                if lower - 3 <= root <= upper + 3:
                    proposals.update(max(lower, min(upper, n))
                                     for n in range(math.floor(root) - 2,
                                                    math.floor(root) + 4))
            gain = lambda shift: a * shift**3 + b * shift**2 + c * shift
            shift = max(proposals, key=lambda value: (gain(value), -abs(value)))
            delta = gain(shift)
            if delta > 0:
                weights[i] += shift
                weights[j] -= shift
                current += delta
                improvements += 1
                changed = True
                assert score(edges, weights) == current
        if not changed:
            break
    assert sum(weights) == Q and min(weights) >= MINIMUM
    assert score(edges, weights) == current
    return weights, current, sweep + 1, improvements


def run():
    cpu_start, wall_start = time.process_time(), time.monotonic()
    resource.setrlimit(resource.RLIMIT_CPU, (45, 46))

    def guard():
        if (time.process_time() - cpu_start >= CPU_LIMIT
                or time.monotonic() - wall_start >= WALL_LIMIT
                or rss_bytes() > RSS_LIMIT):
            raise BudgetStop

    all_profiles = profiles()
    reps = sorted({representative(p) for p in all_profiles})
    assert len(all_profiles) == 42 and len(reps) == 16
    all_templates = [build_edges(p, d) for p in all_profiles for d in (-1, 1)]
    assert len({tuple(edges) for edges in all_templates}) == 84
    assert all(legal(edges) for edges in all_templates)
    known_edges = build_edges(("Z", "Z", "F"), -1)
    known_weights = [1, 1, 1, 3, 1, 2, 4]
    assert score(known_edges, known_weights) == 1104
    illegal_edges = known_edges + [(0, 0, 6)]
    assert not legal(illegal_edges)
    equality = [0, 0, 0, Q // 3, Q // 3, Q // 3, 0]
    equality_k = score(known_edges, equality)
    assert all(9 * score(edges, equality) == 5 * Q**3 for edges in all_templates)
    controls = {
        "template_count": 84,
        "representative_count": 32,
        "fixed_orbit_count": 6,
        "nontrivial_orbit_count": 26,
        "literal_multisets_per_template": 210,
        "negative_control_rejected": True,
        "known_control": {"K": 1104, "Q": 13, "margin": -1049},
        "equality_control": {"K": equality_k, "Q": Q, "margin": 0},
    }
    records, all_pairs = [], []
    for profile in reps:
        for direction in (-1, 1):
            edges = build_edges(profile, direction)
            weights = integer_weights([1] * 7)
            k = score(edges, weights)
            records.append({"profile": list(profile), "bottom_direction": direction,
                            "edges": [list(edge) for edge in edges], "weights": weights,
                            "K": k, "Q": Q, "margin": 9 * k - 5 * Q**3,
                            "starts_completed": 0, "sweeps_completed": 0,
                            "coordinate_improvements": 0})
            all_pairs.append(pair_data(edges))
    rng = random.Random(SEED)
    status = "COMPLETE"
    try:
        for restart in range(RESTARTS):
            for record, pairs in zip(records, all_pairs):
                guard()
                edges = [tuple(edge) for edge in record["edges"]]
                start = initial_weights(restart, rng)
                weights, k, sweeps, improvements = ascend(edges, pairs, start, guard)
                record["starts_completed"] += 1
                record["sweeps_completed"] += sweeps
                record["coordinate_improvements"] += improvements
                if k > record["K"]:
                    record.update(weights=weights, K=k, margin=9 * k - 5 * Q**3)
                if record["margin"] > 0:
                    status = "POSITIVE_CANDIDATE"
                    raise StopIteration
            print(json.dumps({"restart_completed": restart + 1,
                              "best_margin": max(r["margin"] for r in records),
                              "cpu_seconds": time.process_time() - cpu_start}), flush=True)
    except BudgetStop:
        status = "BUDGET_STOP"
    except StopIteration:
        pass
    for record in records:
        assert legal([tuple(e) for e in record["edges"]])
        assert score(record["edges"], record["weights"]) == record["K"]
        assert record["margin"] == 9 * record["K"] - 5 * Q**3
    return {
        "schema": "exceptional-repeat-pilot-v1", "status": status,
        "Q": Q, "minimum_weight": MINIMUM, "seed": SEED,
        "restarts_requested": RESTARTS, "sweeps_per_restart": SWEEPS,
        "controls": controls, "records": records,
        "best_margin": max(r["margin"] for r in records),
        "positive_candidate_found": any(r["margin"] > 0 for r in records),
        "elapsed_cpu_seconds": time.process_time() - cpu_start,
        "elapsed_wall_seconds": time.monotonic() - wall_start,
        "max_rss_bytes": rss_bytes(), "python_version": sys.version,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "method": "12 seeded starts per cyclic representative; at most 12 sweeps of exact-integer pair-coordinate ascent; floating roots only propose moves",
        "scope": "Finite diagnostic on Q=30030 with all weights at least one; no global optimum, unrestricted-weight exclusion, or counterexample without independent literal audit",
        "guard": {"cpu_seconds": CPU_LIMIT, "wall_seconds": WALL_LIMIT,
                  "rss_bytes": RSS_LIMIT, "hard_cpu_seconds": 46},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output already exists; preserve the earlier run")
    result = run()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in
                      ("status", "best_margin", "positive_candidate_found",
                       "elapsed_cpu_seconds", "elapsed_wall_seconds", "max_rss_bytes")}))


if __name__ == "__main__":
    main()
