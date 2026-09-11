"""Independent exact arithmetic review of tournament stability and frontier."""

from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
import json
from math import isqrt
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = spec_from_file_location(name, HERE/filename)
    result = module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


frontier = module('frontier_under_review', 'tournament-moment-frontier.py')
previous = module('previous_internal_bound', 'tail-moment-bound.py')


def energy(weights, arcs):
    scores = [sum(weights[j] for j in range(len(weights)) if (i,j) in arcs)
              for i in range(len(weights))]
    cubic = sum(w*w*w for w in weights)
    return cubic+3*sum(w*d*d for w,d in zip(weights,scores)),scores


def compositions(total, n):
    if n == 1:
        yield (total,)
    else:
        for first in range(1,total-n+2):
            for rest in compositions(total-first,n-1):
                yield (first,)+rest


def main():
    started = time.process_time()
    primary_path = HERE/'tournament-moment-frontier.json'
    primary = json.loads(primary_path.read_text())
    assert primary['source_sha256'] == hashlib.sha256((HERE/'tournament-moment-frontier.py').read_bytes()).hexdigest()
    count = {'composition_tournaments':0,'strict_source_flips':0,
             'scaled_tangent_gap_identities':0,'exact_two_atom_minima':0,
             'radical_comparator_cases':0,'derivative_interval_cases':0}
    pairs = tuple(combinations(range(4),2))
    for weights in compositions(11,4):
        h,q = sum(weights),sum(w*w for w in weights)
        for mask in range(64):
            arcs = {(j,i) if mask >> k & 1 else (i,j) for k,(i,j) in enumerate(pairs)}
            value,scores = energy(weights,arcs)
            exact_target = F(4,9)+F(5,4)*(F(q,h*h)-F(1,3))**2
            assert F(value,h**3) > exact_target
            assert frontier.stability_lower(h,q) == h**3*exact_target
            assert value >= frontier.internal_lower(h,q) >= previous.internal_lower(h,q)
            for a,wa in enumerate(weights):
                if 3*wa < 2*h:
                    continue
                for b,wb in enumerate(weights):
                    if (b,a) not in arcs:
                        continue
                    changed = (arcs-{(b,a)})|{(a,b)}
                    new,_ = energy(weights,changed)
                    delta = 3*wa*wb*(2*(scores[a]-scores[b])+wa+wb)
                    assert new-value == delta <= 3*wa*wb*(2*h-3*wa-wb) < 0
                    count['strict_source_flips'] += 1
            count['composition_tournaments'] += 1
        assert time.process_time()-started < 8
    # Equality with arbitrary zero padding, and coefficient optimality.
    for weights,arcs in [((F(7,5),0,0),{(0,1),(1,2),(2,0)}),
                          ((2,2,2,0),{(0,1),(1,2),(2,0),(0,3),(3,1),(2,3)})]:
        value,_ = energy(weights,arcs)
        h,q = sum(weights),sum(w*w for w in weights)
        assert value == frontier.stability_lower(h,q)
    assert (F(1)-F(4,9))/(F(1)-F(1,3))**2 == F(5,4)
    assert frontier.internal_lower(0,0) == frontier.stability_lower(0,0) == 0
    assert frontier.internal_lower(F(3,7),0) == F(3,4)*F(3,7)**3
    assert frontier.internal_lower(F(3,7),F(9,49),anchors=()) == F(3,7)**3
    # Exact rational contact points and the independent factored tangent gap.
    for h,u,v in product((F(1,7),F(1),F(5,3)),
                          (F(i,23) for i in range(11,24)),
                          frontier.TANGENT_ANCHORS):
        a,c = h*(1+u)/2,h*(1-u)/2
        q = a*a+c*c
        actual,_ = energy((a,c),{(0,1)})
        phi = h**3*(5+3*u*u-3*u+3*u**3)/8
        assert actual == phi
        assert frontier.frontier_equal(h,q,actual)
        assert frontier.frontier_accepts(h,q,actual)
        assert not frontier.frontier_accepts(h,q,actual-h**3/F(10000))
        assert frontier.frontier_accepts(h,q,actual+h**3/F(10000))
        tangent = frontier.frontier_tangent(h,q,v)
        gap = 3*h**3*(u-v)**2*(2*u*v+1+v*v)/(16*v)
        assert actual-tangent == gap >= 0
        assert frontier.internal_lower(h,q) <= actual
        count['scaled_tangent_gap_identities'] += 1
        count['exact_two_atom_minima'] += 1
    # Independently bracket nonsquare frontiers with rational energies.
    for h,q0 in product((F(1,7),F(1),F(5,3)),(F(3,5),F(2,3),F(7,10),F(9,10))):
        q = h*h*q0
        rad = 2*q-h*h
        scale = 1 << 40
        integer = isqrt(rad.numerator*scale*scale//rad.denominator)
        lo,hi = F(integer,scale),F(integer+1,scale)
        assert lo*lo < rad < hi*hi
        base,coef = (h**3+3*h*q)/4,3*(h*h-q)/4
        below,above = base-coef*hi,base-coef*lo
        assert not frontier.frontier_accepts(h,q,below)
        assert frontier.frontier_accepts(h,q,above)
        assert not frontier.frontier_equal(h,q,below)
        assert not frontier.frontier_equal(h,q,above)
        assert frontier.frontier_parameters(h,q) == (base,coef,rad)
        count['radical_comparator_cases'] += 1
    # An independent expanded numerator differentiates L at fixed q.
    for a,rho in product((F(23,30),F(4,5),F(5,6),F(9,10)),
                          (F(0),F(1,4),F(1,2),F(3,4),F(1))):
        c = 1-a
        q = a*a+rho*c*c
        if q < F(3,5):
            continue
        t,u = q-a*a,(q-a*a)/c
        assert 0 <= t <= c*c and 0 <= u <= c
        numerator = 1+3*q*q+8*a-(30+6*q)*a*a+36*a**3-12*a**4
        derivative_numerator = 8-2*(30+6*q)*a+108*a*a-48*a**3
        direct_l = a**3+3*a*c*c+c**3/4+3*t*t/(4*c)
        assert numerator/(4*c) == direct_l
        derivative = (c*derivative_numerator+numerator)/(4*c*c)
        displayed = 3*a*a-6*a*c+F(9,4)*c*c-3*a*u+F(3,4)*u*u
        assert derivative == displayed
        assert derivative-3*(5*a*a-5*a+1) == (c-u)*(3*a-F(3,4)*(c+u)) >= 0
        assert derivative > 0
        count['derivative_interval_cases'] += 1
    # Below-threshold construction, evaluated directly from its three scores.
    weights = (135,52,3)
    h = sum(weights)
    scores = (55,3,0)
    actual = F(sum(w**3+3*w*d*d for w,d in zip(weights,scores)),h**3)
    moment = F(sum(w*w for w in weights),h*h)
    pair = F(7**3+3**3+3*7*3**2,10**3)
    assert moment == F(29,50) and actual == F(3827539,6859000)
    assert pair == F(559,1000) and pair-actual == F(3321,3429500) > 0
    saved_obstruction = primary['below_threshold_obstruction']
    assert F(saved_obstruction['q']) == moment
    assert F(saved_obstruction['pair_energy']) == pair
    assert F(saved_obstruction['transitive_energy']) == actual
    assert F(saved_obstruction['energy_decrease']) == pair-actual
    output = {'passed':True,'count':count,'equality_cases':'Singleton and balanced directed C3, with zero padding',
              'tangent_gap_factor':'3*h^3*(u-v)^2*(2*u*v+1+v^2)/(16*v)',
              'below_threshold_obstruction':{'q':str(moment),'energy':str(actual),'pair_energy':str(pair),'decrease':str(pair-actual)},
              'source_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                  ('tournament-moment-frontier.py','tournament-moment-frontier.json','tail-moment-bound.py')},
              'review_source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'cpu_seconds':time.process_time()-started,
              'peak_rss_bytes':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'producer_fixture_functions_called':False,'numerical_search_performed':False}
    (HERE/'tournament-moment-frontier-review-result.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
