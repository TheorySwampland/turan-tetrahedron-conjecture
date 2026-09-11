#!/usr/bin/env python3
"""Exact two-endpoint conditioning with every tail-incidence cut."""

from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import resource
import time


def solve(matrix, rhs):
    n = len(rhs)
    rows = [list(map(F, row)) + [F(value)] for row, value in zip(matrix, rhs)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if rows[i][col]), None)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [x / divisor for x in rows[col]]
        for i in range(n):
            if i != col and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[col])]
    return [row[-1] for row in rows]


def cubic_lower(mass, moment):
    """Rational supporting line of the proved sharp third-moment bound."""
    mass, moment = F(mass), F(moment)
    if mass == 0:
        assert moment == 0
        return F(0)
    assert 0 < moment <= mass * mass
    k = int(mass * mass // moment)
    return ((2 * k + 1) * mass * moment - mass**3) / (k * (k + 1))


def all_cut_energy(groups):
    """Return exact minimum and a dual certificate for <=4 positive groups.

    Group entries are (mass, second moment, fixed endpoint score offset).
    This relaxes atom realization; it never asserts that accepted data have
    an underlying tournament with the prescribed atom moments.
    """
    assert 1 <= len(groups) <= 4
    mass = [F(g[0]) for g in groups]
    moment = [F(g[1]) for g in groups]
    offset = [F(g[2]) for g in groups]
    assert all(m > 0 and 0 < q <= m * m for m, q in zip(mass, moment))
    h = sum(mass)
    total_score = sum(m * o for m, o in zip(mass, offset)) + (h * h - sum(moment)) / 2
    count = len(groups)
    cuts = []
    for mask in range(1, (1 << count) - 1):
        selected = [i for i in range(count) if mask >> i & 1]
        m = sum(mass[i] for i in selected)
        lower = sum(mass[i] * offset[i] for i in selected) + (m * m - sum(moment[i] for i in selected)) / 2
        cuts.append((mask, m, lower))
    base_score = [m * total_score / h for m in mass]
    attempts = 0
    for active_size in range(count):
        for active in combinations(cuts, active_size):
            attempts += 1
            gram = [[sum(mass[i] for i in range(count)
                         if first[0] >> i & 1 and second[0] >> i & 1)
                     - first[1] * second[1] / h for second in active] for first in active]
            rhs = [lower - m * total_score / h for _, m, lower in active]
            multiplier = solve(gram, rhs)
            if multiplier is None or any(value < 0 for value in multiplier):
                continue
            scores = [base_score[i] + mass[i] * sum(value * (F(mask >> i & 1) - m / h)
                      for value, (mask, m, _) in zip(multiplier, active)) for i in range(count)]
            if any(sum(scores[i] for i in range(count) if mask >> i & 1) < lower
                   for mask, _, lower in cuts):
                continue
            # Exact primal feasibility, dual sign, stationarity, and complementarity.
            assert sum(scores) == total_score
            dual_base = total_score / h - sum(value * m / h for value, (_, m, _) in zip(multiplier, active))
            for i in range(count):
                assert scores[i] / mass[i] == dual_base + sum(value for value, (mask, _, _) in zip(multiplier, active) if mask >> i & 1)
            assert all(sum(scores[i] for i in range(count) if mask >> i & 1) == lower
                       for mask, _, lower in active)
            energy = sum(score * score / m for score, m in zip(scores, mass))
            return {
                "energy": energy,
                "total_score": total_score,
                "scores": scores,
                "active_cut_masks": [entry[0] for entry in active],
                "multipliers": multiplier,
                "dual_base": dual_base,
                "projections_attempted": attempts,
                "cut_count": len(cuts),
            }
    raise AssertionError("No exact KKT certificate found")


def evaluate(weights, arcs, mark, target):
    weights = list(map(F, weights))
    n = len(weights)
    assert all(w > 0 for w in weights) and mark != target
    arcs = set(map(tuple, arcs))
    assert len(arcs) == n * (n - 1) // 2
    assert all(((i, j) in arcs) != ((j, i) in arcs) for i, j in combinations(range(n), 2))
    assert (mark, target) in arcs
    score = [sum(weights[j] for i, j in arcs if i == vertex) for vertex in range(n)]
    s, z = weights[mark], weights[target]
    p, r = score[mark] - z, score[target]
    assert 0 < p < s and z > 0
    total = sum(weights)
    moment = sum(w * w for w in weights)
    cubic = sum(w**3 for w in weights)
    energy = sum(w * d * d for w, d in zip(weights, score))
    actual = cubic + 3 * energy
    h = total - s - z
    mu = (total * total - moment) / (2 * total)
    endpoint_energy = s * score[mark]**2 + z * r**2
    groups = {}
    group_actual_score = {}
    for i, w in enumerate(weights):
        if i in (mark, target):
            continue
        alpha, beta = int((i, mark) in arcs), int((i, target) in arcs)
        key = (alpha, beta)
        if key not in groups:
            groups[key] = [F(0), F(0), s * alpha + z * beta]
            group_actual_score[key] = F(0)
        groups[key][0] += w
        groups[key][1] += w * w
        group_actual_score[key] += w * score[i]
    keys = sorted(groups)
    ordered = [groups[key] for key in keys]
    qp = all_cut_energy(ordered)
    tail_score = total * mu - s * score[mark] - z * r
    assert qp["total_score"] == tail_score
    actual_group_energy = sum(group_actual_score[key]**2 / groups[key][0] for key in keys)
    actual_tail_energy = energy - endpoint_energy
    assert tail_score**2 / h <= qp["energy"] <= actual_group_energy <= actual_tail_energy
    tail_moment = moment - s * s - z * z
    # Endpoint rows and all four groups retain atom-square capacities.
    assert tail_moment <= sum(group[0]**2 for group in ordered) <= p**2 + (h - p)**2
    lower_r = max(cubic_lower(h, tail_moment), sum(cubic_lower(g[0], g[1]) for g in ordered))
    assert lower_r <= cubic - s**3 - z**3
    endpoint_variance = endpoint_energy + tail_score**2 / h - total * mu * mu
    cut_variance = endpoint_energy + qp["energy"] - total * mu * mu
    moment_term = 4 * total**3 / 9 + 3 * (moment - total * total / 3)**2 / (4 * total)
    bounds = {
        "joint_endpoint": moment_term + 15 * endpoint_variance / 8,
        "joint_all_cuts": moment_term + 15 * cut_variance / 8,
        "cubic_endpoint": s**3 + z**3 + lower_r + 3 * (endpoint_energy + tail_score**2 / h),
        "cubic_all_cuts": s**3 + z**3 + lower_r + 3 * (endpoint_energy + qp["energy"]),
        "fixed_weights_all_cuts": cubic + 3 * (endpoint_energy + qp["energy"]),
    }
    threshold = 4 * total**3 / 9 + 3 * z * p * p
    assert all(value <= actual for value in bounds.values())
    return {
        "weights": weights,
        "mark": mark,
        "target": target,
        "s_z_p_r": [s, z, p, r],
        "groups": [{"incoming_bits": key, "mass_moment_offset": groups[key]} for key in keys],
        "qp": qp,
        "endpoint_tail_energy": tail_score**2 / h,
        "cut_improvement": qp["energy"] - tail_score**2 / h,
        "bound_minus_target": {key: value - threshold for key, value in bounds.items()},
        "actual_minus_target": actual - threshold,
        "new_summary_bound_certifies": max(bounds["joint_all_cuts"], bounds["cubic_all_cuts"]) >= threshold,
        "old_endpoint_bound_certifies": max(bounds["joint_endpoint"], bounds["cubic_endpoint"]) >= threshold,
    }


def serializable(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serializable(item) for item in value]
    return value


def run():
    started = time.process_time()
    source = Path(__file__)
    retained_path = source.with_name("two-mark-search-result.json")
    retained = json.loads(retained_path.read_text())
    examples = {}
    for name, record in retained["records"].items():
        examples[name] = evaluate(record["weights"], record["arcs"], record["mark"], record["target"])
    examples["four_label_calibration"] = evaluate([2, 1, 1, 1],
        [(0, 1), (0, 2), (3, 0), (1, 2), (1, 3), (2, 3)], 0, 1)
    assert examples["four_label_calibration"]["cut_improvement"] == F(1, 2)
    result = {
        "status": "PASS",
        "scope": "Exact sufficient energy bounds and calibration on frozen actual tournaments; no global designated-arc theorem or search",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "retained_input_sha256": hashlib.sha256(retained_path.read_bytes()).hexdigest(),
        "record_count": len(examples),
        "strict_cut_improvement_count": sum(item["cut_improvement"] > 0 for item in examples.values()),
        "summary_bound_certificate_count": sum(item["new_summary_bound_certifies"] for item in examples.values()),
        "newly_certified_over_endpoint_count": sum(item["new_summary_bound_certifies"] and not item["old_endpoint_bound_certifies"] for item in examples.values()),
        "projection_attempts": sum(item["qp"]["projections_attempted"] for item in examples.values()),
        "examples": examples,
        "process_cpu_seconds": time.process_time() - started,
        "max_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    }
    result = serializable(result)
    source.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "examples"}, indent=2))


if __name__ == "__main__":
    run()
