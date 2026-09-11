"""Independent audit of ordinary vertex-deletion cuts and repeated-literal counters."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
from pathlib import Path
import resource
import subprocess
import tempfile
import time

from eleven_label_review import auxiliary_extension, direct_legal, direct_template, expected_lex, run_native


def certificate_audit(campaign_path: Path, native_budget: float) -> dict:
    from eleven_label_vertex import build_formula

    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    campaign = json.loads(campaign_path.read_text())
    cases = [case for case in campaign["case"] if case["status"] == "UNSAT"]
    completed = []
    source_directory = Path(__file__).parent
    source_hashes = {
        "source_sha256": hashlib.sha256((source_directory / "eleven_label_vertex.py").read_bytes()).hexdigest(),
        "defect_source_sha256": hashlib.sha256((source_directory / "eleven_label_defect.py").read_bytes()).hexdigest(),
        "orientation_source_sha256": hashlib.sha256((source_directory / "eleven_label_solver.py").read_bytes()).hexdigest(),
    }
    with tempfile.TemporaryDirectory(prefix="eleven-label-vertex-proof-review-") as temporary:
        proof_path = Path(temporary) / "retained.drat"
        for case in cases:
            native_now = resource.getrusage(resource.RUSAGE_CHILDREN)
            spent = native_now.ru_utime + native_now.ru_stime - native_start.ru_utime - native_start.ru_stime
            remaining_seconds = int(native_budget - spent)
            if remaining_seconds < 1:
                break
            checker_seconds = min(10, remaining_seconds)
            path = Path(case["result"])
            manifest = json.loads(path.read_text())
            profile = case["profile"]
            assert manifest["status"] == "UNSAT" and manifest["proof_verified"]
            assert manifest["degrees"] == profile["outdegrees"]
            assert manifest["extra_deletions"] == profile["extra_missing_triples"]
            assert manifest["minimum_distinct_edges"] == profile["T"]
            assert manifest["minimum_K"] == profile["K"]
            assert manifest["ordinary_previous_bound"] == 75
            for key, actual in source_hashes.items():
                assert manifest[key] == actual, (path, key)
            formula = build_formula(manifest["degrees"], manifest["extra_deletions"],
                                    manifest["ordinary_previous_bound"], symmetry=manifest["symmetry"])
            regenerated = f"p cnf {formula['variables']} {len(formula['clauses'])}\n"
            regenerated += "".join(" ".join(map(str, clause)) + " 0\n" for clause in formula["clauses"])
            cnf_path = path.parent / manifest["cnf"]
            actual_cnf = cnf_path.read_bytes()
            assert actual_cnf == regenerated.encode()
            assert hashlib.sha256(actual_cnf).hexdigest() == manifest["cnf_sha256"]
            proof = gzip.decompress((path.parent / manifest["proof"]).read_bytes())
            assert hashlib.sha256(proof).hexdigest() == manifest["retained_proof_sha256"]
            proof_path.write_bytes(proof)
            usage = resource.getrusage(resource.RUSAGE_CHILDREN)
            checked = subprocess.run(["drat-trim", str(cnf_path), str(proof_path), "-t", str(checker_seconds)],
                                     capture_output=True, text=True, timeout=checker_seconds + 3)
            after = resource.getrusage(resource.RUSAGE_CHILDREN)
            assert checked.returncode == 0 and "s VERIFIED" in checked.stdout, (path, checked.returncode, checked.stdout, checked.stderr)
            completed.append({"profile_id": profile["id"], "manifest": str(path), "status": "verified",
                              "cnf_sha256": manifest["cnf_sha256"],
                              "retained_proof_sha256": manifest["retained_proof_sha256"],
                              "native_cpu_seconds": after.ru_utime + after.ru_stime - usage.ru_utime - usage.ru_stime,
                              "checker_output": checked.stdout})
            print(f"verified {profile['id']}", flush=True)
    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"status": "passed" if len(completed) == len(cases) else "budget_incomplete",
            "campaign": str(campaign_path), "source_hashes": source_hashes,
            "expected_certificate_count": len(cases), "verified_certificate_count": len(completed),
            "verified_certificates": completed,
            "unreplayed_profiles": [case["profile"]["id"] for case in cases[len(completed):]],
            "native_cpu_budget": native_budget, "wall_seconds": time.monotonic() - started,
            "python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
            "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime}


def isolated_cut_audit() -> dict:
    from eleven_label_vertex import build_formula

    started = time.monotonic()
    usage_start = resource.getrusage(resource.RUSAGE_SELF)
    patterns = [set(), {(0, 1), (0, 2)}, {(0, 1), (0, 2), (0, 3)},
                {(0, 1), (0, 2), (0, 3), (0, 4)},
                {(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (1, 4)}]
    triples = list(itertools.combinations(range(5), 3))
    count = 0
    rejected = 0
    cached = {}
    for selected in patterns:
        degrees = tuple(sum(a == row for a, b in selected) for row in range(5))
        stars = sum(d * (d - 1) // 2 for d in degrees)
        for mask in range(1 << len(triples)):
            extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
            for limit in sorted({min(6, len(extra)), min(6, max(0, len(extra) - 1))}):
                for symmetry in (False, True):
                    key = (degrees, limit, symmetry)
                    if key not in cached:
                        cached[key] = build_formula(list(degrees), limit, 3, symmetry=symmetry)
                    formula = cached[key]
                    arcs = [tuple(arc) for arc in formula["arcs"]]
                    fixed = {i + 1: arc in selected for i, arc in enumerate(arcs)}
                    fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
                    clauses = formula["clauses"][-formula["vertex_clauses"]:] if formula["vertex_clauses"] else []
                    expected = True
                    expected_caps = []
                    for v in range(5):
                        cap = 6 - (10 - stars - limit) + 3 - degrees[v] * (degrees[v] - 1) // 2
                        expected_caps.append(cap)
                        incoming = sum(degrees[u] - 1 for u in range(5) if (u, v) in selected)
                        extra_incident = sum(v in triple for triple in extra)
                        expected = expected and incoming + extra_incident <= cap
                    assert formula["vertex_weighted_caps"] == expected_caps
                    actual = auxiliary_extension(clauses, fixed)
                    assert actual == expected, (degrees, selected, extra, limit, symmetry)
                    count += 1
                    rejected += not actual
    usage_end = resource.getrusage(resource.RUSAGE_SELF)
    return {"status": "passed", "isolated_vertex_clause_cases": count, "rejected_assignments": rejected,
            "wall_seconds": time.monotonic() - started,
            "python_cpu_seconds": usage_end.ru_utime + usage_end.ru_stime - usage_start.ru_utime - usage_start.ru_stime}


def main() -> None:
    from eleven_label_vertex import atmost, build_formula

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("eleven-label-vertex-review-result.json"))
    parser.add_argument("--cuts-only", action="store_true")
    parser.add_argument("--certificate-campaign", type=Path)
    parser.add_argument("--certificate-cpu-budget", type=float, default=20)
    args = parser.parse_args()
    if args.certificate_campaign is not None:
        result = json.loads(args.output.read_text())
        result["certificate_review"] = certificate_audit(args.certificate_campaign, args.certificate_cpu_budget)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps({k: v for k, v in result["certificate_review"].items() if k != "verified_certificates"}, indent=2))
        return
    if args.cuts_only:
        result = json.loads(args.output.read_text())
        source = Path(__file__).with_name("eleven_label_vertex.py")
        assert result["encoder_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        result["isolated_cut_review"] = isolated_cut_audit()
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result["isolated_cut_review"], indent=2))
        return
    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    weighted_cases = 0
    patterns = [weights for size in range(4) for weights in itertools.product(range(4), repeat=size)]
    patterns.extend([(0, 1, 4, 6), (2, 2, 3, 5)])
    for weights in patterns:
        literals = [i + 1 for i, weight in enumerate(weights) for _ in range(weight)]
        for bound in range(-1, sum(weights) + 2):
            clauses, variables = atmost(literals, bound, len(weights))
            assert variables >= len(weights)
            for mask in range(1 << len(weights)):
                fixed = {i + 1: bool(mask & (1 << i)) for i in range(len(weights))}
                actual = auxiliary_extension(clauses, fixed)
                expected = sum(weight for i, weight in enumerate(weights) if fixed[i + 1]) <= bound
                assert actual == expected, (weights, bound, mask)
                weighted_cases += 1

    fixed_cases = 0
    direct_cut_checks = 0
    cached = {}
    previous = {1: 0, 2: 0, 3: 0, 4: 1, 5: 3}

    def formula_for(degrees: tuple[int, ...], limit: int, symmetry: bool) -> dict:
        key = (degrees, limit, symmetry)
        if key not in cached:
            cached[key] = build_formula(list(degrees), limit, previous[len(degrees)], symmetry=symmetry)
        return cached[key]

    for m in range(1, 5):
        pairs = list(itertools.combinations(range(m), 2))
        triples = list(itertools.combinations(range(m), 3))
        for states in itertools.product(range(3), repeat=len(pairs)):
            selected = {(a, b) if state == 1 else (b, a)
                        for (a, b), state in zip(pairs, states) if state}
            degrees = tuple(sum(a == row for a, b in selected) for row in range(m))
            saturated = direct_template(m, selected)
            for mask in range(1 << len(triples)):
                extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                limit = len(extra)
                legal = direct_legal(m, saturated - extra)
                for symmetry in (False, True):
                    formula = formula_for(degrees, limit, symmetry)
                    arcs = [tuple(arc) for arc in formula["arcs"]]
                    fixed = {i + 1: arc in selected for i, arc in enumerate(arcs)}
                    fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
                    expected = legal and (not symmetry or expected_lex(arcs, degrees, selected))
                    actual = auxiliary_extension(formula["clauses"], fixed)
                    assert actual == expected, (degrees, selected, extra, symmetry)
                    fixed_cases += 1
                    if legal:
                        target = len(triples) - sum(d * (d - 1) // 2 for d in degrees) - limit
                        for v in range(m):
                            lhs = degrees[v] * (degrees[v] - 1) // 2
                            lhs += sum(degrees[u] - 1 for u in range(m) if (u, v) in selected)
                            lhs += sum(v in triple for triple in extra)
                            rhs = (m - 1) * (m - 2) // 2 - target + previous[m]
                            assert lhs <= rhs, (degrees, selected, extra, v, lhs, rhs)
                            direct_cut_checks += 1

    base_manifest = json.loads(Path(__file__).with_name("eleven-label-defect-review-result.json").read_text())
    native_cases = []
    with tempfile.TemporaryDirectory(prefix="eleven-label-vertex-review-") as temporary:
        directory = Path(temporary)
        for case in base_manifest["native_cases"]:
            degrees = tuple(case["degrees"])
            formula = formula_for(degrees, case["limit"], case["symmetry"])
            actual = run_native(formula, directory, "cadical")
            assert actual == (case["status"] == "SAT"), case
            native_cases.append({**case, "ordinary_previous_bound": previous[len(degrees)]})
    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    source = Path(__file__).with_name("eleven_label_vertex.py")
    result = {"status": "passed", "encoder_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "weighted_counter_cases": weighted_cases, "fixed_assignment_cases": fixed_cases,
              "direct_vertex_cut_checks": direct_cut_checks, "native_case_count": len(native_cases),
              "native_cases": native_cases, "wall_seconds": time.monotonic() - started,
              "review_python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
              "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "native_cases"}, indent=2))


if __name__ == "__main__":
    main()
