"""Independently replay the frozen large partition incumbents; no search."""

from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("frozen_large_partition", HERE / "adjacent-partition-large.py")
producer = module_from_spec(SPEC)
SPEC.loader.exec_module(producer)


def energy(masses, moments, flows):
    answer = F(0)
    for b, mass in masses.items():
        q = moments[b]
        other = [c for c in masses if c != b]
        out = sum(flows[b, c] for c in other)
        ext = sum(masses[c] for c in other)
        extq = sum(moments[c] for c in other)
        m = max(q*q/mass, (3*mass*q-mass**3)/2)
        internal = max(F(4, 9)*mass**3, m+F(3, 4)*(mass**2-q)**2/mass)
        target = sum(max(flows[b, c]**2/mass,
                         masses[c]*flows[b, c]-mass*(masses[c]**2-moments[c])/2)
                     for c in other)
        psi = max(out**2/mass, ext*out-mass*(ext**2-extq)/2, target)
        gamma = 3*max(F(0), out**2/ext-ext*q) if ext else F(0)
        jensen = m+3*((mass**2-q)/2+out)**2/mass
        answer += max(jensen, internal+3*psi+gamma)
    return answer


def verify(row, floating, deadline):
    core = [F(s) for s in row['core']]
    h = {int(s): F(v) for s, v in row['h'].items()}
    q = {int(s): F(v) for s, v in row['Q'].items()}
    flow = {tuple(map(int, pair.split(','))): F(v) for pair, v in row['flow'].items()}
    assert producer.BASE.rationalize(floating) == (core, h, q, flow)
    assert set(h) == set(q) == set(floating['types'])
    assert sum(core)+sum(h.values()) == 1 and min(core+list(h.values())) > 0
    assert all(0 < q[s] <= h[s]**2 for s in h)
    assert row['ratios'] == {str(s): str(q[s]/h[s]**2) for s in h}
    atom = {}
    assert set(flow) == {(s, t) for s in h for t in h if s != t}
    for s, t in combinations(h, 2):
        assert min(flow[s, t], flow[t, s]) >= 0
        assert flow[s, t]+flow[t, s] == h[s]*h[t]
        slack = flow[s, t]**2+flow[t, s]**2-q[s]*q[t]
        assert slack >= 0
        atom[f'{s},{t}'] = str(slack)
    assert atom == row['pair_atom_slack']
    ell = {s: sum(core[i] for i in range(3) if not s >> (2-i) & 1) for s in h}
    offset = sum(6*ell[s]*((h[s]**2-q[s])/2+sum(flow[s,t] for t in h if t != s))
                 +3*h[s]*ell[s]**2 for s in h)
    x, y, z = core
    score = [sum(h[s] for s in h if s >> (2-i) & 1) for i in range(3)]
    score[1] += z
    core_r = (x+y+z)**3-3*y*z*(2*x+y+z)
    penalty = 6*min(x*y*z, min(x*y, x*z, y*z)*h.get(5, F(0)))
    constant = 1-core_r-3*sum(w*p*p for w,p in zip(core,score))-penalty-offset
    parts, values = set(), []
    for saved in row['partition_upper']:
        assert time.process_time() < deadline, 'Exact replay CPU cap reached'
        partition = tuple(tuple(block) for block in saved['partition'])
        assert all(block and tuple(sorted(block)) == block for block in partition)
        assert sorted(s for block in partition for s in block) == sorted(h)
        canonical = tuple(sorted(partition))
        assert canonical not in parts
        parts.add(canonical)
        mass = {i: sum(h[s] for s in block) for i, block in enumerate(partition)}
        moment = {i: sum(q[s] for s in block) for i, block in enumerate(partition)}
        transfer = {(i,j): sum(flow[s,t] for s in left for t in right)
                    for i,left in enumerate(partition) for j,right in enumerate(partition) if i != j}
        upper = constant-energy(mass, moment, transfer)
        assert upper == F(saved['upper'])
        assert upper-F(5,9) == F(saved['margin'])
        values.append(upper)
    assert len(parts) == {5:52, 6:203, 7:877, 8:4140}[len(h)]
    strongest = min(values)
    assert strongest == F(row['strongest_upper'])
    assert strongest-F(5,9) == F(row['strongest_margin'])
    assert (strongest > F(5,9)) == row['positive_relaxation_gap']
    heavy = {}
    for s in h:
        if q[s] > h[s]**2/2:
            lower, upper = h[s]/2, h[s]
            for _ in range(36):
                mid = (lower+upper)/2
                if mid**2+(h[s]-mid)**2 < q[s]:
                    lower = mid
                else:
                    upper = mid
            heavy[s] = lower
    violations = []
    for s,t in combinations(heavy, 2):
        if heavy[s]*heavy[t] >= max(flow[s,t], flow[t,s]):
            violations.append({'types':[s,t], 'atom_mass_lower':[str(heavy[s]),str(heavy[t])],
                               'product_lower':str(heavy[s]*heavy[t]),
                               'largest_directional_flow':str(max(flow[s,t],flow[t,s]))})
    assert violations == row['heavy_atom_realizability_violation']
    point = producer.Point(tuple(floating['types']), floating['masses'], floating['ratios'], floating['parameters'])
    cached = [point.upper(p) for p in producer.PARTITIONS[len(h)]]
    eager, _, _, eager_values = producer.BASE.evaluate(tuple(floating['types']), floating['masses'],
                                                       floating['ratios'], floating['parameters'])
    discrepancy = max(abs(a-b) for a,b in zip(cached,eager_values))
    assert discrepancy < 2e-14
    assert min(cached) == floating['upper_value']
    assert abs(eager-floating['upper_value']) < 2e-14
    return {'types':list(h), 'exact_partition_count':len(parts), 'exact_margin':str(strongest-F(5,9)),
            'maximum_cached_eager_float_difference':discrepancy,
            'all_saved_fields_reproduced':True}


def main():
    started, wall = time.process_time(), time.monotonic()
    source = HERE / 'adjacent-partition-large-result.json'
    record = json.loads(source.read_text())
    for name, expected in record['source_sha256'].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest() == expected
    rows = [verify(row, floating, started+9.5)
            for row, floating in zip(record['exact_winners'], record['floating_winners'])]
    assert len(rows) == 4 and [len(r['types']) for r in rows] == [5,6,7,8]
    assert sum(r['exact_partition_count'] for r in rows) == 5272
    assert record['positive_exact_count'] == sum(F(r['exact_margin']) > 0 for r in rows)
    count = record['counter']
    family = record['per_family_count']
    assert len(family) == record['started_type_supports'] == record['fully_evaluated_type_supports'] == 93
    assert sum(r['proposals'] for r in family.values()) == count['proposals']
    starts = sum(r['started'] for r in family.values())
    assert starts+count['accepted_proposals'] == count['fully_evaluated_points']
    assert count['proposals'] == count['accepted_proposals']+count['lazy_rejections']+count['incomplete_due_to_cpu']
    result = {'passed':True, 'exact_incumbent_count':4, 'exact_partition_count':5272,
              'incumbent':rows, 'started_restarts':starts,
              'completed_restarts':sum(r['completed'] for r in family.values()),
              'source_sha256':record['source_sha256'],
              'result_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
              'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds':time.process_time()-started, 'wall_seconds':time.monotonic()-wall,
              'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'numerical_search_performed':False}
    (HERE/'adjacent-partition-large-review-result.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('incumbent','source_sha256')},indent=2))


if __name__ == '__main__':
    main()
