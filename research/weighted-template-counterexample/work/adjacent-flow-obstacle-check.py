#!/usr/bin/env python3
"""Exact counterexample to the type relaxation and its partition refinement."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path

from template import inspect


HERE = Path(__file__).resolve().parent
ENERGY_SOURCE = HERE / 'adjacent-type-energy-check.py'
SPEC = spec_from_file_location('reviewed_type_energy', ENERGY_SOURCE)
energy = module_from_spec(SPEC)
SPEC.loader.exec_module(energy)


def partitions(labels):
    """Each set partition appears once, in restricted-growth order."""
    labels = tuple(labels)
    blocks = []

    def visit(index):
        if index == len(labels):
            yield tuple(tuple(block) for block in blocks)
            return
        label = labels[index]
        for block in blocks:
            block.append(label)
            yield from visit(index + 1)
            block.pop()
        blocks.append([label])
        yield from visit(index + 1)
        blocks.pop()

    yield from visit(0)


def partition_bounds(h, q, ell, flow):
    """Preserve original offsets before aggregating any tail types."""
    if not h:
        return [((), F(0))]
    offset = sum(
        6 * ell[sigma] * ((h[sigma] ** 2 - q[sigma]) / 2
                          + sum(flow[sigma, rho] for rho in h if rho != sigma))
        + 3 * h[sigma] * ell[sigma] ** 2
        for sigma in h
    )
    result = []
    for partition in partitions(sorted(h)):
        mass = {i: sum(h[sigma] for sigma in block) for i, block in enumerate(partition)}
        moment = {i: sum(q[sigma] for sigma in block) for i, block in enumerate(partition)}
        transfer = {(i, j): sum(flow[sigma, rho] for sigma in left for rho in right)
                    for i, left in enumerate(partition) for j, right in enumerate(partition)
                    if i != j}
        zero_core = {i: F(0) for i in mass}
        blocks = energy.type_bounds(mass, moment, zero_core, transfer)
        result.append((partition, offset + sum(row['B'] for row in blocks.values())))
    old = sum(row['B'] for row in energy.type_bounds(h, q, ell, flow).values())
    singleton = tuple((sigma,) for sigma in sorted(h))
    assert dict(result)[singleton] == old
    return result


def actual_data(weights, arcs):
    weights = list(map(F, weights))
    tail = range(3, len(weights))
    sigma_of = {i: sum(int((core, i) in arcs) << (2 - core) for core in range(3))
                for i in tail}
    groups = {sigma: [i for i in tail if sigma_of[i] == sigma and weights[i] > 0]
              for sigma in range(8)}
    groups = {sigma: group for sigma, group in groups.items() if group}
    h = {sigma: sum(weights[i] for i in group) for sigma, group in groups.items()}
    q = {sigma: sum(weights[i] ** 2 for i in group) for sigma, group in groups.items()}
    ell = {sigma: sum(weights[core] for core in range(3)
                      if not (sigma >> (2 - core) & 1)) for sigma in groups}
    flow = {(sigma, rho): sum(weights[i] * weights[j] for i in group for j in groups[rho]
                             if (i, j) in arcs)
            for sigma, group in groups.items() for rho in groups if sigma != rho}
    score = {i: sum(weights[j] for j in range(len(weights)) if (i, j) in arcs) for i in tail}
    actual_energy = sum(weights[i] ** 3 + 3 * weights[i] * score[i] ** 2 for i in tail)
    return h, q, ell, flow, actual_energy


def fixture():
    x = y = z = F(1, 1000)
    h = {1: F(1, 50), 2: F(977, 1000)}
    q = {1: h[1] ** 2, 2: F(7, 16) * h[2] ** 2}
    ell = {1: x + y, 2: x + z}
    flow = {(1, 2): F(2931, 500000), (2, 1): F(6839, 500000)}
    assert x + y + z + sum(h.values()) == 1
    assert all(0 < q[sigma] <= h[sigma] ** 2 for sigma in h)
    assert sum(flow.values()) == h[1] * h[2]
    atom_slack = flow[1, 2] ** 2 + flow[2, 1] ** 2 - q[1] * q[2]
    assert atom_slack == F(54408153, 10 ** 12) > 0
    p = [sum(h[sigma] for sigma in h if sigma >> (2 - core) & 1) for core in range(3)]
    repair = F(0)
    core_r = 15 * x ** 3
    core_energy = x * p[0] ** 2 + y * (z + p[1]) ** 2 + z * p[2] ** 2
    partition_values = partition_bounds(h, q, ell, flow)
    upper = {partition: 1 - core_r - 3 * core_energy - bound - repair
             for partition, bound in partition_values}
    old = upper[((1,), (2,))]
    fused = upper[((1, 2),)]
    assert old == F(2895711449373, 5120000000000)
    assert old - F(5, 9) == F(461403044357, 46080000000000) > 0
    assert fused == F(1593230173, 2880000000)
    assert fused - F(5, 9) == -F(752203, 320000000)

    # A rational realization of the incidence, moments, and flows.
    # The large type proportions are (6,6,25,1,1,1)/40.
    integer_weights = [40, 40, 40, 800, 5862, 5862, 24425, 977, 977, 977]
    assert sum(integer_weights) == 40000
    sigma_of = {3: 1, **{i: 2 for i in range(4, 10)}}
    arcs = {(1, 2)}
    for i, sigma in sigma_of.items():
        for core in range(3):
            arcs.add((core, i) if sigma >> (2 - core) & 1 else (i, core))
    arcs |= {(3, 4), (3, 5)} | {(i, 3) for i in range(6, 10)}
    arcs |= set(combinations(range(4, 10), 2))
    normalized = [F(w, 40000) for w in integer_weights]
    got_h, got_q, got_ell, got_flow, actual_energy = actual_data(normalized, arcs)
    assert (got_h, got_q, got_ell, got_flow) == (h, q, ell, flow)
    assert all(bound <= actual_energy for _, bound in partition_values)
    eligible = {edge for edge in combinations(range(10), 3)
                if not any(all((i, j) in arcs for j in edge if i != j) for i in edge)}
    repeated = {tuple(sorted((i, i, j))) for i, j in arcs}
    template = {'weights': integer_weights,
                'edges': [list(edge) for edge in sorted(eligible | repeated)]}
    checked = inspect(template)
    assert checked['valid'] and not checked['counterexample']
    actual_density = F(checked['K'], checked['Q'] ** 3)
    assert actual_density <= fused < F(5, 9) < old
    return {
        'core_weights': ['1/1000'] * 3,
        'type_mass': {format(k, '03b'): str(v) for k, v in h.items()},
        'type_second_moment': {format(k, '03b'): str(v) for k, v in q.items()},
        'flow': {format(i, '03b') + '->' + format(j, '03b'): str(v)
                 for (i, j), v in flow.items()},
        'pair_atom_slack': str(atom_slack),
        'original_type_bound_upper': str(old),
        'original_margin_over_five_ninths': str(old - F(5, 9)),
        'one_block_bound_upper': str(fused),
        'one_block_margin_over_five_ninths': str(fused - F(5, 9)),
        'original_type_branches': {
            format(k, '03b'): {name: str(value) for name, value in row.items()}
            for k, row in energy.type_bounds(h, q, ell, flow).items()
        },
        'moment_and_flow_data_jointly_realized': True,
        'realizing_template': template,
        'realizing_template_checker': checked,
        'counterexample_template': False,
    }


def actual_partition_checks():
    counts = Counter()
    original_checker = energy.check_actual

    def wrapped(weights, arcs, original_counts):
        original_checker(weights, arcs, original_counts)
        h, q, ell, flow, actual_energy = actual_data(weights, arcs)
        values = partition_bounds(h, q, ell, flow)
        assert len(values) == (1, 1, 2, 5)[len(h)]
        assert all(bound <= actual_energy for _, bound in values)
        counts['actual_orientation_weight_cases'] += 1
        counts['partition_bounds_checked'] += len(values)
        counts['strict_improvements_over_original'] += int(
            max(bound for _, bound in values) >
            dict(values)[tuple((sigma,) for sigma in sorted(h))]
        )

    energy.check_actual = wrapped
    try:
        previous_counts = energy.actual_cases()
    finally:
        energy.check_actual = original_checker
    return {'partition_checks': dict(counts), 'reused_exact_fixture_coverage': previous_counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    assert [len(list(partitions(range(k)))) for k in range(4)] == [1, 1, 2, 5]
    sources = [Path(__file__).resolve(), ENERGY_SOURCE, HERE / 'template.py',
               HERE / 'adjacent-flow-obstacle-probe.py']
    result = {
        'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
        'exact_obstruction': fixture(),
        'actual_template_partition_review': actual_partition_checks(),
        'arithmetic': 'fractions.Fraction',
        'numerical_search_used_by_checker': False,
        'universal_adjacent_pair_exclusion_claimed': False,
    }
    data = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(data)
    print(data)


if __name__ == '__main__':
    main()
