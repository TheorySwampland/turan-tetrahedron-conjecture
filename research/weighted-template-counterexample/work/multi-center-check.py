#!/usr/bin/env python3
"""Exact repeated-insertion repair, certificate calibration, and small weight probe."""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
import argparse
import json
import os
from pathlib import Path
import platform
import random
import resource
import signal
import sys
from time import perf_counter, process_time

import template


MACRO_EDGES = {(0, 0, 1), (1, 1, 2), (0, 2, 2), (0, 1, 2)}


def arc_edge(arc):
    a, b = arc
    return tuple(sorted((a, a, b)))


def edge_arc(edge):
    a, b, c = edge
    return (a, c) if a == b else (b, a)


def baseline(macro):
    return {e for e in combinations_with_replacement(range(len(macro)), 3)
            if e[0] != e[2]
            and tuple(sorted(macro[v] for v in e)) in MACRO_EDGES}


def cost(edge, weights):
    a, b, c = edge
    return (6 if a < b < c else 3) * weights[a] * weights[b] * weights[c]


def score(edges, weights):
    return sum(cost(e, weights) for e in edges)


def certificate(edges, weights):
    return {"weights": list(weights), "edges": [list(e) for e in sorted(edges)]}


def star_repair(old, inserted, weights, branch=None):
    """Exact optimum, or a prescribed common/spoke choice at each new center."""
    old_arcs = {edge_arc(e) for e in old if len(set(e)) == 2}
    assert not inserted & old_arcs
    if any((b, a) in inserted for a, b in inserted):
        return None
    forced_arcs = {(b, a) for a, b in inserted if (b, a) in old_arcs}
    surviving_old = old_arcs - forced_arcs
    oriented = surviving_old | inserted
    forced_triples, stars = set(), {}
    for triple in sorted(e for e in old if len(set(e)) == 3):
        fans = []
        for center in triple:
            outgoing = [(center, v) for v in triple if v != center]
            if all(arc in oriented for arc in outgoing):
                fans.append(outgoing)
        assert len(fans) <= 1
        if not fans:
            continue
        new_count = sum(arc in inserted for arc in fans[0])
        assert new_count in (1, 2)
        if new_count == 2:
            forced_triples.add(triple)
        else:
            old_arc = next(arc for arc in fans[0] if arc in surviving_old)
            stars.setdefault(old_arc, []).append(triple)
    deleted = {arc_edge(arc) for arc in forced_arcs} | forced_triples
    star_records = []
    optimum_loss = score(deleted, weights)
    for arc, triples in sorted(stars.items()):
        old_edge = arc_edge(arc)
        arc_cost = cost(old_edge, weights)
        spoke_cost = score(triples, weights)
        choose_common = arc_cost <= spoke_cost if branch is None else branch[arc[0]]
        if choose_common:
            deleted.add(old_edge)
        else:
            deleted.update(triples)
        dual_remaining = min(arc_cost, spoke_cost)
        dual = []
        for triple in triples:
            allocated = min(dual_remaining, cost(triple, weights))
            dual.append([list(triple), allocated])
            dual_remaining -= allocated
        assert dual_remaining == 0
        optimum_loss += min(arc_cost, spoke_cost)
        star_records.append({"arc": arc, "spokes": triples, "arc_cost": arc_cost,
                             "spoke_cost": spoke_cost, "common_chosen": choose_common,
                             "dual_allocation": dual})
    final = (old | {arc_edge(arc) for arc in inserted}) - deleted
    inspection = template.inspect(certificate(final, weights))
    assert inspection["valid"]
    actual_loss = score(deleted, weights)
    if branch is None:
        assert actual_loss == optimum_loss
    result = {
        "inserted_arcs": sorted(inserted), "forced_arcs": sorted(forced_arcs),
        "forced_triples": sorted(forced_triples), "stars": star_records,
        "deleted_edges": sorted(deleted), "optimal_loss": optimum_loss,
        "actual_loss": actual_loss,
        "gain": score({arc_edge(arc) for arc in inserted}, weights),
        "delta_K": inspection["K"] - score(old, weights),
        "inspection": inspection,
    }
    return final, result


def cyclic_formula(macro, inserted, weights):
    records, delta = [], 0
    for a in sorted({a for a, _ in inserted}):
        group = macro[a]
        x = weights[a]
        y = sum(weights[b] for c, b in inserted if c == a and macro[b] == group)
        z = sum(weights[b] for c, b in inserted if c == a and macro[b] == (group - 1) % 3)
        successor = sum(weights[b] for b, g in enumerate(macro) if g == (group + 1) % 3)
        incoming = sum(weights[b] for b, c in inserted if c == a
                       and macro[b] == (group + 1) % 3)
        contribution = 3 * (x * x * (y + z) - x * z * z
                            - x * (successor - incoming) * min(x, 2 * (y + z)))
        records.append({"center": a, "x": x, "y": y, "z": z,
                        "B": successor, "u": incoming, "delta": contribution})
        delta += contribution
    return delta, records


def literal_brute_loss(old, inserted, weights):
    old_list = sorted(old)
    new_edges = {arc_edge(arc) for arc in inserted}
    candidate = old | new_edges
    clauses = []
    for quad in combinations_with_replacement(range(len(weights)), 4):
        faces = {quad[:j] + quad[j + 1:] for j in range(4)}
        if faces <= candidate:
            mask = sum(1 << i for i, edge in enumerate(old_list) if edge in faces)
            if not mask:
                return None
            clauses.append(mask)
    best = None
    for mask in range(1 << len(old_list)):
        if all(mask & clause for clause in clauses):
            loss = sum(cost(e, weights) for i, e in enumerate(old_list) if mask & (1 << i))
            if best is None or loss < best:
                best = loss
    return best


def calibration(report):
    total, infeasible = 0, 0
    for macro in ([0, 1, 2], [0, 0, 1, 2]):
        old = baseline(macro)
        old_arcs = {edge_arc(e) for e in old if len(set(e)) == 2}
        absent = [(a, b) for a in range(len(macro)) for b in range(len(macro))
                  if a != b and (a, b) not in old_arcs]
        for bits in range(1 << len(absent)):
            inserted = {arc for i, arc in enumerate(absent) if bits & (1 << i)}
            for weights in ([1] * len(macro), list(range(1, len(macro) + 1))):
                brute = literal_brute_loss(old, inserted, weights)
                repaired = star_repair(old, inserted, weights)
                assert (brute is None) == (repaired is None)
                total += 1
                if repaired is None:
                    infeasible += 1
                    continue
                _, record = repaired
                assert record["optimal_loss"] == brute
                formula, _ = cyclic_formula(macro, inserted, weights)
                assert record["delta_K"] == formula
    report["calibration"] = {"insertion_set_weight_pairs": total,
                              "infeasible": infeasible,
                              "literal_all_old_deletion_subsets_checked": True}


def equality_probe():
    output = []
    for r in (1, 2, 3, 10):
        macro = [i // r for i in range(3 * r)]
        weights = [1] * len(macro)
        centers = (0, r, 2 * r)
        inserted = {(a, b) for a in centers for b in range(len(macro))
                    if a != b and macro[a] == macro[b]}
        inserted |= {(centers[i], centers[(i - 1) % 3]) for i in range(3)}
        final, record = star_repair(baseline(macro), inserted, weights)
        assert record["delta_K"] == 0
        grouped_weights = [1, r - 1, 1, r - 1, 1, r - 1]
        grouped_macro = [0, 0, 1, 1, 2, 2]
        grouped_inserted = {(0, 1), (2, 3), (4, 5), (0, 4), (2, 0), (4, 2)}
        grouped_final, grouped_record = star_repair(baseline(grouped_macro), grouped_inserted,
                                                   grouped_weights)
        assert grouped_record["inspection"]["K"] == record["inspection"]["K"]
        output.append({"r": r, "inserted_count": len(inserted), "repair": record,
                       "six_group_certificate": certificate(grouped_final, grouped_weights)})
    return output


PATTERNS = [
    ("same_class_overlap", [0, 0, 0, 1, 2, 2, 2],
     {(0, 1), (0, 2), (0, 4), (0, 5), (1, 2), (1, 5), (1, 6)}),
    ("adjacent_center_discount", [0, 0, 0, 1, 1, 2, 2],
     {(0, 1), (0, 2), (0, 5), (3, 0), (3, 1), (3, 4)}),
    ("cycle_extra_reverse_target", [0, 0, 0, 1, 1, 2, 2],
     {(0, 1), (0, 2), (0, 5), (3, 4), (3, 0), (3, 1), (5, 6), (5, 3)}),
]


def exact_twin_pair(edges, m):
    for a, b in combinations(range(m), 2):
        mapping = [v - (v > b) if v != b else a for v in range(m)]
        image_states = {}
        compatible = True
        for e in combinations_with_replacement(range(m), 3):
            if e[0] == e[2]:
                continue
            image = tuple(sorted(mapping[v] for v in e))
            present = e in edges
            if image[0] == image[2] and present:
                compatible = False
                break
            if image in image_states and image_states[image] != present:
                compatible = False
                break
            image_states[image] = present
        if compatible:
            return a, b
    return None


def build_branches(report):
    records, active = [], []
    seen = set()
    for name, macro, inserted in PATTERNS:
        centers = sorted({a for a, _ in inserted})
        old = baseline(macro)
        for choices in product((False, True), repeat=len(centers)):
            branch = dict(zip(centers, choices))
            final, repair = star_repair(old, inserted, [1] * 7, branch)
            missing = [(a, b) for a, b in combinations(range(7), 2)
                       if arc_edge((a, b)) not in final and arc_edge((b, a)) not in final]
            twins = exact_twin_pair(final, 7)
            key = tuple(sorted(final))
            reason = ("exact_twin_quotient_at_most_six" if twins else
                      "seven_labels_at_most_three_missing_pairs" if len(missing) <= 3 else
                      "duplicate_edge_set" if key in seen else None)
            record = {"pattern": name, "macro": macro, "inserted_arcs": sorted(inserted),
                      "common_branch_centers": [a for a in centers if branch[a]],
                      "missing_pair_count": len(missing), "missing_pairs": missing,
                      "exact_twin_pair": twins, "skip_reason": reason,
                      "uniform_certificate": certificate(final, [1] * 7),
                      "uniform_reception": repair["inspection"]}
            records.append(record)
            seen.add(key)
            if reason is None:
                active.append((final, record))
    report["branches"] = records
    report["branch_skip_histogram"] = dict(Counter(r["skip_reason"] or "searched" for r in records))
    return active


def optimize_weights(active, report, cpu_limit=5.0):
    random_source = random.Random(20260912)
    began = process_time()
    output = []
    report["weight_probe"] = output
    q, seeds, max_iterations = 120, 12, 100
    for edges, branch_record in active:
        edge_list = list(edges)
        trial = {"pattern": branch_record["pattern"],
                 "common_branch_centers": branch_record["common_branch_centers"],
                 "Q": q, "seed_records": [], "status": "running"}
        output.append(trial)
        best_k, best_positive_k = -1, -1
        best_weights, best_positive_weights = None, None
        for seed in range(seeds):
            if process_time() - began >= cpu_limit:
                trial["status"] = "cpu_censored"
                break
            if seed == 0:
                weights = [17, 17, 17, 17, 17, 17, 18]
            else:
                cuts = [0] + sorted(random_source.sample(range(1, q), 6)) + [q]
                weights = [cuts[i + 1] - cuts[i] for i in range(7)]
            start_weights = list(weights)
            current = score(edge_list, weights)
            accepted, evaluated = 0, 0
            reason = "iteration_cap"
            for _ in range(max_iterations):
                if process_time() - began >= cpu_limit:
                    reason = "cpu_censored"
                    break
                if current > best_k:
                    best_k, best_weights = current, list(weights)
                if min(weights) > 0 and current > best_positive_k:
                    best_positive_k, best_positive_weights = current, list(weights)
                best_neighbor, move = current, None
                for source in range(7):
                    if not weights[source]:
                        continue
                    for target in range(7):
                        if source == target:
                            continue
                        weights[source] -= 1
                        weights[target] += 1
                        value = score(edge_list, weights)
                        evaluated += 1
                        weights[source] += 1
                        weights[target] -= 1
                        if value > best_neighbor:
                            best_neighbor, move = value, (source, target)
                if move is None:
                    reason = "unit_transfer_local_optimum"
                    break
                weights[move[0]] -= 1
                weights[move[1]] += 1
                current = best_neighbor
                accepted += 1
            if current > best_k:
                best_k, best_weights = current, list(weights)
            if min(weights) > 0 and current > best_positive_k:
                best_positive_k, best_positive_weights = current, list(weights)
            reception = template.inspect(certificate(edges, weights))
            assert reception["valid"] and reception["K"] == current
            trial["seed_records"].append({"seed": seed, "start_weights": start_weights,
                                          "final_weights": weights, "final_K": current,
                                          "accepted_transfers": accepted,
                                          "evaluated_transfers": evaluated, "stop": reason})
            if reason == "cpu_censored":
                trial["status"] = "cpu_censored"
                break
        if trial["status"] == "running":
            trial["status"] = "complete"
        if best_weights is not None:
            trial["best_certificate"] = certificate(edges, best_weights)
            trial["best_reception"] = template.inspect(trial["best_certificate"])
        if best_positive_weights is not None:
            trial["best_positive_certificate"] = certificate(edges, best_positive_weights)
            trial["best_positive_reception"] = template.inspect(trial["best_positive_certificate"])
        if trial["status"] == "cpu_censored":
            break
    report["weight_probe_scope"] = {
        "Q": q, "seeds_per_branch": seeds, "iteration_cap_per_seed": max_iterations,
        "cpu_limit": cpu_limit, "process_cpu_seconds": process_time() - began,
        "active_branch_count": len(active), "visited_branch_count": len(output),
        "completed_branch_count": sum(r["status"] == "complete" for r in output),
        "method": "Exact integer unit-transfer hill climbing; no global optimality claim",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    began_wall = perf_counter()
    report = {"status": "running", "python": sys.version, "platform": platform.platform(),
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "receiver_sha256": sha256(Path(template.__file__).read_bytes()).hexdigest(),
              "pre_run_load": os.getloadavg(), "attempt": 1,
              "resource_limit": {"total_process_cpu_seconds": 10, "rss_bytes": 200_000_000,
                                 "search_cpu_seconds": 5, "workers": 1}}

    def timeout(_signum, _frame):
        raise TimeoutError("nine-second process CPU guard reached")

    signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, 9)
    try:
        calibration(report)
        report["equality_probe"] = equality_probe()
        active = build_branches(report)
        optimize_weights(active, report)
        report["status"] = "complete"
    except BaseException as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        report["total_process_cpu_seconds"] = process_time()
        report["wall_seconds_after_import"] = perf_counter() - began_wall
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else peak * 1024
        report["within_resource_limit"] = (report["total_process_cpu_seconds"] <= 10
                                           and report["peak_rss_bytes"] <= 200_000_000)
        args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({k: report[k] for k in ("status", "total_process_cpu_seconds",
                                                "peak_rss_bytes", "within_resource_limit")}))


if __name__ == "__main__":
    main()
