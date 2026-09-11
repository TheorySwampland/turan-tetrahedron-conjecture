"""Full-template fixed-integer-weight SAT search and DRAT certification.

Only the Python standard library is used. Every allowed triple gets a Boolean
variable; legality is encoded directly from all four-label multisets. The score
bound uses a weighted unary totalizer on missing edges, with no pair orientation
fixed. Native CaDiCaL supplies a model or proof; DRAT-trim checks an UNSAT proof.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import math
from pathlib import Path
import resource
import shutil
import subprocess
import tempfile
import time

from template import inspect


def edge_coefficient(edge: tuple[int, int, int], weights: list[int]) -> int:
    a, b, c = edge
    if a < b < c:
        return 6 * weights[a] * weights[b] * weights[c]
    repeated, other = (a, c) if a == b else (b, a)
    return 3 * weights[repeated] ** 2 * weights[other]


def build_formula(weights: list[int], minimum_k: int, symmetry: bool = False,
                  distinct_only: bool = False, outdegrees: list[int] | None = None) -> dict:
    """Encode K >= minimum_k, optionally removing equal-weight symmetry only."""
    if not weights or any(type(z) is not int or z < 0 for z in weights) or not sum(weights):
        raise ValueError("weights must be nonnegative integers with positive sum")
    edges = [e for e in itertools.combinations_with_replacement(range(len(weights)), 3) if e[0] != e[2]]
    edge_id = {edge: i + 1 for i, edge in enumerate(edges)}
    clauses = set()
    for four in itertools.combinations_with_replacement(range(len(weights)), 4):
        triples = {four[:i] + four[i + 1:] for i in range(4)}
        if all(e in edge_id for e in triples):
            clauses.add(tuple(sorted(-edge_id[e] for e in triples)))
    clauses = [list(c) for c in sorted(clauses)]
    legality_count = len(clauses)
    if distinct_only:
        clauses.extend([[-edge_id[e]] for e in edges if len(set(e)) == 2])
    if outdegrees is not None:
        if len(outdegrees) != len(weights) or any(type(d) is not int or not 0 <= d < len(weights) for d in outdegrees):
            raise ValueError("outdegrees must give one feasible integer for every label")
        for a, degree in enumerate(outdegrees):
            arcs = [edge_id[tuple(sorted((a, a, b)))] for b in range(len(weights)) if a != b]
            # At most degree true arcs; at most (m-1-degree) false arcs.
            clauses.extend([[-x for x in subset] for subset in itertools.combinations(arcs, degree + 1)])
            clauses.extend([list(subset) for subset in itertools.combinations(arcs, len(arcs) - degree + 1)])
    coefficients = [edge_coefficient(e, weights) for e in edges]
    divisor = math.gcd(*coefficients) if coefficients else 1
    divisor = divisor or 1
    costs = [c // divisor for c in coefficients]
    total_cost = sum(costs)
    minimum_cost = -(-minimum_k // divisor)
    missing_bound = total_cost - minimum_cost
    next_var = len(edges)
    symmetry_start = len(clauses)
    if symmetry:
        # Every weight-preserving permutation orbit has a lexicographic minimum.
        # Require the original edge vector <= its image under each transposition
        # of equal-weight labels. This keeps at least that minimum in every orbit.
        for a, b in itertools.combinations(range(len(weights)), 2):
            if weights[a] != weights[b]:
                continue
            if outdegrees is not None and outdegrees[a] != outdegrees[b]:
                continue
            permutation = list(range(len(weights)))
            permutation[a], permutation[b] = b, a
            previous = None  # The empty prefix is equal (true).
            for edge in edges:
                x = edge_id[edge]
                y = edge_id[tuple(sorted(permutation[i] for i in edge))]
                if x == y:
                    continue
                antecedent = [] if previous is None else [-previous]
                clauses.append(antecedent + [-x, y])
                next_var += 1
                equal = next_var
                # Equality of x,y with an equal previous prefix must propagate
                # to the next prefix. Converse clauses are unnecessary: choose
                # false at the first strict lexicographic inequality.
                clauses.append(antecedent + [x, y, equal])
                clauses.append(antecedent + [-x, -y, equal])
                previous = equal
    symmetry_count = len(clauses) - symmetry_start

    def merge(left: list[int], right: list[int]) -> list[int]:
        nonlocal next_var
        size = min(len(left) + len(right), missing_bound + 1)
        output = list(range(next_var + 1, next_var + size + 1))
        next_var += size
        # Sentinel threshold zero is true. If each child reaches its threshold,
        # their sum reaches the parent threshold; no reverse direction is needed
        # for an upper bound. Repeated literals in a leaf encode its integer cost.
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

    if missing_bound < 0:
        clauses.append([])
    elif missing_bound < total_cost:
        nodes = [[-(i + 1)] * min(cost, missing_bound + 1) for i, cost in enumerate(costs) if cost]
        while len(nodes) > 1:
            nodes = [merge(nodes[i], nodes[i + 1]) if i + 1 < len(nodes) else nodes[i]
                     for i in range(0, len(nodes), 2)]
        clauses.append([-nodes[0][missing_bound]])
    return {
        "weights": weights, "edges": edges, "coefficients": coefficients,
        "score_divisor": divisor, "minimum_K": minimum_k,
        "effective_minimum_K": minimum_cost * divisor, "clauses": clauses,
        "variables": next_var, "legality_clauses": legality_count,
        "symmetry": symmetry, "symmetry_clauses": symmetry_count,
        "distinct_only": distinct_only,
        "outdegrees": outdegrees,
    }


def cyclic_baseline(weights: list[int]) -> dict:
    """Best blow-up of the cyclic three-class template over these labels."""
    m = len(weights)
    best = None
    for tail in itertools.product(range(3), repeat=max(0, m - 1)):
        part = (0,) + tail
        sums = [sum(z for z, p in zip(weights, part) if p == a) for a in range(3)]
        k = 6 * math.prod(sums) + 3 * sum(sums[a] ** 2 * sums[(a + 1) % 3] for a in range(3))
        if best is None or k > best[0]:
            best = (k, part)
    edges = []
    for edge in itertools.combinations_with_replacement(range(m), 3):
        a, b, c = sorted(best[1][i] for i in edge)
        if a < b < c:
            edges.append(list(edge))
        elif a != c:
            repeated, other = (a, c) if a == b else (b, a)
            if (repeated + 1) % 3 == other:
                edges.append(list(edge))
    candidate = {"weights": weights, "edges": edges}
    reception = inspect(candidate)
    assert reception["valid"] and reception["K"] == best[0]
    return {"template": candidate, "reception": reception, "partition": best[1]}


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1 << 20), b""):
            result.update(block)
    return result.hexdigest()


def solve(weights: list[int], minimum_k: int, prefix: Path, seconds: int,
          cadical: str = "cadical", checker: str = "drat-trim", symmetry: bool = False,
          distinct_only: bool = False, outdegrees: list[int] | None = None,
          checker_seconds: int | None = None) -> dict:
    prefix.parent.mkdir(parents=True, exist_ok=True)
    formula = build_formula(weights, minimum_k, symmetry, distinct_only, outdegrees)
    cnf = prefix.with_suffix(".cnf")
    proof = prefix.with_suffix(".drat")
    log = prefix.with_suffix(".log")
    checker_log = prefix.with_suffix(".check.log")
    trimmed = prefix.with_suffix(".trim.drat")
    result_path = prefix.with_suffix(".json")
    checker_seconds = seconds if checker_seconds is None else checker_seconds
    with cnf.open("w") as out:
        out.write(f"p cnf {formula['variables']} {len(formula['clauses'])}\n")
        for clause in formula["clauses"]:
            out.write(" ".join(map(str, clause)) + " 0\n")
    command = [cadical, "-t", str(seconds), str(cnf), str(proof)]
    started = time.monotonic()
    usage_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    with log.open("w") as out:
        process = subprocess.Popen(command, stdout=out, stderr=subprocess.STDOUT)
        forced_termination = False
        censor_reason = None
        while process.poll() is None:
            if time.monotonic() - started > seconds + 10:
                censor_reason = "outer wall time limit"
                break
            if proof.exists() and proof.stat().st_size > 500_000_000:
                censor_reason = "500 MB raw proof size limit"
                break
            try:
                process.wait(timeout=1)
            except subprocess.TimeoutExpired:
                pass
        if process.poll() is None:
            forced_termination = True
            process.terminate()
            try:
                returncode = process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                returncode = process.wait()
        else:
            returncode = process.returncode
    usage_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    elapsed = time.monotonic() - started
    content = log.read_text()
    status = "SAT" if returncode == 10 else "UNSAT" if returncode == 20 else "UNKNOWN"
    if status == "UNKNOWN" and censor_reason is None:
        censor_reason = "Native solver returned UNKNOWN; see solver log for its stopping condition."
    result = {key: formula[key] for key in ("weights", "score_divisor", "minimum_K", "effective_minimum_K", "variables", "legality_clauses", "symmetry", "symmetry_clauses", "distinct_only", "outdegrees")}
    result.update({"status": status, "clauses": len(formula["clauses"]),
                   "edge_variables": len(formula["edges"]), "command": command,
                   "returncode": returncode, "forced_termination": forced_termination,
                   "censor_reason": censor_reason,
                   "wall_seconds": elapsed,
                   "solver_cpu_seconds": usage_end.ru_utime + usage_end.ru_stime - usage_start.ru_utime - usage_start.ru_stime,
                   "cnf": cnf.name, "cnf_sha256": digest(cnf), "solver_log": log.name,
                   "solver_time_limit_seconds": seconds,
                   "checker_time_limit_seconds": checker_seconds,
                   "baseline": cyclic_baseline(weights)})
    result["baseline"]["scope"] = "Unrestricted full-template lower bound for these weights; may not obey the auxiliary outdegree restriction."
    if distinct_only:
        result["baseline"]["template"]["edges"] = [e for e in result["baseline"]["template"]["edges"] if len(set(e)) == 3]
        result["baseline"]["reception"] = inspect(result["baseline"]["template"])
    if status == "SAT":
        literals = {int(s) for line in content.splitlines() if line.startswith("v ") for s in line.split()[1:]}
        candidate = {"weights": weights, "edges": [list(e) for i, e in enumerate(formula["edges"], 1) if i in literals]}
        reception = inspect(candidate)
        assert reception["valid"] and reception["K"] >= minimum_k, reception
        if distinct_only:
            assert all(len(set(e)) == 3 for e in candidate["edges"])
        if outdegrees is not None:
            actual = [0] * len(weights)
            for a, b, c in candidate["edges"]:
                if a == b:
                    actual[a] += 1
                elif b == c:
                    actual[b] += 1
            assert actual == outdegrees, (actual, outdegrees)
        result.update({"template": candidate, "reception": reception})
    if status == "UNSAT":
        verify_command = [checker, str(cnf), str(proof), "-l", str(trimmed), "-C", "-t", str(checker_seconds)]
        checker_started = time.monotonic()
        checker_usage = resource.getrusage(resource.RUSAGE_CHILDREN)
        with checker_log.open("w") as out:
            try:
                checked = subprocess.run(verify_command, stdout=out, stderr=subprocess.STDOUT, timeout=checker_seconds + 10)
                checker_returncode = checked.returncode
            except subprocess.TimeoutExpired:
                checker_returncode = None
        checker_usage_end = resource.getrusage(resource.RUSAGE_CHILDREN)
        result.update({"proof_verified": checker_returncode == 0 and "s VERIFIED" in checker_log.read_text(),
                       "checker_returncode": checker_returncode, "checker_log": checker_log.name,
                       "checker_command": verify_command, "proof_sha256": digest(proof)})
        result["checker_wall_seconds"] = time.monotonic() - checker_started
        result["checker_time_limit_seconds"] = checker_seconds
        result["checker_cpu_seconds"] = checker_usage_end.ru_utime + checker_usage_end.ru_stime - checker_usage.ru_utime - checker_usage.ru_stime
        if not result["proof_verified"]:
            result["certificate_status"] = "UNCHECKED: proof checker failed or exceeded its time limit"
        compressed = prefix.with_suffix(".drat.gz")
        retained = trimmed if result["proof_verified"] and trimmed.exists() else proof
        result["retained_proof_sha256"] = digest(retained)
        result["retained_raw_proof_bytes"] = retained.stat().st_size
        with retained.open("rb") as src, gzip.GzipFile(filename=str(compressed), mode="wb", mtime=0) as dst:
            shutil.copyfileobj(src, dst)
        result["proof"] = compressed.name
        result["compressed_proof_bytes"] = compressed.stat().st_size
    if trimmed.exists():
        trimmed.unlink()
    if proof.exists():
        result["raw_proof_bytes"] = proof.stat().st_size
        # Completed proofs are preserved compressed. Partial DRAT is not a proof;
        # retain its size and censoring in the result, but avoid storing it.
        proof.unlink()
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    return result


def replay_certificate(result_path: Path, checker: str, seconds: int) -> dict:
    """Rebuild the CNF and verify the exact compressed proof being retained."""
    saved = json.loads(result_path.read_text())
    formula = build_formula(saved["weights"], saved["minimum_K"], saved.get("symmetry", False), saved.get("distinct_only", False), saved.get("outdegrees"))
    dimacs = f"p cnf {formula['variables']} {len(formula['clauses'])}\n" + "".join(
        " ".join(map(str, clause)) + " 0\n" for clause in formula["clauses"])
    assert hashlib.sha256(dimacs.encode()).hexdigest() == saved["cnf_sha256"]
    baseline = saved["baseline"]
    assert inspect(baseline["template"]) == baseline["reception"]
    if saved["status"] == "SAT":
        reception = inspect(saved["template"])
        assert reception == saved["reception"] and reception["valid"]
        assert reception["K"] >= saved["minimum_K"]
        return {"status": "SAT", "cnf_regenerated": True, "reception": reception}
    if saved["status"] != "UNSAT" or not saved.get("proof"):
        return {"status": saved["status"], "cnf_regenerated": True, "proof_verified": False}
    log = result_path.with_suffix(".recheck.log")
    with tempfile.TemporaryDirectory(prefix="weighted-template-proof-", dir="/private/tmp") as directory:
        proof = Path(directory) / "proof.drat"
        with gzip.open(result_path.parent / saved["proof"], "rb") as src, proof.open("wb") as out:
            shutil.copyfileobj(src, out)
        assert digest(proof) == saved.get("retained_proof_sha256", saved["proof_sha256"])
        start = time.monotonic()
        with log.open("w") as out:
            checked = subprocess.run([checker, str(result_path.parent / saved["cnf"]), str(proof), "-t", str(seconds)],
                                     stdout=out, stderr=subprocess.STDOUT, timeout=seconds + 10)
        verified = checked.returncode == 0 and "s VERIFIED" in log.read_text()
        assert verified
    result = {"status": "UNSAT", "cnf_regenerated": True, "retained_proof_verified": verified,
              "wall_seconds": time.monotonic() - start, "checker_log": log.name}
    result_path.with_suffix(".recheck.json").write_text(json.dumps(result, indent=2) + "\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--weights", help="comma-separated integer weights")
    parser.add_argument("--minimum-k", type=int, help="default: first K strictly above target")
    parser.add_argument("--prefix", type=Path)
    parser.add_argument("--recheck-result", type=Path)
    parser.add_argument("--seconds", type=int, default=120)
    parser.add_argument("--checker-seconds", type=int, help="optional separate proof-checking limit")
    parser.add_argument("--cadical", default=shutil.which("cadical"))
    parser.add_argument("--checker", default=shutil.which("drat-trim"))
    parser.add_argument("--symmetry", action="store_true", help="lex leaders for equal-weight label transpositions")
    parser.add_argument("--distinct-only", action="store_true", help="restrict to ordinary triples for a distinct-edge auxiliary bound")
    parser.add_argument("--outdegrees", help="comma-separated exact arc outdegrees for an auxiliary structural branch")
    args = parser.parse_args()
    if args.recheck_result:
        print(json.dumps(replay_certificate(args.recheck_result, args.checker, args.seconds), indent=2))
        return
    if args.weights is None or args.prefix is None:
        parser.error("--weights and --prefix are required unless --recheck-result is given")
    weights = list(map(int, args.weights.split(",")))
    minimum_k = args.minimum_k if args.minimum_k is not None else 5 * sum(weights) ** 3 // 9 + 1
    outdegrees = list(map(int, args.outdegrees.split(","))) if args.outdegrees is not None else None
    result = solve(weights, minimum_k, args.prefix, args.seconds, args.cadical, args.checker, args.symmetry, args.distinct_only, outdegrees, args.checker_seconds)
    print(json.dumps({k: v for k, v in result.items() if k not in ("template", "baseline")}, indent=2))


if __name__ == "__main__":
    main()
