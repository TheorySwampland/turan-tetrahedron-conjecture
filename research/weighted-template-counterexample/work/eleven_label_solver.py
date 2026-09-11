"""Exact SAT search for saturated partial-orientation templates.

Arc variables and outgoing-two-star variables suffice: every quartet must
contain a star. Exact degree profiles define separately documented branches.
No numerical optimization, weights, or distinct-edge score totalizer is used.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import resource
import shutil
import subprocess
import time

from template import inspect


def build_formula(degrees: list[int], symmetry: bool = False) -> dict:
    n = len(degrees)
    if not n or any(type(d) is not int or not 0 <= d < n for d in degrees):
        raise ValueError("degrees must be feasible nonnegative integer outdegrees")
    arcs = [(a, b) for a in range(n) for b in range(n) if a != b]
    arc_id = {arc: i + 1 for i, arc in enumerate(arcs)}
    next_var = len(arcs)
    clauses = []
    for a, b in itertools.combinations(range(n), 2):
        clauses.append([-arc_id[a, b], -arc_id[b, a]])
    pair_count = len(clauses)
    for a, degree in enumerate(degrees):
        row = [arc_id[a, b] for b in range(n) if a != b]
        clauses.extend([[-x for x in subset] for subset in itertools.combinations(row, degree + 1)])
        clauses.extend([list(subset) for subset in itertools.combinations(row, len(row) - degree + 1)])
    degree_count = len(clauses) - pair_count
    star_id = {}
    for a in range(n):
        for b, c in itertools.combinations((v for v in range(n) if v != a), 2):
            next_var += 1
            star_id[a, b, c] = next_var
            x, y = arc_id[a, b], arc_id[a, c]
            clauses.extend([[-next_var, x], [-next_var, y], [next_var, -x, -y]])
    star_count = 3 * len(star_id)
    for four in itertools.combinations(range(n), 4):
        clause = []
        for a in four:
            for b, c in itertools.combinations((v for v in four if v != a), 2):
                clause.append(star_id[a, b, c])
        assert len(clause) == 12
        clauses.append(clause)
    quartet_count = len(list(itertools.combinations(range(n), 4)))
    symmetry_start = len(clauses)
    if symmetry:
        for a, b in itertools.combinations(range(n), 2):
            if degrees[a] != degrees[b]:
                continue
            permutation = list(range(n))
            permutation[a], permutation[b] = b, a
            previous = None
            for u, v in arcs:
                x, y = arc_id[u, v], arc_id[permutation[u], permutation[v]]
                if x == y:
                    continue
                antecedent = [] if previous is None else [-previous]
                clauses.append(antecedent + [-x, y])
                next_var += 1
                clauses.append(antecedent + [x, y, next_var])
                clauses.append(antecedent + [-x, -y, next_var])
                previous = next_var
    return {
        "degrees": degrees, "symmetry": symmetry, "arcs": arcs,
        "arc_variables": len(arcs), "star_variables": len(star_id),
        "variables": next_var, "clauses": clauses,
        "clause_count": {"anti_reciprocity": pair_count, "degree": degree_count,
                         "star_equivalence": star_count, "quartet": quartet_count,
                         "symmetry": len(clauses) - symmetry_start},
    }


def decode_template(degrees: list[int], selected: set[tuple[int, int]]) -> dict:
    n = len(degrees)
    assert not any((b, a) in selected for a, b in selected)
    assert [sum((a, b) in selected for b in range(n) if b != a) for a in range(n)] == degrees
    edges = {tuple(sorted((a, a, b))) for a, b in selected}
    for triple in itertools.combinations(range(n), 3):
        if all(sum((a, b) in selected for b in triple if b != a) <= 1 for a in triple):
            edges.add(triple)
    template = {"weights": [1] * n, "edges": [list(e) for e in sorted(edges)]}
    reception = inspect(template)
    assert reception["valid"], reception
    stars = sum(d * (d - 1) // 2 for d in degrees)
    expected_t = len(list(itertools.combinations(range(n), 3))) - stars
    assert sum(len(set(e)) == 3 for e in edges) == expected_t
    assert reception["K"] == 3 * sum(degrees) + 6 * expected_t
    return {"template": template, "reception": reception,
            "arc_count": len(selected), "star_count": stars,
            "distinct_edge_count": expected_t}


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1 << 20), b""):
            result.update(chunk)
    return result.hexdigest()


def bounded_run(command: list[str], log: Path, seconds: int, proof: Path | None = None) -> dict:
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    started = time.monotonic()
    reason = None
    with log.open("w") as out:
        process = subprocess.Popen(command, stdout=out, stderr=subprocess.STDOUT)
        while process.poll() is None:
            if time.monotonic() - started > seconds + 3:
                reason = "outer wall time limit"
                break
            if proof is not None and proof.exists() and proof.stat().st_size > 100_000_000:
                reason = "100 MB raw proof cap"
                break
            try:
                process.wait(timeout=0.25)
            except subprocess.TimeoutExpired:
                pass
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
    after = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"command": command, "returncode": process.returncode,
            "wall_seconds": time.monotonic() - started,
            "cpu_seconds": after.ru_utime + after.ru_stime - usage.ru_utime - usage.ru_stime,
            "censor_reason": reason, "log": log.name}


def solve(degrees: list[int], prefix: Path, seconds: int = 60, symmetry: bool = False,
          checker_seconds: int = 30) -> dict:
    formula = build_formula(degrees, symmetry)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    cnf, proof, log = (prefix.with_suffix(s) for s in (".cnf", ".drat", ".log"))
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    result = {k: formula[k] for k in ("degrees", "symmetry", "arc_variables", "star_variables", "variables", "clause_count")}
    command = [shutil.which("cadical"), "-t", str(seconds), str(cnf), str(proof)]
    result["solver"] = bounded_run(command, log, seconds, proof)
    code = result["solver"]["returncode"]
    result["status"] = "SAT" if code == 10 else "UNSAT" if code == 20 else "UNKNOWN"
    if result["status"] == "UNKNOWN" and result["solver"]["censor_reason"] is None:
        result["solver"]["censor_reason"] = "Native solver returned UNKNOWN at its configured limit; see log."
    result.update({"cnf": cnf.name, "cnf_sha256": digest(cnf), "clauses": len(formula["clauses"]),
                   "source_sha256": digest(Path(__file__)), "raw_proof_bytes": proof.stat().st_size if proof.exists() else 0})
    if result["status"] == "SAT":
        literals = {int(s) for line in log.read_text().splitlines() if line.startswith("v ") for s in line.split()[1:]}
        selected = {arc for i, arc in enumerate(formula["arcs"], 1) if i in literals}
        result.update(decode_template(degrees, selected))
    if result["status"] == "UNSAT":
        trimmed = prefix.with_suffix(".trim.drat")
        check_log = prefix.with_suffix(".check.log")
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
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=60)
    parser.add_argument("--checker-seconds", type=int, default=30)
    parser.add_argument("--symmetry", action="store_true")
    args = parser.parse_args()
    result = solve(list(map(int, args.degrees.split(","))), args.prefix, args.seconds, args.symmetry, args.checker_seconds)
    print(json.dumps({k: v for k, v in result.items() if k != "template"}, indent=2))


if __name__ == "__main__":
    main()
