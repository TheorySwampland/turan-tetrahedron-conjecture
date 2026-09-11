#!/usr/bin/env python3
"""Exact checks for coupled tail-type moments, flows, and score energy."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path

from template import inspect


def type_bounds(h, moment, core_out, flow):
    """Bounds for positive types; all quantities may use an unnormalized scale."""
    result = {}
    for sigma, mass in h.items():
        q = moment[sigma]
        ell = core_out[sigma]
        other = [rho for rho in h if rho != sigma]
        outward = sum(flow[sigma, rho] for rho in other)
        external_mass = sum(h[rho] for rho in other)
        external_q = sum(moment[rho] for rho in other)
        score_mass = mass * ell + (mass ** 2 - q) / 2 + outward
        cubic = max(q ** 2 / mass, (3 * mass * q - mass ** 3) / 2)
        internal = max(F(4, 9) * mass ** 3,
                       cubic + 3 * (mass ** 2 - q) ** 2 / (4 * mass))
        individual = sum(max(
            flow[sigma, rho] ** 2 / mass,
            h[rho] * flow[sigma, rho] - mass * (h[rho] ** 2 - moment[rho]) / 2
        ) for rho in other)
        external = max(
            outward ** 2 / mass,
            external_mass * outward - mass * (external_mass ** 2 - external_q) / 2,
            individual,
        )
        mixed = (3 * max(F(0), outward ** 2 / external_mass - external_mass * q)
                 if external_mass else F(0))
        jensen = cubic + 3 * score_mass ** 2 / mass
        expanded = (internal + 3 * mass * ell ** 2 + 3 * ell * (mass ** 2 - q)
                    + 6 * ell * outward + 3 * external + mixed)
        result[sigma] = {
            'M': cubic, 'I': internal, 'Psi': external, 'Gamma': mixed,
            'L': score_mass, 'jensen': jensen, 'expanded': expanded,
            'B': max(jensen, expanded),
        }
    return result


def exact_obstruction():
    e, mass = F(1, 100), F(97, 200)
    h = {0: mass, 7: mass}
    moment = {sigma: mass ** 2 for sigma in h}
    core_out = {0: 3 * e, 7: F(0)}
    flow = {(0, 7): F(8827, 80000), (7, 0): F(9991, 80000)}
    assert sum(flow.values()) == mass ** 2
    bound = type_bounds(h, moment, core_out, flow)
    assert all(bound[sigma]['L'] / mass == F(103, 400) for sigma in h)
    assert all(bound[sigma]['M'] == mass ** 3 for sigma in h)
    assert all(bound[sigma]['Gamma'] == 0 for sigma in h)
    core_r = 15 * e ** 3
    core_energy = e * (2 * mass ** 2 + (mass + e) ** 2)
    naive = 1 - core_r - 3 * core_energy - sum(row['jensen'] for row in bound.values())
    assert naive == F(8918421, 16000000)
    assert naive - F(5, 9) == F(265789, 144000000) > 0

    # Even the strengthened internal moment bound, with only external
    # Jensen, gives the same false upper value.
    for sigma in h:
        outgoing = flow[sigma, 7 - sigma]
        ell = core_out[sigma]
        previous = (bound[sigma]['I'] + 3 * mass * ell ** 2
                    + 6 * ell * outgoing + 3 * outgoing ** 2 / mass)
        assert previous == bound[sigma]['jensen']

    gap = moment[0] * moment[7] - flow[0, 7] ** 2 - flow[7, 0] ** 2
    assert gap == F(88190557, 3200000000) > 0
    assert all(row['B'] == F(4732727, 16000000) for row in bound.values())
    strengthened = 1 - core_r - 3 * core_energy - sum(row['B'] for row in bound.values())
    assert strengthened == F(3095439, 8000000) < F(5, 9)
    return {
        'core_weights': [str(e)] * 3,
        'type_mass': {'000': str(mass), '111': str(mass)},
        'type_second_moment': {'000': str(mass ** 2), '111': str(mass ** 2)},
        'flow_000_to_111': str(flow[0, 7]),
        'flow_111_to_000': str(flow[7, 0]),
        'conditional_jensen_density': str(naive),
        'conditional_jensen_margin': str(naive - F(5, 9)),
        'pair_atom_constraint_violation': str(gap),
        'strengthened_expression': str(strengthened),
        'actual_template_realization': False,
    }


def check_actual(weights, arcs, counts):
    weights = list(map(F, weights))
    size = len(weights)
    tail = range(3, size)
    types = {i: sum(int((core, i) in arcs) << (2 - core) for core in range(3))
             for i in tail}
    groups = {sigma: [i for i in tail if types[i] == sigma and weights[i] > 0]
              for sigma in range(8)}
    groups = {sigma: members for sigma, members in groups.items() if members}
    h = {sigma: sum(weights[i] for i in members) for sigma, members in groups.items()}
    moment = {sigma: sum(weights[i] ** 2 for i in members)
              for sigma, members in groups.items()}
    cubic = {sigma: sum(weights[i] ** 3 for i in members)
             for sigma, members in groups.items()}
    core_out = {sigma: sum(weights[core] for core in range(3)
                           if not (sigma >> (2 - core) & 1)) for sigma in groups}
    score = [sum(weights[j] for j in range(size) if (i, j) in arcs) for i in range(size)]
    flow = {(sigma, rho): sum(weights[i] * weights[j]
                             for i in members for j in groups[rho] if (i, j) in arcs)
            for sigma, members in groups.items() for rho in groups if sigma != rho}
    bounds = type_bounds(h, moment, core_out, flow)
    for sigma, rho in combinations(groups, 2):
        assert flow[sigma, rho] + flow[rho, sigma] == h[sigma] * h[rho]
        assert moment[sigma] * moment[rho] <= flow[sigma, rho] ** 2 + flow[rho, sigma] ** 2
        counts['pair_atom_checks'] += 1
    for sigma, members in groups.items():
        row = bounds[sigma]
        internal = {i: sum(weights[j] for j in members if (i, j) in arcs) for i in members}
        external = {i: sum(weights[j] for j in tail
                           if types[j] != sigma and (i, j) in arcs) for i in members}
        inside_energy = sum(weights[i] * internal[i] ** 2 for i in members)
        outside_energy = sum(weights[i] * external[i] ** 2 for i in members)
        mixed_energy = 6 * sum(weights[i] * internal[i] * external[i] for i in members)
        total_energy = sum(weights[i] * score[i] ** 2 for i in members)
        assert row['L'] == sum(weights[i] * score[i] for i in members)
        assert row['M'] <= cubic[sigma]
        assert row['I'] <= cubic[sigma] + 3 * inside_energy
        assert row['Psi'] <= outside_energy
        assert row['Gamma'] <= mixed_energy
        assert row['B'] <= cubic[sigma] + 3 * total_energy
        counts['positive_type_checks'] += 1
        counts['positive_mixed_corrections'] += int(row['Gamma'] > 0)

    # Independently check the repaired weighted template and the final bound.
    eligible = {edge for edge in combinations(range(size), 3)
                if not any(all((i, j) in arcs for j in edge if i != j) for i in edge)}
    conflict_labels = [i for i in tail if types[i] == 5]
    product_weight = lambda edge: weights[edge[0]] * weights[edge[1]] * weights[edge[2]]
    deleted = set()
    if conflict_labels:
        local = {min(((0, 1, i), (0, 2, i), (1, 2, i)), key=product_weight)
                 for i in conflict_labels}
        deleted = ({(0, 1, 2)} if product_weight((0, 1, 2)) <= sum(map(product_weight, local))
                   else local)
    repeated = {tuple(sorted((i, i, j))) for i, j in arcs}
    artifact = {'weights': [int(w) for w in weights],
                'edges': [list(edge) for edge in sorted((eligible - deleted) | repeated)]}
    checked = inspect(artifact)
    assert checked['valid']
    x, y, z = weights[:3]
    s = x + y + z
    core_r = s ** 3 - 3 * y * z * (s + x)
    core_energy = sum(weights[i] * score[i] ** 2 for i in range(3))
    penalty = 6 * min(x * y * z, min(x * y, x * z, y * z) * h.get(5, 0))
    exact_numerator = sum(weights) ** 3 - core_r - sum(cubic.values())
    exact_numerator -= 3 * sum(weights[i] * score[i] ** 2 for i in range(size)) + penalty
    upper_numerator = sum(weights) ** 3 - core_r - 3 * core_energy
    upper_numerator -= sum(row['B'] for row in bounds.values()) + penalty
    assert exact_numerator == checked['K'] <= upper_numerator
    counts['actual_orientation_weight_cases'] += 1
    counts['full_multiset_checks'] += checked['checked_four_label_multisets']


def actual_cases():
    counts = Counter()
    for size in (3, 4, 5):
        free = [pair for pair in combinations(range(size), 2)
                if pair not in {(0, 1), (0, 2), (1, 2)}]
        for code in range(1 << len(free)):
            arcs = {(1, 2)} | {(b, a) if code >> index & 1 else (a, b)
                               for index, (a, b) in enumerate(free)}
            choices = [[1] * size, list(range(1, size + 1))]
            choices.append([0, 2, 3] if size == 3 else
                           [1, 2, 3, 0] + list(range(5, size + 1)))
            for weights in choices:
                check_actual(weights, arcs, counts)
        counts['exhausted_orientations_through_five'] += 1 << len(free)
    size = 6
    free = [pair for pair in combinations(range(size), 2)
            if pair not in {(0, 1), (0, 2), (1, 2)}]
    for index in range(32):
        code = index * 137 % (1 << len(free))
        arcs = {(1, 2)} | {(b, a) if code >> j & 1 else (a, b)
                           for j, (a, b) in enumerate(free)}
        for weights in ([1, 2, 3, 4, 5, 6], [6, 1, 4, 2, 5, 3]):
            check_actual(weights, arcs, counts)
    # Two same-type labels send to an external target, making Gamma positive.
    arcs = {(1, 2), (3, 4), (3, 5), (4, 5)}
    arcs |= {(i, core) for i in (3, 4) for core in range(3)}
    arcs |= {(core, 5) for core in range(3)}
    check_actual([1, 2, 3, 4, 5, 6], arcs, counts)
    assert counts['positive_mixed_corrections'] > 0
    return dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve()
    sources = [here, here.with_name('template.py')]
    result = {
        'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
        'fractional_flow_obstruction': exact_obstruction(),
        'actual_template_check': actual_cases(),
        'arithmetic': 'fractions.Fraction',
        'numerical_search_used': False,
        'universal_adjacent_pair_exclusion_claimed': False,
    }
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
