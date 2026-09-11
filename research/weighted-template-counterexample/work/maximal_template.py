"""Enumerate inclusion-maximal weighted-template edge sets, up to five labels.

Weights are not chosen during this classification. Exact legality is encoded by
pair orientations and distinct-edge clauses; stored representatives also pass
the separate direct four-multiset checker.
"""

import argparse
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import platform
from time import perf_counter

from template import validate


def classify(m):
    started = perf_counter()
    alphabet = list(t for t in combinations_with_replacement(range(m), 3) if t[0] != t[2])
    index = {e: i for i, e in enumerate(alphabet)}
    triples = list(combinations(range(m), 3))
    tid = {e: i for i, e in enumerate(triples)}
    pairs = list(combinations(range(m), 2))
    forbidden = [sum(1 << tid[e] for e in combinations(q, 3)) for q in combinations(range(m), 4)]

    @cache
    def maximal_distinct(mask):
        violation = next((q for q in forbidden if mask & q == q), None)
        if violation is None:
            return (mask,)
        candidates = set()
        for j in range(len(triples)):
            if violation >> j & 1:
                candidates.update(maximal_distinct(mask ^ (1 << j)))
        ordered = sorted(candidates, key=lambda s: (-s.bit_count(), s))
        maximal = []
        for candidate in ordered:
            if not any(candidate & other == candidate for other in maximal):
                maximal.append(candidate)
        return tuple(maximal)

    # Independent submask enumeration checks the recursion on its complete
    # finite domain (3^10 mask/submask pairs for m=5).
    distinct_checks = 0
    for allowed in range(1 << len(triples)):
        direct = set()
        subset = allowed
        while True:
            if not any(subset & q == q for q in forbidden):
                if all(subset >> j & 1 or not (allowed >> j & 1)
                       or any(((subset | (1 << j)) & q) == q for q in forbidden)
                       for j in range(len(triples))):
                    direct.add(subset)
            distinct_checks += 1
            if subset == 0:
                break
            subset = (subset - 1) & allowed
        assert direct == set(maximal_distinct(allowed))

    full_distinct = [0] * (1 << len(triples))
    for mask in range(1, len(full_distinct)):
        low = mask & -mask
        j = low.bit_length() - 1
        full_distinct[mask] = full_distinct[mask ^ low] | (1 << index[triples[j]])
    maximal_masks = set()
    examined = 0
    for states in product(range(3), repeat=len(pairs)):
        outgoing = [set() for _ in range(m)]
        repeated_mask = 0
        missing = []
        for (a, b), state in zip(pairs, states):
            if state == 0:
                missing.append((a, b))
            elif state == 1:
                outgoing[a].add(b)
                repeated_mask |= 1 << index[a, a, b]
            else:
                outgoing[b].add(a)
                repeated_mask |= 1 << index[a, b, b]
        allowed = sum(1 << j for j, triple in enumerate(triples)
                      if not any(set(triple) - {a} <= outgoing[a] for a in triple))
        for distinct in maximal_distinct(allowed):
            examined += 1
            maximal = True
            for a, b in missing:
                # Adding either arc must create an outgoing fan with an
                # existing distinct edge, otherwise this is not maximal.
                for source, target in ((a, b), (b, a)):
                    if not any(distinct >> tid[tuple(sorted((source, target, c)))] & 1
                               for c in outgoing[source]):
                        maximal = False
                        break
                if not maximal:
                    break
            if maximal:
                complete = repeated_mask | full_distinct[distinct]
                assert complete not in maximal_masks
                maximal_masks.add(complete)
    maps = [[index[tuple(sorted(p[v] for v in edge))] for edge in alphabet]
            for p in permutations(range(m))]
    remaining = set(maximal_masks)
    representatives = []
    while remaining:
        canonical = min(remaining)
        selected = [i for i in range(len(alphabet)) if canonical >> i & 1]
        orbit = {sum(1 << mapping[i] for i in selected) for mapping in maps}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        edges = [list(alphabet[i]) for i in selected]
        assert validate({"weights": [1] * m, "edges": edges})["valid"]
        for i, edge in enumerate(alphabet):
            if canonical >> i & 1:
                continue
            assert not validate({"weights": [1] * m, "edges": edges + [list(edge)]})["valid"]
        representatives.append({"mask": canonical, "orbit_size": len(orbit), "edges": edges})
    assert sum(row["orbit_size"] for row in representatives) == len(maximal_masks)
    return {
        "m": m,
        "edge_position_count": len(alphabet),
        "pair_state_count": 3 ** len(pairs),
        "maximal_distinct_candidates_examined": examined,
        "maximal_labeled_template_count": len(maximal_masks),
        "isomorphism_class_count": len(representatives),
        "direct_distinct_mask_submask_comparisons": distinct_checks,
        "all_representatives_literal_checked_and_maximal": True,
        "representative": representatives,
        "elapsed_seconds": round(perf_counter() - started, 6),
        "python_version": platform.python_version(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m", type=int, choices=range(1, 6), default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = classify(args.m)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "representative"}))


if __name__ == "__main__":
    main()
