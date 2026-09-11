#!/usr/bin/env python3
"""Exact completion certificates and a marked-core relaxation diagnostic."""

import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

from template import inspect


HERE = Path(__file__).resolve().parent
DIMENSION = 9


class Poly:
    """A small exact polynomial ring for the displayed core identities."""

    def __init__(self, terms=0):
        if isinstance(terms, Poly):
            self.terms = terms.terms.copy()
        elif isinstance(terms, dict):
            self.terms = {p: F(c) for p, c in terms.items() if c}
        else:
            self.terms = {(0,) * DIMENSION: F(terms)} if terms else {}

    @staticmethod
    def var(index):
        powers = [0] * DIMENSION
        powers[index] = 1
        return Poly({tuple(powers): 1})

    def __add__(self, other):
        result = self.terms.copy()
        for p, c in Poly(other).terms.items():
            result[p] = result.get(p, F(0)) + c
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({p: -c for p, c in self.terms.items()})

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        result = {}
        for p, c in self.terms.items():
            for q, d in Poly(other).terms.items():
                key = tuple(a + b for a, b in zip(p, q))
                result[key] = result.get(key, F(0)) + c * d
        return Poly(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result = Poly(1)
        for _ in range(exponent):
            result *= self
        return result

    def __eq__(self, other):
        return self.terms == Poly(other).terms

    def substitute(self, replacements):
        result = Poly()
        for powers, coefficient in self.terms.items():
            term = Poly(coefficient)
            for value, power in zip(replacements, powers):
                term *= value ** power
            result += term
        return result


VARIABLES = [Poly.var(i) for i in range(DIMENSION)]
x, y, z, u, v, q0, q1, outward, total_core = VARIABLES


def bit(sigma, core):
    return (sigma >> (2 - core)) & 1


def core_part(pair, weights, h, moment, flow):
    """All saturated numerator terms meeting the core, before repair."""
    a, b, c = weights
    result = 3 * b ** 2 * c + 6 * a * b * c
    for sigma in pair:
        result += 3 * h[sigma] * sum(weights[i] ** 2 for i in range(3) if bit(sigma, i))
        result += 3 * moment[sigma] * sum(weights[i] for i in range(3) if not bit(sigma, i))
        result += 6 * h[sigma] * (
            a * b * int(bit(sigma, 0) or bit(sigma, 1))
            + a * c * int(bit(sigma, 0) or bit(sigma, 2))
            + b * c * int(not bit(sigma, 1) and bit(sigma, 2))
        )
    left, right = pair
    for i in range(3):
        if bit(left, i) and not bit(right, i):
            result += 6 * weights[i] * flow[left, right]
        if bit(right, i) and not bit(left, i):
            result += 6 * weights[i] * flow[right, left]
    return result


def symbolic_checks():
    count = Counter()
    for pair, coefficient in [
        ((0, 5), y ** 2),
        ((2, 5), y * (y - 2 * u)),
        ((1, 5), y ** 2 + u * (x + z + 2 * y) - q0 - 2 * (u * v - outward)),
    ]:
        h = {pair[0]: u, pair[1]: v}
        moments = {pair[0]: q0, pair[1]: q1}
        flow = {(pair[0], pair[1]): outward, (pair[1], pair[0]): u * v - outward}
        value = core_part(pair, [x, y, z], h, moments, flow)
        swapped = core_part(pair, [z, y, x], h, moments, flow)
        assert swapped - value == 3 * (x - z) * coefficient
        count['symbolic_swap_identities'] += 1

    # Removing shared abc makes the a/c transfer affine when their incidence agrees.
    for partner in [0, 2, 7]:
        pair = tuple(sorted((partner, 5)))
        h = {pair[0]: u, pair[1]: v}
        moments = {pair[0]: q0, pair[1]: q1}
        flow = {(pair[0], pair[1]): outward, (pair[1], pair[0]): u * v - outward}
        value = core_part(pair, [x, y, z], h, moments, flow) - 6 * x * y * z
        replacement = VARIABLES.copy()
        replacement[2] = total_core - x
        transferred = value.substitute(replacement)
        assert all(powers[0] <= 1 for powers in transferred.terms)
        count['shared_repair_affine_identities'] += 1

    pair = (0, 7)
    core = core_part(pair, [x, y, z], {0: u, 7: v}, {0: q0, 7: q1},
                     {(0, 7): outward, (7, 0): u * v - outward})
    s = x + y + z
    collapsed = 3 * v * s ** 2 + 3 * s * q0 + 6 * s * (u * v - outward)
    gain = 3 * y * z * (2 * x + y - 2 * v)
    assert core - collapsed == gain
    replacement = VARIABLES.copy()
    replacement[0] = v
    replacement[1] = F(2, 3) * (total_core - v)
    replacement[2] = F(1, 3) * (total_core - v)
    assert gain.substitute(replacement) == F(4, 9) * (total_core - v) ** 3
    count['core_optimization_identities'] += 2
    return dict(count)


def family():
    pairs = list(combinations(range(8), 2))
    safe = {pair for pair in pairs
            if all(not bit(sigma, 0) for sigma in pair)
            or all(not bit(sigma, 2) for sigma in pair)}
    assert len(safe) == 11
    excluded = safe | {(0, 5)}
    assert len(excluded) == 12
    return sorted(excluded), [pair for pair in pairs if pair not in excluded]


def maximum_edges(weights, arcs):
    size = len(weights)
    eligible = {edge for edge in combinations(range(size), 3)
                if not any(all((i, j) in arcs for j in edge if i != j) for i in edge)}
    tail101 = [i for i in range(3, size)
               if (0, i) in arcs and (i, 1) in arcs and (2, i) in arcs]
    deleted = set()
    branch = 'no_repair'
    if tail101:
        core_pairs = [(0, 1), (0, 2), (1, 2)]
        cheapest = min(core_pairs, key=lambda ij: weights[ij[0]] * weights[ij[1]])
        local_cost = weights[cheapest[0]] * weights[cheapest[1]] * sum(weights[i] for i in tail101)
        if weights[0] * weights[1] * weights[2] <= local_cost:
            deleted = {(0, 1, 2)}
            branch = 'shared_abc'
        else:
            deleted = {tuple(sorted((*cheapest, i))) for i in tail101}
            branch = 'local_' + ''.join('abc'[i] for i in cheapest)
    repeated = {tuple(sorted((i, i, j))) for i, j in arcs}
    return repeated | (eligible - deleted), branch


def numerator(weights, edges):
    return sum((3 if len(set(edge)) == 2 else 6)
               * weights[edge[0]] * weights[edge[1]] * weights[edge[2]] for edge in edges)


def artifact(weights, edges):
    return {'weights': list(weights), 'edges': [list(edge) for edge in sorted(edges)]}


def completion_fixtures():
    counts = Counter()
    excluded, surviving = family()
    for pair in excluded:
        for left_size, right_size in [(1, 1), (1, 2), (2, 1), (2, 2)]:
            tail_types = [pair[0]] * left_size + [pair[1]] * right_size
            size = 3 + len(tail_types)
            tail_pairs = list(combinations(range(3, size), 2))
            codes = (range(1 << len(tail_pairs)) if size <= 6
                     else [0, 1, 7, 15, 31, 42, 55, 63])
            for code in codes:
                arcs = {(1, 2)}
                for i, sigma in enumerate(tail_types, 3):
                    for core in range(3):
                        arcs.add((core, i) if bit(sigma, core) else (i, core))
                for index, (i, j) in enumerate(tail_pairs):
                    arcs.add((j, i) if code >> index & 1 else (i, j))
                for fixture, core in enumerate([(2, 3, 5), (7, 4, 2), (2, 7, 4), (1, 1, 1)]):
                    weights = list(core) + [1 + (2 * i + fixture) % 3 for i in range(len(tail_types))]
                    edges, old_branch = maximum_edges(weights, arcs)
                    checked = inspect(artifact(weights, edges))
                    assert checked['valid']
                    previous = checked['K']
                    counts['full_multiset_checks'] += checked['checked_four_label_multisets']

                    h = {sigma: sum(weights[i] for i, s in enumerate(tail_types, 3) if s == sigma)
                         for sigma in pair}
                    moment = {sigma: sum(weights[i] ** 2 for i, s in enumerate(tail_types, 3) if s == sigma)
                              for sigma in pair}
                    flow = {(a, b): sum(weights[i] * weights[j]
                                      for i, si in enumerate(tail_types, 3)
                                      for j, sj in enumerate(tail_types, 3)
                                      if si == a and sj == b and (i, j) in arcs)
                            for a in pair for b in pair if a != b}
                    tail_edges = {edge for edge in edges if edge[0] >= 3}
                    penalty = 6 * min(weights[0] * weights[1] * weights[2],
                                      min(weights[0] * weights[1], weights[0] * weights[2],
                                          weights[1] * weights[2]) * h.get(5, 0))
                    assert previous == numerator(weights, tail_edges) + core_part(
                        pair, weights[:3], h, moment, flow) - penalty
                    counts['core_formula_checks'] += 1

                    if all(not bit(sigma, 0) for sigma in pair):
                        addition = (0, 1)
                        reason = 'safe_a'
                    elif all(not bit(sigma, 2) for sigma in pair):
                        addition = (2, 0)
                        reason = 'safe_c'
                    else:
                        assert pair == (0, 5)
                        if weights[0] > weights[2]:
                            weights[0], weights[2] = weights[2], weights[0]
                            counts['weight_swaps'] += 1
                        edges, branch = maximum_edges(weights, arcs)
                        assert numerator(weights, edges) >= previous
                        addition = {'shared_abc': (1, 0), 'local_ab': (0, 1), 'local_ac': (0, 2)}[branch]
                        reason = branch
                    before_addition = numerator(weights, edges)
                    edges.add(tuple(sorted((addition[0], addition[0], addition[1]))))
                    repaired = inspect(artifact(weights, edges))
                    assert repaired['valid']
                    assert repaired['K'] == before_addition + 3 * weights[addition[0]] ** 2 * weights[addition[1]]
                    assert repaired['K'] >= previous
                    counts['full_multiset_checks'] += repaired['checked_four_label_multisets']
                    counts['completion_' + reason] += 1
                    counts['orientation_weight_cases'] += 1
    assert counts['orientation_weight_cases'] == 1248
    return {
        'excluded_pairs': [[format(i, '03b') for i in pair] for pair in excluded],
        'remaining_pairs': [[format(i, '03b') for i in pair] for pair in surviving],
        'counts': dict(counts),
    }


def collapsed_diagnostic():
    """Finite rational diagnostic of a specifically weaker marked-core estimate."""
    best = None
    count = 0
    for a in range(1, 30):
        for b in range(1, 30 - a):
            c = 30 - a - b
            s, u, v = [F(w, 30) for w in (a, b, c)]
            t = u + v
            if not v < s < 7 * v:
                continue
            ratio = s * u / t ** 2
            if ratio <= F(1, 36):
                q = F(4, 9) * t ** 2 + 2 * s * u
            elif ratio <= F(1, 4):
                q = t ** 2 / 2
            else:
                q = min(2 * s * u, u ** 2 + v ** 2)
            k = int(t ** 2 // q)
            moment = ((2 * k + 1) * t * q - t ** 3) / (k * (k + 1))
            conditional = s ** 3 + moment + 3 * s * v ** 2 + 3 * (s * u + (t ** 2 - q) / 2) ** 2 / t
            old_stability = F(4, 9) + F(3, 4) * (s ** 2 + q - F(1, 3)) ** 2
            gap = max(conditional, old_stability) - F(4, 9) - F(4, 9) * (s - v) ** 3
            entry = (gap, s, u, v, q, conditional, old_stability)
            if best is None or entry[0] < best[0]:
                best = entry
            count += 1
    assert count == 154
    gap, s, u, v, q, conditional, old_stability = best
    assert (gap, s, u, v, q) == (-F(1, 30375), F(2, 5), F(4, 15), F(1, 3), F(41, 225))
    assert q == u ** 2 + v ** 2
    # The sharper 5/4 coefficient gives exactly the same active conditional bound.
    stronger_stability = F(4, 9) + F(5, 4) * (s ** 2 + q - F(1, 3)) ** 2
    assert stronger_stability == conditional == F(4501, 10125)
    weak_upper = 1 - max(conditional, stronger_stability) + F(4, 9) * (s - v) ** 3
    assert weak_upper == F(5, 9) + F(1, 30375)

    weights = [15, 2, 1, 12, 15]
    arcs = {(1, 2)}
    for core in range(3):
        arcs.add((3, core))
        arcs.add((core, 4))
    arcs.add((4, 3))
    edges, _ = maximum_edges(weights, arcs)
    checked = inspect(artifact(weights, edges))
    assert checked['valid'] and not checked['counterexample']
    actual = F(checked['K'], sum(weights) ** 3)
    variance = 3 * u * v * (s - u) ** 2 / (u + v)
    assert variance == F(16, 2025)
    assert actual == weak_upper - variance == F(5, 9) - F(239, 30375)
    return {
        'diagnostic_scope': 'Collapsed marked-core Jensen plus exact rational tail-moment bound and stability; NOT the full two-partition bound.',
        'rational_grid_points': count,
        'grid_denominator': 30,
        'best_core_mass_s': str(s),
        'best_h000': str(u),
        'best_h111': str(v),
        'tail_second_moment': str(q),
        'conditional_energy': str(conditional),
        'stability_coefficient_3_over_4': str(old_stability),
        'stability_coefficient_5_over_4': str(stronger_stability),
        'weaker_upper': str(weak_upper),
        'weaker_margin': str(weak_upper - F(5, 9)),
        'actual_two_atom_variance_penalty': str(variance),
        'actual_density': str(actual),
        'actual_margin': str(actual - F(5, 9)),
        'realizing_template': artifact(weights, edges),
        'realization_checker': checked,
        'full_partition_false_positive_claimed': False,
        'counterexample_template': False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    start = time.process_time()
    result = {
        'status': 'PASS',
        'scope': 'Twelve of twenty-eight actual two-type families excluded at arbitrary support, with additional conditional reductions.',
        'symbolic_check': symbolic_checks(),
        'completion': completion_fixtures(),
        'collapsed_diagnostic': collapsed_diagnostic(),
        'native_solver_used': False,
        'heuristic_search_used': False,
    }
    result['dependencies_sha256'] = {
        path.name: hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [Path(__file__), HERE / 'template.py', HERE / 'missing-pair.md',
                     HERE / 'matching-theorem.md', HERE / 'tail-moment-bound.md',
                     HERE / 'adjacent-one-type.md', HERE / 'tournament-moment-frontier.md']
    }
    result['resource'] = {
        'cpu_seconds_before_json_export': time.process_time() - start,
        'peak_rss_mib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == 'darwin' else 1024),
        'python': sys.version.split()[0],
    }
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ['status', 'symbolic_check', 'resource']}, indent=2))
    print(json.dumps(result['completion']['counts'], indent=2))


if __name__ == '__main__':
    main()
