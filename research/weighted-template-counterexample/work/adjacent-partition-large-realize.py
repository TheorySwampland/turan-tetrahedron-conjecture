"""Realize the retained all-singleton type incumbents as exact finite templates."""

from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from math import lcm
from pathlib import Path
import resource
import time

from template import inspect

HERE = Path(__file__).resolve().parent


def realize(point):
    types = sorted(map(int, point['h']))
    weights = list(map(F, point['core'])) + [F(point['h'][str(s)]) for s in types]
    assert min(weights) > 0 and sum(weights) == 1
    assert all(F(point['Q'][str(s)]) == F(point['h'][str(s)]) ** 2 for s in types)
    arcs = {(1, 2)}
    for i, sigma in enumerate(types, 3):
        for core in range(3):
            arcs.add((core, i) if sigma >> (2 - core) & 1 else (i, core))
    for (i, sigma), (j, rho) in combinations(enumerate(types, 3), 2):
        a, b = F(point['flow'][f'{sigma},{rho}']), F(point['flow'][f'{rho},{sigma}'])
        assert a + b == weights[i] * weights[j] and a * b == 0
        arcs.add((i, j) if a else (j, i))
    distinct = {e for e in combinations(range(len(weights)), 3)
                if not any(all((a, b) in arcs for b in e if b != a) for a in e)}
    cost = lambda e: weights[e[0]] * weights[e[1]] * weights[e[2]]
    removed = []
    if 5 in types:
        d = 3 + types.index(5)
        removed = [min(combinations((0, 1, 2, d), 3), key=lambda e: (cost(e), e))]
        distinct.difference_update(removed)
    repeated = {tuple(sorted((a, a, b))) for a, b in arcs}
    denominator = lcm(*(w.denominator for w in weights))
    artifact = {'weights': [int(w * denominator) for w in weights],
                'edges': [list(e) for e in sorted(distinct | repeated)]}
    checked = inspect(artifact)
    assert checked['valid'] and not checked['counterexample']
    assert F(checked['density']) == F(point['strongest_upper'])
    return {'positive_tail_types': types, 'certificate': artifact, 'inspection': checked,
            'deleted_distinct_edge': [list(e) for e in removed],
            'density_equals_complete_partition_upper': True}


def main():
    started = time.process_time()
    source = HERE / 'adjacent-partition-large-result.json'
    data = json.loads(source.read_text())
    rows = [realize(p) for p in data['exact_winners']]
    result = {'scope': 'Exact finite realizations of the four retained large-type incumbents',
              'record': rows, 'counterexample_found': False,
              'total_four_multisets': sum(r['inspection']['checked_four_label_multisets'] for r in rows),
              'source_sha256': {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                                for name in ('adjacent-partition-large-realize.py',
                                             'adjacent-partition-large-result.json', 'template.py')},
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (HERE / 'adjacent-partition-large-template.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'record'}, indent=2))


if __name__ == '__main__':
    main()
