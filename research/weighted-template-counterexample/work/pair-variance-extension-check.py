"""Bounded exact quartic certificate construction; no template search."""

from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
from time import process_time


def solve(a, b):
    rows = [list(map(F, row))+[F(v)] for row, v in zip(a, b)]
    n = len(rows)
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            return None
        rows[j], rows[pivot] = rows[pivot], rows[j]
        v = rows[j][j]
        rows[j] = [x/v for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                v = rows[i][j]
                rows[i] = [x-v*y for x, y in zip(rows[i], rows[j])]
    return tuple(row[-1] for row in rows)


def value(row, v):
    return sum(a*b for a, b in zip(row[:3], v))+row[3]


def center(vertices):
    return tuple(sum(v[i] for v in vertices)/len(vertices) for i in range(3))


def cell(upper_s_h, upper_s_g):
    constraints = [
        (1, 0, 0, 0), (0, 1, 0, 0), (-1, -1, 0, F(1, 3)),
        (0, 0, 1, 0), (1, 0, -1, F(1, 3)),
        (-1, -1, -1, F(1, 3)) if upper_s_h else (1, 1, 1, -F(1, 3)),
        (1, 2, -1, 0) if upper_s_g else (-1, -2, 1, 0),
    ]
    vertices = set()
    for chosen in combinations(constraints, 3):
        point = solve([row[:3] for row in chosen], [-row[3] for row in chosen])
        if point is not None and all(value(row, point) >= 0 for row in constraints):
            vertices.add(point)
    vertices = sorted(vertices)
    faces = set()
    for row in constraints:
        face = frozenset(i for i, v in enumerate(vertices) if not value(row, v))
        if len(face) >= 3:
            faces.add(face)
    faces = sorted(faces, key=lambda x: tuple(sorted(x)))
    tetrahedra = []
    middle = center(vertices)
    for face in faces:
        face_middle = center([vertices[i] for i in face])
        edges = set()
        for other in faces:
            intersection = face & other
            if other != face and len(intersection) >= 2:
                pair = max(combinations(sorted(intersection), 2),
                           key=lambda pair: sum((vertices[pair[0]][j]-vertices[pair[1]][j])**2
                                                for j in range(3)))
                edges.add(pair)
        for i, j in sorted(edges):
            tetrahedra.append((middle, face_middle, vertices[i], vertices[j]))
    return vertices, faces, tetrahedra


def add(*terms):
    out = defaultdict(F)
    for term in terms:
        for key, value in term.items():
            out[key] += value
    return {key: value for key, value in out.items() if value}


def scale(poly, c):
    return {key: c*value for key, value in poly.items() if c*value}


def mul(*terms):
    out = {(0, 0, 0, 0): F(1)}
    for term in terms:
        nxt = defaultdict(F)
        for key, value in out.items():
            for other, weight in term.items():
                nxt[tuple(a+b for a, b in zip(key, other))] += value*weight
        out = {key: value for key, value in nxt.items() if value}
    return out


def coefficients(tetrahedron, upper_s_h, upper_s_g):
    monomials = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    one = {key: F(1) for key in monomials}
    x, y, s = [{key: vertex[i] for key, vertex in zip(monomials, tetrahedron) if vertex[i]}
               for i in range(3)]
    a = add(scale(one, F(1, 3)), x)
    b = add(scale(one, F(1, 3)), y)
    h = add(scale(one, F(1, 3)), scale(x, -1), scale(y, -1))
    z = add(a, scale(s, -1))
    gap = add(b, scale(h, -1))
    q = mul(s, z, gap, gap)
    if not upper_s_h:
        term = add(s, scale(h, -1))
        q = add(q, mul(s, b, term, term))
    if upper_s_g:
        term = add(gap, scale(s, -1))
        q = add(q, mul(z, b, term, term))
    return add(scale(q, 9), scale(mul(add(a, b), x, y, add(x, y)), -24))


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def main():
    results = []
    checked = 0
    for first in (True, False):
        for second in (True, False):
            vertices, faces, tetrahedra = cell(first, second)
            pending = [(tetrahedron, 0) for tetrahedron in tetrahedra]
            passed, unresolved = [], []
            while pending and process_time() < F(7, 2):
                tetrahedron, depth = pending.pop()
                coeff = coefficients(tetrahedron, first, second)
                checked += 1
                if all(v >= 0 for v in coeff.values()):
                    passed.append({"vertices": tetrahedron, "depth": depth})
                elif depth == 3:
                    unresolved.append({"vertices": tetrahedron, "depth": depth,
                                       "minimum_coefficient": min(coeff.values())})
                else:
                    mid = center(tetrahedron)
                    pending.extend(((mid,)+tuple(tetrahedron[j] for j in range(4) if j != i), depth+1)
                                   for i in range(4))
            results.append({
                "s_at_most_h": first, "s_at_most_b_minus_h": second,
                "vertices": vertices, "facets": [sorted(f) for f in faces],
                "initial_tetrahedra": len(tetrahedra),
                "certified_leaves": passed, "depth_limited_leaves": unresolved,
                "unexamined_leaves": [{"vertices": t, "depth": d} for t, d in pending],
            })
    complete = all(not c["depth_limited_leaves"] and not c["unexamined_leaves"] for c in results)
    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "status": "CERTIFICATE_CONSTRUCTED" if complete else "INCOMPLETE_COEFFICIENT_CERTIFICATE",
        "scope": "sufficient pairwise variance quartic only; no template or weight optimization search",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "cells": results, "tetrahedra_checked": checked,
        "process_cpu_seconds": process_time(),
        "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(encode(result), indent=2)+"\n")
    print(json.dumps({"status": result["status"], "tetrahedra_checked": checked,
                      "certified": sum(len(c["certified_leaves"]) for c in results),
                      "depth_limited": sum(len(c["depth_limited_leaves"]) for c in results),
                      "unexamined": sum(len(c["unexamined_leaves"]) for c in results),
                      "process_cpu_seconds": result["process_cpu_seconds"],
                      "peak_rss_bytes": result["peak_rss_bytes"]}))


if __name__ == "__main__":
    main()
