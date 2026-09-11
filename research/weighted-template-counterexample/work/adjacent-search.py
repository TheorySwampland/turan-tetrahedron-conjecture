"""Integer-weight search with exactly two adjacent missing pair orientations."""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from math import exp, isqrt
from pathlib import Path
import platform
import random
import resource
import sys
import time

from template import inspect


def conflicts(out: list[int]) -> list[int]:
    if out[1] >> 2 & 1:
        return [d for d in range(3, len(out)) if out[0] >> d & 1 and out[2] >> d & 1 and out[d] >> 1 & 1]
    return [d for d in range(3, len(out)) if out[0] >> d & 1 and out[1] >> d & 1 and out[d] >> 2 & 1]


def base(z: list[int]) -> int:
    return sum(z)**3 - sum(x**3 for x in z) - 3 * z[0] * z[1] * (z[0] + z[1]) - 3 * z[0] * z[2] * (z[0] + z[2])


def degree(out: list[int], z: list[int]) -> list[int]:
    return [sum(x for j, x in enumerate(z) if row >> j & 1) for row in out]


def branches(out: list[int], z: list[int], bad: list[int] | None = None) -> tuple[int, ...]:
    d = degree(out, z)
    saturated = base(z) - 3 * sum(x * y * y for x, y in zip(z, d))
    t = sum(z[v] for v in conflicts(out)) if bad is None else sum(z[v] for v in bad)
    x, y, zz = z[:3]
    return tuple(saturated - 6 * cost for cost in (x*y*zz, x*y*t, x*zz*t, y*zz*t))


def score(out: list[int], z: list[int]) -> int:
    return max(branches(out, z))


def coordinate(out: list[int], z: list[int], a: int, b: int, minimum: int) -> tuple[list[int], int]:
    """Global integer maximum along one mass-transfer coordinate."""
    total = z[a] + z[b]
    low, high = minimum, total - minimum
    bad = conflicts(out)
    trial = z[:]
    samples = []
    for t in range(4):
        trial[a], trial[b] = t, total - t
        samples.append(branches(out, trial, bad))
    candidates = {low, high, z[a]}
    for branch in range(4):
        v0, v1, v2, v3 = [row[branch] for row in samples]
        aa = v3 - 3*v2 + 3*v1 - v0
        bb = 3*(v2 - 2*v1 + v0) - 3*aa
        cc = 6*(v1-v0) - aa - bb
        centers = []
        if aa:
            discriminant = bb*bb - 3*aa*cc
            if discriminant >= 0:
                root = isqrt(discriminant)
                centers = [(-bb-root)//(3*aa), (-bb+root)//(3*aa)]
        elif bb:
            centers = [(-cc)//(2*bb)]
        for center in centers:
            candidates.update(t for t in range(center-2, center+3) if low <= t <= high)
    best_z, best_k = z[:], score(out, z)
    for t in sorted(candidates):
        trial[a], trial[b] = t, total - t
        value = max(branches(out, trial, bad))
        if value > best_k:
            best_z, best_k = trial[:], value
    return best_z, best_k


def certificate(out: list[int], z: list[int]) -> dict:
    edges = {tuple(sorted((a, a, b))) for a, row in enumerate(out) for b in range(len(out)) if row >> b & 1}
    for triple in combinations(range(len(out)), 3):
        if not any(sum(out[a] >> b & 1 for b in triple if a != b) == 2 for a in triple):
            edges.add(triple)
    bad = conflicts(out)
    if bad:
        common = (0, 1, 2)
        local = {min((tuple(sorted(face)) for face in ((0, 1, d), (0, 2, d), (1, 2, d))), key=lambda e: z[e[0]]*z[e[1]]*z[e[2]]) for d in bad}
        cost = lambda e: z[e[0]]*z[e[1]]*z[e[2]]
        deleted = {common} if cost(common) <= sum(map(cost, local)) else local
        edges -= deleted
    return {"weights": z[:], "edges": [list(e) for e in sorted(edges)]}


def checked(out: list[int], z: list[int]) -> dict:
    cert = certificate(out, z)
    result = inspect(cert)
    assert result["valid"] and result["K"] == score(out, z)
    n = len(out)
    missing = [(a, b) for a, b in combinations(range(n), 2) if not ((out[a] >> b & 1) or (out[b] >> a & 1))]
    assert missing == [(0, 1), (0, 2)] and min(z) > 0
    return {"certificate": cert, "inspection": result, "outgoing_bitmask": out[:], "conflicting_labels": conflicts(out), "repair_branch_score": list(branches(out, z))}


def initial(n: int, seed: int, q: int, minimum: int) -> tuple[list[int], list[int], str]:
    rng = random.Random(seed)
    kind = ("random", "cyclic_filled", "kostochka_filled")[seed % 3]
    out = [0] * n
    for a, b in combinations(range(n), 2):
        if (a, b) in ((0, 1), (0, 2)):
            continue
        forward = bool(rng.randrange(2))
        if kind != "random" and a % 3 != b % 3:
            direction = 1
            if kind == "kostochka_filled":
                xa = (a//3+1) * (-1 if (a//3)%2 == 0 else 1)
                xb = (b//3+1) * (-1 if (b//3)%2 == 0 else 1)
                direction = 1 if xa + xb < 0 else 2
            forward = (b-a)%3 == direction
        tail, head = (a, b) if forward else (b, a)
        out[tail] |= 1 << head
    raw = [rng.randrange(1, 100) for _ in range(n)] if seed % 2 else [1]*n
    free = q - n*minimum
    z = [minimum + free*x//sum(raw) for x in raw]
    for i in range(q-sum(z)):
        z[i%n] += 1
    return out, z, kind


def run(n: int, seed: int, q: int, minimum: int, steps: int) -> dict:
    started = time.process_time()
    rng = random.Random(seed + 33197*n)
    out, z, kind = initial(n, seed, q, minimum)
    pairs = [p for p in combinations(range(n), 2) if p not in ((0, 1), (0, 2))]
    counters = Counter()
    current = score(out, z)
    best = (current, out[:], z[:])
    for step in range(steps):
        if step % 12 == 0:
            a, b = rng.sample(range(n), 2)
            z, current = coordinate(out, z, a, b, minimum)
            counters["exact_weight_coordinates"] += 1
        else:
            ds = degree(out, z)
            energy = sum(x*d*d for x, d in zip(z, ds))
            best_proposal = None
            for _ in range(4):
                proposed = out[:]
                new_degree = ds[:]
                new_energy = energy
                move_size = rng.choices((1, 2, 3), weights=(7, 2, 1))[0]
                for a, b in rng.sample(pairs, move_size):
                    tail, head = (a, b) if proposed[a] >> b & 1 else (b, a)
                    new_energy += z[tail] * (-2*new_degree[tail]*z[head] + z[head]**2)
                    new_energy += z[head] * (2*new_degree[head]*z[tail] + z[tail]**2)
                    new_degree[tail] -= z[head]
                    new_degree[head] += z[tail]
                    proposed[tail] ^= 1 << head
                    proposed[head] ^= 1 << tail
                t = sum(z[d] for d in conflicts(proposed))
                x, y, zz = z[:3]
                value = base(z) - 3*new_energy - 6*min(x*y*zz, x*y*t, x*zz*t, y*zz*t)
                counters["orientation_proposals"] += 1
                counters[f"proposal_{move_size}_arc"] += 1
                if best_proposal is None or value > best_proposal[0]:
                    best_proposal = (value, proposed)
            value, proposed = best_proposal
            phase = ((3*step) % steps) / steps
            temperature = 0.0015*(1-phase)**2 + 0.000002
            if value >= current or rng.random() < exp((value-current)/(q**3*temperature)):
                current, out = value, proposed
                counters["orientation_accepted"] += 1
        if current > best[0]:
            best = current, out[:], z[:]
    # Polish the best state, rather than a potentially inferior annealing tail.
    current, out, z = best
    for _ in range(2):
        before = current
        coordinate_order = list(combinations(range(n), 2))
        rng.shuffle(coordinate_order)
        for a, b in coordinate_order:
            z, current = coordinate(out, z, a, b, minimum)
            counters["exact_weight_coordinates"] += 1
        if current == before:
            break
    return {"labels": n, "seed": seed, "denominator": q, "minimum_weight": minimum, "initialization": kind, "steps": steps, "counter": dict(counters), "best": checked(out, z), "cpu_seconds": time.process_time()-started, "all_orientations": 2**len(pairs), "global_optimization": False}


def calibration() -> dict:
    rng = random.Random(96011)
    cases = 0
    coordinate_cases = 0
    for n in (4, 5):
        pairs = [p for p in combinations(range(n), 2) if p not in ((0, 1), (0, 2))]
        for code in range(2**len(pairs)):
            out = [0]*n
            for index, (a, b) in enumerate(pairs):
                tail, head = (b, a) if code >> index & 1 else (a, b)
                out[tail] |= 1 << head
            z = [rng.randrange(1, 9) for _ in range(n)]
            checked(out, z)
            cases += 1
            for a, b in combinations(range(n), 2):
                got_z, got = coordinate(out, z, a, b, 1)
                trial = z[:]
                values = []
                for t in range(1, z[a]+z[b]):
                    trial[a], trial[b] = t, z[a]+z[b]-t
                    values.append(score(out, trial))
                assert got == max(values) and got == score(out, got_z)
                coordinate_cases += 1
    return {"full_multiset_score_cases": cases, "brute_integer_coordinate_cases": coordinate_cases}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=list(range(7, 13)))
    parser.add_argument("--seeds", type=int, nargs="+", default=list(range(12)))
    parser.add_argument("--steps", type=int, default=16000)
    parser.add_argument("--denominator", type=int, default=3600)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("adjacent-search-result.json"))
    args = parser.parse_args()
    started = time.process_time()
    data = {"calibration": calibration(), "runs": []}
    for n in args.sizes:
        for seed in args.seeds:
            minimum = 1 if seed % 6 < 3 else max(1, args.denominator//(12*n))
            data["runs"].append(run(n, seed, args.denominator, minimum, args.steps))
    data["best"] = max((run["best"] for run in data["runs"]), key=lambda row: Fraction(row["inspection"]["density"]))
    data["environment"] = {"python": sys.version, "platform": platform.platform(), "process_seconds": time.process_time()-started, "peak_rss_raw": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    data["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    data["arguments"] = vars(args) | {"output": str(args.output)}
    data["counterexample_found"] = data["best"]["inspection"]["counterexample"]
    args.output.write_text(json.dumps(data, separators=(",", ":"))+"\n")
    print(json.dumps({"runs": len(data["runs"]), "environment": data["environment"], "best": data["best"]["inspection"]}, indent=2))


if __name__ == "__main__":
    main()
