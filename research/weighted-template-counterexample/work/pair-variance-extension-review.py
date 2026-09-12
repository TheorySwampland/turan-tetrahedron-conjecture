"""Independent exact replay of the four-cell pair-variance certificate.

No producer modules are imported. Cell vertices use Cramer's rule; facet
polygons use planar convex hulls. Coverage is verified by geometric subdivision
trees, and quartics by integer expansion in barycentric coordinates.
"""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import lcm
from pathlib import Path
import argparse
import json
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
INPUTS = ("pair-variance-extension-check.py", "pair-variance-extension-check.json",
          "pair-variance-extension-resume.py", "pair-variance-extension-resume.json")
COUNTS = Counter()
CHOICES = [(indices, tuple(indices.count(i) for i in range(4)))
           for indices in product(range(4), repeat=4)]


def determinant(rows):
    a, b, c = rows
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def volume(tetra):
    edges = [tuple(tetra[i][j]-tetra[0][j] for j in range(3)) for i in (1, 2, 3)]
    result = abs(determinant(edges))/6
    assert result > 0, "Degenerate certificate tetrahedron"
    return result


def center(points):
    return tuple(sum(p[j] for p in points)/len(points) for j in range(3))


def decode(vertices):
    return tuple(tuple(F(v) for v in point) for point in vertices)


def key(tetra):
    assert len(tetra) == len(set(tetra)) == 4
    return tuple(sorted(tetra))


def constraint_value(row, point):
    return row[3]+sum(row[i]*point[i] for i in range(3))


def constraints(first, second):
    rows = [(1, 0, 0, 0), (0, 1, 0, 0), (-1, -1, 0, F(1, 3)),
            (0, 0, 1, 0), (1, 0, -1, F(1, 3))]
    # The last two forms are h-s and (b-h)-s, respectively.
    cuts = [(-1, -1, -1, F(1, 3)), (1, 2, -1, 0)]
    rows += [tuple(v if flag else -v for v in cut)
             for flag, cut in zip((first, second), cuts)]
    return rows


def hull(indices, vertices, normal):
    dropped = next(i for i in range(3) if normal[i])
    coordinates = [i for i in range(3) if i != dropped]
    points = sorted((tuple(vertices[i][j] for j in coordinates), i) for i in indices)

    def turn(a, b, c):
        return ((b[0][0]-a[0][0])*(c[0][1]-a[0][1])
                - (b[0][1]-a[0][1])*(c[0][0]-a[0][0]))

    chains = []
    for sequence in (points, list(reversed(points))):
        chain = []
        for point in sequence:
            while len(chain) >= 2 and turn(chain[-2], chain[-1], point) <= 0:
                chain.pop()
            chain.append(point)
        chains.append(chain[:-1])
    polygon = [point[1] for chain in chains for point in chain]
    assert len(polygon) >= 3 and set(polygon) == set(indices)
    return polygon


def reconstruct_cell(first, second, record):
    rows = constraints(first, second)
    vertices = set()
    for selected in combinations(rows, 3):
        matrix = [row[:3] for row in selected]
        denominator = determinant(matrix)
        if not denominator:
            continue
        point = []
        for column in range(3):
            replacement = [list(row) for row in matrix]
            for i in range(3):
                replacement[i][column] = -selected[i][3]
            point.append(F(determinant(replacement), denominator))
        point = tuple(point)
        if all(constraint_value(row, point) >= 0 for row in rows):
            vertices.add(point)
    vertices = sorted(vertices)
    assert vertices == list(decode(record["vertices"]))
    middle = center(vertices)
    assert all(constraint_value(row, middle) > 0 for row in rows)
    polygons = {}
    for row in rows:
        indices = frozenset(i for i, v in enumerate(vertices) if not constraint_value(row, v))
        if len(indices) >= 3:
            polygons[indices] = hull(indices, vertices, row[:3])
    assert set(polygons) == {frozenset(face) for face in record["facets"]}
    roots = []
    for polygon in polygons.values():
        face_middle = center([vertices[i] for i in polygon])
        for j, i in enumerate(polygon):
            roots.append((middle, face_middle, vertices[i], vertices[polygon[(j+1) % len(polygon)]]))
    assert len(roots) == record["initial_tetrahedra"]
    assert len({key(root) for root in roots}) == len(roots)
    return rows, roots


def record_map(records):
    result = {}
    for row in records:
        tetra = decode(row["vertices"])
        k = key(tetra)
        assert k not in result, "Duplicate leaf"
        result[k] = (tetra, row["depth"])
    return result


def verify_tree(tetra, terminal, depth, mode, deadline):
    assert process_time() < deadline, "Review CPU budget exhausted"
    k = key(tetra)
    parent_volume = volume(tetra)
    if k in terminal:
        _, expected_depth = terminal.pop(k)
        assert expected_depth == depth
        COUNTS[mode+"_terminal"] += 1
        return parent_volume
    if mode == "initial":
        assert depth < 3, "Missing initial leaf"
        midpoint = center(tetra)
        children = [(midpoint,)+tuple(v for j, v in enumerate(tetra) if j != i)
                    for i in range(4)]
        # An interior barycenter cones the four facets into disjoint interiors.
        assert all(volume(child) == parent_volume/4 for child in children)
    else:
        assert depth < 12, "Missing supplemental leaf"
        pair = max(combinations(range(4), 2), key=lambda ij:
                   sum((tetra[ij[0]][j]-tetra[ij[1]][j])**2 for j in range(3)))
        midpoint = tuple((tetra[pair[0]][j]+tetra[pair[1]][j])/2 for j in range(3))
        children = []
        for replaced in pair:
            child = list(tetra)
            child[replaced] = midpoint
            children.append(tuple(child))
        # The common triangle through an edge midpoint separates the two halves.
        assert all(volume(child) == parent_volume/2 for child in children)
    total = sum(verify_tree(child, terminal, depth+1, mode, deadline) for child in children)
    assert total == parent_volume
    COUNTS[mode+"_internal_node"] += 1
    return total


def coefficients(tetra, first, second):
    denominator = lcm(3, *(v.denominator for point in tetra for v in point))
    x, y, s = [tuple(int(point[j]*denominator) for point in tetra) for j in range(3)]
    a = tuple(denominator//3+v for v in x)
    b = tuple(denominator//3+v for v in y)
    h = tuple(denominator//3-u-v for u, v in zip(x, y))
    z = tuple(u-v for u, v in zip(a, s))
    g = tuple(u-v for u, v in zip(b, h))
    terms = [(9, (s, z, g, g)),
             (-24, (tuple(u+v for u, v in zip(a, b)), x, y,
                    tuple(u+v for u, v in zip(x, y))))]
    if not first:
        difference = tuple(u-v for u, v in zip(s, h))
        terms.append((9, (s, b, difference, difference)))
    if second:
        difference = tuple(u-v for u, v in zip(g, s))
        terms.append((9, (z, b, difference, difference)))
    out = Counter()
    for scale, factors in terms:
        for (i, j, k, ell), exponent in CHOICES:
            out[exponent] += scale*factors[0][i]*factors[1][j]*factors[2][k]*factors[3][ell]
    assert len(out) == 35
    assert all(c >= 0 for c in out.values()), "Negative homogeneous quartic coefficient"
    COUNTS["zero_coefficient"] += sum(c == 0 for c in out.values())
    COUNTS["positive_coefficient"] += sum(c > 0 for c in out.values())
    COUNTS["quartic_leaf"] += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "pair-variance-extension-review.json")
    args = parser.parse_args()
    deadline = F(24, 5)
    hashes = {name: sha256((HERE/name).read_bytes()).hexdigest() for name in INPUTS}
    initial = json.loads((HERE/INPUTS[1]).read_text())
    resume = json.loads((HERE/INPUTS[3]).read_text())
    assert initial["source_sha256"] == hashes[INPUTS[0]]
    assert resume["source_sha256"] == hashes[INPUTS[2]]
    assert resume["initial_source_sha256"] == hashes[INPUTS[0]]
    assert resume["initial_record_sha256"] == hashes[INPUTS[1]]
    assert resume["status"] == "QUARTIC_CERTIFICATE_COMPLETE"
    assert not resume["remaining_leaves"] and not resume["quartic_obstructions"]
    assert len(initial["cells"]) == 4
    assert {(c["s_at_most_h"], c["s_at_most_b_minus_h"]) for c in initial["cells"]} == set(product((False, True), repeat=2))
    summaries = []
    for ci, record in enumerate(initial["cells"]):
        first, second = record["s_at_most_h"], record["s_at_most_b_minus_h"]
        rows, roots = reconstruct_cell(first, second, record)
        passed = record_map(record["certified_leaves"])
        unfinished = record_map(record["depth_limited_leaves"]+record["unexamined_leaves"])
        assert not set(passed) & set(unfinished)
        terminals = passed | unfinished
        remaining = dict(terminals)
        initial_volume = sum(verify_tree(t, remaining, 0, "initial", deadline) for t in roots)
        assert not remaining, "Uncovered or duplicate initial leaf"
        supplements = record_map([r for r in resume["additional_certified_leaves"] if r["cell"] == ci])
        remaining = dict(supplements)
        supplemented_volume = sum(verify_tree(t, remaining, 0, "resume", deadline)
                                  for t, _ in unfinished.values())
        assert not remaining, "Uncovered or duplicate supplemental leaf"
        assert not set(passed) & set(supplements)
        assert supplemented_volume == sum(volume(t) for t, _ in unfinished.values())
        leaves = passed | supplements
        for tetra, _ in leaves.values():
            assert all(constraint_value(row, v) >= 0 for row in rows for v in tetra)
            coefficients(tetra, first, second)
        certified_volume = sum(volume(t) for t, _ in leaves.values())
        assert certified_volume == initial_volume
        summaries.append({"s_at_most_h": first, "s_at_most_b_minus_h": second,
                          "root_tetrahedron_count": len(roots), "initial_certified_count": len(passed),
                          "initial_unfinished_count": len(unfinished), "supplemental_count": len(supplements),
                          "final_certified_count": len(leaves), "cell_volume": str(initial_volume),
                          "initial_subdivision_exactly_reconciled": True,
                          "supplemental_subdivision_exactly_reconciled": True,
                          "all_35_coefficients_per_leaf_nonnegative": True})
    assert sum(F(row["cell_volume"]) for row in summaries) == F(2, 81)
    assert sum(row["initial_certified_count"] for row in summaries) == resume["initial_certified_leaf_count"]
    assert sum(row["supplemental_count"] for row in summaries) == len(resume["additional_certified_leaves"])
    assert all(sha256((HERE/name).read_bytes()).hexdigest() == value for name, value in hashes.items())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    assert rss < 200000000 and process_time() < 5
    result = {"status": "PASS", "scope": "independent exact cell, coverage, and quartic replay; analytic bridge reviewed separately",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "input_sha256": hashes,
              "cell": summaries, "counter": dict(COUNTS), "domain_volume": "2/81",
              "coverage_proof": "convex facet fans and verified subdivision trees give disjoint interiors; all terminal leaves consumed exactly once",
              "producer_modules_imported": False, "program_run_count": 1, "failed_or_discarded_runs": 0,
              "process_cpu_seconds": process_time(), "peak_rss_bytes": rss}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
