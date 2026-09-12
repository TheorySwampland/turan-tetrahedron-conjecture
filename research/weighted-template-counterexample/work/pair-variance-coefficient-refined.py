"""Exact coefficient-two quartic cover using two compatible lower bounds."""

from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
DEPENDENCY = HERE / "pair-variance-coefficient.py"
spec = importlib.util.spec_from_file_location("first_coefficient", DEPENDENCY)
first_bound = importlib.util.module_from_spec(spec)
spec.loader.exec_module(first_bound)
old = first_bound.old


def endpoint_coefficients(tetra):
    monomials = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    one = {m: F(1) for m in monomials}
    x, y, s = [{m: v[i] for m, v in zip(monomials, tetra) if v[i]} for i in range(3)]
    a = old.add(old.scale(one, F(1, 3)), x)
    z = old.add(a, old.scale(s, -1))
    gap = old.add(x, old.scale(y, 2))
    return old.add(old.mul(s, z, gap, gap),
                   old.scale(old.mul(a, x, y, old.add(x, y)), -3))


def endpoint_value(point):
    x, y, s = point
    a, z, gap = F(1, 3)+x, F(1, 3)+x-s, x+2*y
    return s*z*gap*gap-3*a*x*y*(x+y)


def main():
    cells, obstruction, checked = [], None, 0
    for first in (True, False):
        for second in (True, False):
            vertices, faces, roots = old.cell(first, second)
            pending = [(t, 0) for t in roots]
            passed, unresolved = [], []
            while pending and process_time() < F(7, 2) and checked < 2400 and obstruction is None:
                tetra, depth = pending.pop()
                choices = (first_bound.coefficients(tetra, first, second), endpoint_coefficients(tetra))
                checked += 1
                acceptable = [i for i, poly in enumerate(choices) if all(v >= 0 for v in poly.values())]
                if acceptable:
                    passed.append({"vertices": tetra, "depth": depth, "bound": acceptable[0]})
                    continue
                for point in tetra:
                    values = (first_bound.point_value(point), endpoint_value(point))
                    if max(values) < 0:
                        obstruction = {"point": point, "quartics": values,
                                       "first": first, "second": second}
                        break
                if obstruction is not None or depth == 12:
                    unresolved.append({"vertices": tetra, "depth": depth})
                    continue
                a, b = max(combinations(range(4), 2), key=lambda ij:
                           sum((tetra[ij[0]][j]-tetra[ij[1]][j])**2 for j in range(3)))
                midpoint = tuple((tetra[a][j]+tetra[b][j])/2 for j in range(3))
                for replaced in (a, b):
                    child = list(tetra)
                    child[replaced] = midpoint
                    pending.append((tuple(child), depth+1))
            cells.append({"first": first, "second": second, "vertices": vertices,
                          "facets": [sorted(face) for face in faces], "roots": len(roots),
                          "certified": passed, "unresolved": unresolved,
                          "pending": [{"vertices": t, "depth": d} for t, d in pending]})
    complete = not obstruction and all(not row["unresolved"] and not row["pending"] for row in cells)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    result = {"status": "COMPLETE" if complete else "SCALAR_OBSTRUCTION" if obstruction else "INCOMPLETE",
              "scope": "Union of pairwise and missing-endpoint variance sufficient quartics",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": {p.name: sha256(p.read_bytes()).hexdigest() for p in (DEPENDENCY, first_bound.BASE)},
              "checked": checked, "obstruction": obstruction, "cells": cells,
              "process_cpu_seconds": process_time(), "peak_rss_bytes": rss,
              "template_search": False, "run_count": 1}
    Path(__file__).with_suffix(".json").write_text(json.dumps(old.encode(result), indent=2)+"\n")
    print(json.dumps(old.encode({key: result[key] for key in result if key != "cells"}), indent=2))


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    main()
