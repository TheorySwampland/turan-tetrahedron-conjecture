"""Resume only unresolved exact quartic certificate leaves by edge bisection."""

from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).parent
SOURCE = HERE / "pair-variance-extension-check.py"
INPUT = HERE / "pair-variance-extension-check.json"
spec = importlib.util.spec_from_file_location("initial_quartic_certificate", SOURCE)
BASE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(BASE)


def main():
    original = json.loads(INPUT.read_text())
    assert original["source_sha256"] == sha256(SOURCE.read_bytes()).hexdigest()
    pending = []
    for ci, cell in enumerate(original["cells"]):
        for leaf in cell["depth_limited_leaves"]+cell["unexamined_leaves"]:
            pending.append((ci, tuple(tuple(map(F, v)) for v in leaf["vertices"]), 0))
    passed, unresolved, obstruction = [], [], []
    checked = 0
    while pending and process_time() < 3:
        ci, tetrahedron, depth = pending.pop()
        cell = original["cells"][ci]
        coeff = BASE.coefficients(tetrahedron, cell["s_at_most_h"], cell["s_at_most_b_minus_h"])
        checked += 1
        if all(v >= 0 for v in coeff.values()):
            passed.append({"cell": ci, "vertices": tetrahedron, "depth": depth})
            continue
        for i in range(4):
            monomial = tuple(4 if j == i else 0 for j in range(4))
            if coeff.get(monomial, F(0)) < 0:
                obstruction.append({"cell": ci, "point": tetrahedron[i],
                                    "quartic_value": coeff[monomial]})
        if obstruction:
            unresolved.append({"cell": ci, "vertices": tetrahedron, "depth": depth})
            break
        if depth == 12:
            unresolved.append({"cell": ci, "vertices": tetrahedron, "depth": depth,
                               "minimum_coefficient": min(coeff.values())})
            continue
        i, j = max(combinations(range(4), 2),
                   key=lambda pair: sum((tetrahedron[pair[0]][k]-tetrahedron[pair[1]][k])**2
                                        for k in range(3)))
        midpoint = tuple((x+y)/2 for x, y in zip(tetrahedron[i], tetrahedron[j]))
        for replace in (i, j):
            child = list(tetrahedron)
            child[replace] = midpoint
            pending.append((ci, tuple(child), depth+1))
    unresolved.extend({"cell": ci, "vertices": tetrahedron, "depth": depth, "unexamined": True}
                      for ci, tetrahedron, depth in pending)
    complete = not unresolved and not obstruction
    usage = resource.getrusage(resource.RUSAGE_SELF)
    result = {
        "status": "QUARTIC_CERTIFICATE_COMPLETE" if complete else
                  "QUARTIC_OBSTRUCTION" if obstruction else "QUARTIC_CERTIFICATE_INCOMPLETE",
        "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "initial_source_sha256": original["source_sha256"],
        "initial_record_sha256": sha256(INPUT.read_bytes()).hexdigest(),
        "initial_certified_leaf_count": sum(len(c["certified_leaves"]) for c in original["cells"]),
        "additional_certified_leaves": passed,
        "remaining_leaves": unresolved, "quartic_obstructions": obstruction,
        "tetrahedra_checked": checked,
        "process_cpu_seconds": process_time(),
        "peak_rss_bytes": usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(BASE.encode(result), indent=2)+"\n")
    print(json.dumps({"status": result["status"], "checked": checked, "certified": len(passed),
                      "remaining": len(unresolved), "obstructions": len(obstruction),
                      "process_cpu_seconds": result["process_cpu_seconds"],
                      "peak_rss_bytes": result["peak_rss_bytes"]}))


if __name__ == "__main__":
    main()
