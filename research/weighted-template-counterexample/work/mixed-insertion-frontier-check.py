#!/usr/bin/env python3
"""Five predetermined exact fixtures for continuous mixed-insertion bounds."""

from __future__ import annotations

import argparse
from fractions import Fraction
from hashlib import sha256
import importlib.util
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


def full_internal(macro, centers):
    return {(a, b) for a in centers for b, group in enumerate(macro)
            if a != b and macro[a] == group}


def fixtures():
    yield ("sharp_internal_spoke", [0, 0, 1, 2], [3, 1, 4, 4], {(0, 1)}, None)
    macro = [0, 0, 1, 1, 2, 2]
    inserted = full_internal(macro, (1, 3, 5)) | {(1, 5), (3, 1), (5, 3), (4, 3)}
    yield ("q12_mixed_attainer", macro, [3, 1, 3, 1, 3, 1], inserted, None)
    macro = [0, 0, 0, 1, 1, 2, 2]
    inserted = full_internal(macro, (0, 3, 5)) | {(0, 5), (3, 1), (5, 3), (1, 5)}
    yield ("heterogeneous_cap_chain", macro, [2, 20, 8, 15, 15, 6, 24], inserted, (3, 5, 0, 1))
    macro = [0, 0, 1, 1, 1, 2, 2]
    inserted = full_internal(macro, (0, 2, 5)) | {(0, 6), (2, 0), (5, 2), (6, 3)}
    yield ("positive_common_part_at_three_eighths", macro, [4, 6, 4, 3, 3, 2, 8], inserted, (0, 2, 5, 6))
    yield ("both_residual_screens_pass", macro, [35, 15, 25, 18, 7, 10, 40], inserted, (0, 2, 5, 6))


def record_fixture(name, macro, weights, inserted, chain):
    groups = [[a for a, group in enumerate(macro) if group == g] for g in range(3)]
    totals = [sum(weights[a] for a in group) for group in groups]
    assert totals[0] == totals[1] == totals[2]
    s = totals[0]
    active = {a for a, _ in inserted}
    row = {}
    for a in active:
        x = weights[a]
        y = sum(weights[b] for c, b in inserted if c == a and macro[b] == macro[a])
        z = sum(weights[b] for c, b in inserted if c == a and macro[b] != macro[a])
        u = sum(weights[c] for c, b in inserted if b == a and macro[c] != macro[a])
        common = 2 * (y + z) >= x or u == s
        row[a] = {"x": x, "y": y, "z": z, "t": y + z, "u": u,
                  "m": x if common else 2 * (y + z), "common": common}
    common = {a for a in active if row[a]["common"]}
    spokes = active - common
    for a in active:
        item = row[a]
        item["R"] = sum(weights[b] * row[b]["m"] for c, b in inserted
                        if c == a and b in active and macro[b] != macro[a])
        item["redistributed_delta_over_3"] = item["x"] * (
            item["x"] * item["t"] - item["z"] ** 2 - s * item["m"] + item["R"])
    old = OLD.baseline(macro)
    final, repair = OLD.star_repair(old, inserted, weights)
    assert sum(item["redistributed_delta_over_3"] for item in row.values()) * 3 == repair["delta_K"]
    common_inserted = {(a, b) for a, b in inserted if a in common}
    common_final, common_repair = OLD.star_repair(old, common_inserted, weights,
                                                 {a: True for a in common})
    assert common_repair["delta_K"] <= 0
    common_part = sum(row[a]["redistributed_delta_over_3"] for a in common)
    spoke_part = sum(row[a]["redistributed_delta_over_3"] for a in spokes)
    incoming_credit = 0
    overlap_bound = 0
    for p in spokes:
        item = row[p]
        incoming = sum(weights[a] for a, b in inserted if b == p and a in common
                       and macro[a] != macro[p])
        item["incoming_common_mass"] = incoming
        incoming_credit += 2 * item["x"] * item["t"] * incoming
        overlap_bound -= item["x"] * item["t"] * (2 * (s - incoming) - item["x"])
        assert item["R"] <= item["z"] ** 2
    assert common_part == Fraction(common_repair["delta_K"], 3) + incoming_credit
    assert repair["delta_K"] <= 3 * overlap_bound
    overlap_sufficient = all(2 * row[p]["incoming_common_mass"] <= 2 * s - weights[p]
                             for p in spokes)
    if overlap_sufficient and spokes:
        assert repair["delta_K"] < 0
    cap_sufficient = all(3 * row[p]["t"] <= weights[p] for p in spokes)
    cap_record = {"hypothesis_holds": cap_sufficient}
    if cap_sufficient:
        quantitative = -sum(weights[p] * row[p]["t"] * (2 * s - weights[p]) for p in spokes)
        assert common_part <= 0 and repair["delta_K"] <= 3 * quantitative
        class_records = []
        common_max = [max((weights[a] for a in block if a in common), default=0) for block in groups]
        for group, block in enumerate(groups):
            largest, predecessor = common_max[group], common_max[(group - 1) % 3]
            actual = sum(row[a]["redistributed_delta_over_3"] for a in block if a in common)
            if largest == 0:
                bound, branch = Fraction(0), "empty"
            elif 3 * largest <= 4 * predecessor:
                bound = largest ** 2 * (predecessor - largest) + Fraction(max(0, predecessor - largest) ** 3, 6)
                branch = "regular"
            else:
                bound = -Fraction(15 * largest ** 3, 64)
                branch = "heavy"
            assert actual <= bound
            class_records.append({"L": largest, "M": predecessor, "actual": actual,
                                  "bound": bound, "branch": branch})
        assert sum(item["bound"] for item in class_records) <= 0
        cap_record.update({"delta_K_upper_bound": 3 * quantitative, "class_bound": class_records})
    if name in ("sharp_internal_spoke", "q12_mixed_attainer"):
        assert repair["delta_K"] == -45 and cap_sufficient
    if name == "positive_common_part_at_three_eighths":
        assert common_part == 8 and not cap_sufficient and overlap_sufficient
        assert repair["delta_K"] == -1056
    if name == "both_residual_screens_pass":
        assert not cap_sufficient and not overlap_sufficient
        assert common_part == 8275 and spoke_part == -56160
        assert repair["delta_K"] == -143655
    chain_record = None
    if chain is not None:
        a_label, b_label, c_label, p_label = chain
        assert common == {a_label, b_label, c_label} and spokes == {p_label}
        reverse_common = {(a, b) for a, b in inserted if a in common and macro[a] != macro[b]}
        assert reverse_common == {(c_label, b_label), (b_label, a_label), (a_label, p_label)}
        a, b, c, p = (weights[v] for v in chain)
        t = row[p_label]["t"]
        assert 2 * t < p and p <= s
        first_bound = -a ** 3 - b ** 3 - c ** 3 + c * c * b + b * b * a + a * a * p - a * p * p + p * t * (p + 2 * a - 2 * s)
        k = Fraction(421, 529)
        reduced_bound = -k * a ** 3 + a * a * p - a * p * p + p * t * (p + 2 * a - 2 * s)
        assert Fraction(repair["delta_K"], 3) <= first_bound <= reduced_bound
        if p + 2 * a - 2 * s <= 0:
            final_bound = -k * a ** 3 + a * a * p - a * p * p
            branch = "nonpositive_target_coefficient"
            assert a > 0 and final_bound < 0
        else:
            final_bound = (Fraction(4, 27) / (k * k) - Fraction(1, 2)) * p ** 3
            branch = "positive_target_coefficient"
            assert final_bound < 0
        assert reduced_bound <= final_bound
        chain_record = {"labels_a_b_c_p": chain, "a": a, "b": b, "c": c, "p": p,
                        "t": t, "s": s, "first_bound_over_3": first_bound,
                        "reduced_bound_over_3": reduced_bound, "final_bound_over_3": final_bound,
                        "branch": branch}
    return {"name": name, "macro": macro, "weights": weights, "inserted_arcs": sorted(inserted),
            "common_centers": sorted(common), "spoke_centers": sorted(spokes), "rows": row,
            "common_redistributed_part_over_3": common_part,
            "spoke_redistributed_part_over_3": spoke_part,
            "common_only_certificate": OLD.certificate(common_final, weights),
            "common_only_repair": common_repair,
            "overlap_criterion": {"hypothesis_holds": overlap_sufficient,
                                   "delta_K_upper_bound": 3 * overlap_bound,
                                   "incoming_common_credit_over_3": incoming_credit},
            "one_third_cap": cap_record, "three_common_chain": chain_record,
            "certificate": OLD.certificate(final, weights), "repair": repair}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = perf_counter()
    report = {"status": "running", "attempt": 1, "python": sys.version,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                                    for p in (PRODUCER, Path(template.__file__))},
              "pre_run_load": os.getloadavg(), "scope": "five predetermined fixtures; no search",
              "resource_limit": {"route_cpu_seconds": 5, "this_run_cpu_seconds": 1,
                                 "rss_bytes": 200_000_000, "workers": 1}, "fixtures": []}

    def timeout(_signum, _frame):
        raise TimeoutError("one-second fixed-calibration CPU guard reached")

    signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, 1)
    try:
        for fixture in fixtures():
            report["fixtures"].append(record_fixture(*fixture))
        report["status"] = "complete"
    except BaseException as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        report["total_process_cpu_seconds"] = process_time()
        report["wall_seconds_after_import"] = perf_counter() - started
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else peak * 1024
        args.output.write_text(json.dumps(report, indent=2, default=str) + "\n")
        print(json.dumps({key: report[key] for key in
                          ("status", "total_process_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
