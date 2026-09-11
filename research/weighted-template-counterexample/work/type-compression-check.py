"""Exact within-type interpolation, compression, and sharpness verification."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import random
import resource
import sys
import time

from template import inspect

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('type_compression_base', HERE / 'adjacent-two-type-check.py')
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)


def core_arcs(types):
    arcs = {(1, 2)}
    for i, sigma in enumerate(types, 3):
        for core in range(3):
            arcs.add((core, i) if BASE.bit(sigma, core) else (i, core))
    return arcs


def checked(weights, arcs, counts):
    edges, branch = BASE.maximum_edges(weights, arcs)
    template = BASE.artifact(weights, edges)
    result = inspect(template)
    assert result['valid']
    counts['template_checks'] += 1
    counts['four_label_multisets'] += result['checked_four_label_multisets']
    counts['repair_' + branch] += 1
    return result['K'], template, result


def coefficient(weights, arcs, i, j, sigma):
    assert (i, j) in arcs
    alpha = sum(weights[k] for k in range(3, len(weights)) if k not in (i, j) and (i, k) in arcs)
    beta = sum(weights[k] for k in range(3, len(weights)) if k not in (i, j) and (j, k) in arcs)
    gamma = sum(weights[k] for k in range(3, len(weights))
                if k not in (i, j) and (j, k) in arcs and (k, i) in arcs)
    incoming_core = sum(weights[k] for k in range(3) if not BASE.bit(sigma, k))
    return alpha + beta - 2 * gamma + 2 * incoming_core


def interpolation(counts):
    for sigma in range(8):
        types = [sigma, sigma, (sigma + 1) % 8, (sigma + 5) % 8]
        for code in range(16):
            arcs = core_arcs(types) | {(3, 4), (5, 6)}
            for k, mode in ((5, code % 4), (6, code // 4)):
                # Common successor, common predecessor, forward path, cyclic path.
                pairs = [((3, k), (4, k)), ((k, 3), (k, 4)),
                         ((3, k), (k, 4)), ((k, 3), (4, k))]
                arcs.update(pairs[mode])
            for core in ((2, 3, 5), (7, 2, 4), (2, 7, 4), (4, 7, 2)):
                values = []
                for v in range(7):
                    weights = list(core) + [v, 6 - v, 2, 3]
                    value, _, _ = checked(weights, arcs, counts)
                    values.append(value)
                weights = list(core) + [3, 3, 2, 3]
                constant = coefficient(weights, arcs, 3, 4, sigma)
                incoming_core = sum(core[k] for k in range(3) if not BASE.bit(sigma, k))
                assert constant >= 2 * incoming_core - 5
                for v in range(1, 6):
                    chord = F((6 - v) * values[0] + v * values[6], 6)
                    assert values[v] - chord == 3 * v * (6 - v) * (v - constant)
                    counts['interpolation_identity'] += 1
                    if 2 * incoming_core >= 11:
                        assert values[v] < chord <= max(values[0], values[6])
                        counts['strict_endpoint_comparison'] += 1
                counts['orientation_weight_fixture'] += 1


def compress(counts):
    rng = random.Random(20260912041)
    summaries = []
    for size in range(1, 5):
        for support in combinations(range(7), size):
            types = [sigma for sigma in support for _ in range(2)]
            weights = [20, 21, 22] + [w for _ in support for w in (2, 1)]
            arcs = core_arcs(types)
            for i, j in combinations(range(3, len(weights)), 2):
                arcs.add((i, j) if rng.randrange(2) else (j, i))
            initial, _, _ = checked(weights, arcs, counts)
            previous = initial
            for sigma in support:
                same = [i for i, kind in enumerate(types, 3) if kind == sigma and weights[i] > 0]
                assert len(same) == 2
                i, j = same
                if (i, j) not in arcs:
                    i, j = j, i
                r, v = weights[i] + weights[j], weights[i]
                mass = sum(weights[3:])
                incoming_core = sum(weights[k] for k in range(3) if not BASE.bit(sigma, k))
                assert 2 * incoming_core >= mass
                assert coefficient(weights, arcs, i, j, sigma) >= r
                endpoints = []
                for chosen in (i, j):
                    moved = weights.copy()
                    moved[i] = moved[j] = 0
                    moved[chosen] = r
                    value, _, _ = checked(moved, arcs, counts)
                    endpoints.append((value, moved))
                weights = max(endpoints, key=lambda row: row[0])[1]
                value = max(row[0] for row in endpoints)
                assert value > previous
                previous = value
                counts['strict_compression_step'] += 1
            positive = [i for i, w in enumerate(weights) if w > 0]
            relabel = {i: j for j, i in enumerate(positive)}
            reduced_arcs = {(relabel[i], relabel[j]) for i, j in arcs if i in relabel and j in relabel}
            reduced_weights = [weights[i] for i in positive]
            final, _, result = checked(reduced_weights, reduced_arcs, counts)
            assert final == previous and len(reduced_weights) == 3 + size <= 7
            assert result['margin_9K_minus_5Q3'] <= 0
            summaries.append({'type_support': [format(sigma, '03b') for sigma in support],
                              'initial_K': initial, 'final_K': final,
                              'final_positive_support': len(reduced_weights)})
            counts['compression_case'] += 1
    return summaries


def obstruction(counts):
    weights = [2, 2, 2, 13, 1]
    arcs = core_arcs([0, 0]) | {(3, 4)}
    value, template, result = checked(weights, arcs, counts)
    endpoint_values = []
    for i in (3, 4):
        moved = weights.copy()
        moved[3] = moved[4] = 0
        moved[i] = 14
        endpoint, _, _ = checked(moved, arcs, counts)
        endpoint_values.append(endpoint)
    assert value == 3639 and endpoint_values == [3600, 3600]
    assert value - max(endpoint_values) == 39
    assert result['margin_9K_minus_5Q3'] < 0
    return {'template': template, 'receiver': result, 'endpoint_K': endpoint_values,
            'strict_interior_advantage': 39,
            'scope': 'Sharpness of a blanket within-type compression threshold, not a density counterexample'}


def verify():
    counts = Counter()
    interpolation(counts)
    summaries = compress(counts)
    retained = obstruction(counts)
    return dict(counts), summaries, retained


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE / 'type-compression-result.json')
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
    started = time.process_time()
    counts, summaries, retained = verify()
    result = {'status': 'PASS', 'scope': 'Exact calibration of an analytic compression theorem; no optimization campaign',
              'counter': counts, 'compression_summary': summaries, 'obstruction': retained,
              'source_sha256': {name: sha256((HERE / name).read_bytes()).hexdigest() for name in
                                ('type-compression-check.py', 'adjacent-two-type-check.py', 'template.py')},
              'cpu_seconds': time.process_time() - started,
              'peak_rss_bytes': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    if sys.platform != 'darwin':
        result['peak_rss_bytes'] *= 1024
    assert result['peak_rss_bytes'] < 200000000
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'counter', 'cpu_seconds', 'peak_rss_bytes')}))


if __name__ == '__main__':
    main()
