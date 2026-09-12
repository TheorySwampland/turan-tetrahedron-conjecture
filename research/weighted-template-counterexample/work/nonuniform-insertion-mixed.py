#!/usr/bin/env python3
"""Exact mixed-branch repeated-insertion optimization at balanced Q=12."""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import product
import json
import os
from pathlib import Path
import resource
import signal
import sys
from time import perf_counter, process_time

import template


PRODUCER = Path(__file__).with_name("multi-center-check.py")
SPEC = importlib.util.spec_from_file_location("earlier_multi_center", PRODUCER)
OLD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(OLD)
PARTITIONS = ((4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1))
PRIOR_CPU = 0.462581


def cells_for_common(macro, weights, spokes):
    """Orbit cells preserve every fixed spoke arc, including protected opposites."""
    groups = {}
    for a, group in enumerate(macro):
        if a in spokes:
            continue
        signature = tuple(p for p, target in sorted(spokes.items()) if target == a)
        groups.setdefault((group, weights[a], signature), []).append(a)
    return list(groups.values())


def common_profiles(cells):
    for counts in product(*(range(len(cell) + 1) for cell in cells)):
        yield frozenset(a for cell, count in zip(cells, counts) for a in cell[:count])


def mixed_template(old, old_arcs, designated, inserted):
    assert not inserted & old_arcs
    assert not any((b, a) in inserted for a, b in inserted)
    forced = {(b, a) for a, b in inserted if (b, a) in old_arcs}
    removed_arcs = forced | {arc for arc in old_arcs if arc[0] in designated}
    final_arcs = old_arcs - removed_arcs | inserted
    deleted = {OLD.arc_edge(arc) for arc in removed_arcs}
    for triple in (edge for edge in old if len(set(edge)) == 3):
        if any(all((a, b) in final_arcs for b in triple if a != b) for a in triple):
            deleted.add(triple)
    return (old | {OLD.arc_edge(arc) for arc in inserted}) - deleted


def optimize_profile(macro, weights, blocks, spokes, common):
    """Exact for designated common centers and fixed one-target spoke centers."""
    inserted = set(spokes.items())
    for block in blocks:
        centers = sorted((a for a in block if a in common), key=lambda a: (-weights[a], a))
        other = [b for b in block if b not in common]
        for a in centers:
            inserted.update((a, b) for b in other if spokes.get(b) != a)
        inserted.update((a, b) for i, a in enumerate(centers) for b in centers[i + 1:])
    internal = sum(weights[a] ** 2 * weights[b] for a, b in inserted if macro[a] == macro[b])
    value = internal - 4 * (sum(weights[a] ** 2 for a in common) + 2 * sum(weights[a] for a in spokes))
    credit = [weights[b] ** 2 if b in common else 2 * weights[b] if b in spokes else 0
              for b in range(len(weights))]
    for a, b in spokes.items():
        if macro[a] != macro[b]:
            z = weights[b]
            value += weights[a] * (weights[a] * z + credit[b] - z * z)
    subset_count = 0
    for a in sorted(common):
        predecessor = blocks[(macro[a] - 1) % 3]
        best, best_targets = 0, ()
        for mask in range(1 << len(predecessor)):
            targets = tuple(b for i, b in enumerate(predecessor) if mask & (1 << i))
            z = sum(weights[b] for b in targets)
            reward = weights[a] * (weights[a] * z + sum(credit[b] for b in targets) - z * z)
            subset_count += 1
            if reward > best:
                best, best_targets = reward, targets
        value += best
        inserted.update((a, b) for b in best_targets)
    assert {a: [b for c, b in inserted if a == c] for a in spokes} == {
        a: [b] for a, b in spokes.items()}
    return 3 * value, inserted, subset_count


def calibration(report):
    """Small predetermined branches test common activity, opposite arcs and ties."""
    fixtures = [
        ([0, 0, 1, 1, 2, 2], [3, 1, 3, 1, 3, 1], {0: 1}, {1, 2, 4}),
        ([0, 0, 1, 1, 2, 2], [3, 1, 3, 1, 3, 1], {0: 5, 2: 1}, {1, 3, 4, 5}),
        ([0, 1, 2, 2, 2, 2], [4, 4, 1, 1, 1, 1], {0: 2}, {1, 2, 3}),
    ]
    report["calibration"] = []
    for macro, weights, spokes, common in fixtures:
        blocks = [[a for a, group in enumerate(macro) if group == g] for g in range(3)]
        old = OLD.baseline(macro)
        old_arcs = {OLD.edge_arc(e) for e in old if len(set(e)) == 2}
        delta, inserted, subset_count = optimize_profile(macro, weights, blocks, spokes, common)
        final = mixed_template(old, old_arcs, common, inserted)
        inspection = template.inspect(OLD.certificate(final, weights))
        assert inspection["valid"] and inspection["K"] - 960 == delta
        active = {a for a, _ in inserted}
        branch = {a: a in common for a in active}
        star_final, repair = OLD.star_repair(old, inserted, weights, branch)
        star_final -= {OLD.arc_edge(arc) for arc in old_arcs if arc[0] in common}
        assert final == star_final
        report["calibration"].append({"macro": macro, "weights": weights,
                                      "spokes": sorted(spokes.items()), "common": sorted(common),
                                      "actual_active": sorted(active), "delta_K": delta,
                                      "reverse_subsets_evaluated": subset_count,
                                      "certificate": OLD.certificate(final, weights),
                                      "inspection": inspection, "star_repair": repair})


def scan(report):
    started = process_time()
    shapes = [parts for parts in product(PARTITIONS, repeat=3)
              if parts == min(parts, parts[1:] + parts[:1], parts[2:] + parts[:2])]
    counts = Counter()
    records = []
    scope = {"status": "running", "shape_count": len(shapes), "counts": counts,
             "global_maximum_delta_K_including_empty": 0}
    report["q12_scope"] = scope
    report["q12_cases"] = records
    try:
        for shape in shapes:
            macro, weights = [], []
            for group, partition in enumerate(shape):
                macro.extend([group] * len(partition))
                weights.extend(partition)
            blocks = [[a for a, group in enumerate(macro) if group == g] for g in range(3)]
            eligible = {a: [b for b in range(len(weights)) if b != a and weights[b] == 1
                            and macro[b] in (macro[a], (macro[a] - 1) % 3)]
                        for a in range(len(weights)) if weights[a] >= 3}
            eligible = {a: targets for a, targets in eligible.items() if targets}
            case = {"class_weight_partitions": shape, "macro": macro, "weights": weights,
                    "status": "running", "eligible_spoke_targets": eligible,
                    "spoke_maps": [], "counts": Counter()}
            records.append(case)
            counts["shapes_visited"] += 1
            if not eligible:
                case["status"] = "no_strict_spoke_possible_all_common_theorem"
                counts["shapes_without_strict_spoke"] += 1
                continue
            old = OLD.baseline(macro)
            old_arcs = {OLD.edge_arc(e) for e in old if len(set(e)) == 2}
            best, best_item, best_final = None, None, None
            for choices in product(*((None, *targets) for targets in eligible.values())):
                spokes = {a: target for a, target in zip(eligible, choices) if target is not None}
                if not spokes:
                    counts["empty_spoke_maps_all_common_theorem"] += 1
                    case["counts"]["empty_spoke_maps_all_common_theorem"] += 1
                    continue
                cells = cells_for_common(macro, weights, spokes)
                map_record = {"spokes": sorted(spokes.items()), "common_cells": cells,
                              "profiles": [], "counts": Counter(), "status": "running"}
                case["spoke_maps"].append(map_record)
                for counter in (counts, case["counts"]):
                    counter["nonempty_spoke_maps"] += 1
                    counter["raw_common_subsets_before_cell_symmetry"] += 1 << (len(weights) - len(spokes))
                for common in common_profiles(cells):
                    if process_time() - started >= 3:
                        scope["status"] = case["status"] = map_record["status"] = "cpu_censored"
                        return
                    for counter in (counts, case["counts"], map_record["counts"]):
                        counter["common_profiles"] += 1
                    item = {"common": sorted(common)}
                    map_record["profiles"].append(item)
                    if len({weights[a] for a in common | spokes.keys()}) == 1:
                        item["status"] = "equal_center_weight_theorem"
                        for counter in (counts, case["counts"], map_record["counts"]):
                            counter["equal_center_weight_theorem"] += 1
                        continue
                    delta, inserted, subset_count = optimize_profile(macro, weights, blocks, spokes, common)
                    final = mixed_template(old, old_arcs, common, inserted)
                    assert OLD.score(final, weights) - 960 == delta
                    active = {a for a, _ in inserted}
                    item.update({"status": "optimized", "delta_K": delta,
                                 "inserted_arcs": sorted(inserted), "actual_active": sorted(active),
                                 "unused_common_designations": sorted(common - active)})
                    for counter in (counts, case["counts"], map_record["counts"]):
                        counter["optimized_profiles"] += 1
                        counter["reverse_subsets_evaluated"] += subset_count
                        counter["positive" if delta > 0 else "zero" if delta == 0 else "negative"] += 1
                    if best is None or delta > best:
                        best, best_item, best_final = delta, {"spokes": sorted(spokes.items()), **item}, final
                    scope["global_maximum_delta_K_including_empty"] = max(
                        scope["global_maximum_delta_K_including_empty"], delta)
                map_record["status"] = "complete"
            case["status"] = "complete"
            if best_item is not None:
                certificate = OLD.certificate(best_final, weights)
                inspection = template.inspect(certificate)
                assert inspection["valid"]
                case.update({"best_mixed_profile": best_item, "best_certificate": certificate,
                             "best_inspection": inspection})
            peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            if (peak if sys.platform == "darwin" else 1024 * peak) >= 200_000_000:
                scope["status"] = "memory_censored"
                return
        scope["status"] = "complete"
    finally:
        scope["process_cpu_seconds"] = process_time() - started


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    wall_start = perf_counter()
    report = {"status": "running", "attempt": 1, "python": sys.version,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                                    for p in (PRODUCER, Path(template.__file__))},
              "pre_run_load": os.getloadavg(), "prior_route_cpu_seconds": PRIOR_CPU,
              "resource_limit": {"aggregate_cpu_seconds": 10, "scan_cpu_seconds": 3,
                                 "rss_bytes": 200_000_000, "workers": 1},
              "coverage": {"macro_totals": [4, 4, 4], "strict_spoke_weights": [3, 4],
                           "strict_spoke_target_weight": 1,
                           "zero_spoke_case": "continuous all-common theorem",
                           "branch_ties_assigned_common": True,
                           "common_designations_may_be_unused_but_are_deleted_and_charged": True,
                           "spoke_target_maps_not_quotiented": True}}

    def timeout(_signum, _frame):
        raise TimeoutError("nine-second CPU guard reached")

    signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, 9)
    try:
        calibration(report)
        scan(report)
        report["status"] = report["q12_scope"]["status"]
    except BaseException as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        report["total_process_cpu_seconds"] = process_time()
        report["cumulative_route_cpu_seconds"] = PRIOR_CPU + process_time()
        report["wall_seconds_after_import"] = perf_counter() - wall_start
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else 1024 * peak
        args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({k: report[k] for k in
                          ("status", "total_process_cpu_seconds", "cumulative_route_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
