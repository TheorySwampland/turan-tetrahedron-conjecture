"""Exact endpoint-transfer energy envelope and rational sufficient condition."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import time

from template import inspect

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('transfer_polynomial', HERE / 'adjacent-two-type-check.py')
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def energy(weights, arcs):
    scores = [sum(weights[j] for j in range(len(weights)) if (i, j) in arcs)
              for i in range(len(weights))]
    return sum(w**3 for w in weights) + 3 * sum(w*v*v for w, v in zip(weights, scores))


def coefficients(weights, arcs, mark=0, target=1):
    assert (mark, target) in arcs
    s, z = weights[mark], weights[target]
    tail = [i for i in range(len(weights)) if i not in (mark, target)]
    p = sum(weights[i] for i in tail if (mark, i) in arcs)
    r = sum(weights[i] for i in tail if (target, i) in arcs)
    group_b = [i for i in tail if (mark, i) in arcs and (i, target) in arcs]
    group_c = [i for i in tail if (target, i) in arcs and (i, mark) in arcs]
    b, q = sum(weights[i] for i in group_b), sum(weights[i] for i in group_c)
    jb = sum(weights[i]*sum(weights[j] for j in tail if (i, j) in arcs) for i in group_b)
    jc = sum(weights[i]*sum(weights[j] for j in tail if (i, j) in arcs) for i in group_c)
    h = s+z
    k = h-p
    ell = -h*h+2*h*p-2*p*p+r*r+2*(jb-jc)-2*h*q
    return {'h': h, 'k': k, 'p': p, 'r': r, 'b': b, 'q': q,
            'J_B': jb, 'J_C': jc, 'L': ell}


def lower_gap(weights, arcs, mark=0, target=1):
    row = coefficients(weights, arcs, mark, target)
    z = weights[target]
    k, ell, b, q = (row[key] for key in ('k', 'L', 'b', 'q'))
    return F(5, 9)*k**3+3*ell*z+3*(2*k+b+q)*z*z-3*z**3


def symbolic():
    h, z, p, r, b, q, jb, jc, _ = BASE.VARIABLES
    k = h-p
    ell = -h*h+2*h*p-2*p*p+r*r+2*(jb-jc)-2*h*q
    endpoint = (h-z)**3+z**3-h**3+3*((h-z)*(z+p)**2-h*p*p+z*r*r)
    tail = 3*(2*jb*z+b*z*z-2*jc*z-2*h*q*z+q*z*z)
    residual = endpoint+tail-3*z*p*p-3*ell*z-3*(2*k+b+q)*z*z+3*z**3
    assert not residual.terms
    t = BASE.VARIABLES[0]
    g = F(5, 9)-F(33, 10)*t+6*t*t-3*t**3
    residual = 90*g-(1-t)*(330*(t-F(7, 18))**2+F(5, 54))-t*(60*(t-F(7, 18))**2+F(16, 27))
    assert not residual.terms
    return ['endpoint_energy_expansion', 'rational_positive_decomposition']


def receiver(weights, arcs, counter):
    edges = {tuple(sorted((i, i, j))) for i, j in arcs}
    for triple in combinations(range(len(weights)), 3):
        if not any(all((i, j) in arcs for j in triple if j != i) for i in triple):
            edges.add(triple)
    payload = BASE.artifact(weights, edges)
    result = inspect(payload)
    assert result['valid']
    counter['receiver_objects'] += 1
    counter['four_label_multisets'] += result['checked_four_label_multisets']
    return result['K']


def split(weights, arcs, p):
    # Old M=0 becomes a=0,b=1; old c=1 becomes c=2.
    moved = [p, weights[0]-p] + list(weights[1:])
    mapped = {(1, 2)}
    for i, j in arcs:
        if 0 not in (i, j):
            mapped.add((i+1, j+1))
        elif j != 1 and i == 0:
            mapped.update(((0, j+1), (1, j+1)))
        elif j == 0:
            mapped.update(((i+1, 0), (i+1, 1)))
    return moved, mapped


def fixtures():
    counter = Counter()
    samples = []
    pairs = [pair for pair in combinations(range(5), 2) if pair != (0, 1)]
    profiles = [(5, 2, 1, 2, 1), (2, 1, 1, 1, 1), (4, 1, 3, 2, 1)]
    for mask in range(1 << len(pairs)):
        arcs = {(0, 1)} | {(j, i) if mask >> bit & 1 else (i, j)
                            for bit, (i, j) in enumerate(pairs)}
        for profile in profiles:
            weights = list(profile)
            row = coefficients(weights, arcs)
            p, h, k = row['p'], row['h'], row['k']
            if p >= weights[0]:
                continue
            counter['actual_tournament_fixtures'] += 1
            total = sum(weights)
            merged = [h, 0]+weights[2:]
            base = energy(merged, arcs)-F(4, 9)*total**3
            assert base >= F(5, 9)*k**3
            for v in sorted({F(0), F(weights[1], 2), F(weights[1]), F(k, 2), F(k)}):
                moved = [h-v, v]+weights[2:]
                actual = energy(moved, arcs)-F(4, 9)*total**3-3*v*p*p
                polynomial = 3*row['L']*v+3*(2*k+row['b']+row['q'])*v*v-3*v**3
                assert actual == base+polynomial
                assert actual >= lower_gap(moved, arcs)
                counter['rational_transfer_identities'] += 1
                if 10*row['L'] >= -11*k*k:
                    assert lower_gap(moved, arcs) >= F(k**3, 972)
                    counter['uniform_sufficient_comparisons'] += 1
            original = receiver(weights, arcs, counter)
            assert original == total**3-energy(weights, arcs)
            split_weights, split_arcs = split(weights, arcs, p)
            split_numerator = receiver(split_weights, split_arcs, counter)
            assert split_numerator == original+3*weights[1]*p*p
            assert 9*split_numerator <= 5*total**3
            if len(samples) < 2 and 0 < p < weights[0] and lower_gap(weights, arcs) > 0:
                samples.append({'weights': weights, 'arcs': sorted(arcs), 'coefficient': row,
                                'bound_gap': lower_gap(weights, arcs),
                                'actual_gap': energy(weights, arcs)-F(4, 9)*total**3-3*weights[1]*p*p})
    return dict(counter), samples


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    started = time.process_time()
    identities = symbolic()
    count, samples = fixtures()
    result = {'passed': True, 'symbolic_identities': identities, 'count': count,
              'samples': samples, 'numerical_search': False,
              'cpu_seconds': time.process_time()-started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'sha256': {name: sha256((HERE/name).read_bytes()).hexdigest() for name in
                         ('arc-transfer-envelope-check.py', 'adjacent-two-type-check.py', 'template.py')}}
    args.output.write_text(json.dumps(serial(result), indent=2)+'\n')
    print(json.dumps({key: value for key, value in serial(result).items() if key != 'samples'}, indent=2))


if __name__ == '__main__':
    main()
