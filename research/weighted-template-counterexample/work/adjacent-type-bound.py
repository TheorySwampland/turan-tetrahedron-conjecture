"""Exact joint tail-type second-moment bound for two adjacent missing pairs."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from functools import cache
import hashlib
from itertools import combinations
import json
from pathlib import Path
import random
import time


TYPES = tuple(range(8))
CONFLICT = 5  # Core-to-tail bits (a,b,c)=(1,0,1), with core arc b->c.
FREE = tuple(i for i in TYPES if i != CONFLICT)


def column(kind):
    return (1, (kind >> 2) & 1, (kind >> 1) & 1, kind & 1)


def inverse(matrix):
    n = len(matrix)
    rows = [[F(x) for x in row] + [F(i == j) for j in range(n)]
            for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        scale = rows[j][j]
        rows[j] = [x / scale for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                scale = rows[i][j]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[j])]
    return tuple(tuple(row[n:]) for row in rows)


@cache
def bases():
    result = []
    for chosen in combinations(FREE, 4):
        matrix = tuple(tuple(column(kind)[i] for kind in chosen) for i in range(4))
        inv = inverse(matrix)
        if inv is not None:
            for i in range(4):
                for j in range(4):
                    assert sum(matrix[i][k] * inv[k][j] for k in range(4)) == (i == j)
            result.append((chosen, inv))
    return tuple(result)


def joint_bound(total, marginals, conflict):
    total, conflict = F(total), F(conflict)
    marginals = tuple(map(F, marginals))
    if len(marginals) != 3:
        raise ValueError("exactly three core-to-tail marginals are required")
    if total < 0 or conflict < 0 or any(p < 0 or p > total for p in marginals):
        return {"feasible": False, "vertices": (), "upper_second_moment": None}
    target = (total - conflict, marginals[0] - conflict,
              marginals[1], marginals[2] - conflict)
    vertices = set()
    for chosen, inv in bases():
        values = [sum(inv[i][j] * target[j] for j in range(4)) for i in range(4)]
        if any(x < 0 for x in values):
            continue
        masses = [F(0)] * 8
        masses[CONFLICT] = conflict
        for kind, value in zip(chosen, values):
            masses[kind] = value
        assert tuple(sum(column(kind)[i] * masses[kind] for kind in TYPES)
                     for i in range(4)) == (total, *marginals)
        vertices.add(tuple(masses))
    if not vertices:
        return {"feasible": False, "vertices": (), "upper_second_moment": None}
    vertices = tuple(sorted(vertices))
    upper = max(sum(x * x for x in vertex) for vertex in vertices)
    maximum = next(vertex for vertex in vertices if sum(x * x for x in vertex) == upper)
    return {"feasible": True, "vertices": vertices,
            "upper_second_moment": upper, "maximizing_vertex": maximum}


def encoded(result):
    return {key: [[str(x) for x in row] for row in value] if key == "vertices"
            else [str(x) for x in value] if key == "maximizing_vertex"
            else str(value) if isinstance(value, F) else value
            for key, value in result.items()}


def calibrate():
    zero = joint_bound(0, (0, 0, 0), 0)
    assert zero["feasible"] and zero["upper_second_moment"] == 0
    assert not joint_bound(1, (1, 0, 1), 0)["feasible"]
    assert not joint_bound(1, (0, 0, 0), 1)["feasible"]
    assert joint_bound(1, (1, 1, 1), 0)["upper_second_moment"] == 1
    rng = random.Random(20260912)
    for _ in range(128):
        atoms = [(rng.randrange(8), F(rng.randrange(1, 9)))
                 for _ in range(rng.randrange(1, 13))]
        total = sum(w for _, w in atoms)
        marginals = [sum(w * column(kind)[i] for kind, w in atoms) for i in range(1, 4)]
        conflict = sum(w for kind, w in atoms if kind == CONFLICT)
        result = joint_bound(total, marginals, conflict)
        assert result["feasible"]
        assert sum(w * w for _, w in atoms) <= result["upper_second_moment"]
    return {"boundary_cases": 4, "seeded_actual_tail_cases": 128,
            "every_retained_basis_inverse_checked": True,
            "candidate_basis_count": 35, "nonsingular_basis_count": len(bases())}


def candidate_check(record):
    certificate = record["best"]["certificate"]
    weights = certificate["weights"]
    arcs = {(edge[0], edge[2]) if edge[0] == edge[1] else (edge[1], edge[0])
            for edge in certificate["edges"] if len(set(edge)) == 2}
    a, b, c = (0, 1, 2) if (1, 2) in arcs else (0, 2, 1)
    assert (b, c) in arcs
    tail = [v for v in range(len(weights)) if v not in (a, b, c)]
    total = sum(weights[v] for v in tail)
    marginal = [sum(weights[v] for v in tail if (u, v) in arcs) for u in (a, b, c)]
    conflict = sum(weights[v] for v in tail if (a, v) in arcs and (c, v) in arcs and (v, b) in arcs)
    square = sum(weights[v] ** 2 for v in tail)
    result = joint_bound(total, marginal, conflict)
    assert result["feasible"] and square <= result["upper_second_moment"]
    return {"core_order": [a, b, c], "tail_weight": total, "marginal": marginal,
            "conflict_weight": conflict, "actual_tail_second_moment": square,
            "joint_bound": encoded(result), "density_exclusion_claimed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--candidate-record", type=Path)
    args = parser.parse_args()
    started = time.process_time()
    calibration = calibrate()
    obstruction = joint_bound(F(12, 25), (F(8, 25), F(4, 25), F(8, 25)), 0)
    assert obstruction["upper_second_moment"] == F(48, 625)
    assert obstruction["vertices"] == ((F(0), F(4, 25), F(0), F(0), F(4, 25), F(0), F(0), F(4, 25)),)
    repaired = joint_bound(F(12, 25), (F(8, 25), F(4, 25), F(8, 25)), F(8, 25))
    assert repaired["upper_second_moment"] == F(80, 625)
    result = {"method": "complete exact vertex enumeration of the joint orientation-type mass polytope",
              "scope": "tail incidence and second moment only; not full-template score or density feasibility",
              "calibration": calibration, "obstruction_T_zero": encoded(obstruction),
              "obstruction_requested_second_moment": "16/125",
              "obstruction_second_moment_excess": str(F(80 - 48, 625)),
              "same_marginal_with_T_eight_over_twentyfive": encoded(repaired),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    if args.candidate_record:
        record = json.loads(args.candidate_record.read_text())
        result["saved_candidate"] = candidate_check(record)
        result["candidate_record_sha256"] = hashlib.sha256(args.candidate_record.read_bytes()).hexdigest()
    result["cpu_seconds"] = time.process_time() - started
    data = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(data)
    print(data, end="")


if __name__ == "__main__":
    main()
