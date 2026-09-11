"""Bounded exact diagnostic of necessary group bounds; not a template search."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import resource
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
FRONTIER = runpy.run_path(str(HERE / 'tournament-moment-frontier.py'))
FLOW = runpy.run_path(str(HERE / 'two-type-flow.py'))
VARIANCE = runpy.run_path(str(HERE / 'marked-variance.py'))


def group_lower(h, q, offset, other, other_q, flow):
    cubic = FRONTIER['moment_lower'](h, q)
    internal = FRONTIER['internal_lower'](h, q)
    weighted_score = h * offset + (h * h - q) / 2 + flow
    external = max(flow * flow / h,
                   other * flow - h * (other * other - other_q) / 2)
    mixed = 3 * max(F(0), flow * flow / other - other * q)
    return max(cubic + 3 * weighted_score**2 / h,
               internal + 3 * h * offset**2 + 3 * offset * (h*h-q)
               + 6 * offset * flow + 3 * external + mixed)


def evaluate(s, z, u, p, qi, qp, a):
    n = s + z + u + p
    li, lp = (u*u-qi)/2+a, (p*p-qp)/2+u*p-a
    base = s**3 + z**3 + 3*s*(z+p)**2 + 3*z*u*u
    offsets = 3*u*s*s + 3*p*z*z + 6*s*li + 6*z*lp
    q = s*s + z*z + qi + qp
    mu = (n*n-q)/(2*n)
    variance = (s*(z+p-mu)**2 + z*(u-mu)**2
                + u*(s+li/u-mu)**2 + p*(z+lp/p-mu)**2)
    bounds = {
        'group_jensen': base + FRONTIER['moment_lower'](u, qi)
        + FRONTIER['moment_lower'](p, qp)
        + 3*(u*s+li)**2/u + 3*(p*z+lp)**2/p,
        'expanded_group': base + group_lower(u, qi, s, p, qp, a)
        + group_lower(p, qp, z, u, qi, u*p-a),
        'pooled_tail': base + offsets + FRONTIER['internal_lower'](u+p, qi+qp),
        'global_moment': FRONTIER['internal_lower'](n, q),
        'global_joint_variance': VARIANCE['joint_lower'](n, q, variance),
        'marked_M': F(4, 9)*n**3 + F(5, 9)*max(s-z-p, F(0))**3,
        'marked_c': F(4, 9)*n**3 + F(5, 9)*max(z-u, F(0))**3,
    }
    target = F(4, 9)*n**3 + 3*z*p*p
    lower = max(bounds.values())
    return (lower-target)/n**3, {
        'mass_s_z_u_p': list(map(str, (s, z, u, p))),
        'second_moments_I_P': list(map(str, (qi, qp))),
        'flow_I_to_P': str(a),
        'flow_realizable': True,
        'lower_bounds': {key: str(value) for key, value in bounds.items()},
        'target': str(target), 'maximum_lower_bound': str(lower),
        'normalized_bound_minus_target': str((lower-target)/n**3),
    }


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (8, 8))
    started = time.process_time()
    counts = Counter()
    worst = None
    for s in (F(2), F(3), F(4)):
        for p in map(F, range(1, int(s))):
            for z, u in product(map(F, range(1, 5)), repeat=2):
                for ki, kp in product((1, 2, 3), repeat=2):
                    qi, qp = u*u/ki, p*p/kp
                    # Equalizing the two group mean scores is included in
                    # addition to five fixed rational cross-flow locations.
                    equal = u*p/(u+p)*(z-s+(p*p-qp)/(2*p)+u-(u*u-qi)/(2*u))
                    flows = {u*p*F(k, 4) for k in range(5)}
                    flows.add(min(u*p, max(F(0), equal)))
                    for a in sorted(flows):
                        counts['aggregate_cases'] += 1
                        if not FLOW['feasible'](u, qi, p, qp, a):
                            counts['flow_infeasible'] += 1
                            continue
                        counts['flow_realizable'] += 1
                        gap, detail = evaluate(s, z, u, p, qi, qp, a)
                        counts['bound_below_target' if gap < 0 else 'bound_closes_target'] += 1
                        if worst is None or gap < worst[0]:
                            worst = gap, detail
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        rss *= 1024
    assert rss < 200000000
    result = {
        'scope': 'Fixed finite exact aggregate diagnostic; no enumeration of actual templates and no universal claim',
        'parameter_grid': {'s': [2, 3, 4], 'p': 'positive integer less than s',
                           'z_and_u': [1, 2, 3, 4],
                           'group_second_moment': 'mass squared divided by 1, 2, or 3',
                           'flow': '0, 1/4, 1/2, 3/4, 1 of up, plus clamped group-score equalizer'},
        'counter': dict(counts), 'worst_bound_case': worst[1],
        'cpu_seconds': time.process_time()-started, 'peak_rss_bytes': rss,
        'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest()
                          for name in ('alternating-group-diagnostic.py', 'tournament-moment-frontier.py',
                                       'two-type-flow.py', 'marked-variance.py')},
    }
    (HERE / 'alternating-group-diagnostic.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
