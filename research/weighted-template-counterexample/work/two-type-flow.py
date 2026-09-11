"""Exact feasibility of one directed flow between two finite weighted groups."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent


def feasible(h, q, mass, moment, flow):
    """Decide finite real realizability of h,Q,H,R,A; no energy is prescribed."""
    h, q, mass, moment, flow = map(F, (h, q, mass, moment, flow))
    if not (h > 0 and mass > 0 and 0 < q <= h*h
            and 0 < moment <= mass*mass and 0 <= flow <= h*mass):
        return False
    if 2*q <= h*h or 2*moment <= mass*mass:
        return True
    p, r = 2*q/(h*h)-1, 2*moment/(mass*mass)-1
    c = 4*max(flow, h*mass-flow)/(h*mass)
    d = (c-1)**2+r-p*(1+r)
    assert c >= 2 and d >= 0
    return d*d >= 4*r*(p+c-1)**2


def heavy_path_fixture(h, a, mass, b, t):
    """An exact rational point on a path, with its fixed moments recovered."""
    h, a, mass, b, t = map(F, (h, a, mass, b, t))
    assert h/2 < a <= h and mass/2 < b <= mass and 0 <= t <= 1
    x = (a, (h-a)*(1-t), (h-a)*t)
    y = (b, (mass-b)*(1-t), (mass-b)*t)
    q, moment = sum(w*w for w in x), sum(w*w for w in y)
    assert 2*q > h*h and 2*moment > mass*mass
    r = (1-t)**2+t*t
    for total, heavy, second in ((h, a, q), (mass, b, moment)):
        root = (1+r)*heavy-r*total
        assert root > 0
        assert root*root == (1+r)*second-r*total*total
    # All other cross arcs point X to Y.
    reverse = {(2, 0), (0, 2), (2, 2)}
    minor = sum(x[i]*y[j] for i, j in reverse)
    formula = t*(b*(h-a)+a*(mass-b))+t*t*(h-a)*(mass-b)
    assert minor == formula
    assert feasible(h, q, mass, moment, minor)
    assert feasible(h, q, mass, moment, h*mass-minor)
    if t == 0:
        assert minor == 0
    if t == 1:
        assert minor == h*mass-a*b
    return dict(X=list(map(str, x)), Y=list(map(str, y)),
                Q=str(q), R=str(moment), flow_Y_to_X=str(minor))


def check():
    counts = Counter()
    # Every bipartite orientation on these actual integer weight lists.
    lists = [weights for n in (1, 2, 3)
             for weights in combinations_with_replacement((1, 2, 5), n)]
    for x, y in product(lists, repeat=2):
        h, mass = sum(x), sum(y)
        q, moment = sum(w*w for w in x), sum(w*w for w in y)
        weights = [a*b for a in x for b in y]
        flows = [0]
        for w in weights:
            flows += [a+w for a in flows]
        counts['weight_list_pair'] += 1
        counts['bipartite_orientation'] += len(flows)
        for a in sorted(set(flows)):
            assert feasible(h, q, mass, moment, a)
            assert feasible(mass, moment, h, q, h*mass-a)
            counts['distinct_flow_with_fixed_weight_lists'] += 1
    # Rational radicals give exact threshold and both sides of it.
    for u, v in product((F(1, 10), F(1, 3), F(1, 2), F(3, 4), F(1)), repeat=2):
        q, r = (1+u*u)/2, (1+v*v)/2
        heavy_product = (1+u)*(1+v)/4
        for a in (F(0), F(1), F(1, 2), heavy_product, 1-heavy_product,
                  heavy_product-F(1, 10000), heavy_product+F(1, 10000)):
            if 0 <= a <= 1:
                assert feasible(1, q, 1, r, a) == (max(a, 1-a) >= heavy_product)
                counts['rational_radical_threshold'] += 1
    # The low-moment branch includes the exact half-moment boundary.
    for q, r, a in product((F(1, 100), F(1, 3), F(1, 2)),
                           (F(1, 100), F(1, 2), F(4, 5), F(1)),
                           (F(0), F(1, 7), F(1, 2), F(1))):
        assert feasible(1, q, 1, r, a)
        assert feasible(1, r, 1, q, a)
        counts['low_moment_boundary'] += 1
    # Exact finite moment splitting: a common rational interpolation parameter
    # yields arbitrary split masses while the formula recovers its second moment.
    for n, lam, f in product(range(1, 9), (F(0), F(1, 5), F(2, 3), F(1)),
                             (F(0), F(1, 7), F(1, 2), F(1))):
        split = []
        for s in (f, 1-f):
            weights = [s*(1+(n-1)*lam)/n]+[s*(1-lam)/n]*(n-1)
            assert sum(weights) == s and min(weights) >= 0
            split.extend(weights)
        second = sum(w*w for w in split)
        target = (f*f+(1-f)**2)*(1+(n-1)*lam*lam)/n
        assert second == target
        counts['finite_moment_split'] += 1
    paths = []
    for a, b, t in product((F(3, 4), F(4, 5), F(1)), repeat=3):
        paths.append(heavy_path_fixture(F(2, 5), F(2, 5)*a,
                                        F(3, 5), F(3, 5)*b, t))
    for t in (F(0), F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(1)):
        paths.append(heavy_path_fixture(F(2, 5), F(3, 10),
                                        F(3, 5), F(12, 25), t))
    counts['rational_heavy_path_fixture'] = len(paths)
    q = F(4, 5)
    a = F(77, 100)
    atom_slack = a*a+(1-a)**2-q*q
    assert atom_slack == F(29, 5000) and not feasible(1, q, 1, q, a)
    # A second exact example: old pair-atom constraints permit every flow,
    # yet two 3/5 moments exclude the exactly balanced flow.
    assert F(3, 5)**2 < F(1, 2)
    assert not feasible(1, F(3, 5), 1, F(3, 5), F(1, 2))
    return {'passed': True, 'count': dict(counts), 'heavy_path_fixture': paths,
            'old_pair_atom_false_point': {'h': '1', 'H': '1', 'Q': str(q),
                                         'R': str(q), 'A': str(a),
                                         'old_slack': str(atom_slack),
                                         'realizable': False},
            'balanced_false_point': {'h': '1', 'H': '1', 'Q': '3/5', 'R': '3/5',
                                     'A': '1/2', 'old_slack': '7/50',
                                     'realizable': False}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE/'two-type-flow-result.json')
    args = parser.parse_args()
    start, wall = time.process_time(), time.monotonic()
    result = check()
    result.update(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  cpu_seconds=time.process_time()-start, wall_seconds=time.monotonic()-wall,
                  peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  numerical_search_performed=False,
                  scope='Finite real h,Q,H,R,A feasibility; no prescribed cubic moment or energy')
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'heavy_path_fixture'}, indent=2))


if __name__ == '__main__':
    main()
