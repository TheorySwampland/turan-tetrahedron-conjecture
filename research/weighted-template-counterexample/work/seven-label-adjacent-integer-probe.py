#!/usr/bin/env python3
"""Timing pilot replacing bordered Fraction solves by reviewed integer face checks."""
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import resource
import runpy
import time

HERE = Path(__file__).resolve().parent
F = runpy.run_path(str(HERE / 'seven-label-adjacent-fast-probe.py'))
C = F['C']
OLD = F['P']['OLD'].OLD
REVIEW = runpy.run_path(str(HERE / 'six-label-sparse-review.py'))


@lru_cache(maxsize=10000)
def copositive(matrix):
    if any(matrix[i][i] < 0 for i in range(len(matrix))):
        return False
    if all(x >= 0 for row in matrix for x in row):
        return True
    negative = [[x if i == j or x < 0 else 0 for j, x in enumerate(row)] for i, row in enumerate(matrix)]
    if OLD['psd'](negative) or OLD['psd'](matrix):
        return True
    try:
        REVIEW['copositive_by_principal_systems'](matrix)
    except AssertionError as error:
        if error.args and isinstance(error.args[0], tuple) and error.args[0][0] == 'negative principal face':
            return False
        raise
    return True


def main():
    started = time.process_time()
    deadline = started + 10
    baseline = json.loads((HERE / 'seven-label-adjacent-fast-probe.json').read_text())
    pool = F['directions']()
    rows = []
    counts = Counter()
    for original in baseline['sample']:
        mask = original['mask']
        arcs = [(a, b) for a, b in C.RINDEX if mask >> C.RINDEX[a, b] & 1]
        triples = [e for e in C.TRIPLES if mask >> C.INDEX[e] & 1]
        outgoing = [sum(1 << b for a, b in arcs if a == i) for i in range(7)]
        found = None
        finished = True
        for v, total, support, doubled in pool:
            if time.process_time() >= deadline:
                finished = False
                break
            counts['direction_considered'] += 1
            positions = range(7) if support.bit_count() > 1 else [i for i in range(7) if not support >> i & 1]
            if any(9 * ((outgoing[i] & support).bit_count() + (outgoing[i] & doubled).bit_count()) > 5 * total for i in positions):
                continue
            d, g, h = F['derivative'](arcs, triples, v)
            success = True
            for k in range(7):
                if not v[k]:
                    continue
                rest = [i for i in range(7) if i != k]
                matrix = tuple(tuple(row) for row in [[2*d] + [g[i] for i in rest]] +
                               [[g[i]] + [h[i][j] for j in rest] for i in rest])
                if not copositive(matrix):
                    success = False
                    break
            if success:
                found = v
                break
        row = {'mask': mask, 'direction': found,
               'status': 'certified' if found else 'pool_exhausted' if finished else 'unexamined'}
        if finished:
            assert row['status'] == original['status'] and list(found) == original['direction']
        rows.append(row)
        counts[row['status']] += 1
        if not finished:
            break
    result = {'scope': 'Integer-copositivity timing pilot replaying the exact same 256 samples and direction order',
              'sample_requested': len(baseline['sample']), 'sample_examined': len(rows), 'sample': rows,
              'count': dict(counts), 'all_finished_outcomes_equal_bordered_solver': True,
              'cpu_seconds': round(time.process_time() - started, 6),
              'max_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (HERE / 'seven-label-adjacent-integer-probe.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'sample'}, indent=2), flush=True)


if __name__ == '__main__':
    main()
