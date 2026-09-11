#!/usr/bin/env python3
"""Exhaustively optimize uniform finite templates for 1 <= m <= 6.

No dependencies beyond the Python standard library. Run with ``uv run``.
The optimizer reduces repeated-label conditions to a directed graph; an
independent checker below reads every four-label multiset literally.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import platform
import sys
from time import perf_counter


def full_multiset_check(m: int, edges: set[tuple[int, int, int]]) -> bool:
    """Definition-level check independent of the directed-graph reduction."""
    if any(len(edge) != 3 or edge != tuple(sorted(edge))
           or not all(0 <= vertex < m for vertex in edge)
           or edge[0] == edge[2] for edge in edges):
        return False
    for quad in combinations_with_replacement(range(m), 4):
        if all(quad[:index] + quad[index + 1:] in edges
               for index in range(4)):
            return False
    return True


def exact_uniform_numerator(edges: set[tuple[int, int, int]]) -> int:
    return sum(6 if len(set(edge)) == 3 else 3 for edge in edges)


def direct_edge_subset_audit(m: int) -> dict:
    """Enumerate edge positions directly, without pair-state restrictions."""
    started = perf_counter()
    positions = [edge for edge in combinations_with_replacement(range(m), 3)
                 if edge[0] != edge[2]]
    legal_count, maximum, maximizing_count = 0, -1, 0
    legal_masks = set()
    for mask in range(1 << len(positions)):
        edges = {edge for index, edge in enumerate(positions)
                 if mask & (1 << index)}
        if not full_multiset_check(m, edges):
            continue
        legal_count += 1
        legal_masks.add(mask)
        numerator = exact_uniform_numerator(edges)
        if numerator > maximum:
            maximum = numerator
            maximizing_count = 0
        if numerator == maximum:
            maximizing_count += 1
    maximal_masks = [mask for mask in legal_masks
                     if all(mask & (1 << index) or mask | (1 << index) not in legal_masks
                            for index in range(len(positions)))]
    position_index = {edge: index for index, edge in enumerate(positions)}
    permutation_maps = [
        [position_index[tuple(sorted(permutation[vertex] for vertex in edge))]
         for edge in positions]
        for permutation in permutations(range(m))
    ]
    orbits: Counter[int] = Counter()
    for mask in maximal_masks:
        canonical = min(
            sum(1 << mapping[index] for index in range(len(positions))
                if mask & (1 << index))
            for mapping in permutation_maps
        )
        orbits[canonical] += 1
    representatives = []
    for mask, orbit_size in sorted(orbits.items()):
        edges = [edge for index, edge in enumerate(positions)
                 if mask & (1 << index)]
        representatives.append({
            "canonical_edge_position_mask": mask,
            "orbit_size": orbit_size,
            "uniform_K": exact_uniform_numerator(set(edges)),
            "edges": edges,
        })
    return {
        "raw_edge_subset_count": 1 << len(positions),
        "admissible_labeled_template_count": legal_count,
        "maximum_K": maximum,
        "maximizing_labeled_template_count": maximizing_count,
        "inclusion_maximal_labeled_template_count": len(maximal_masks),
        "inclusion_maximal_isomorphism_class_count": len(orbits),
        "canonical_position_order": "lexicographic sorted triples, excluding aaa",
        "inclusion_maximal_isomorphism_representatives": representatives,
        "elapsed_seconds": round(perf_counter() - started, 6),
    }


def distinct_table(m: int, triples: list[tuple[int, int, int]]):
    """For every allowed mask, count legal subsets and retain an optimum."""
    triple_index = {triple: index for index, triple in enumerate(triples)}
    tetrahedra = [sum(1 << triple_index[triple]
                      for triple in combinations(quad, 3))
                  for quad in combinations(range(m), 4)]
    size = 1 << len(triples)
    legal = [not any(mask & tetrahedron == tetrahedron
                     for tetrahedron in tetrahedra)
             for mask in range(size)]
    count = [int(value) for value in legal]
    best = [mask.bit_count() if legal[mask] else -1 for mask in range(size)]
    witness = [mask if legal[mask] else 0 for mask in range(size)]
    optimum_count = [int(value) for value in legal]
    # Subset zeta transform counts each legal subset exactly once.
    # At each stage the added families are disjoint, so equal maxima sum
    # their counts; a strictly larger maximum replaces its count.
    for bit in range(len(triples)):
        for mask in range(size):
            if mask & (1 << bit):
                without = mask ^ (1 << bit)
                count[mask] += count[without]
                if best[without] > best[mask]:
                    best[mask] = best[without]
                    witness[mask] = witness[without]
                    optimum_count[mask] = optimum_count[without]
                elif best[without] == best[mask]:
                    optimum_count[mask] += optimum_count[without]
    # Check the transform by independently enumerating each allowed submask.
    if m <= 5:
        for allowed in range(size):
            subset = allowed
            counted = 0
            while True:
                if legal[subset] and subset.bit_count() == best[allowed]:
                    counted += 1
                if subset == 0:
                    break
                subset = (subset - 1) & allowed
            assert counted == optimum_count[allowed]
    return count, best, witness, optimum_count


def enumerate_uniform(m: int) -> dict:
    started = perf_counter()
    pairs = list(combinations(range(m), 2))
    triples = list(combinations(range(m), 3))
    subset_count, best_distinct, distinct_witness, optimum_count = (
        distinct_table(m, triples)
    )
    maximum = -1
    maximum_template_count = 0
    total_templates = 0
    best_edges: set[tuple[int, int, int]] = set()
    orientation_count = 0
    histogram: Counter[int] = Counter()
    for states in product(range(3), repeat=len(pairs)):
        outgoing = [0] * m
        repeated_edges = set()
        for (a, b), state in zip(pairs, states):
            if state == 1:
                outgoing[a] |= 1 << b
                repeated_edges.add((a, a, b))
            elif state == 2:
                outgoing[b] |= 1 << a
                repeated_edges.add((a, b, b))
        allowed = 0
        for index, (a, b, c) in enumerate(triples):
            if not (outgoing[a] & (1 << b) and outgoing[a] & (1 << c)
                    or outgoing[b] & (1 << a) and outgoing[b] & (1 << c)
                    or outgoing[c] & (1 << a) and outgoing[c] & (1 << b)):
                allowed |= 1 << index
        numerator = 3 * len(repeated_edges) + 6 * best_distinct[allowed]
        orientation_count += 1
        total_templates += subset_count[allowed]
        histogram[numerator] += 1
        if numerator > maximum:
            maximum = numerator
            maximum_template_count = 0
            mask = distinct_witness[allowed]
            best_edges = repeated_edges | {
                triple for index, triple in enumerate(triples)
                if mask & (1 << index)
            }
        if numerator == maximum:
            maximum_template_count += optimum_count[allowed]
        # Audit the reduction exhaustively for every m <= 4 template, using
        # the literal four-label predicate and no bitmask legality criterion.
        if m <= 4:
            for subset in range(1 << len(triples)):
                edges = repeated_edges | {
                    triple for index, triple in enumerate(triples)
                    if subset & (1 << index)
                }
                predicted = (subset & allowed == subset and all(
                    not all(triple in edges for triple in combinations(quad, 3))
                    for quad in combinations(range(m), 4)
                ))
                if full_multiset_check(m, edges) != predicted:
                    raise AssertionError((m, states, subset))
    assert orientation_count == 3 ** len(pairs)
    assert full_multiset_check(m, best_edges)
    assert maximum == exact_uniform_numerator(best_edges)
    density = Fraction(maximum, m ** 3)
    return {
        "m": m,
        "weights": [1] * m,
        "Q": m,
        "maximum_K": maximum,
        "maximum_density": str(density),
        "density_decimal": float(density),
        "strict_improvement_margin_9K_minus_5Qcubed": 9 * maximum - 5 * m ** 3,
        "pair_state_count": orientation_count,
        "distinct_subset_table_size": 1 << len(triples),
        "admissible_labeled_template_count": total_templates,
        "maximizing_labeled_template_count": maximum_template_count,
        "best_numerator_per_pair_state_histogram": dict(sorted(histogram.items())),
        "witness_edges_zero_based": sorted(best_edges),
        "witness_full_multiset_checked": True,
        "all_pair_state_distinct_subsets_literal_checked": m <= 4,
        "elapsed_seconds": round(perf_counter() - started, 6),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-m", type=int, default=5, choices=range(1, 7))
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    result = {
        "scope": "Every labeled admissible template at weights z_i=1 for each m in range",
        "method": "Exhaustive directed-pair states and exact distinct-edge subset table",
        "index_convention": "zero-based vertex labels",
        "python_version": sys.version,
        "platform": platform.platform(),
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "results": [],
    }
    for m in range(1, arguments.max_m + 1):
        item = enumerate_uniform(m)
        if m <= 4:
            audit = direct_edge_subset_audit(m)
            for key in ("admissible_labeled_template_count", "maximum_K",
                        "maximizing_labeled_template_count"):
                assert audit[key] == item[key], (m, key)
            item["independent_direct_edge_subset_audit"] = audit
        result["results"].append(item)
        print(f"m={m}: K={item['maximum_K']}, density={item['maximum_density']}, "
              f"templates={item['admissible_labeled_template_count']}, "
              f"seconds={item['elapsed_seconds']}", file=sys.stderr)
    encoded = json.dumps(result, indent=2) + "\n"
    if arguments.output:
        arguments.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
