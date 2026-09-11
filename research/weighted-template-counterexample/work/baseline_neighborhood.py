"""Exact best deletion-only repair for every one-edge move at a split baseline.

Each violation created by a missing edge has a disjoint set of old edges. Thus
choosing a cheapest edge from each set is a proved minimum-cost repair when the
inserted edge must remain. No generic hitting-set heuristic is used here.
"""

from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations_with_replacement, permutations
import json
from pathlib import Path
import platform
from time import perf_counter

from template import inspect, score


def run(r: int) -> dict:
    started = perf_counter()
    m = 3 * r
    types = [e for e in combinations_with_replacement(range(m), 3) if e[0] != e[2]]
    index = {e: i for i, e in enumerate(types)}
    cost = [6 if len(set(e)) == 3 else 3 for e in types]
    macro_edges = {(0, 0, 1), (0, 1, 2), (0, 2, 2), (1, 1, 2)}
    present = {i for i, e in enumerate(types) if tuple(v // r for v in e) in macro_edges}
    baseline = {"weights": [1] * m, "edges": [list(types[i]) for i in sorted(present)]}
    received = inspect(baseline)
    assert received["valid"] and received["margin_9K_minus_5Q3"] == 0
    incident = [[] for _ in types]
    constraints = 0
    for quad in combinations_with_replacement(range(m), 4):
        sub = {quad[:j] + quad[j + 1 :] for j in range(4)}
        if any(e not in index for e in sub):
            continue
        clause = {index[e] for e in sub}
        constraints += 1
        assert not clause <= present
        for i in clause:
            incident[i].append(clause - {i})
    moves = []
    summaries = {}
    checked_type = set()
    for i, edge in enumerate(types):
        if i in present:
            moves.append([i, "delete", -cost[i], []])
            continue
        violations = [old for old in incident[i] if old <= present]
        used = set()
        removed = []
        for old in violations:
            assert not used.intersection(old), (edge, old)
            used.update(old)
            removed.append(min(old, key=lambda j: (cost[j], j)))
        delta = cost[i] - sum(cost[j] for j in removed)
        group = [v // r for v in edge]
        if len(set(edge)) == 2:
            kind = "within_macro_double" if len(set(group)) == 1 else "reverse_macro_double"
            predicted = 3 - 3 * r if kind == "within_macro_double" else -3 * r
        else:
            kind = "within_macro_distinct" if len(set(group)) == 1 else "reverse_macro_distinct"
            predicted = 6 - 6 * r if kind == "within_macro_distinct" else 3 - 6 * r
        assert delta == predicted and delta < 0
        if kind not in summaries:
            summaries[kind] = {"count": 0, "delta_K": delta, "created_violation_count": len(violations)}
        summaries[kind]["count"] += 1
        repaired = (present | {i}) - set(removed)
        # A deletion cannot introduce a violation. Check every possible new
        # violation incident to the inserted edge, including previously absent
        # old edges, so this is also a complete incremental legality check.
        assert not any(old <= repaired for old in incident[i])
        if kind not in checked_type:
            report = inspect({"weights": [1] * m, "edges": [list(types[j]) for j in sorted(repaired)]})
            assert report["valid"] and report["K"] == received["K"] + delta
            checked_type.add(kind)
        moves.append([i, kind, delta, removed])
    transfer = Counter()
    for donor, recipient in permutations(range(m), 2):
        weights = [1] * m
        weights[donor] -= 1
        weights[recipient] += 1
        delta = score({**baseline, "weights": weights})["K"] - received["K"]
        category = "same_macro" if donor // r == recipient // r else "different_macro"
        assert (delta == 0) == (category == "same_macro")
        assert delta <= 0
        transfer[(category, delta)] += 1
    return {
        "r": r,
        "m": m,
        "weights": [1] * m,
        "baseline": received,
        "edge_type_count": len(types),
        "present_edge_count": len(present),
        "nontrivial_constraint_count": constraints,
        "all_single_edge_moves_complete": True,
        "all_created_violation_old_edge_sets_disjoint": True,
        "all_forced_insert_optima_strictly_decrease_K": True,
        "independent_full_check_one_repair_per_missing_type": sorted(checked_type),
        "missing_type_summary": summaries,
        "weight_transfer_count": m * (m - 1),
        "weight_transfer_summary": [{"kind": kind, "delta_K": delta, "count": count} for (kind, delta), count in sorted(transfer.items())],
        "edge_index": [list(e) for e in types],
        "move_row_schema": ["edge_index", "kind", "optimal_delta_K_with_insert_retained", "removed_old_edge_indices"],
        "move": moves,
        "elapsed_seconds": round(perf_counter() - started, 6),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--r", nargs="+", type=int, default=[1, 2, 3, 10])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if any(r < 1 for r in args.r):
        parser.error("r must be positive")
    output = {"python_version": platform.python_version(), "result": []}
    for r in args.r:
        result = run(r)
        output["result"].append(result)
        print(json.dumps({key: value for key, value in result.items() if key not in ("edge_index", "move")}))
    args.output.write_text(json.dumps(output, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
