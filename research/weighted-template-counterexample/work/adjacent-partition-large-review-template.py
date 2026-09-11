"""Independent multiset and weighted-score audit of four realized templates."""

from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent


def main():
    started = time.process_time()
    source = HERE / 'adjacent-partition-large-template.json'
    data = json.loads(source.read_text())
    points = json.loads((HERE/'adjacent-partition-large-result.json').read_text())['exact_winners']
    for name, expected in data['source_sha256'].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest() == expected
    rows = []
    assert len(data['record']) == len(points) == 4
    for row, point in zip(data['record'], points):
        cert = row['certificate']
        weights = cert['weights']
        n = len(weights)
        assert all(type(w) is int and w > 0 for w in weights)
        edges = {tuple(e) for e in cert['edges']}
        assert len(edges) == len(cert['edges'])
        assert all(len(e) == 3 and e == tuple(sorted(e)) and 0 <= min(e) <= max(e) < n for e in edges)
        q = sum(weights)
        types = sorted(map(int, point['h']))
        normalized = list(map(F, point['core']))+[F(point['h'][str(s)]) for s in types]
        assert [F(w,q) for w in weights] == normalized
        assert all(F(point['Q'][str(s)]) == F(point['h'][str(s)])**2 for s in types)
        arcs = set()
        for edge in edges:
            multiplicity = Counter(edge)
            assert len(multiplicity) != 1
            if len(multiplicity) == 2:
                a = next(i for i,v in multiplicity.items() if v == 2)
                b = next(i for i,v in multiplicity.items() if v == 1)
                arcs.add((a,b))
        assert (1,2) in arcs and (2,1) not in arcs
        missing = []
        for i,j in combinations(range(n),2):
            assert int((i,j) in arcs)+int((j,i) in arcs) <= 1
            if (i,j) not in arcs and (j,i) not in arcs:
                missing.append((i,j))
        assert missing == [(0,1),(0,2)]
        for i,s in enumerate(types,3):
            assert s == sum(int((c,i) in arcs) << (2-c) for c in range(3))
        for (i,s),(j,t) in combinations(enumerate(types,3),2):
            assert F(point['flow'][f'{s},{t}']) == (normalized[i]*normalized[j] if (i,j) in arcs else 0)
            assert F(point['flow'][f'{t},{s}']) == (normalized[i]*normalized[j] if (j,i) in arcs else 0)
        eligible = {edge for edge in combinations(range(n),3)
                    if all(sum((v,u) in arcs for u in edge if u != v) < 2 for v in edge)}
        removed = set()
        if 5 in types:
            d = 3+types.index(5)
            cost = lambda e: weights[e[0]]*weights[e[1]]*weights[e[2]]
            removed.add(min(combinations((0,1,2,d),3),key=lambda e:(cost(e),e)))
        assert sorted(removed) == [tuple(e) for e in row['deleted_distinct_edge']]
        assert {e for e in edges if len(set(e)) == 3} == eligible-removed
        checked = 0
        for four in combinations_with_replacement(range(n),4):
            assert any(tuple(four[j] for j in range(4) if j != i) not in edges for i in range(4))
            checked += 1
        numerator = 0
        for edge in edges:
            coefficient = 6 if len(set(edge)) == 3 else 3
            numerator += coefficient*weights[edge[0]]*weights[edge[1]]*weights[edge[2]]
        density = F(numerator,q**3)
        assert density == F(point['strongest_upper']) == F(row['inspection']['density'])
        assert numerator == row['inspection']['K'] and q == row['inspection']['Q']
        assert checked == row['inspection']['checked_four_label_multisets']
        assert 9*numerator-5*q**3 < 0
        rows.append({'label_count':n, 'edge_count':len(edges), 'checked_four_multisets':checked,
                     'density':str(density), 'margin':str(density-F(5,9)),
                     'density_equals_complete_partition_upper':True, 'valid':True})
    total = sum(row['checked_four_multisets'] for row in rows)
    assert total == data['total_four_multisets'] == 2541
    output = {'passed':True, 'record':rows, 'total_four_multisets':total,
              'producer_source_sha256':data['source_sha256'],
              'template_result_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
              'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds':time.process_time()-started,
              'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'numerical_search_performed':False}
    (HERE/'adjacent-partition-large-review-template.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k not in ('record','producer_source_sha256')},indent=2))


if __name__ == '__main__':
    main()
