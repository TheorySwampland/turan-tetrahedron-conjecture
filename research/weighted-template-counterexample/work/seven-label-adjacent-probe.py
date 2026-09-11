#!/usr/bin/env python3
"""Small timing probe, not a complete seven-label weight-bound campaign."""
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import time
import resource

import seven_label_adjacent as C
import six_label_sparse as OLD


def merge(mask):
    for a, b in sorted(C.MISSING):
        if all(((mask >> C.RINDEX[a, k]) & 1) + ((mask >> C.RINDEX[b, k]) & 1)
               >= 2 * ((mask >> C.INDEX[tuple(sorted((a, b, k)))]) & 1)
               for k in range(7) if k not in (a, b)):
            return [a, b]


def derivative(mask, v):
    total = sum(v)
    d = 5 * total ** 3
    g = [15 * total ** 2] * 7
    h = [[30 * total] * 7 for _ in range(7)]
    for j, edge in enumerate(C.ALPHABET):
        if not mask >> j & 1:
            continue
        coefficient = 54 if len(set(edge)) == 3 else 27
        d -= coefficient * v[edge[0]] * v[edge[1]] * v[edge[2]]
        for p in range(3):
            other = [q for q in range(3) if q != p]
            g[edge[p]] -= coefficient * v[edge[other[0]]] * v[edge[other[1]]]
            for q in other:
                h[edge[p]][edge[q]] -= coefficient * v[edge[3-p-q]]
    return d, g, h


@lru_cache(maxsize=2000)
def copositive(matrix):
    if any(matrix[i][i] < 0 for i in range(7)):
        return False
    return OLD.OLD['quadratic_certificate']([list(row) for row in matrix]) is not None


def main():
    started = time.process_time()
    deadline = started + 14
    classification = json.loads((C.HERE / 'seven-label-adjacent-class.json').read_text())
    remaining = []
    merge_count = 0
    for mask, _, extension in classification['record']:
        if extension:
            continue
        if merge(mask):
            merge_count += 1
        else:
            remaining.append(mask)
    sample = [remaining[len(remaining) * i // 256] for i in range(256)]
    count = Counter()
    outcomes = []
    ray_started = time.process_time()
    for mask in sample:
        if time.process_time() >= deadline:
            break
        d, g, h = derivative(mask, [1] * 7)
        success = True
        for k in range(7):
            rest = [i for i in range(7) if i != k]
            matrix = tuple(tuple(row) for row in [[2*d] + [g[i] for i in rest]] +
                           [[g[i]] + [h[i][j] for j in rest] for i in rest])
            count['remainder_attempt_count'] += 1
            if not copositive(matrix):
                success = False
                break
        count['all_one_ray_pass' if success else 'all_one_ray_not_certified'] += 1
        outcomes.append([mask, success])
    result = {'scope': 'Complete merge count and evenly spaced 256-class all-one-ray timing sample; no complete survivor bound',
              'fully_maximal_survivor_count': classification['fully_maximal_survivor_class_count'],
              'convex_merge_count': merge_count, 'nonmerge_count': len(remaining),
              'sample_requested': 256, 'sample_examined': len(outcomes), 'sample': outcomes,
              'count': dict(count), 'ray_cpu_seconds': round(time.process_time() - ray_started, 6),
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'caveat': 'A failed all-one ray is not an exhausted ray search or a counterexample.'}
    (C.HERE / 'seven-label-adjacent-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'sample'}, indent=2))


if __name__ == '__main__':
    main()
