#!/usr/bin/env python3
"""Exact fixtures for the adjacent missing-pair score bound and its obstacles."""

import argparse
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path

from template import inspect


def sharp_defect():
    x, y, z, tail = [F(v, 16) for v in (3, 3, 3, 7)]
    weights = [x, y, z, tail]
    s = x + y + z
    local = [s, x + y, x + z, tail]
    q = sum(w * ell for w, ell in zip(weights, local))
    r = sum(w ** 3 for w in weights) + 3 * x * y * (x + y) + 3 * x * z * (x + z)
    assert r + 2 * x * y * z == sum(w * ell ** 2 for w, ell in zip(weights, local))
    defect = (1 + x / s) * x * y * z - y * z * (y - z) ** 2 / s
    assert q == F(7, 16) and r == F(187, 1024)
    assert q ** 2 - r == defect == F(9, 1024)
    assert (s ** 2 - 2 * y * z) / s == tail
    return {'q': str(q), 'r': str(r), 'q_squared_minus_r': str(defect),
            'conditional_variance_bound_attained': True}


def score_relaxation():
    x, y, z, t = [F(v, 25) for v in (7, 3, 3, 12)]
    da, db, dc, dr = [F(v, 25) for v in (8, 7, 8, 8)]
    s, qtail, repair_mass = x + y + z, F(80, 625), F(0)
    pa, pb, pc = da, db - z, dc
    mu = (1 - s ** 2 + 2 * y * z - qtail) / 2
    beta = (t ** 2 - qtail) / (2 * t)
    assert x + y + z + t == 1
    assert all(0 <= p <= t for p in (pa, pb, pc))
    assert beta <= dr <= s + beta
    assert x * da + y * db + z * dc + t * dr == mu == F(197, 625)
    assert beta == F(8, 75)
    assert 0 <= qtail <= t ** 2
    assert all(qtail == p ** 2 + (t - p) ** 2 for p in (pa, pb, pc))
    assert max(0, pa + pc - pb - t) <= repair_mass <= min(pa, pc, t - pb)
    energy = x * da ** 2 + y * db ** 2 + z * dc ** 2 + t * dr ** 2
    cubic_lower = s ** 3 - 3 * y * z * (s + x) + qtail ** 2 / t
    penalty = 6 * min(x * y * z, min(x * y, x * z, y * z) * repair_mass)
    relaxed = 1 - cubic_lower - 3 * energy - penalty
    assert energy == F(1555, 15625) and cubic_lower == F(6571, 46875)
    assert relaxed == F(26309, 46875)
    assert relaxed - F(5, 9) == F(802, 140625) > 0

    # At T=0 the only possible nonzero aggregate types are 111,100,001,
    # each of mass4/25. Their square sum bounds every actual tail Q.
    type_mass = {'111': F(4, 25), '100': F(4, 25), '001': F(4, 25)}
    assert sum(type_mass.values()) == t
    for coordinate, p in enumerate((pa, pb, pc)):
        assert sum(mass for key, mass in type_mass.items() if key[coordinate] == '1') == p
    joint_q_bound = sum(mass ** 2 for mass in type_mass.values())
    assert joint_q_bound == F(48, 625) < qtail
    return {
        'weights_core_and_tail': list(map(str, (x, y, z, t))),
        'tail_second_moment': str(qtail),
        'scores_core_and_tail': list(map(str, (da, db, dc, dr))),
        'repair_mass': str(repair_mass),
        'relaxed_density': str(relaxed),
        'relaxed_margin_over_five_ninths': str(relaxed - F(5, 9)),
        'all_individual_constraints_pass': True,
        'forced_type_aggregate': {key: str(value) for key, value in type_mass.items()},
        'joint_type_second_moment_upper_bound': str(joint_q_bound),
        'realizable_as_template': False,
    }


def saturation_obstacle():
    weights = [1, 2, 2, 3]
    arcs = {(0, 3), (1, 2), (2, 3), (3, 1)}
    eligible = {edge for edge in combinations(range(4), 3)
                if not any(all((i, j) in arcs for j in edge if i != j) for i in edge)}
    assert len(eligible) == 4
    repeated = {tuple(sorted((i, i, j))) for i, j in arcs}
    formal = {'weights': weights, 'edges': [list(edge) for edge in sorted(eligible | repeated)]}
    formal_check = inspect(formal)
    assert formal_check['K'] == 291 and not formal_check['valid']
    deleted = min(eligible, key=lambda edge: weights[edge[0]] * weights[edge[1]] * weights[edge[2]])
    assert deleted == (0, 1, 2)
    legal = {'weights': weights,
             'edges': [list(edge) for edge in sorted((eligible - {deleted}) | repeated)]}
    legal_check = inspect(legal)
    assert legal_check['valid'] and legal_check['K'] == 267
    assert F(291, 512) > F(9, 16)
    return {'formal_checker': formal_check, 'legal_checker': legal_check,
            'deleted_triple': list(deleted), 'legal_template': legal}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve()
    sources = [here, here.with_name('template.py')]
    result = {
        'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
        'sharp_defect_fixture': sharp_defect(),
        'score_relaxation_obstacle': score_relaxation(),
        'saturation_obstacle': saturation_obstacle(),
        'arithmetic': 'fractions.Fraction',
        'parameter_sampling_used_by_checker': False,
        'universal_adjacent_pair_exclusion_claimed': False,
    }
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
