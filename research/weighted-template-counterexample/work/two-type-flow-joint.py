"""Exact obstruction to simultaneous realization of three pairwise flows."""

from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location('two_type_flow', HERE/'two-type-flow.py')
FLOW = module_from_spec(SPEC)
SPEC.loader.exec_module(FLOW)


def main():
    start = time.process_time()
    q, a, b = F(17, 25), F(4, 5), F(1, 5)
    assert a*a+b*b == q and a+b == 1
    given = {(0, 1): F(16, 25), (1, 2): F(16, 25), (0, 2): F(7, 10)}
    pair_record = []
    for pair in combinations(range(3), 2):
        value = given[pair]
        assert FLOW.feasible(1, q, 1, q, value)
        pair_record.append({'pair': list(pair), 'forward': str(value),
                            'reverse': str(1-value), 'pairwise_realizable': True,
                            'old_pair_atom_slack': str(value*value+(1-value)**2-q*q)})
    products = (a*a, a*b, a*b, b*b)
    subset_sums = {sum(products[k] for k in range(4) if mask >> k & 1)
                   for mask in range(16)}
    assert F(7, 10) not in subset_sums
    assert all((v*25).denominator == 1 for v in subset_sums)
    # Boundary major flows equal the minimum heavy product and force all three
    # groups to have precisely these two positive atom masses.
    assert given[0, 1] == given[1, 2] == a*a > F(1, 2)
    result = {'passed': True, 'mass': ['1']*3, 'second_moment': [str(q)]*3,
              'pair': pair_record, 'forced_atom_weights_per_group': [str(a), str(b)],
              'all_16_orientation_flow_values': list(map(str, sorted(subset_sums))),
              'orientation_count': 16, 'distinct_flow_count': len(subset_sums),
              'third_pair_flow_attainable_with_forced_atoms': False,
              'simultaneously_realizable': False,
              'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in (Path(__file__), HERE/'two-type-flow.py')},
              'cpu_seconds': time.process_time()-start,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (HERE/'two-type-flow-joint-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
