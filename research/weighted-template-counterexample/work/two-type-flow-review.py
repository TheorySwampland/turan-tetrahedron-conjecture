"""Independent exact fixture audit of the two-group real-flow criterion."""

from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement, product
import json
from math import isqrt
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location('reviewed_two_group_flow', HERE/'two-type-flow.py')
primary = module_from_spec(SPEC)
SPEC.loader.exec_module(primary)


def root_interval(value, bits):
    """Rational enclosing interval, including exact rational square roots."""
    n, d = isqrt(value.numerator), isqrt(value.denominator)
    if n*n == value.numerator and d*d == value.denominator:
        return F(n,d), F(n,d)
    scale = 1 << bits
    lower = isqrt(value.numerator*scale*scale//value.denominator)
    return F(lower,scale), F(lower+1,scale)


def radical_decision(p, q, c):
    """Compare radicals using certified intervals, without the quartic."""
    for bits in (8,16,32,64,128):
        pl, pu = root_interval(p,bits)
        ql, qu = root_interval(q,bits)
        if (1+pu)*(1+qu) <= c:
            return True
        if (1+pl)*(1+ql) > c:
            return False
    raise AssertionError('Unresolved radical comparison fixture')


def main():
    start = time.process_time()
    record_path = HERE/'two-type-flow-result.json'
    saved = json.loads(record_path.read_text())
    source_hash = hashlib.sha256((HERE/'two-type-flow.py').read_bytes()).hexdigest()
    assert saved['source_sha256'] == source_hash
    count = {}
    cases = 0
    for p,q,c in product((F(i,10) for i in range(1,11)),
                          (F(i,10) for i in range(1,11)),
                          (F(2)+F(i,8) for i in range(17))):
        expected = radical_decision(p,q,c)
        moment, other = (1+p)/2, (1+q)/2
        a = c/4
        assert primary.feasible(1,moment,1,other,a) == expected
        assert primary.feasible(1,other,1,moment,1-a) == expected
        h,H = F(2,5),F(3,7)
        assert primary.feasible(h,moment*h*h,H,other*H*H,a*h*H) == expected
        z = c-1
        d = z*z+q-p*(1+q)
        expanded = z**4-2*(p+q+p*q)*z*z-8*p*q*z+(p-q)**2-2*p*q*(p+q)+p*p*q*q
        assert d*d-4*q*(z+p)**2 == expanded
        cases += 1
    count['independent_radical_interval_cases'] = cases
    count['scaled_or_reversed_decision_calls'] = 3*cases
    cases = 0
    for u,v in product((F(i,10) for i in range(1,11)),repeat=2):
        threshold = (1+u)*(1+v)/4
        for a in (threshold,1-threshold):
            assert primary.feasible(1,(1+u*u)/2,1,(1+v*v)/2,a)
            cases += 1
    count['exact_radical_boundary_cases'] = cases
    cases = 0
    for f,ratio in product((F(0),F(1,7),F(1,2),F(2,3),F(1)),
                           (F(i,17) for i in range(1,18))):
        s = f*f+(1-f)**2
        target = s*ratio
        reciprocal = s/target
        n = (reciprocal.numerator+reciprocal.denominator-1)//reciprocal.denominator
        if n == 1:
            assert target == s
        else:
            lam2 = (n*target/s-1)/(n-1)
            assert 0 <= lam2 < 1
            assert s*(1+(n-1)*lam2)/n == target
        cases += 1
    count['common_parameter_moment_splits'] = cases
    cases = 0
    for moment,other,a in product((F(1,2),F(1,3),F(1,11)),
                                  (F(1,5),F(2,3),F(1)),
                                  (F(0),F(1,13),F(6,13),F(1))):
        assert primary.feasible(F(2,5),moment*F(4,25),F(3,7),other*F(9,49),a*F(6,35))
        cases += 1
    count['low_moment_cases'] = cases
    for row in saved['heavy_path_fixture']:
        x,y = list(map(F,row['X'])),list(map(F,row['Y']))
        h,H = sum(x),sum(y)
        assert h == F(2,5) and H == F(3,5)
        q,r = sum(v*v for v in x),sum(v*v for v in y)
        assert q == F(row['Q']) and r == F(row['R'])
        assert min(x+y) >= 0 and 2*q > h*h and 2*r > H*H
        t = x[2]/(h-x[0]) if h != x[0] else y[2]/(H-y[0]) if H != y[0] else F(0)
        assert x[1:] == [(h-x[0])*(1-t),(h-x[0])*t]
        assert y[1:] == [(H-y[0])*(1-t),(H-y[0])*t]
        reverse = sum(x[i]*y[j] for i in range(3) for j in range(3)
                      if (i,j) in ((2,0),(0,2),(2,2)))
        assert reverse == F(row['flow_Y_to_X'])
        assert reverse == t*(y[0]*(h-x[0])+x[0]*(H-y[0]))+t*t*(h-x[0])*(H-y[0])
        assert radical_decision(2*q/(h*h)-1,2*r/(H*H)-1,4*max(reverse,h*H-reverse)/(h*H))
    count['primary_path_records_replayed'] = len(saved['heavy_path_fixture'])
    false_points = []
    for moment,a,slack in ((F(3,5),F(1,2),F(7,50)),(F(4,5),F(77,100),F(29,5000))):
        assert a*a+(1-a)**2-moment*moment == slack > 0
        assert not radical_decision(2*moment-1,2*moment-1,4*max(a,1-a))
        assert not primary.feasible(1,moment,1,moment,a)
        false_points.append({'Q':str(moment),'R':str(moment),'A':str(a),'old_pair_atom_slack':str(slack)})
    bad = [(0,1,1,1,0),(1,0,1,1,0),(1,2,1,1,0),(1,1,0,1,0),
           (1,1,1,0,0),(1,1,1,2,0),(1,1,1,1,-1),(1,1,1,1,2)]
    assert all(not primary.feasible(*row) for row in bad)
    count['invalid_domain_cases'] = len(bad)
    lists = [w for n in (1,2,3) for w in combinations_with_replacement((1,2,5),n)]
    orientations = sum(1 << (len(x)*len(y)) for x,y in product(lists,repeat=2))
    distinct = 0
    for x,y in product(lists,repeat=2):
        values = {0}
        for a,b in product(x,y):
            values |= {v+a*b for v in values}
        distinct += len(values)
    assert len(lists)**2 == saved['count']['weight_list_pair'] == 361
    assert orientations == saved['count']['bipartite_orientation'] == 60098
    assert distinct == saved['count']['distinct_flow_with_fixed_weight_lists'] == 6313
    joint_path = HERE/'two-type-flow-joint-result.json'
    joint = json.loads(joint_path.read_text())
    for name,expected in joint['source_sha256'].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest() == expected
    assert joint['mass'] == ['1']*3 and joint['second_moment'] == ['17/25']*3
    heavy,residual = F(4,5),F(1,5)
    assert heavy+residual == 1 and heavy*heavy+residual*residual == F(17,25)
    assert (2*heavy-1)**2 == 2*F(17,25)-1
    for row in joint['pair']:
        a = F(row['forward'])
        assert F(row['reverse']) == 1-a
        assert max(a,1-a) >= heavy*heavy
        assert radical_decision(F(9,25),F(9,25),4*max(a,1-a))
        assert primary.feasible(1,F(17,25),1,F(17,25),a)
        assert F(row['old_pair_atom_slack']) == a*a+(1-a)**2-F(17,25)**2 > 0
    assert joint['forced_atom_weights_per_group'] == ['4/5','1/5']
    subset = {F(0)}
    for a,b in product((heavy,residual),repeat=2):
        subset |= {v+a*b for v in subset}
    assert sorted(subset) == list(map(F,joint['all_16_orientation_flow_values']))
    assert len(subset) == joint['distinct_flow_count'] == 12
    assert joint['orientation_count'] == 16
    assert F(7,10) not in subset and (F(7,10)*25).denominator == 2
    assert all((v*25).denominator == 1 for v in subset)
    assert joint['third_pair_flow_attainable_with_forced_atoms'] is False
    assert joint['simultaneously_realizable'] is False
    output = {'passed':True, 'count':count, 'false_points':false_points,
              'primary_orientation_coverage':orientations,'primary_distinct_flow_cases':distinct,
              'primary_decision_calls_for_flow_cases':2*distinct,
              'joint_obstruction_review':{'pairwise_criteria_passed':3,
                  'orientation_count':16,'distinct_subset_sums':12,
                  'third_pair_flow_in_subset_sums':False,
                  'source_sha256':joint['source_sha256'],
                  'result_sha256':hashlib.sha256(joint_path.read_bytes()).hexdigest()},
              'primary_source_sha256':source_hash,
              'primary_result_sha256':hashlib.sha256(record_path.read_bytes()).hexdigest(),
              'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds':time.process_time()-start,
              'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'numerical_search_performed':False}
    (HERE/'two-type-flow-review-result.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
