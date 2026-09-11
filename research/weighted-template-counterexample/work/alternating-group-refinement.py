"""Second fixed exact aggregate diagnostic, emphasizing the endpoint s=p."""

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
BASE = runpy.run_path(str(HERE / 'alternating-group-diagnostic.py'))


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (7, 7))
    started = time.process_time()
    count = Counter()
    worst, per_bound = None, {}
    p = F(1)
    for s, z, u in product((F(11,10), F(4,3), F(3,2), F(2)),
                            (F(1,4), F(1,2), F(1), F(2), F(4)),
                            (F(1,4), F(1,2), F(1), F(2), F(4))):
        for ri, rp in product((F(1), F(3,4), F(1,2), F(1,3)), repeat=2):
            qi, qp = u*u*ri, p*p*rp
            equal = u*p/(u+p)*(z-s+(p*p-qp)/(2*p)+u-(u*u-qi)/(2*u))
            flows = {u*p*F(k,4) for k in range(5)}
            flows.add(min(u*p, max(F(0), equal)))
            for a in sorted(flows):
                count['aggregate_cases'] += 1
                if not BASE['FLOW']['feasible'](u, qi, p, qp, a):
                    count['flow_infeasible'] += 1
                    continue
                count['flow_realizable'] += 1
                gap, detail = BASE['evaluate'](s, z, u, p, qi, qp, a)
                count['bound_below_target' if gap < 0 else 'bound_closes_target'] += 1
                if worst is None or gap < worst[0]:
                    worst = gap, detail
                target = F(detail['target'])
                n = s+z+u+p
                for name, value in detail['lower_bounds'].items():
                    lower_gap = (F(value)-target)/n**3
                    count[name+'_below_target'] += int(lower_gap < 0)
                    if name not in per_bound or lower_gap < F(per_bound[name]['normalized_gap']):
                        per_bound[name] = {'normalized_gap': str(lower_gap),
                                           'mass_s_z_u_p': detail['mass_s_z_u_p'],
                                           'second_moments_I_P': detail['second_moments_I_P'],
                                           'flow_I_to_P': detail['flow_I_to_P']}
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != 'darwin':
        rss *= 1024
    assert rss < 200000000
    result = {
        'scope': 'Second fixed exact aggregate diagnostic, not an actual-template search or a proof',
        'parameter_grid': {'p': '1', 's': ['11/10','4/3','3/2','2'],
                           'z_and_u': ['1/4','1/2','1','2','4'],
                           'second_moment_ratios': ['1','3/4','1/2','1/3'],
                           'flow': 'five quarter points and clamped equalizer'},
        'counter': dict(count), 'worst_combined_case': worst[1], 'worst_by_bound': per_bound,
        'previous_run_cpu_seconds': json.loads((HERE/'alternating-group-diagnostic.json').read_text())['cpu_seconds'],
        'cpu_seconds': time.process_time()-started, 'peak_rss_bytes': rss,
        'source_sha256': {name: sha256((HERE/name).read_bytes()).hexdigest()
                          for name in ('alternating-group-refinement.py','alternating-group-diagnostic.py')},
    }
    (HERE/'alternating-group-refinement.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
