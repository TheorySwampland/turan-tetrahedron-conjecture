#!/usr/bin/env python3
"""Counting-only feasibility probe; no new template classification or theorem."""
from collections import Counter
from itertools import combinations, permutations
import json
from pathlib import Path
import resource
import time

from six_label_five_missing import PAIRS, PAIR_INDEX, TRIPLES, TINDEX, FORBIDDEN
from six_label_three_missing import minimal_covers


def main():
    start = time.process_time()
    deadline = start + 10
    remaining = set(range(1 << 15))
    catalog = []
    while remaining:
        mask = min(remaining)
        missing = [p for i, p in enumerate(PAIRS) if mask >> i & 1]
        orbit = {sum(1 << PAIR_INDEX[tuple(sorted((p[a], p[b])))] for a, b in missing)
                 for p in permutations(range(6))}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        catalog.append((mask, missing, len(orbit)))
    graph_count = Counter(len(missing) for _, missing, _ in catalog)
    assert sum(size for _, _, size in catalog) == 32768
    assert len(catalog) == 156
    rows = []
    stopped = False
    for mask, missing, orbit_size in sorted(catalog, key=lambda row: (len(row[1]), row[0])):
        r = len(missing)
        if r < 6:
            continue
        pairs = [p for p in PAIRS if p not in missing]
        maximal_count = survivor_count = orientation_count = maximum_branch = 0
        minimal_covers.cache_clear()
        for code in range(1 << len(pairs)):
            if time.process_time() >= deadline:
                stopped = True
                break
            arcs = {(b, a) if code >> j & 1 else (a, b) for j, (a, b) in enumerate(pairs)}
            eligible = sum(1 << j for j, e in enumerate(TRIPLES)
                           if not any(all((a, b) in arcs for b in e if b != a) for a in e))
            clauses = tuple(q for q in FORBIDDEN if q & eligible == q)
            covers = minimal_covers(clauses)
            # Adding a->b on a missing pair is illegal precisely when H contains
            # abc for an already present a->c. Count only; store no templates.
            blocked = [sum(1 << TINDEX[tuple(sorted((a, b, c)))]
                           for c in range(6) if c not in (a, b) and (a, c) in arcs)
                       for i, j in missing for a, b in ((i, j), (j, i))]
            maximal_count += len(covers)
            maximum_branch = max(maximum_branch, len(covers))
            if all(blocked):
                survivor_count += sum(all((eligible ^ cover) & q for q in blocked) for cover in covers)
            orientation_count += 1
        rows.append({'missing_pair_count': r, 'graph_mask': mask,
                     'labeled_missing_graph_count': orbit_size,
                     'orientation_count': orientation_count,
                     'orientation_total': 1 << len(pairs),
                     'maximal_H_labeled_count': maximal_count,
                     'arc_maximal_labeled_count': survivor_count,
                     'maximum_cover_branch_count': maximum_branch,
                     'complete': orientation_count == 1 << len(pairs)})
        if stopped:
            break
    aggregate = []
    for r in range(6, 16):
        selected = [row for row in rows if row['missing_pair_count'] == r]
        aggregate.append({'missing_pair_count': r, 'missing_graph_class_count': graph_count[r],
                          'orientation_total': graph_count[r] * (1 << (15 - r)),
                          'completed_graph_count': sum(row['complete'] for row in selected),
                          'observed_maximal_H_labeled_count': sum(row['maximal_H_labeled_count'] for row in selected),
                          'observed_arc_maximal_labeled_count': sum(row['arc_maximal_labeled_count'] for row in selected),
                          'complete': len(selected) == graph_count[r] and all(row['complete'] for row in selected)})
    result = {'scope': 'Counting-only producer feasibility estimate, not an independently reviewed classification or weight bound',
              'all_graph_orbit_count': len(catalog),
              'graph_count_by_missing_pair_count': dict(sorted(graph_count.items())),
              'layer': aggregate, 'family': rows, 'stopped_at_cpu_limit': stopped,
              'cpu_seconds': round(time.process_time() - start, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    path = Path(__file__).with_name('six-label-next-count.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'family'}, indent=2))


if __name__ == '__main__':
    main()
