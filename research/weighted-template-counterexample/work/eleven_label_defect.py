"""Exact prescribed-degree template search allowing a few extra missing triples.

This extends the separately certified orientation-only encoder without changing
its source. A small counter bounds deletions beyond outgoing-star exclusions.
"""

from __future__ import annotations

import argparse
import gzip
import itertools
import json
from pathlib import Path
import shutil

from eleven_label_solver import bounded_run, build_formula as orientation_formula, digest
from template import inspect


def build_formula(degrees: list[int], extra_deletions: int, symmetry: bool = False) -> dict:
    n = len(degrees)
    triples = list(itertools.combinations(range(n), 3))
    if type(extra_deletions) is not int or not 0 <= extra_deletions <= len(triples):
        raise ValueError("extra_deletions must be an integer between zero and the triple count")
    base = orientation_formula(degrees, symmetry)
    count = base["clause_count"]
    first_quartet = count["anti_reciprocity"] + count["degree"] + count["star_equivalence"]
    clauses = base["clauses"][:first_quartet] + base["clauses"][first_quartet + count["quartet"]:]
    star_id = {}
    index = base["arc_variables"]
    for a in range(n):
        for b, c in itertools.combinations((v for v in range(n) if v != a), 2):
            index += 1
            star_id[a, b, c] = index
    assert index == base["arc_variables"] + base["star_variables"]
    next_var = base["variables"]
    deleted_id, absent_id = {}, {}
    for triple in triples:
        next_var += 1
        deleted_id[triple] = next_var
        next_var += 1
        absent_id[triple] = next_var
        choices = [deleted_id[triple]]
        for a in triple:
            b, c = (v for v in triple if v != a)
            choices.append(star_id[a, b, c])
        clauses.extend([[-x, absent_id[triple]] for x in choices])
        clauses.append([-absent_id[triple], *choices])
    for four in itertools.combinations(range(n), 4):
        clauses.append([absent_id[t] for t in itertools.combinations(four, 3)])
    # At-most L on extra deletions. Prefix threshold variables are forced by
    # either the previous threshold or this literal plus the preceding one.
    previous = []
    for x in deleted_id.values():
        size = min(len(previous) + 1, extra_deletions + 1)
        current = list(range(next_var + 1, next_var + size + 1))
        next_var += size
        clauses.append([-x, current[0]])
        clauses.extend([[-p, current[j]] for j, p in enumerate(previous)])
        clauses.extend([[-x, -previous[j - 1], current[j]] for j in range(1, size)])
        previous = current
    if len(previous) > extra_deletions:
        clauses.append([-previous[extra_deletions]])
    stars = sum(d * (d - 1) // 2 for d in degrees)
    return {"degrees": degrees, "extra_deletions": extra_deletions, "symmetry": symmetry,
            "arcs": base["arcs"], "triples": triples, "deleted_id": deleted_id,
            "absent_id": absent_id, "variables": next_var, "clauses": clauses,
            "star_count": stars, "minimum_distinct_edges": len(triples) - stars - extra_deletions,
            "minimum_K": 3 * sum(degrees) + 6 * (len(triples) - stars - extra_deletions)}


def decode_template(formula: dict, literals: set[int]) -> dict:
    degrees = formula["degrees"]
    selected = {arc for i, arc in enumerate(formula["arcs"], 1) if i in literals}
    assert not any((b, a) in selected for a, b in selected)
    assert [sum((a, b) in selected for b in range(len(degrees)) if b != a)
            for a in range(len(degrees))] == degrees
    edges = {tuple(sorted((a, a, b))) for a, b in selected}
    edges.update(t for t in formula["triples"] if formula["absent_id"][t] not in literals)
    extra_missing = [t for t in formula["triples"] if t not in edges and all(
        sum((a, b) in selected for b in t if a != b) <= 1 for a in t)]
    assert len(extra_missing) <= formula["extra_deletions"]
    template = {"weights": [1] * len(degrees), "edges": [list(e) for e in sorted(edges)]}
    reception = inspect(template)
    assert reception["valid"] and reception["K"] >= formula["minimum_K"], reception
    return {"template": template, "reception": reception,
            "extra_missing_triples": [list(t) for t in extra_missing]}


def solve(degrees: list[int], extra_deletions: int, prefix: Path, seconds: int = 10,
          symmetry: bool = True, checker_seconds: int = 5) -> dict:
    formula = build_formula(degrees, extra_deletions, symmetry)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    cnf, proof, log = (prefix.with_suffix(s) for s in (".cnf", ".drat", ".log"))
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    result = {k: formula[k] for k in ("degrees", "extra_deletions", "symmetry", "variables", "star_count", "minimum_distinct_edges", "minimum_K")}
    result["solver"] = bounded_run([shutil.which("cadical"), "-t", str(seconds), str(cnf), str(proof)], log, seconds, proof)
    code = result["solver"]["returncode"]
    result["status"] = "SAT" if code == 10 else "UNSAT" if code == 20 else "UNKNOWN"
    if result["status"] == "UNKNOWN" and result["solver"]["censor_reason"] is None:
        result["solver"]["censor_reason"] = "Native solver returned UNKNOWN at its configured limit; see log."
    result.update({"cnf": cnf.name, "cnf_sha256": digest(cnf), "clauses": len(formula["clauses"]),
                   "source_sha256": digest(Path(__file__)),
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
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=10)
    parser.add_argument("--checker-seconds", type=int, default=5)
    parser.add_argument("--no-symmetry", action="store_true")
    args = parser.parse_args()
    result = solve(list(map(int, args.degrees.split(","))), args.extra_deletions,
                   args.prefix, args.seconds, not args.no_symmetry, args.checker_seconds)
    print(json.dumps({k: v for k, v in result.items() if k != "template"}, indent=2))


if __name__ == "__main__":
    main()
