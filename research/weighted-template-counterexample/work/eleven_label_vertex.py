"""Explicit ordinary-vertex-deletion cuts for the reviewed defect encoder.

The extra premise is a supplied bound on the ordinary extremal number on n-1
labels. The frozen defect and saturation producers are imported unchanged.
"""

from __future__ import annotations

import argparse
import gzip
import itertools
import json
from pathlib import Path
import shutil

from eleven_label_defect import build_formula as defect_formula, decode_template
from eleven_label_solver import bounded_run, digest


def atmost(literals: list[int], bound: int, next_var: int) -> tuple[list[list[int]], int]:
    """Sequential upper bound; repeated literals carry their integer weight."""
    if bound < 0:
        return [[]], next_var
    if bound >= len(literals):
        return [], next_var
    clauses, previous = [], []
    for x in literals:
        size = min(len(previous) + 1, bound + 1)
        current = list(range(next_var + 1, next_var + size + 1))
        next_var += size
        clauses.append([-x, current[0]])
        clauses.extend([[-p, current[j]] for j, p in enumerate(previous)])
        clauses.extend([[-x, -previous[j - 1], current[j]] for j in range(1, size)])
        previous = current
    clauses.append([-previous[bound]])
    return clauses, next_var


def build_formula(degrees: list[int], extra_deletions: int, ordinary_previous_bound: int,
                  symmetry: bool = True) -> dict:
    if type(ordinary_previous_bound) is not int or ordinary_previous_bound < 0:
        raise ValueError("ordinary_previous_bound must be a nonnegative integer")
    formula = defect_formula(degrees, extra_deletions, symmetry)
    n = len(degrees)
    arc_id = {arc: i + 1 for i, arc in enumerate(formula["arcs"])}
    degree_of_complete_link = (n - 1) * (n - 2) // 2
    caps, added = [], 0
    for v in range(n):
        bound = degree_of_complete_link - formula["minimum_distinct_edges"] + ordinary_previous_bound - degrees[v] * (degrees[v] - 1) // 2
        literals = []
        for u in range(n):
            if u != v:
                # A zero-outdegree source has every outgoing arc false, so its
                # nominal coefficient -1 may safely be replaced by zero.
                literals.extend([arc_id[u, v]] * max(0, degrees[u] - 1))
        literals.extend(formula["deleted_id"][t] for t in formula["triples"] if v in t)
        clauses, formula["variables"] = atmost(literals, bound, formula["variables"])
        formula["clauses"].extend(clauses)
        added += len(clauses)
        caps.append(bound)
    formula.update({"ordinary_previous_bound": ordinary_previous_bound,
                    "vertex_weighted_caps": caps, "vertex_clauses": added})
    return formula


def solve(degrees: list[int], extra_deletions: int, ordinary_previous_bound: int,
          prefix: Path, seconds: int = 5, symmetry: bool = True, checker_seconds: int = 3) -> dict:
    formula = build_formula(degrees, extra_deletions, ordinary_previous_bound, symmetry)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    cnf, proof, log = (prefix.with_suffix(s) for s in (".cnf", ".drat", ".log"))
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    fields = ("degrees", "extra_deletions", "symmetry", "variables", "star_count", "minimum_distinct_edges", "minimum_K", "ordinary_previous_bound", "vertex_weighted_caps", "vertex_clauses")
    result = {k: formula[k] for k in fields}
    result["solver"] = bounded_run([shutil.which("cadical"), "-t", str(seconds), str(cnf), str(proof)], log, seconds, proof)
    code = result["solver"]["returncode"]
    result["status"] = "SAT" if code == 10 else "UNSAT" if code == 20 else "UNKNOWN"
    if result["status"] == "UNKNOWN" and result["solver"]["censor_reason"] is None:
        result["solver"]["censor_reason"] = "Native solver returned UNKNOWN at its configured limit; see log."
    result.update({"cnf": cnf.name, "cnf_sha256": digest(cnf), "clauses": len(formula["clauses"]),
                   "source_sha256": digest(Path(__file__)),
                   "defect_source_sha256": digest(Path(__file__).with_name("eleven_label_defect.py")),
                   "orientation_source_sha256": digest(Path(__file__).with_name("eleven_label_solver.py")),
                   "raw_proof_bytes": proof.stat().st_size if proof.exists() else 0})
    if result["status"] == "SAT":
        literals = {int(s) for line in log.read_text().splitlines() if line.startswith("v ") for s in line.split()[1:]}
        result.update(decode_template(formula, literals))
    if result["status"] == "UNSAT":
        trimmed, check_log = prefix.with_suffix(".trim.drat"), prefix.with_suffix(".check.log")
        command = [shutil.which("drat-trim"), str(cnf), str(proof), "-l", str(trimmed), "-C", "-t", str(checker_seconds)]
        result["checker"] = bounded_run(command, check_log, checker_seconds)
        result["proof_verified"] = result["checker"]["returncode"] == 0 and "s VERIFIED" in check_log.read_text()
        result["raw_proof_sha256"] = digest(proof)
        retained = trimmed if result["proof_verified"] and trimmed.exists() else proof
        result["retained_proof_sha256"] = digest(retained)
        result["retained_raw_proof_bytes"] = retained.stat().st_size
        compressed = prefix.with_suffix(".drat.gz")
        with retained.open("rb") as src, gzip.GzipFile(filename=str(compressed), mode="wb", mtime=0) as out:
            shutil.copyfileobj(src, out)
        result.update({"proof": compressed.name, "compressed_proof_bytes": compressed.stat().st_size})
        if trimmed.exists():
            trimmed.unlink()
    if proof.exists():
        proof.unlink()
    prefix.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degrees", required=True)
    parser.add_argument("--extra-deletions", type=int, required=True)
    parser.add_argument("--ordinary-previous-bound", type=int, required=True)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=5)
    parser.add_argument("--checker-seconds", type=int, default=3)
    parser.add_argument("--no-symmetry", action="store_true")
    args = parser.parse_args()
    result = solve(list(map(int, args.degrees.split(","))), args.extra_deletions,
                   args.ordinary_previous_bound, args.prefix, args.seconds, not args.no_symmetry, args.checker_seconds)
    print(json.dumps({k: v for k, v in result.items() if k != "template"}, indent=2))


if __name__ == "__main__":
    main()
