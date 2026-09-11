"""Exact missing-graph shapes for the remaining uniform eleven-label branch.

The completeness proof is in eleven-label-structure.md. This program constructs
the twelve shapes, checks their elementary invariants, distinguishes them by
exact graph isomorphism, and records complete automorphism and vertex orbits.
It does not solve the remaining orientation problem.
"""

from __future__ import annotations

import argparse
from collections import Counter, deque
import hashlib
import itertools
import json
from pathlib import Path


def edge(a: int, b: int) -> tuple[int, int]:
    assert a != b
    return tuple(sorted((a, b)))


def cycle(vertices: list[int]) -> set[tuple[int, int]]:
    assert len(vertices) >= 3 and len(set(vertices)) == len(vertices)
    return {edge(vertices[i], vertices[(i + 1) % len(vertices)]) for i in range(len(vertices))}


def construct(kind: str, lengths: tuple[int, ...]) -> set[tuple[int, int]]:
    if kind == "figure-eight":
        a, b = lengths
        return cycle(list(range(a))) | cycle([0] + list(range(a, a + b - 1)))
    if kind == "theta":
        edges = set()
        following = 2
        for length in lengths:
            path = [0] + list(range(following, following + length - 1)) + [1]
            following += length - 1
            edges.update(edge(a, b) for a, b in zip(path, path[1:]))
        return edges
    if kind == "barbell":
        a, b, length = lengths
        edges = cycle(list(range(a))) | cycle(list(range(a, a + b)))
        path = [0] + list(range(a + b, a + b + length - 1)) + [a]
        return edges | {edge(u, v) for u, v in zip(path, path[1:])}
    raise ValueError(kind)


def adjacency(edges: set[tuple[int, int]], n: int = 11) -> list[set[int]]:
    adjacent = [set() for _ in range(n)]
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    return adjacent


def distances(adjacent: list[set[int]], source: int) -> list[int]:
    result = [-1] * len(adjacent)
    result[source] = 0
    queue = deque([source])
    while queue:
        a = queue.popleft()
        for b in adjacent[a]:
            if result[b] < 0:
                result[b] = result[a] + 1
                queue.append(b)
    return result


def girth(adjacent: list[set[int]]) -> int | None:
    best = len(adjacent) + 1
    for source in range(len(adjacent)):
        length = [-1] * len(adjacent)
        parent = [-1] * len(adjacent)
        length[source] = 0
        queue = deque([source])
        while queue:
            a = queue.popleft()
            for b in adjacent[a]:
                if length[b] < 0:
                    parent[b], length[b] = a, length[a] + 1
                    queue.append(b)
                elif parent[a] != b:
                    best = min(best, length[a] + length[b] + 1)
    return best if best <= len(adjacent) else None


def signature(adjacent: list[set[int]], a: int) -> tuple:
    return (len(adjacent[a]), tuple(sorted(len(adjacent[b]) for b in adjacent[a])),
            tuple(sorted(Counter(distances(adjacent, a)).items())))


def isomorphisms(left: list[set[int]], right: list[set[int]], first_only: bool = False) -> list[list[int]]:
    """Exhaust all invariant-compatible permutations, pruning only adjacency."""
    n = len(left)
    assert len(right) == n
    left_signatures = [signature(left, a) for a in range(n)]
    right_signatures = [signature(right, a) for a in range(n)]
    if Counter(left_signatures) != Counter(right_signatures):
        return []
    mapping, used, result = {}, set(), []

    def visit() -> bool:
        if len(mapping) == n:
            result.append([mapping[a] for a in range(n)])
            return first_only
        a = max((a for a in range(n) if a not in mapping),
                key=lambda a: (len(left[a] & mapping.keys()), len(left[a]), -a))
        for b in range(n):
            if b in used or left_signatures[a] != right_signatures[b]:
                continue
            if any((v in left[a]) != (mapping[v] in right[b]) for v in mapping):
                continue
            mapping[a] = b
            used.add(b)
            if visit():
                return True
            used.remove(b)
            del mapping[a]
        return False

    visit()
    return result


def build_record() -> dict:
    parameters = []
    for a in range(5, 12):
        for b in range(a, 12):
            if a + b == 12:
                parameters.append(("figure-eight", (a, b)))
    for a in range(1, 12):
        for b in range(a, 12):
            for c in range(b, 12):
                if a + b + c == 12 and a + b >= 5:
                    parameters.append(("theta", (a, b, c)))
    for a in range(5, 12):
        for b in range(a, 12):
            for length in range(1, 12):
                if a + b + length == 12:
                    parameters.append(("barbell", (a, b, length)))
    assert len(parameters) == 12
    records, graphs = [], []
    for kind, lengths in parameters:
        missing = construct(kind, lengths)
        adjacent = adjacency(missing)
        assert len(missing) == 12
        assert min(len(neighbors) for neighbors in adjacent) == 2
        assert all(d >= 0 for d in distances(adjacent, 0))
        assert girth(adjacent) >= 5
        assert all(not isomorphisms(adjacent, other, first_only=True) for other in graphs)
        automorphisms = isomorphisms(adjacent, adjacent)
        assert automorphisms
        for permutation in automorphisms:
            assert {edge(permutation[a], permutation[b]) for a, b in missing} == missing
        remaining, orbits = set(range(11)), []
        while remaining:
            a = min(remaining)
            orbit = sorted({permutation[a] for permutation in automorphisms})
            assert set(orbit) <= remaining
            orbits.append(orbit)
            remaining.difference_update(orbit)
        name = kind + "-" + "-".join(map(str, lengths))
        records.append({"name": name, "kind": kind, "lengths": list(lengths),
                        "vertex_count": 11, "missing_edges": [list(pair) for pair in sorted(missing)],
                        "missing_degrees": [len(neighbors) for neighbors in adjacent],
                        "girth": girth(adjacent), "automorphism_count": len(automorphisms),
                        "automorphisms": automorphisms, "vertex_orbits": orbits,
                        "exceptional_vertex_representatives": [orbit[0] for orbit in orbits]})
        graphs.append(adjacent)
    return {"scope": "Necessary missing graphs for the saturated eleven-label counterexample branch",
            "premise": "Ordinary T10 <= 75 and T11 <= 102; see finite-bound-transfer.md",
            "completeness_proof": "eleven-label-structure.md",
            "shape_count": len(records),
            "exceptional_vertex_orbit_count": sum(len(item["vertex_orbits"]) for item in records),
            "shape": records,
            "orientation_feasibility": "Not decided by this graph-shape record"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = build_record()
    result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
