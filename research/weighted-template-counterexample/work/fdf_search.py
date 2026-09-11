"""Seeded exact-score search of weighted Fon-der-Flaass complement templates.

No third-party dependency. Run with uv from the repository root. Search legality
uses induced directed four-cycles; reception uses every four-label multiset.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import random
import sys
import time
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

from template import inspect


def masks(graph: list[list[int]]) -> tuple[list[int], list[int]]:
    return (
        [sum(1 << j for j, x in enumerate(row) if x == 1) for row in graph],
        [sum(1 << j for j, x in enumerate(row) if x == -1) for row in graph],
    )


def c4(graph: list[list[int]], changed: tuple[int, int] | None = None) -> bool:
    outgoing, incoming = masks(graph)
    n = len(graph)
    sets = combinations(range(n), 4) if changed is None else (
        (*changed, a, b)
        for a, b in combinations([v for v in range(n) if v not in changed], 2)
    )
    for vertices in sets:
        subset = sum(1 << v for v in vertices)
        if all((outgoing[v] & subset).bit_count() == 1 for v in vertices) and all(
            (incoming[v] & subset).bit_count() == 1 for v in vertices
        ):
            return True
    return False


def quantities(graph: list[list[int]], weights: list[int]) -> tuple[int, int, int]:
    """Return exact hypergraph numerator K, edge-pair mass R, and P1 mass."""
    degree = [sum(z for z, edge in zip(weights, row) if edge) for row in graph]
    outdegree = [sum(z for z, edge in zip(weights, row) if edge == 1) for row in graph]
    triangle = 0
    single_edge = 0
    for a, b, c in combinations(range(len(weights)), 3):
        edges = bool(graph[a][b]) + bool(graph[a][c]) + bool(graph[b][c])
        mass = weights[a] * weights[b] * weights[c]
        if edges == 3:
            triangle += mass
        elif edges == 1:
            single_edge += mass
    numerator = 3 * sum(z * (g * g - d * d) for z, g, d in zip(weights, degree, outdegree)) - 12 * triangle
    underlying = sum(z * g for z, g in zip(weights, degree))
    return numerator, underlying, 6 * single_edge


def pair_delta(graph: list[list[int]], weights: list[int], a: int, b: int, new: int) -> int:
    """Exact K change from altering the pair (a,b); no legality assumption."""
    old = graph[a][b]
    if old == new:
        return 0
    if old == -1:
        return pair_delta(graph, weights, b, a, -new)
    if old == 0 and new == -1:
        return pair_delta(graph, weights, b, a, 1)
    za, zb = weights[a], weights[b]
    incoming_a = sum(z for z, value in zip(weights, graph[a]) if value == -1)
    degree_b = sum(z for z, value in zip(weights, graph[b]) if value)
    common = sum(z for vertex, z in enumerate(weights) if graph[a][vertex] and graph[b][vertex])
    if old == 0:
        return 3 * za * zb * (2 * incoming_a + 2 * degree_b + za - 4 * common)
    if new == 0:
        return 3 * za * zb * (-2 * incoming_a - 2 * degree_b + za + 4 * common)
    outgoing_a = sum(z for z, value in zip(weights, graph[a]) if value == 1)
    outgoing_b = sum(z for z, value in zip(weights, graph[b]) if value == 1)
    return 3 * za * zb * (2 * (outgoing_a - outgoing_b) - za - zb)


def certificate(graph: list[list[int]], weights: list[int]) -> dict:
    edges = [sorted((a, a, b)) for a, row in enumerate(graph) for b, edge in enumerate(row) if edge == 1]
    for vertices in combinations(range(len(weights)), 3):
        isolated = any(all(graph[v][u] == 0 for u in vertices if u != v) for v in vertices)
        source = any(sum(graph[v][u] == 1 for u in vertices if u != v) == 2 for v in vertices)
        if not isolated and not source:
            edges.append(list(vertices))
    return {"weights": weights[:], "edges": sorted(edges)}


def record(graph: list[list[int]], weights: list[int]) -> dict:
    candidate = certificate(graph, weights)
    k, rho, p1 = quantities(graph, weights)
    checked = inspect(candidate)
    assert checked["valid"] and checked["K"] == k and not c4(graph)
    q = sum(weights)
    return {
        "certificate": candidate,
        "arcs": [[a, b] for a, row in enumerate(graph) for b, value in enumerate(row) if value == 1],
        "inspection": checked,
        "underlying_density": str(Fraction(rho, q * q)),
        "underlying_density_float": rho / (q * q),
        "underlying_single_edge_triple_density": str(Fraction(p1, q**3)),
        "complete_multipartite": p1 == 0,
        "induced_directed_four_cycle_free": True,
    }


def calibration() -> dict:
    """Check the translation exhaustively on every orientation through 4 labels."""
    counts = []
    pair_change_checks = 0
    for n in range(1, 5):
        pairs = list(combinations(range(n), 2))
        legal = 0
        for states in product((-1, 0, 1), repeat=len(pairs)):
            graph = [[0] * n for _ in range(n)]
            for (a, b), value in zip(pairs, states):
                graph[a][b], graph[b][a] = value, -value
            weights = list(range(1, n + 1))
            template = certificate(graph, weights)
            result = inspect(template)
            assert result["valid"] == (not c4(graph))
            assert result["K"] == quantities(graph, weights)[0]
            for a, b in pairs:
                old = graph[a][b]
                for new in (-1, 0, 1):
                    if new == old:
                        continue
                    expected = pair_delta(graph, weights, a, b, new)
                    graph[a][b], graph[b][a] = new, -new
                    assert quantities(graph, weights)[0] - result["K"] == expected
                    graph[a][b], graph[b][a] = old, -old
                    pair_change_checks += 1
            legal += result["valid"]
        counts.append({"labels": n, "oriented_graphs": 3 ** len(pairs), "legal": legal})
    cycle = [[0, 1, -1], [-1, 0, 1], [1, -1, 0]]
    result = record(cycle, [1, 1, 1])
    assert result["inspection"]["density"] == "5/9"
    for n in (6, 9, 12, 15):
        graph = initial_graph(n, random.Random(0), Fraction(2, 3), "kostochka")
        assert record(graph, [1] * n)["inspection"]["density"] == "5/9"
    return {"exhaustive_translation": counts, "pair_change_checks": pair_change_checks, "balanced_cycle_density": "5/9", "kostochka_equality_labels": [6, 9, 12, 15]}


def initial_graph(n: int, rng: random.Random, cap: Fraction, kind: str) -> list[list[int]]:
    graph = [[0] * n for _ in range(n)]
    if kind in ("cyclic", "kostochka"):
        for a, b in combinations(range(n), 2):
            if a % 3 != b % 3:
                direction = 1
                if kind == "kostochka":
                    coordinate = lambda vertex: (vertex // 3 + 1) * (-1 if (vertex // 3) % 2 == 0 else 1)
                    direction = 1 if coordinate(a) + coordinate(b) < 0 else 2
                graph[a][b] = 1 if (b - a) % 3 == direction else -1
                graph[b][a] = -graph[a][b]
        # General threshold orientations can have chorded directed four-cycles;
        # check every deletion so removing a chord never introduces one.
        occupied = [(a, b) for a, b in combinations(range(n), 2) if graph[a][b]]
        rng.shuffle(occupied)
        while Fraction(2 * len(occupied), n * n) > cap:
            for index, (a, b) in enumerate(occupied):
                old = graph[a][b]
                graph[a][b] = graph[b][a] = 0
                if not c4(graph, (a, b)):
                    occupied.pop(index)
                    break
                graph[a][b], graph[b][a] = old, -old
            else:
                raise RuntimeError("No legal edge deletion in initializer")
    else:
        # A random vertex order produces an acyclic initial orientation.
        vertices = list(range(n))
        rng.shuffle(vertices)
        pairs = [(vertices[a], vertices[b]) for a, b in combinations(range(n), 2)]
        rng.shuffle(pairs)
        for a, b in pairs[:int(cap * n * n / 2)]:
            graph[a][b], graph[b][a] = 1, -1
    assert not c4(graph)
    return graph


def search(n: int, seed: int, steps: int, cap: Fraction, weighted: bool, kind: str) -> dict:
    rng = random.Random(seed)
    weights = [12] * n
    q = sum(weights)
    graph = initial_graph(n, rng, cap, kind)
    current, rho, p1 = quantities(graph, weights)
    best = (list(map(list, graph)), weights[:]) if p1 else None
    best_key = current if p1 else -1
    accepted = 0
    illegal = 0
    outside = 0
    accepted_nonmultipartite = 0
    for step in range(steps):
        old_graph = None
        old_weights = None
        if weighted and rng.randrange(5) == 0:
            a, b = rng.sample(range(n), 2)
            shift = rng.choice((1, 1, 2, 3))
            if weights[a] - shift < 4 or weights[b] + shift > 28:
                continue
            old_weights = (a, b, weights[a], weights[b])
            weights[a] -= shift
            weights[b] += shift
        else:
            a, b = rng.sample(range(n), 2)
            old_graph = (a, b, graph[a][b])
            choices = [value for value in (-1, 0, 1) if value != graph[a][b]]
            graph[a][b] = rng.choice(choices)
            graph[b][a] = -graph[a][b]
            if c4(graph, (a, b)):
                graph[a][b], graph[b][a] = old_graph[2], -old_graph[2]
                illegal += 1
                continue
        value, rho, p1 = quantities(graph, weights)
        feasible = rho * cap.denominator <= cap.numerator * q * q
        if not feasible:
            outside += 1
        # Keep every feasible nonmultipartite proposal, including one below a
        # current multipartite state that annealing subsequently rejects.
        if feasible and p1 and value > best_key:
            best_key = value
            best = (list(map(list, graph)), weights[:])
        # Three annealing cycles with a final nearly greedy phase.
        phase = (step % max(1, steps // 3)) / max(1, steps // 3)
        temperature = 0.006 * (1 - phase) ** 2 + 0.00002
        take = feasible and (value >= current or rng.random() < math.exp((value - current) / (q**3 * temperature)))
        if take:
            current = value
            accepted += 1
            if p1:
                accepted_nonmultipartite += 1
        else:
            if old_graph is not None:
                a, b, old = old_graph
                graph[a][b], graph[b][a] = old, -old
            if old_weights is not None:
                a, b, wa, wb = old_weights
                weights[a], weights[b] = wa, wb
    return {
        "labels": n,
        "seed": seed,
        "steps": steps,
        "density_cap": str(cap),
        "weighted": weighted,
        "initialization": kind,
        "weight_range": [4, 28] if weighted else [12, 12],
        "accepted": accepted,
        "c4_rejected": illegal,
        "density_rejected": outside,
        "accepted_nonmultipartite": accepted_nonmultipartite,
        "best": record(*best) if best is not None else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sizes", type=int, nargs="+", default=[9, 12, 15])
    parser.add_argument("--seeds", type=int, nargs="+", default=[0, 1])
    parser.add_argument("--kinds", choices=("cyclic", "acyclic", "kostochka"), nargs="+", default=["cyclic", "acyclic", "kostochka"])
    parser.add_argument("--steps", type=int, default=3000)
    parser.add_argument("--caps", type=Fraction, nargs="+", default=[Fraction(16, 25), Fraction(133, 200)])
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("fdf-result.json"))
    parser.add_argument("--candidate", type=Path, default=Path(__file__).with_name("fdf-candidate.json"))
    parser.add_argument("--calibrate-only", action="store_true")
    args = parser.parse_args()
    started = time.process_time()
    result = {"calibration": calibration(), "runs": []}
    if not args.calibrate_only:
        for n, cap, seed, kind in product(args.sizes, args.caps, args.seeds, args.kinds):
            for weighted in (False, True):
                run = search(n, 100000 * n + 1000 * args.caps.index(cap) + 10 * seed + weighted, args.steps, cap, weighted, kind)
                result["runs"].append(run)
        candidates = [run["best"] for run in result["runs"] if run["best"] is not None]
        if candidates:
            result["best"] = max(candidates, key=lambda item: Fraction(item["inspection"]["density"]))
            result["counterexample_found"] = any(item["inspection"]["counterexample"] for item in candidates)
            args.candidate.write_text(json.dumps(result["best"]["certificate"], indent=2) + "\n")
        for run in result["runs"]:
            if run["best"] is not None:
                # Arcs and weights reconstruct each template exactly; retain
                # the full independent template only for the overall best.
                run["best"] = {key: value for key, value in run["best"].items() if key != "certificate"} | {"weights": run["best"]["certificate"]["weights"]}
    result["environment"] = {"python": sys.version, "platform": platform.platform(), "process_seconds": time.process_time() - started}
    result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["command_arguments"] = vars(args) | {"output": str(args.output), "candidate": str(args.candidate), "caps": list(map(str, args.caps))}
    args.output.write_text(json.dumps(result, separators=(",", ":")) + "\n")
    summary = {"runs": len(result["runs"]), "process_seconds": result["environment"]["process_seconds"], "best": result.get("best", {}).get("inspection"), "result": str(args.output)}
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
