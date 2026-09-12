"""Bounded exact test of the coefficient-two sufficient quartic.

An obstruction here concerns the pairwise score-interval relaxation only.
It is neither a template nor a disproof of a joint variance theorem.
"""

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
BASE = HERE / "pair-variance-extension-check.py"
spec = importlib.util.spec_from_file_location("old_quartic", BASE)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def coefficients(tetra, first, second):
    monomials = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    one = {m: F(1) for m in monomials}
    x, y = [{m: v[i] for m, v in zip(monomials, tetra) if v[i]} for i in range(2)]
    mass = old.add(old.scale(one, F(2, 3)), x, y)
    correction = old.scale(old.mul(mass, x, y, old.add(x, y)), -3)
    return old.add(old.coefficients(tetra, first, second), correction)


def point_value(point):
    x, y, s = point
    a, b, h = F(1, 3)+x, F(1, 3)+y, F(1, 3)-x-y
    z, g = a-s, b-h
    q = s*z*g*g+s*b*max(s-h, 0)**2+z*b*max(g-s, 0)**2
    return 9*q-27*(a+b)*x*y*(x+y)


def main():
    cells, obstruction = [], None
    checked = 0
    for first in (True, False):
        for second in (True, False):
            vertices, faces, roots = old.cell(first, second)
            pending = [(t, 0) for t in roots]
            passed, unresolved = [], []
            while pending and process_time() < F(7, 2) and checked < 2000 and obstruction is None:
                tetra, depth = pending.pop()
                poly = coefficients(tetra, first, second)
                checked += 1
                if all(v >= 0 for v in poly.values()):
                    passed.append({"vertices": tetra, "depth": depth})
                    continue
                for point in tetra:
                    value = point_value(point)
                    if value < 0:
                        obstruction = {"point": point, "quartic": value,
                                       "first": first, "second": second}
                        break
                if obstruction is not None or depth == 10:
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
              "scope": "Only the sufficient coefficient-two pairwise-interval quartic",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependency_sha256": {BASE.name: sha256(BASE.read_bytes()).hexdigest()},
              "checked": checked, "obstruction": obstruction, "cells": cells,
              "process_cpu_seconds": process_time(), "peak_rss_bytes": rss,
              "template_search": False, "run_count": 1}
    Path(__file__).with_suffix(".json").write_text(json.dumps(old.encode(result), indent=2)+"\n")
    print(json.dumps(old.encode({key: result[key] for key in result if key != "cells"}), indent=2))


if __name__ == "__main__":
    resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
    main()
