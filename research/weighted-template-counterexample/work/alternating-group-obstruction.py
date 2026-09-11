"""Exact actual fixture exposing the loss in group-mean Jensen alone."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import resource
import runpy
import sys
import time


HERE = Path(__file__).resolve().parent


def saturation(weights, arcs):
    edges = {tuple(sorted((i, i, j))) for i, j in arcs}
    for triple in combinations(range(len(weights)), 3):
        if all(sum((i, j) in arcs for j in triple if j != i) <= 1 for i in triple):
            edges.add(triple)
    return {'weights': weights, 'edges': [list(e) for e in sorted(edges)]}


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    started = time.process_time()
    checker = runpy.run_path(str(HERE / 'template.py'))
    diagnostic = runpy.run_path(str(HERE / 'alternating-group-diagnostic.py'))

    # M,c,I_1,I_2,I_3,P; I_1 -> I_2 -> I_3 -> I_1.
    weights = [2, 1, 450, 450, 100, 1]
    arcs = {(0, 1), (0, 5), (5, 1), (2, 3), (3, 4), (4, 2)}
    for i in (2, 3, 4):
        arcs.update({(1, i), (i, 0), (i, 5)})
    assert len(arcs) == 15
    assert all(((i, j) in arcs) != ((j, i) in arcs)
               for i, j in combinations(range(6), 2))
    scores = [sum(weights[j] for a, j in arcs if a == i) for i in range(6)]
    assert scores == [2, 1000, 453, 103, 453, 1]
    n = sum(weights)
    energy = sum(w**3 for w in weights) + 3*sum(w*d*d for w, d in zip(weights, scores))
    s, z, u, p = map(F, (2, 1, 1000, 1))
    qi, qp, ri, rp, a = map(F, (415000, 1, 183250000, 1, 1000))
    li, lp = (u*u-qi)/2+a, (p*p-qp)/2+u*p-a
    base = s**3+z**3+3*s*(z+p)**2+3*z*u*u
    sharp_mean_bound = base+ri+rp+3*(u*s+li)**2/u+3*(p*z+lp)**2/p
    target = F(4, 9)*n**3+3*z*p*p
    assert energy == 539167037
    assert sharp_mean_bound == 448210787
    assert sharp_mean_bound-target == F(-14295200, 9)
    assert energy-target == F(804311050, 9)
    assert energy-sharp_mean_bound == 90956250

    # The attained moment minimum has k=2 equal large atoms and one small atom.
    assert u*u/3 < qi < u*u/2
    assert qi == 2*450**2+100**2 and ri == 2*450**3+100**3

    _, aggregate = diagnostic['evaluate'](s, z, u, p, qi, qp, a)
    assert F(aggregate['maximum_lower_bound']) >= target
    pair_q = sum(w*w for w in weights)+2*s*z
    assert 3*pair_q > n*n

    # Split M as a,b of weights p,s-p. Only ab and ac are missing.
    split_weights = [1, 1, 1, 450, 450, 100, 1]
    split_arcs = {(1, 2), (0, 6), (1, 6), (6, 2), (3, 4), (4, 5), (5, 3)}
    for i in (3, 4, 5):
        split_arcs.update({(2, i), (i, 0), (i, 1), (i, 6)})
    assert len(split_arcs) == 19
    certificates = {
        'collapsed_complete_tournament': saturation(weights, arcs),
        'optimized_split_template': saturation(split_weights, split_arcs),
    }
    checks = {name: checker['inspect'](cert) for name, cert in certificates.items()}
    assert all(check['valid'] and not check['counterexample'] for check in checks.values())
    assert checks['collapsed_complete_tournament']['K'] == n**3-energy
    assert checks['optimized_split_template']['K'] == n**3-energy+3*z*p*p
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        rss *= 1024
    assert rss < 200000000
    result = {
        'status': 'PASS',
        'scope': 'One exact legal fixture; it refutes only sufficiency of sharp moments plus group-mean Jensen, not the designated-arc target',
        'collapsed_labels': ['M', 'c', 'I_1', 'I_2', 'I_3', 'P'],
        'collapsed_arcs': [list(arc) for arc in sorted(arcs)],
        'collapsed_scores': scores,
        'split_labels': ['a', 'b', 'c', 'I_1', 'I_2', 'I_3', 'P'],
        'split_arcs': [list(arc) for arc in sorted(split_arcs)],
        'mass_s_z_u_p': list(map(str, (s, z, u, p))),
        'group_second_moments': list(map(str, (qi, qp))),
        'group_sharp_cubic_moments': list(map(str, (ri, rp))),
        'flow_I_to_P': str(a),
        'energy_S': energy,
        'target': str(target),
        'sharp_moment_group_mean_lower': str(sharp_mean_bound),
        'sharp_mean_minus_target': str(sharp_mean_bound-target),
        'actual_minus_target': str(energy-target),
        'lost_within_group_variance_times_3': str(energy-sharp_mean_bound),
        'combined_aggregate_bound': aggregate,
        'q_pair': str(pair_q),
        'q_pair_minus_N_squared_over_3': str(pair_q-F(n*n, 3)),
        'q_pair_small_moment_screen_applies': False,
        'certificates': certificates,
        'certificate_checks': checks,
        'cpu_seconds': time.process_time()-started,
        'peak_rss_bytes': rss,
        'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in (
            'alternating-group-obstruction.py', 'alternating-group-diagnostic.py',
            'template.py', 'tournament-moment-frontier.py', 'two-type-flow.py', 'marked-variance.py')},
    }
    (HERE / 'alternating-group-obstruction.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ('certificates', 'source_sha256')}, indent=2))


if __name__ == '__main__':
    main()
