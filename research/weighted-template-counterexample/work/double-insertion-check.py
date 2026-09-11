#!/usr/bin/env python3
"""Bounded exact checks for simultaneous insertions at the cyclic baseline."""

from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
import os
from pathlib import Path
import platform
import resource
import signal
import sys
from time import perf_counter, process_time

import template


MACRO_EDGES = {(0, 0, 1), (1, 1, 2), (0, 2, 2), (0, 1, 2)}


def baseline(macro):
    return {e for e in combinations_with_replacement(range(len(macro)), 3)
            if e[0] != e[2]
            and tuple(sorted(macro[v] for v in e)) in MACRO_EDGES}


def weight(edge, weights):
    a, b, c = edge
    if a < b < c:
        return 6 * weights[a] * weights[b] * weights[c]
    repeated, other = (a, c) if a == b else (b, a)
    return 3 * weights[repeated] ** 2 * weights[other]


def certificate(edges, weights):
    return {"weights": list(weights), "edges": [list(e) for e in sorted(edges)]}


def exact_repair(old, added, weights):
    """Literal multiset clauses plus exact minimum-weight hitting set."""
    old_list = sorted(old)
    index = {e: i for i, e in enumerate(old_list)}
    candidate = old | added
    clauses = set()
    for quad in combinations_with_replacement(range(len(weights)), 4):
        faces = {quad[:j] + quad[j + 1:] for j in range(4)}
        if faces <= candidate:
            available = faces & old
            if not available:
                return None
            clauses.add(tuple(sorted(index[e] for e in available)))
    clauses = sorted(clauses, key=lambda c: (len(c), c))
    clauses = [c for i, c in enumerate(clauses)
               if not any(set(d) <= set(c) for d in clauses[:i])]
    cover = [0] * len(old_list)
    for i, clause in enumerate(clauses):
        for v in clause:
            cover[v] |= 1 << i
    costs = [weight(e, weights) for e in old_list]

    @lru_cache(maxsize=None)
    def solve(uncovered):
        if not uncovered:
            return 0, 0
        first = (uncovered & -uncovered).bit_length() - 1
        best = None
        for v in clauses[first]:
            subtotal, deleted = solve(uncovered & ~cover[v])
            proposal = subtotal + costs[v], deleted | (1 << v)
            if best is None or proposal < best:
                best = proposal
        return best

    loss, deleted_mask = solve((1 << len(clauses)) - 1)
    deleted = {e for i, e in enumerate(old_list) if deleted_mask & (1 << i)}
    repaired = certificate((old | added) - deleted, weights)
    reception = template.inspect(repaired)
    assert reception["valid"]
    return {
        "loss": loss,
        "gain": sum(weight(e, weights) for e in added),
        "delta_K": sum(weight(e, weights) for e in added) - loss,
        "deleted": [list(e) for e in sorted(deleted)],
        "clause_count": len(clauses),
        "hitting_set_states": solve.cache_info().currsize,
        "reception": reception,
    }


def small_pair_exhaustion(r):
    macro = [i // r for i in range(3 * r)]
    weights = [1] * (3 * r)
    old = baseline(macro)
    missing = [e for e in combinations_with_replacement(range(3 * r), 3)
               if e[0] != e[2] and e not in old]
    records, histogram = [], Counter()
    best, best_certificate = None, None
    for pair in combinations(missing, 2):
        item = exact_repair(old, set(pair), weights)
        if item is None:
            histogram["infeasible"] += 1
            records.append({"added": pair, "status": "infeasible"})
            continue
        histogram[str(item["delta_K"])] += 1
        records.append({"added": pair, "status": "optimal", **item})
        if best is None or item["delta_K"] > best:
            best = item["delta_K"]
            deleted = {tuple(e) for e in item["deleted"]}
            best_certificate = certificate((old | set(pair)) - deleted, weights)
    return {
        "r": r, "missing_edge_count": len(missing),
        "pair_count": len(records), "histogram": dict(sorted(histogram.items())),
        "best_delta_K": best, "best_certificate": best_certificate,
        "records": records,
    }


def same_center(macro, weights, internal, reverse, exact=False):
    old = baseline(macro)
    a = 0
    added = {(a, a, b) for b in internal + reverse}
    successor = [b for b, group in enumerate(macro) if group == 1]
    x = weights[a]
    y = sum(weights[b] for b in internal)
    z = sum(weights[b] for b in reverse)
    total = y + z
    bmass = sum(weights[b] for b in successor)
    if x <= 2 * total:
        deleted = {(a, a, b) for b in successor}
        branch = "common"
    else:
        deleted = {tuple(sorted((a, b, c)))
                   for b in internal + reverse for c in successor}
        branch = "spoke"
    deleted |= {tuple(sorted((a, c, c))) for c in reverse}
    deleted |= {tuple(sorted((a, c, d))) for c, d in combinations(reverse, 2)}
    assert deleted <= old and not added & old
    formula = 3 * x * x * total - 3 * x * bmass * min(x, 2 * total) - 3 * x * z * z
    repaired = certificate((old | added) - deleted, weights)
    reception = template.inspect(repaired)
    before = template.score(certificate(old, weights))
    assert reception["valid"] and reception["K"] - before["K"] == formula
    result = {
        "weights": weights, "macro": macro,
        "internal_targets": internal, "reverse_targets": reverse,
        "branch": branch, "x": x, "y": y, "z": z, "B": bmass,
        "added": sorted(added), "deleted": sorted(deleted),
        "delta_K": formula, "reception": reception,
    }
    if exact:
        optimum = exact_repair(old, added, weights)
        assert optimum is not None and optimum["delta_K"] == formula
        result["exact_hitting_set"] = optimum
    if not reverse:
        grouped_weights = [x, y, sum(weights[v] for v, group in enumerate(macro)
                                    if group == 0 and v != a and v not in internal),
                           bmass, sum(weights[v] for v, group in enumerate(macro)
                                      if group == 2)]
        grouped = baseline([0, 0, 0, 1, 2]) | {(0, 0, 1)}
        grouped.remove((0, 0, 3) if branch == "common" else (0, 1, 3))
        compressed = certificate(grouped, grouped_weights)
        compressed_reception = template.inspect(compressed)
        assert compressed_reception["valid"]
        assert compressed_reception["K"] == reception["K"]
        result["five_group_certificate"] = compressed
        result["five_group_reception"] = compressed_reception
    six_weights = [x, y, sum(weights[v] for v, group in enumerate(macro)
                             if group == 0 and v != a and v not in internal),
                   bmass, z, sum(weights[v] for v, group in enumerate(macro)
                                 if group == 2 and v not in reverse)]
    six_edges = baseline([0, 0, 0, 1, 2, 2]) | {(0, 0, 1), (0, 0, 4)}
    six_edges -= ({(0, 0, 3)} if branch == "common" else {(0, 1, 3), (0, 3, 4)})
    six_edges.remove((0, 4, 4))
    six_certificate = certificate(six_edges, six_weights)
    six_reception = template.inspect(six_certificate)
    assert six_reception["valid"] and six_reception["K"] == reception["K"]
    fine_group = [0 if v == a else (1 if v in internal else 2) if group == 0
                  else 3 if group == 1 else (4 if v in reverse else 5)
                  for v, group in enumerate(macro)]
    checked_positions = 0
    final_edges = (old | added) - deleted
    for edge in combinations_with_replacement(range(len(weights)), 3):
        if edge[0] == edge[2]:
            continue
        image = tuple(sorted(fine_group[v] for v in edge))
        assert (edge in final_edges) == (image in six_edges)
        checked_positions += 1
    result["six_group_certificate"] = six_certificate
    result["six_group_reception"] = six_reception
    result["six_group_pullback_positions_checked"] = checked_positions
    return result, repaired


def extra_compression_probes():
    macro = [0, 0, 0, 1, 1, 1, 2, 2, 2]
    examples = [
        (macro, [3, 1, 2, 2, 1, 3, 1, 4, 1], [1, 2], [6, 7, 8]),
        (macro, [2, 1, 3, 2, 1, 3, 1, 4, 1], [], [6]),
        ([0, 1, 2], [1, 1, 1], [], [2]),
    ]
    return [same_center(groups, weights, internal, reverse)[0]
            for groups, weights, internal, reverse in examples]


def refresh_compression(report):
    """Add new compression checks without repeating pair or hitting searches."""
    for key in ("uniform_radius_attainment", "weighted_formula_probe"):
        for record in report[key]:
            updated, _ = same_center(record["macro"], record["weights"],
                                     record["internal_targets"], record["reverse_targets"])
            assert record["delta_K"] == updated["delta_K"]
            assert record["reception"] == updated["reception"]
            record.update({key: value for key, value in updated.items()
                           if key.startswith("six_group_")})
    report["six_group_extra_probe"] = extra_compression_probes()


def run():
    output = {"small_pair_exhaustion": [small_pair_exhaustion(r) for r in (1, 2)]}
    uniform = []
    for r in (2, 3, 10):
        macro, weights = [i // r for i in range(3 * r)], [1] * (3 * r)
        for k in range(1, r + 1):
            internal = list(range(1, min(k, r - 1) + 1))
            reverse = [2 * r] if k == r else []
            record, repaired = same_center(macro, weights, internal, reverse, exact=r <= 3)
            assert record["delta_K"] == (3 * (k - r) if k < r else -3)
            record.update({"r": r, "k": k})
            uniform.append(record)
            if r == 10 and k == 2:
                output["source_scale_best_pair_certificate"] = repaired
    output["uniform_radius_attainment"] = uniform
    probes = []
    macro = [0, 0, 0, 1, 1, 1, 2, 2, 2]
    for weights in ([3, 1, 2, 2, 1, 3, 1, 4, 1],
                    [3, 1, 2, 1, 1, 1, 2, 1, 1]):
        for internal, reverse in (([1], []), ([1, 2], []),
                                  ([], [6]), ([1], [6]), ([1, 2], [6, 7])):
            record, _ = same_center(macro, list(weights), internal, reverse, exact=True)
            probes.append(record)
    output["weighted_formula_probe"] = probes
    output["six_group_extra_probe"] = extra_compression_probes()
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--refresh-compression", action="store_true",
                        help="Update an existing output with only the new compression checks")
    args = parser.parse_args()
    cpu_start, wall_start = process_time(), perf_counter()

    def timeout(_signum, _frame):
        raise TimeoutError("18 process CPU-second guard reached")

    signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, 18)
    previous = json.loads(args.output.read_text()) if args.refresh_compression else None
    attempts = []
    if previous is not None:
        attempts = previous.get("attempts", [])
        if len(attempts) == 1 and "process_cpu_seconds" not in attempts[0]:
            attempts[0].update({key: previous[key] for key in
                               ("source_sha256", "status", "process_cpu_seconds",
                                "wall_seconds", "peak_rss_bytes", "pre_run_load")})
    report = {**(previous or {}),
        "status": "running", "python": sys.version, "platform": platform.platform(),
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "receiver_sha256": sha256(Path(template.__file__).read_bytes()).hexdigest(),
        "resource_limit": {"aggregate_process_cpu_seconds": 20, "rss_megabytes": 200,
                           "guard_cpu_seconds": 18, "workers": 1},
        "pre_run_load": os.getloadavg(),
        "attempts": attempts,
    }
    attempt = {"purpose": "six-group compression extension" if previous is not None
               else "small exact pair check and analytic-witness validation including compression",
               "source_sha256": report["source_sha256"],
               "pre_run_load": report["pre_run_load"]}
    report["attempts"].append(attempt)
    try:
        if previous is not None:
            refresh_compression(report)
        else:
            report.update(run())
        report["status"] = "complete"
    except Exception as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        report["process_cpu_seconds"] = process_time() - cpu_start
        report["wall_seconds"] = perf_counter() - wall_start
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else peak * 1024
        assert report["peak_rss_bytes"] <= 200_000_000
        attempt.update({key: report[key] for key in
                        ("status", "process_cpu_seconds", "wall_seconds", "peak_rss_bytes")})
        report["cumulative_process_cpu_seconds"] = sum(a["process_cpu_seconds"]
                                                       for a in report["attempts"])
        assert report["cumulative_process_cpu_seconds"] <= 20
        args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({key: report[key] for key in
                          ("status", "process_cpu_seconds", "wall_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
