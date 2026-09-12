"""Independent union-of-quartics certificate review; no producer imports."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from math import lcm
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
GEOMETRY = "pair-variance-extension-review.py"
INPUTS = ("pair-variance-coefficient.py", "pair-variance-coefficient.json",
          "pair-variance-coefficient-refined.py", "pair-variance-coefficient-refined.json",
          "pair-variance-extension-check.py", GEOMETRY)
spec = importlib.util.spec_from_file_location("independent_pair_geometry", HERE / GEOMETRY)
geo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(geo)
CHOICES = [(choice, tuple(choice.count(i) for i in range(4)))
           for choice in product(range(4), repeat=4)]


def coefficients(tetra, first, second, selected):
    """Expand four affine factors directly, clearing a positive denominator."""
    denominator = lcm(3, *(v.denominator for point in tetra for v in point))
    x, y, s = [tuple(int(point[j]*denominator) for point in tetra) for j in range(3)]
    a = tuple(denominator//3+v for v in x)
    b = tuple(denominator//3+v for v in y)
    h = tuple(denominator//3-u-v for u, v in zip(x, y))
    z = tuple(u-v for u, v in zip(a, s))
    gap = tuple(u-v for u, v in zip(b, h))
    tau = tuple(u+v for u, v in zip(x, y))
    if selected == 0:
        total = tuple(u+v for u, v in zip(a, b))
        terms = [(9, (s, z, gap, gap)), (-27, (total, x, y, tau))]
        if not first:
            difference = tuple(u-v for u, v in zip(s, h))
            terms.append((9, (s, b, difference, difference)))
        if second:
            difference = tuple(u-v for u, v in zip(gap, s))
            terms.append((9, (z, b, difference, difference)))
    else:
        assert selected == 1
        terms = [(1, (s, z, gap, gap)), (-3, (a, x, y, tau))]
    out = Counter()
    for factor, forms in terms:
        for indices, exponent in CHOICES:
            value = factor
            for form, index in zip(forms, indices):
                value *= form[index]
            out[exponent] += value
    assert len(out) == 35
    assert min(out.values()) >= 0, "Negative selected coefficient"
    return Counter({"positive_coefficient": sum(v > 0 for v in out.values()),
                    "zero_coefficient": sum(v == 0 for v in out.values()),
                    f"bound_{selected}_leaf": 1})


def tree(tetra, terminal, depth=0):
    """Allow either longest edge in a tie; certify the actual geometric split."""
    assert process_time() < F(24, 5), "Review CPU allocation exhausted"
    volume = geo.volume(tetra)
    key = geo.key(tetra)
    if key in terminal:
        _, expected_depth = terminal.pop(key)
        assert depth == expected_depth
        return volume, Counter({"terminal": 1})
    if depth >= 12:
        raise ValueError("Missing terminal leaf")
    lengths = {ij: sum((tetra[ij[0]][j]-tetra[ij[1]][j])**2 for j in range(3))
               for ij in combinations(range(4), 2)}
    longest = max(lengths.values())
    for pair, length in lengths.items():
        if length != longest:
            continue
        midpoint = tuple((tetra[pair[0]][j]+tetra[pair[1]][j])/2 for j in range(3))
        children = []
        for replaced in pair:
            child = list(tetra)
            child[replaced] = midpoint
            children.append(tuple(child))
        assert all(geo.volume(child) == volume/2 for child in children)
        trial = terminal.copy()
        try:
            results = [tree(child, trial, depth+1) for child in children]
        except ValueError:
            continue
        assert sum(v for v, _ in results) == volume
        terminal.clear()
        terminal.update(trial)
        count = Counter({"internal": 1})
        for _, child_count in results:
            count.update(child_count)
        return volume, count
    raise ValueError("No longest-edge subdivision matches the terminal cover")


def poly_add(*polys):
    out = Counter()
    for poly in polys:
        for exponent, value in poly.items():
            out[exponent] += value
    return {e: v for e, v in out.items() if v}


def poly_scale(poly, scalar):
    return {e: scalar*v for e, v in poly.items() if scalar*v}


def poly_mul(*polys):
    out = {(0, 0): F(1)}
    for poly in polys:
        new = Counter()
        for e, u in out.items():
            for f, v in poly.items():
                new[tuple(a+b for a, b in zip(e, f))] += u*v
        out = {e: v for e, v in new.items() if v}
    return out


def scalar_checks(initial):
    tau, y, one = {(1, 0): F(1)}, {(0, 1): F(1)}, {(0, 0): F(1)}
    x = poly_add(tau, poly_scale(y, -1))
    b = poly_add(poly_scale(one, F(1, 3)), y)
    gap = poly_add(y, poly_scale(tau, F(-7, 18)))
    lhs = poly_add(poly_scale(poly_mul(tau, b), 4),
                   poly_scale(poly_mul(x, y, poly_add(one, poly_scale(b, -1))), -27))
    rhs = poly_add(poly_scale(poly_mul(gap, gap), 18), poly_scale(tau, F(4, 3)),
                   poly_scale(poly_mul(tau, tau), F(-49, 18)), poly_scale(poly_mul(x, y, y), 27))
    assert lhs == rhs
    remainder = poly_add(poly_scale(tau, F(4, 3)),
                         poly_scale(poly_mul(tau, tau), F(-49, 18)),
                         poly_scale(tau, F(-23, 54)))
    assert remainder == poly_scale(poly_mul(tau, poly_add(poly_scale(one, F(1, 3)),
                                                        poly_scale(tau, -1))), F(49, 18))
    assert initial["status"] == "SCALAR_OBSTRUCTION"
    point = tuple(F(v) for v in initial["obstruction"]["point"])
    assert point == (F(11, 96), F(1, 16), F(19, 96))
    x, y, s = point
    a, b, h = F(1, 3)+x, F(1, 3)+y, F(1, 3)-x-y
    z, gap = a-s, b-h
    assert x >= 0 and y >= 0 and x+y <= F(1, 3) and 0 <= s <= a
    qcal = s*z*gap**2+s*b*max(s-h, 0)**2+z*b*max(gap-s, 0)**2
    first = 9*qcal-27*(a+b)*x*y*(x+y)
    second = s*z*gap**2-3*a*x*y*(x+y)
    assert first == F(initial["obstruction"]["quartic"]) == F(-2639, 4718592)
    assert second > 0
    return {"uniform_coefficient_identities": 2, "point": list(map(str, point)),
            "P0": str(first), "P1": str(second), "actual_template_claimed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "pair-variance-coefficient-review.json")
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    hashes = {name: sha256((HERE/name).read_bytes()).hexdigest() for name in INPUTS}
    initial = json.loads((HERE/INPUTS[1]).read_text())
    refined = json.loads((HERE/INPUTS[3]).read_text())
    assert initial["source_sha256"] == hashes[INPUTS[0]]
    assert refined["source_sha256"] == hashes[INPUTS[2]]
    for record in (initial, refined):
        assert all(value == hashes[name] for name, value in record["dependency_sha256"].items())
    scalar = scalar_checks(initial)
    assert refined["status"] == "COMPLETE" and refined["obstruction"] is None
    assert len(refined["cells"]) == 4
    assert {(row["first"], row["second"]) for row in refined["cells"]} == set(product((False, True), repeat=2))
    count, summaries = Counter(), []
    for record in refined["cells"]:
        assert not record["unresolved"] and not record["pending"]
        first, second = record["first"], record["second"]
        adapted = dict(record, initial_tetrahedra=record["roots"])
        rows, roots = geo.reconstruct_cell(first, second, adapted)
        leaves = geo.record_map(record["certified"])
        remaining = leaves.copy()
        cell_count, volume = Counter(), F(0)
        for root in roots:
            root_volume, root_count = tree(root, remaining)
            volume += root_volume
            cell_count.update(root_count)
        assert not remaining
        assert volume == sum(geo.volume(tetra) for tetra, _ in leaves.values())
        for leaf in record["certified"]:
            tetra = geo.decode(leaf["vertices"])
            assert all(geo.constraint_value(row, vertex) >= 0 for row in rows for vertex in tetra)
            assert type(leaf["bound"]) is int and leaf["bound"] in (0, 1)
            cell_count.update(coefficients(tetra, first, second, leaf["bound"]))
        assert cell_count["terminal"] == len(leaves)
        count.update(cell_count)
        count["root"] += len(roots)
        summaries.append({"first": first, "second": second, "roots": len(roots),
                          "volume": str(volume), "counter": dict(cell_count)})
    assert sum(F(row["volume"]) for row in summaries) == F(2, 81)
    assert count["root"]+count["internal"] == count["terminal"]
    assert count["internal"]+count["terminal"] == refined["checked"]
    assert count["terminal"] == count["bound_0_leaf"]+count["bound_1_leaf"]
    assert count["positive_coefficient"]+count["zero_coefficient"] == 35*count["terminal"]
    assert all(sha256((HERE/name).read_bytes()).hexdigest() == value for name, value in hashes.items())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    assert rss < 200000000 and process_time() < 5
    result = {"status": "PASS", "scope": "Complete closed-domain union-of-quartics certificate; analytic bridge reviewed separately",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "input_sha256": hashes,
              "geometry_dependency": GEOMETRY, "producer_modules_imported": False,
              "cell": summaries, "counter": dict(count), "domain_volume": "2/81",
              "scalar_checks": scalar, "program_run_count": 1, "failed_or_discarded_runs": 0,
              "process_cpu_seconds": process_time(), "peak_rss_bytes": rss}
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
