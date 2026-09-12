"""Fixed exact checks for the complete complementary-family proof; no search."""

from fractions import Fraction as Q
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
from time import process_time
import traceback


ROOT = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def polynomial_checks(P):
    x,y,z,v,r,a,b,di,dj,e,h,u = [P.var(i) for i in range(12)]
    lam = di+dj-2*e
    mass = a+b
    linear = 9*a*a-6*(mass+lam)*a
    f = lambda t: -3*t**3+3*(mass+lam)*t*t+linear*t
    checks = {'stationary_deletion':f(0)-f(a)-3*a*a*(b-a+lam)}
    rp, ri, q = di, dj, a
    da = v-q
    dp = y+z+rp+ri
    eligible = y+z+ri
    checks['delete_a_bracket'] = q-x+da+dp-2*eligible-(v-x-y-z+rp-ri)
    w, internal, beta = a, di, dj
    dc = u-w
    d_i = x+y+internal+beta
    eligible = x+y+beta
    checks['delete_c_bracket'] = w-z+dc+d_i-2*eligible-(u-x-y-z+internal-beta)
    c0 = y+2*(z-x)
    checks['last_P_weight_threshold'] = c0+v-(x+y+z)-(v+z-3*x)
    checks['first_P_weight_threshold'] = 2*(y+z)+c0-(3*y+4*z-2*x)
    checks['first_last_contradiction_margin'] = 3*y+4*z-2*x-(3*x-z)-3*y-5*(z-x)
    twice_vr = v*v-2*v*(y+z)+2*x*z
    t = (2*z+y)*v-2*x*z
    upper = 2*x*(v+z)-v*v
    checks['flip_threshold_T'] = y*v-v*v+twice_vr+t
    checks['deletion_threshold_U'] = twice_vr-2*v*v+2*v*(x+y+z)-upper
    checks['small_v_outgoing_mass'] = twice_vr-v*(v-y)+t
    checks['large_v_outgoing_mass'] = (x*twice_vr-2*x*v*(x-y)
        +v*(v-2*x)**2+(v-x)*upper)
    slack = a
    v_sub = c0+r+slack
    checks['first_compression_mass_margin'] = x+y+v_sub-z-(z-x+2*y+r+slack)
    assert all(not expression.c for expression in checks.values()), [k for k,p in checks.items() if p.c]
    return list(checks)


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    helper = load('complementary_frozen_helper', 'complementary-tail-check.py')
    receiver = load('complementary_frozen_receiver', 'quantitative-pair-check.py')
    identities = polynomial_checks(helper.P)
    objects = []
    def receive(weights, arcs):
        record = receiver.direct_template(list(weights), sorted(arcs))
        objects.append(record)
        return record

    def single_p_fixture(name, core, p, ow, jw):
        weights = core+[p]+ow+jw
        oo = list(range(4,4+len(ow)))
        jj = list(range(4+len(ow),len(weights)))
        tail = {(3,i) for i in oo} | {(i,3) for i in jj}
        for group in (oo,jj):
            tail.update(combinations(group,2))
            if len(group)>=3:
                tail.remove((group[0],group[-1]))
                tail.add((group[-1],group[0]))
        for index,i in enumerate(oo):
            for j in jj:
                tail.add((i,j) if index<len(oo)//2 else (j,i))
        types = ['100']+['001']*(len(weights)-4)
        return {'name':name,'weights':weights,'arcs':helper.arcs_for(types,tail),'O':oo,'J':jj,'P':[3]}

    profiles = [
        single_p_fixture('both_compression_stages',[60,30,90],54,[1,1,2,3],[10,11,12]),
        single_p_fixture('large_v_branch',[12,3,12],18,[1,1],[2,3]),
        single_p_fixture('empty_outgoing_subset',[2,1,2],4,[],[2,2]),
        single_p_fixture('empty_incoming_subset',[12,3,12],18,[1,1],[]),
    ]
    tail = {(3,4),(3,5),(6,3),(5,4),(4,6),(5,6)}
    profiles.append({'name':'multiple_P_transfer_calibration','weights':[2,1,3,4,1,3,2],
        'arcs':helper.arcs_for(['100','100','001','001'],tail),'O':[],'J':[5,6],'P':[3,4]})
    results = []
    total_steps = 0
    total_curves = 0
    for profile in profiles:
        weights, arcs = profile['weights'], profile['arcs']
        original = receive(weights,arcs)
        x,y,z = weights[:3]
        pp = profile['P']
        ii = [i for i in range(3,len(weights)) if i not in pp]
        pairs = [(0,j) for j in pp]+[(pp[0],1)]
        pairs += [(2,group[0]) for group in (profile['O'],profile['J']) if group]
        if len(pp)>1:
            pairs.append((pp[0],pp[-1]))
        curves = []
        for i,j in pairs:
            assert (i,j) in arcs
            di = sum(weights[k] for a,k in arcs if a==i and k!=j)
            dj = sum(weights[k] for a,k in arcs if a==j and k!=i)
            edge_set = set(map(tuple,original['edges']))
            e = sum(weights[k] for k in range(len(weights)) if k not in (i,j)
                and tuple(sorted((i,j,k))) in edge_set)
            pair_mass = weights[i]+weights[j]
            step = Q(pair_mass,3)
            values = []
            for index in range(4):
                test = list(map(Q,weights))
                test[i],test[j] = index*step,pair_mass-index*step
                values.append(receive(test,arcs)['ordered_numerator'])
            third = (values[3]-3*values[2]+3*values[1]-values[0])/(6*step**3)
            second = (values[2]-2*values[1]+values[0]-6*third*step**3)/(2*step**2)
            assert third==-3 and second==3*(pair_mass+di+dj-2*e)
            curves.append({'arc':[i,j],'outside_scores':[di,dj],'eligible_third_mass':e,
                'values_at_four_equispaced_points':values,'grid_step':step,
                'cubic_coefficient':third,'quadratic_coefficient':second})
        total_curves += len(curves)
        record = {'name':profile['name'],'original':original,'transfer_curves':curves}
        if len(pp)==1:
            v = weights[3]
            r = sum(weights[i] for i in profile['O'])
            u = sum(weights[i] for i in ii)
            t = (2*z+y)*v-2*x*z
            upper = 2*x*(v+z)-v*v
            assert 2*v*r==v*v-2*v*(y+z)+2*x*z and t>0 and upper>0
            assert r<x and u<x+y+z+v<2*(x+y+v)
            if v<=x:
                assert r==Q(v-y,2)-Q(t,2*v)
            else:
                assert r==x-y-Q((v-2*x)**2,2*x)-Q((v-x)*upper,2*x*v)
            current = weights.copy()
            steps = []
            def compress(indices,pool_mass,outside_out_mass,stage):
                nonlocal current,total_steps
                assert 2*outside_out_mass>=pool_mass
                while len(positive := [i for i in indices if current[i]>0])>1:
                    i,j = positive[:2]
                    before = receive(current,arcs)
                    first,second = current.copy(),current.copy()
                    first[i] += first[j]
                    first[j] = 0
                    second[j] += second[i]
                    second[i] = 0
                    endpoints = [receive(first,arcs),receive(second,arcs)]
                    chosen = max(range(2),key=lambda k:endpoints[k]['ordered_numerator'])
                    assert endpoints[chosen]['ordered_numerator']>before['ordered_numerator']
                    steps.append({'stage':stage,'pair':[i,j],'pool_mass':pool_mass,
                        'common_outside_out_mass_lower_bound':outside_out_mass,
                        'before':before['ordered_numerator'],
                        'endpoints':[end['ordered_numerator'] for end in endpoints],
                        'chosen_endpoint':chosen})
                    current = (first,second)[chosen]
                    total_steps += 1
            compress(profile['J'],u,x+y+v,'incoming_to_P')
            survivors_j = [i for i in profile['J'] if current[i]>0]
            if survivors_j:
                survivor = survivors_j[0]
                classes = [[i for i in profile['O'] if (i,survivor) in arcs],
                           [i for i in profile['O'] if (survivor,i) in arcs]]
            else:
                classes = [profile['O']]
            for group in classes:
                compress(group,r,x+y,'outgoing_from_P')
            positive = [i for i,w in enumerate(current) if w>0]
            relabel = {i:j for j,i in enumerate(positive)}
            final = receive([current[i] for i in positive],
                {(relabel[i],relabel[j]) for i,j in arcs if i in relabel and j in relabel})
            assert len(positive)<=7
            assert final['ordered_numerator']>=original['ordered_numerator']
            assert 9*final['ordered_numerator']<=5*sum(current)**3
            assert sum(current)==sum(weights)
            assert sum(current[i] for i in profile['O'])==r
            assert sum(current[i] for i in profile['J'])==u-r
            record.update({'u':u,'v':v,'r':r,'T':t,'U':upper,
                'r_bound_branch':'v<=x' if v<=x else 'v>=x','compression_steps':steps,'final':final})
        results.append(record)
    usage = resource.getrusage(resource.RUSAGE_SELF)
    peak = usage.ru_maxrss if sys.platform=='darwin' else 1024*usage.ru_maxrss
    assert peak<200*1024**2
    result = {'status':'PASS','scope':'eleven identities, five fixed actual fixtures, no search',
        'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'dependency_sha256':{name:sha256((ROOT/name).read_bytes()).hexdigest()
            for name in ('complementary-tail-check.py','quantitative-pair-check.py')},
        'polynomial_identities':identities,'fixtures':results,'receiver_objects':len(objects),
        'four_multisets_checked':sum(obj['four_multisets_checked'] for obj in objects),
        'transfer_curves':total_curves,'strict_compression_steps':total_steps,
        'receiver_records':objects,'process_cpu_seconds_before_export':process_time(),
        'peak_rss_bytes':peak,'resource_limit':'five-second process CPU cap; measured RSS checked below200MiB',
        'execution_ledger':'First and only mathematical invocation in this continuation; all analytic reviews used no execution.'}
    output = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'complementary-extremizer-result.json'
    output.write_text(json.dumps(receiver.encode(result),indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ('status','receiver_objects','four_multisets_checked',
        'transfer_curves','strict_compression_steps','process_cpu_seconds_before_export','peak_rss_bytes')}))


if __name__=='__main__':
    try:
        main()
    except BaseException:
        usage = resource.getrusage(resource.RUSAGE_SELF)
        number = 1+len(list(ROOT.glob('complementary-extremizer-failure-*.json')))
        record = {'status':'FAIL','source_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'error':traceback.format_exc(),'process_cpu_seconds_before_failure_export':process_time(),
            'peak_rss_bytes':usage.ru_maxrss if sys.platform=='darwin' else 1024*usage.ru_maxrss}
        (ROOT/f'complementary-extremizer-failure-{number}.json').write_text(json.dumps(record,indent=2)+'\n')
        raise
