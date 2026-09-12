#!/usr/bin/env python3
"""Exact weighted insertion certificates and the balanced Q=12 common-repair test."""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import importlib.util
from itertools import combinations, combinations_with_replacement, product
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


def actual_active(inserted):
    return {a for a, _ in inserted}


def common_template(macro, weights, designated, inserted):
    """Delete all forward arcs at designated centers, including unused ones."""
    old = OLD.baseline(macro)
    old_arcs = {OLD.edge_arc(e) for e in old if len(set(e)) == 2}
    assert not any((b, a) in inserted for a, b in inserted)
    forced = {(b, a) for a, b in inserted if (b, a) in old_arcs}
    deleted_arcs = forced | {arc for arc in old_arcs if arc[0] in designated}
    deleted = {OLD.arc_edge(arc) for arc in deleted_arcs}
    final_arcs = old_arcs - deleted_arcs | inserted
    for triple in (e for e in old if len(set(e)) == 3):
        if any(all((a, b) in final_arcs for b in triple if b != a) for a in triple):
            deleted.add(triple)
    final = old | {OLD.arc_edge(arc) for arc in inserted}
    final -= deleted
    return final


def active_profiles(weights, labels):
    groups = {}
    for a in labels:
        groups.setdefault(weights[a], []).append(a)
    blocks = list(groups.values())
    for counts in product(*(range(len(block) + 1) for block in blocks)):
        yield frozenset(a for block, count in zip(blocks, counts) for a in block[:count])


def optimum_designated_profile(macro, weights, designated):
    inserted = set()
    internal_gain = 0
    class_labels = [[a for a, g in enumerate(macro) if g == group] for group in range(3)]
    for group in class_labels:
        active = sorted((a for a in group if a in designated), key=lambda a: (-weights[a], a))
        passive = [a for a in group if a not in designated]
        for a in active:
            inserted.update((a, b) for b in passive)
        inserted.update((a, b) for i, a in enumerate(active) for b in active[i + 1:])
    internal_gain = sum(weights[a] ** 2 * weights[b] for a, b in inserted)
    constant = internal_gain - sum(weights[a] ** 2 * sum(weights[b] for b in class_labels[(macro[a] + 1) % 3])
                                   for a in designated)
    reverse_value = 0
    subset_count = 0
    for a in sorted(designated):
        predecessor = class_labels[(macro[a] - 1) % 3]
        best, targets = 0, []
        for mask in range(1 << len(predecessor)):
            chosen = [b for i, b in enumerate(predecessor) if mask & (1 << i)]
            mass = sum(weights[b] for b in chosen)
            active_square = sum(weights[b] ** 2 for b in chosen if b in designated)
            value = weights[a] * (weights[a] * mass + active_square - mass * mass)
            subset_count += 1
            if value > best:
                best, targets = value, chosen
        reverse_value += best
        inserted.update((a, b) for b in targets)
    return 3 * (constant + reverse_value), inserted, subset_count


def dominance_record(macro, weights, inserted):
    active = actual_active(inserted)
    totals = [sum(weights[a] for a, g in enumerate(macro) if g == group) for group in range(3)]
    assert totals[0] == totals[1] == totals[2]
    s = totals[0]
    target_mass = {a: sum(weights[b] for c, b in inserted if c == a) for a in active}
    truncation = {a: min(weights[a], 2 * target_mass[a]) for a in active}
    uphill = [(a, b) for a, b in inserted if macro[b] == (macro[a] - 1) % 3
              and b in active and weights[b] > weights[a]]
    terms = []
    for a in sorted(active):
        x = weights[a]
        y = sum(weights[b] for c, b in inserted if c == a and macro[b] == macro[a])
        z = target_mass[a] - y
        redistributed = sum(weights[b] * truncation[b] for c, b in inserted
                            if c == a and macro[b] == (macro[a] - 1) % 3 and b in active)
        term = 3 * x * (x * (y + z) - z * z - s * truncation[a] + redistributed)
        item = {"center": a, "x": x, "y": y, "z": z, "m": truncation[a],
                "R": redistributed, "redistributed_delta": term}
        if not uphill:
            assert redistributed <= x * z
            if truncation[a] == x:
                components = [(z - x) ** 2, x * (s - x - y), x * z - redistributed]
                assert min(components) >= 0 and term == -3 * x * sum(components)
                item["nonnegative_common_components"] = components
            else:
                upper = 3 * x * (2 * (y + z) * (x - s) - z * z)
                assert term <= upper <= 0 and term < 0
                item["spoke_upper_bound"] = upper
        terms.append(item)
    final, repair = OLD.star_repair(OLD.baseline(macro), inserted, weights)
    assert sum(t["redistributed_delta"] for t in terms) == repair["delta_K"]
    if not uphill:
        assert repair["delta_K"] <= 0
    return {"macro": macro, "weights": weights, "inserted_arcs": sorted(inserted),
            "uphill_active_reverse_arcs": uphill, "terms": terms,
            "certificate": OLD.certificate(final, weights), "repair": repair}


def analytic_calibration():
    macro = [0, 0, 0, 1, 1, 1, 2, 2, 2]
    weights = [2, 1, 3, 2, 2, 2, 2, 3, 1]
    centers = (0, 3, 6)
    cycle = {(a, b) for a in centers for b in range(9) if a != b and macro[a] == macro[b]}
    cycle |= {(0, 6), (3, 0), (6, 3)}
    examples = [dominance_record(macro, weights, cycle),
                dominance_record(macro, weights, cycle | {(3, 1)})]
    macro = [0, 0, 1, 1, 2, 2]
    weights = [3, 1, 2, 2, 1, 3]
    examples.append(dominance_record(macro, weights, {(0, 1), (0, 4), (2, 3), (4, 5)}))
    examples.append(dominance_record(macro, weights, {(0, 1), (2, 3)}))
    return examples


def rejected_activity_formula():
    macro, weights = [0, 0, 0, 1, 2], [2, 1, 1, 4, 4]
    examples = [
        ("greedy_with_forced_nonempty_reverse", {0, 1, 2}, {(0, 1), (0, 2), (1, 2), (2, 4)}, -81),
        ("internal_cycle_true_active", {0, 1, 2}, {(0, 1), (1, 2), (2, 0)}, -51),
        ("relaxed_greedy_with_empty_reverse", {0, 1, 2}, {(0, 1), (0, 2), (1, 2)}, -45),
        ("unused_designation_removed", {0, 1}, {(0, 1), (0, 2), (1, 2)}, -33),
    ]
    output = []
    before = OLD.score(OLD.baseline(macro), weights)
    for name, designated, inserted, delta in examples:
        final = common_template(macro, weights, designated, inserted)
        checked = template.inspect(OLD.certificate(final, weights))
        assert checked["valid"] and checked["K"] - before == delta
        output.append({"name": name, "designated": sorted(designated),
                       "inserted_arcs": sorted(inserted), "delta_K": delta,
                       "certificate": OLD.certificate(final, weights), "inspection": checked})
    return output


def scan_q12(report):
    started = process_time()
    shapes = [parts for parts in product(PARTITIONS, repeat=3)
              if parts == min(parts, parts[1:] + parts[:1], parts[2:] + parts[:2])]
    records = []
    counts = Counter()
    report["q12_cases"] = records
    for shape in shapes:
        macro, weights = [], []
        for group, partition in enumerate(shape):
            macro.extend([group] * len(partition))
            weights.extend(partition)
        blocks = [[a for a, g in enumerate(macro) if g == group] for group in range(3)]
        choices = [list(active_profiles(weights, labels)) for labels in blocks]
        case = {"class_weight_partitions": shape, "macro": macro, "weights": weights,
                "status": "running", "profiles": [], "profile_counts": {}}
        records.append(case)
        local = Counter()
        best, best_data = None, None
        for parts in product(*choices):
            if process_time() - started >= 3:
                case["status"] = "cpu_censored"
                case["profile_counts"] = dict(local)
                report["q12_scope"] = {"status": "cpu_censored", "case_count": len(shapes),
                                        "visited_case_count": len(records), "counts": dict(counts),
                                        "process_cpu_seconds": process_time() - started}
                return
            designated = frozenset().union(*parts)
            counts["profiles"] += 1
            local["profiles"] += 1
            if not designated:
                reason = "empty"
            elif len({weights[a] for a in designated}) == 1:
                reason = "equal_center_weight_theorem"
            else:
                reason = None
            if reason:
                counts[reason] += 1
                local[reason] += 1
                case["profiles"].append({"designated": sorted(designated), "status": reason})
                continue
            delta, inserted, subset_count = optimum_designated_profile(macro, weights, designated)
            counts["searched"] += 1
            local["searched"] += 1
            counts["reverse_subsets_evaluated"] += subset_count
            local["reverse_subsets_evaluated"] += subset_count
            final = common_template(macro, weights, designated, inserted)
            actual_delta = OLD.score(final, weights) - 960
            assert actual_delta == delta
            active = actual_active(inserted)
            uphill = [(a, b) for a, b in inserted if b in active
                      and macro[b] == (macro[a] - 1) % 3 and weights[b] > weights[a]]
            item = {"designated": sorted(designated), "status": "optimized",
                    "delta_K": delta, "inserted_arcs": sorted(inserted),
                    "actual_active": sorted(active), "uphill_active_reverse_arcs": uphill}
            case["profiles"].append(item)
            counts["positive" if delta > 0 else "zero" if delta == 0 else "negative"] += 1
            if best is None or delta > best:
                best, best_data = delta, (item, final)
        case["status"] = "complete"
        case["profile_counts"] = dict(local)
        if best_data is not None:
            item, final = best_data
            checked = template.inspect(OLD.certificate(final, weights))
            assert checked["valid"]
            case["best_heterogeneous_profile"] = item
            case["best_certificate"] = OLD.certificate(final, weights)
            case["best_inspection"] = checked
    report["q12_scope"] = {"status": "complete", "case_count": len(shapes),
                            "visited_case_count": len(records), "counts": dict(counts),
                            "process_cpu_seconds": process_time() - started,
                            "global_maximum_delta_K_including_empty": max(
                                [0] + [c["best_heterogeneous_profile"]["delta_K"]
                                       for c in records if "best_heterogeneous_profile" in c])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    wall_start = perf_counter()
    report = {"status": "running", "python": sys.version, "attempt": 1,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                                    for p in (PRODUCER, Path(template.__file__))},
              "pre_run_load": os.getloadavg(),
              "resource_limit": {"aggregate_cpu_seconds": 10, "test_cpu_seconds": 3,
                                 "rss_bytes": 200_000_000, "workers": 1}}

    def timeout(_signum, _frame):
        raise TimeoutError("nine-second CPU guard reached")

    signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, 9)
    try:
        report["dominance_calibration"] = analytic_calibration()
        report["rejected_fixed_active_formula"] = rejected_activity_formula()
        scan_q12(report)
        report["status"] = "complete"
    except BaseException as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        report["total_process_cpu_seconds"] = process_time()
        report["wall_seconds_after_import"] = perf_counter() - wall_start
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else 1024 * peak
        args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({k: report[k] for k in
                          ("status", "total_process_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
