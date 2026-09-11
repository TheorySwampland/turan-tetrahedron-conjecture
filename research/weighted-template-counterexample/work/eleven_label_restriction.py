"""Additional certified deletion bounds for the frozen eleven-label encoders.

The full one-vertex bound and optional ordinary two-vertex bound are explicit
premises. Signed weighted rows use a compact truncated balanced totalizer.
"""

from __future__ import annotations

import argparse
import gzip
import itertools
import json
from pathlib import Path
import shutil

from eleven_label_defect import decode_template
from eleven_label_solver import bounded_run, digest
from eleven_label_vertex import build_formula as vertex_formula


def weighted_atmost(terms: list[tuple[int, int]], bound: int, next_var: int) -> tuple[list[list[int]], int, dict]:
    """Encode sum coefficient*I(literal)<=bound, including signed coefficients."""
    normalized = []
    for literal, coefficient in terms:
        if type(literal) is not int or literal == 0 or type(coefficient) is not int:
            raise ValueError("terms must have a nonzero literal and integer coefficient")
        if coefficient < 0:
            bound -= coefficient
            literal, coefficient = -literal, -coefficient
        if coefficient:
            normalized.append((literal, coefficient))
    total = sum(weight for _, weight in normalized)
    metadata = {"normalized_bound": bound, "normalized_total_weight": total}
    if bound < 0:
        return [[]], next_var, metadata
    if bound >= total:
        return [], next_var, metadata
    clauses = []
    nodes = [[literal] * min(weight, bound + 1) for literal, weight in normalized]

    def merge(left: list[int], right: list[int]) -> list[int]:
        nonlocal next_var
        size = min(len(left) + len(right), bound + 1)
        output = list(range(next_var + 1, next_var + size + 1))
        next_var += size
        for i in range(len(left) + 1):
            for j in range(len(right) + 1):
                if i + j == 0 or i + j > size:
                    continue
                clause = [output[i + j - 1]]
                if i:
                    clause.append(-left[i - 1])
                if j:
                    clause.append(-right[j - 1])
                clauses.append(clause)
        return output

    while len(nodes) > 1:
        nodes = [merge(nodes[i], nodes[i + 1]) if i + 1 < len(nodes) else nodes[i]
                 for i in range(0, len(nodes), 2)]
    clauses.append([-nodes[0][bound]])
    return clauses, next_var, metadata


def selected_pairs(degrees: list[int], selection: str) -> list[tuple[int, int]]:
    pairs = list(itertools.combinations(range(len(degrees)), 2))
    if selection == "all":
        return pairs
    if selection != "degree-representative":
        raise ValueError("pair selection must be all or degree-representative")
    seen, selected = set(), []
    for a, b in pairs:
        kind = tuple(sorted((degrees[a], degrees[b])))
        if kind not in seen:
            seen.add(kind)
            selected.append((a, b))
    return selected


def build_formula(degrees: list[int], extra_deletions: int, ordinary_previous_bound: int,
                  full_previous_bound: int, symmetry: bool = True,
                  ordinary_pair_bound: int | None = None,
                  pair_selection: str = "all") -> dict:
    if type(full_previous_bound) is not int or full_previous_bound < 0:
        raise ValueError("full_previous_bound must be a nonnegative integer W bound")
    if ordinary_pair_bound is not None and (type(ordinary_pair_bound) is not int or ordinary_pair_bound < 0):
        raise ValueError("ordinary_pair_bound must be a nonnegative integer")
    formula = vertex_formula(degrees, extra_deletions, ordinary_previous_bound, symmetry)
    n = len(degrees)
    arc_id = {arc: i + 1 for i, arc in enumerate(formula["arcs"])}
    link_size = (n - 1) * (n - 2) // 2
    minimum_w = formula["minimum_K"] // 3
    full_rows, full_count = [], 0
    for v in range(n):
        bound = 2 * link_size - minimum_w + full_previous_bound + degrees[v] - degrees[v] * (degrees[v] - 1)
        terms = [(arc_id[u, v], 2 * degrees[u] - 3) for u in range(n) if u != v]
        terms.extend((formula["deleted_id"][t], 2) for t in formula["triples"] if v in t)
        clauses, formula["variables"], metadata = weighted_atmost(terms, bound, formula["variables"])
        formula["clauses"].extend(clauses)
        full_count += len(clauses)
        full_rows.append({"vertex": v, "bound_before_normalization": bound, **metadata})
    pair_rows, pair_count = [], 0
    if ordinary_pair_bound is not None:
        for a, b in selected_pairs(degrees, pair_selection):
            meeting = [t for t in formula["triples"] if a in t or b in t]
            bound = len(meeting) - formula["minimum_distinct_edges"] + ordinary_pair_bound
            terms = [(formula["absent_id"][t], 1) for t in meeting]
            clauses, formula["variables"], metadata = weighted_atmost(terms, bound, formula["variables"])
            formula["clauses"].extend(clauses)
            pair_count += len(clauses)
            pair_rows.append({"pair": [a, b], "potential_meeting_triples": len(meeting), **metadata})
    formula.update({"full_previous_bound": full_previous_bound, "full_vertex_rows": full_rows,
                    "full_vertex_clauses": full_count, "ordinary_pair_bound": ordinary_pair_bound,
                    "pair_selection": pair_selection, "pair_rows": pair_rows, "pair_clauses": pair_count})
    return formula


def solve(degrees: list[int], extra_deletions: int, ordinary_previous_bound: int,
          full_previous_bound: int, prefix: Path, seconds: int = 8,
          symmetry: bool = True, checker_seconds: int = 4,
          ordinary_pair_bound: int | None = None, pair_selection: str = "all") -> dict:
    formula = build_formula(degrees, extra_deletions, ordinary_previous_bound,
                            full_previous_bound, symmetry, ordinary_pair_bound, pair_selection)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    cnf, proof, log = (prefix.with_suffix(s) for s in (".cnf", ".drat", ".log"))
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    fields = ("degrees", "extra_deletions", "symmetry", "variables", "star_count", "minimum_distinct_edges", "minimum_K", "ordinary_previous_bound", "full_previous_bound", "full_vertex_rows", "full_vertex_clauses", "ordinary_pair_bound", "pair_selection", "pair_rows", "pair_clauses")
    result = {k: formula[k] for k in fields}
    result["solver"] = bounded_run([shutil.which("cadical"), "-t", str(seconds), str(cnf), str(proof)], log, seconds, proof)
    code = result["solver"]["returncode"]
    result["status"] = "SAT" if code == 10 else "UNSAT" if code == 20 else "UNKNOWN"
    if result["status"] == "UNKNOWN" and result["solver"]["censor_reason"] is None:
        result["solver"]["censor_reason"] = "Native solver returned UNKNOWN at its configured limit; see log."
    dependencies = ("eleven_label_solver.py", "eleven_label_defect.py", "eleven_label_vertex.py")
    result.update({"cnf": cnf.name, "cnf_sha256": digest(cnf), "clauses": len(formula["clauses"]),
                   "source_sha256": digest(Path(__file__)),
                   "dependency_sha256": {name: digest(Path(__file__).with_name(name)) for name in dependencies},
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
    parser.add_argument("--full-previous-bound", type=int, required=True)
    parser.add_argument("--ordinary-pair-bound", type=int)
    parser.add_argument("--pair-selection", choices=("all", "degree-representative"), default="all")
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=8)
    parser.add_argument("--checker-seconds", type=int, default=4)
    parser.add_argument("--no-symmetry", action="store_true")
    args = parser.parse_args()
    result = solve(list(map(int, args.degrees.split(","))), args.extra_deletions,
                   args.ordinary_previous_bound, args.full_previous_bound, args.prefix,
                   args.seconds, not args.no_symmetry, args.checker_seconds,
                   args.ordinary_pair_bound, args.pair_selection)
    print(json.dumps({k: v for k, v in result.items() if k != "template"}, indent=2))


if __name__ == "__main__":
    main()
