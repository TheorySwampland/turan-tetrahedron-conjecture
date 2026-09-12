"""Exact complementary-tail identities and fixed fixtures; no search."""

from collections import defaultdict
from fractions import Fraction as R
from hashlib import sha256
from itertools import combinations
import importlib.util
import json
from pathlib import Path
import resource
import sys
from time import process_time


class P:
    def __init__(self, x=0):
        self.c = x if isinstance(x, dict) else {(0,) * 12: R(x)}
        self.c = {k: v for k, v in self.c.items() if v}

    @classmethod
    def var(cls, i):
        e = [0] * 12
        e[i] = 1
        return cls({tuple(e): R(1)})

    def __add__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = defaultdict(R, self.c)
        for e, c in other.c.items():
            out[e] += c
        return P(dict(out))

    __radd__ = __add__

    def __neg__(self):
        return P({e: -c for e, c in self.c.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, P) else P(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, P) else P(other)
        out = defaultdict(R)
        for e, c in self.c.items():
            for f, d in other.c.items():
                out[tuple(a + b for a, b in zip(e, f))] += c * d
        return P(dict(out))

    __rmul__ = __mul__

    def __pow__(self, n):
        out = P(1)
        for _ in range(n):
            out *= self
        return out

    def derivative(self, i):
        out = {}
        for e, c in self.c.items():
            if e[i]:
                f = list(e)
                f[i] -= 1
                out[tuple(f)] = c * e[i]
        return P(out)


def formula(x, y, z, u, v, qi, qp, a, ft):
    return (ft + 3*y*y*z + 6*x*y*z + 3*u*z*z + 3*qi*(x+y)
            + 3*v*x*x + 3*qp*(y+z) + 6*u*z*(x+y)
            + 6*v*x*(y+z) + 6*x*(u*v-a) + 6*z*a)


def identities():
    x, y, z, u, v, qi, qp, a, ft, q, rho, h = [P.var(i) for i in range(12)]
    checks = {}
    original = formula(x, h-x-z, z, u, v, qi, qp, a, ft)
    reduced = ft+3*h*(qi+qp)+3*((2*v*(h+u)-qp-2*a)*x-(v+z)*x*x
        +(h*h+2*u*h+2*a-qi)*z-(u+2*h)*z*z+z**3)
    checks['fixed_core_polynomial'] = original-reduced
    checks['interchange_gain'] = (formula(z,y,x,v,u,qp,qi,u*v-a,ft)
        - formula(x,y,z,u,v,qi,qp,a,ft)-3*y*y*(x-z))
    jp = R(1,2)*(v*v-qp)+u*v-a
    checks['first_flip_gain'] = (-3*(y*((z+v)**2-z*z)-2*y*(jp+z*v)-y*y*v)
        -3*y*(y*v-qp+2*(u*v-a)))
    checks['second_flip_gain'] = (3*y*y*(x-z)+3*y*(y*u-qi+2*a)
        -3*y*(y*(u+x-z)-qi+2*a))
    checks['hessian_xx'] = reduced.derivative(0).derivative(0)+6*(v+z)
    checks['hessian_xz'] = reduced.derivative(0).derivative(2)+6*x
    checks['hessian_zz'] = reduced.derivative(2).derivative(2)+6*(u+2*h-3*z)
    qi_star = 2*u*(x+y)+2*a+y*y+2*x*y-2*z*(x+y)
    qp_star = 2*v*(y+z+u)-2*a-2*x*z
    total_q = 2*u*(x+y)+2*v*(y+z+u)+y*y+2*x*y-4*x*z-2*y*z
    checks['stationary_q_sum'] = qi_star+qp_star-total_q
    checks['stationary_first_flip'] = y*v-qp_star+2*(u*v-a)-(2*z*(x-v)-v*y)
    checks['stationary_second_flip'] = (y*(u+x-z)-qi_star+2*a
        + (2*x+y)*(u-z)+y*(x+y))
    checks['stationary_core_value'] = (formula(x,y,z,u,v,qi_star,qp_star,a,ft)
        -ft-3*(x+y+z)*total_q-3*(v+2*z)*x*x-3*(u+2*(x+y+z))*z*z+6*z**3)
    checks['stationary_euler_expression'] = (total_q+2*z*(x+y+u)+2*v*x
        -2*(x+y+z)*(u+v)-2*u*v-y*y-2*x*y+2*x*z)
    c = 2*z+rho-2*x-2*(y+q)
    linear = -9*y*y-6*c*y
    f = lambda t: 3*t**3+3*c*t*t+linear*t
    checks['stationary_b_P_endpoint'] = (f(y+q)-f(y)
        -3*q*q*(y-q+2*(z-x)+rho))
    assert all(not p.c for p in checks.values()), [k for k, p in checks.items() if p.c]
    return list(checks)


def arcs_for(types, tail_arcs):
    arcs = {(1, 2)} | set(tail_arcs)
    for i, bits in enumerate(types, 3):
        for k, bit in enumerate(bits):
            arcs.add((k, i) if bit == '1' else (i, k))
    return arcs


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    path = Path(__file__).resolve()
    dependency = path.with_name('quantitative-pair-check.py')
    spec = importlib.util.spec_from_file_location('pair_receiver', dependency)
    receiver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(receiver)
    checked_identities = identities()
    profiles = [
        ('core_interior', [2,1,3,19,2,6], ['001','001','100'], [(3,4),(3,5),(4,5)]),
        ('first_transfer', [2,4,3,3,1,2], ['001','100','100'], [(3,4),(4,5),(5,3)]),
        ('interchange', [4,1,2,3,1,2], ['001','100','100'], [(3,4),(4,5),(5,3)]),
        ('mixed_groups', [2,1,3,3,2,4,1], ['001','001','100','100'],
         [(3,4),(5,6),(3,5),(6,3),(5,4),(4,6)]),
        ('zero_core', [0,1,2,3,1,2], ['001','100','100'], [(3,4),(4,5),(5,3)]),
    ]
    fixture_records = []
    receiver_records = []
    def receive(weights, arcs):
        result = receiver.direct_template(weights, sorted(arcs))
        receiver_records.append(result)
        return result
    for name, weights, types, tail_arcs in profiles:
        arcs = arcs_for(types, tail_arcs)
        original = receive(weights, arcs)
        x, y, z = weights[:3]
        ii = [i for i, t in enumerate(types,3) if t=='001']
        pp = [i for i, t in enumerate(types,3) if t=='100']
        u, v = sum(weights[i] for i in ii), sum(weights[i] for i in pp)
        qi, qp = sum(weights[i]**2 for i in ii), sum(weights[i]**2 for i in pp)
        a = sum(weights[i]*weights[j] for i in ii for j in pp if (i,j) in arcs)
        tail_weights = weights[3:]
        tail_record = receive(tail_weights, {(i-3,j-3) for i,j in tail_arcs})
        actual = original['ordered_numerator']
        assert actual == formula(x,y,z,u,v,qi,qp,a,tail_record['ordered_numerator'])
        assert qi*qp <= a*a+(u*v-a)**2
        flipped_types = ['110' if t=='100' else t for t in types]
        first = receive(weights, arcs_for(flipped_types, tail_arcs))
        assert first['ordered_numerator']-actual == 3*y*(y*v-qp+2*(u*v-a))
        swapped_types = ['100' if t=='001' else '001' for t in types]
        swapped_weights = [z,y,x]+weights[3:]
        swapped = receive(swapped_weights, arcs_for(swapped_types, tail_arcs))
        assert swapped['ordered_numerator']-actual == 3*y*y*(x-z)
        second_types = ['110' if t=='100' else t for t in swapped_types]
        second = receive(swapped_weights, arcs_for(second_types, tail_arcs))
        assert second['ordered_numerator']-actual == 3*y*(y*(u+x-z)-qi+2*a)
        transfer_records = []
        for j in pp:
            q = weights[j]
            rho = sum(weights[k] for i,k in tail_arcs if i==j)
            c = 2*z+rho-2*x-2*(y+q)
            values = []
            for t in range(4):
                test = weights.copy()
                test[1], test[j] = t, y+q-t
                if test[j] < 0:
                    break
                values.append(receive(test, arcs)['ordered_numerator'])
            if len(values)==4:
                assert values[3]-3*values[2]+3*values[1]-values[0] == 18
                assert values[2]-2*values[1]+values[0] == 18+6*c
            transfer_records.append({'P_label':j,'outgoing_tail_mass':rho,'values_at_t_0_to_3':values})
        fixture_records.append({'name':name,'original':original,'tail_numerator':tail_record['ordered_numerator'],
            'mass_I':u,'mass_P':v,'Q_I':qi,'Q_P':qp,'flow_I_to_P':a,
            'first_gain':first['ordered_numerator']-actual,'interchange_gain':swapped['ordered_numerator']-actual,
            'second_gain':second['ordered_numerator']-actual,'transfer_polynomial_values':transfer_records})
        if name=='core_interior':
            assert (actual,tail_record['ordered_numerator']) == (16827,8736)
            assert R(5,9)*sum(weights)**3-actual == 3138
            assert u>x+y+z and v*(u+2*(x+y+z))>(x+y+z)**2
            assert 2*v*(y+z+u)-2*a-2*x*z == qp
            assert 2*u*(x+y)+2*a+y*y+2*x*y-2*z*(x+y) == qi
    x,z,y,u,v,a = R(1),R(1),R(1,100),R(24,5),R(7,4),R(153,20)
    qi = 2*u*(x+y)+2*a+y*y+2*x*y-2*z*(x+y)
    qp = 2*v*(y+z+u)-2*a-2*x*z
    n = x+y+z+u+v
    ell = 2*(x+y+z)*(u+v)+2*u*v+y*y+2*x*y-2*x*z
    assert (qi,qp)==(R(229961,10000),R(607,200))
    assert (u*u-qi,v*v-qp)==(R(439,10000),R(11,400))
    assert 0<a<u*v and x<=z and y<v and x<2*v and z<2*u and y<2*z
    assert y*v-qp+2*(u*v-a)==-R(607,400)
    assert 5*n*n-9*ell==-R(39919,10000)
    assert qi*qp-a*a-(u*v-a)**2==R(21416327,2000000)
    assert qi/u>R(19,4) and qp/v>R(17,10)
    assert u*v-R(323,40)<a<R(323,40)
    scalar={'status':'infeasible scalar point, not a template','x':x,'y':y,'z':z,'u':u,'v':v,'A':a,
        'Q_I':qi,'Q_P':qp,'N':n,'Euler_L':ell,'Euler_gap':5*n*n-9*ell,
        'cross_moment_violation':qi*qp-a*a-(u*v-a)**2}
    usage=resource.getrusage(resource.RUSAGE_SELF)
    peak_rss = usage.ru_maxrss if sys.platform=='darwin' else 1024*usage.ru_maxrss
    assert peak_rss < 200*1024**2
    result={'status':'PASS','scope':'exact identities and five constructed actual fixtures; no search',
        'source_sha256':sha256(path.read_bytes()).hexdigest(),
        'receiver_dependency_sha256':sha256(dependency.read_bytes()).hexdigest(),
        'polynomial_identities':checked_identities,'fixtures':fixture_records,'scalar_obstruction':scalar,
        'receiver_objects':len(receiver_records),
        'four_multisets_checked':sum(r['four_multisets_checked'] for r in receiver_records),
        'receiver_records':receiver_records,'process_cpu_seconds_before_export':process_time(),
        'peak_rss_bytes':peak_rss,
        'execution_ledger':'One earlier startup failed installing RLIMIT_AS before any mathematical check; see complementary-tail-attempt-1.json. This is the first mathematical execution; no search or solver.'}
    out=Path(sys.argv[1]) if len(sys.argv)>1 else path.with_name('complementary-tail-result.json')
    out.write_text(json.dumps(receiver.encode(result),indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('status','receiver_objects','four_multisets_checked',
        'process_cpu_seconds_before_export','peak_rss_bytes')}))


if __name__=='__main__':
    main()
