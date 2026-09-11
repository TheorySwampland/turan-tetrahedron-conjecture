"""Independent signed-counter, full-vertex, and ordinary-pair audit."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib
import itertools
import json
from pathlib import Path
import random
import resource
import subprocess
import tempfile
import time

from eleven_label_review import auxiliary_extension, direct_legal, direct_score, direct_template, expected_lex, run_native


def inventory_audit(path: Path) -> dict:
    inventory = json.loads(path.read_text())
    directory = path.parent
    prior_path = directory / inventory["profile_source"]
    assert hashlib.sha256(prior_path.read_bytes()).hexdigest() == inventory["profile_source_sha256"]
    prior = json.loads(prior_path.read_text())
    unresolved = {case["profile"]["id"]: case["profile"] for case in prior["case"] if case["status"] == "UNKNOWN"}
    assert len(unresolved) == 24
    assert {case["profile_id"] for case in inventory["unresolved_profile"]} == set(unresolved)
    for name, expected in inventory["source_sha256"].items():
        assert hashlib.sha256((directory / name).read_bytes()).hexdigest() == expected
    research_cpu = calibration_cpu = 0
    by_profile = {}
    for kind in ("research_run", "calibration"):
        for item in inventory[kind]:
            result_path = directory / item["result"]
            raw = result_path.read_bytes()
            assert hashlib.sha256(raw).hexdigest() == item["result_sha256"]
            result = json.loads(raw)
            for field in ("status", "cnf_sha256", "variables", "clauses", "source_sha256"):
                assert result[field] == item[field]
            assert abs(result["solver"]["cpu_seconds"] - item["solver_cpu_seconds"]) < 1e-9
            native = item["solver_cpu_seconds"] + item["checker_cpu_seconds"]
            if kind == "research_run":
                assert item["status"] == "UNKNOWN"
                profile = unresolved[item["profile_id"]]
                assert result["degrees"] == profile["outdegrees"]
                assert result["extra_deletions"] == profile["extra_missing_triples"]
                assert result["minimum_K"] == profile["K"]
                assert result["minimum_distinct_edges"] == profile["T"]
                assert result["minimum_distinct_edges"] >= 0
                assert result["ordinary_previous_bound"] == 75 and result["full_previous_bound"] == 184
                assert result["ordinary_pair_bound"] in (None, 54)
                by_profile.setdefault(item["profile_id"], set()).add(item["result"])
                research_cpu += native
            else:
                calibration_cpu += native
    for row in inventory["unresolved_profile"]:
        profile = unresolved[row["profile_id"]]
        for name in ("A", "T", "W", "outdegrees", "extra_missing_triples"):
            assert row[name] == profile[name]
        assert row["current_status"] == "UNKNOWN"
        assert set(row["new_result"]) == by_profile.get(row["profile_id"], set())
    assert len(inventory["research_run"]) == inventory["research_run_count"] == 6
    assert len(inventory["calibration"]) == 5 and len(by_profile) == inventory["research_profile_count"] == 5
    assert abs(research_cpu - inventory["research_solver_cpu_seconds"]) < 1e-8
    assert abs(calibration_cpu - inventory["calibration_native_cpu_seconds"]) < 1e-8
    assert inventory["new_verified_profile_exclusion_count"] == 0
    assert inventory["current_full_W11_upper_bound"] == 246
    return {"status": "passed", "inventory_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "research_run_count": 6, "research_profile_count": 5, "calibration_count": 5,
            "unresolved_profile_count": 24, "research_native_cpu_seconds": research_cpu,
            "calibration_native_cpu_seconds": calibration_cpu}


def retained_result_audit(paths: list[Path], native_budget: float,
                          encoder_module: str = "eleven_label_restriction") -> dict:
    assert encoder_module in ("eleven_label_restriction", "eleven_label_exact_defect")
    build_formula = importlib.import_module(encoder_module).build_formula

    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    source_directory = Path(__file__).parent
    completed = []
    with tempfile.TemporaryDirectory(prefix="eleven-label-restriction-proof-review-") as temporary:
        for path in paths:
            manifest = json.loads(path.read_text())
            assert manifest["source_sha256"] == hashlib.sha256((source_directory / (encoder_module + ".py")).read_bytes()).hexdigest()
            for name, digest in manifest["dependency_sha256"].items():
                assert digest == hashlib.sha256((source_directory / name).read_bytes()).hexdigest()
            formula = build_formula(manifest["degrees"], manifest["extra_deletions"], manifest["ordinary_previous_bound"],
                                    manifest["full_previous_bound"], symmetry=manifest["symmetry"],
                                    ordinary_pair_bound=manifest["ordinary_pair_bound"], pair_selection=manifest["pair_selection"])
            regenerated = f"p cnf {formula['variables']} {len(formula['clauses'])}\n"
            regenerated += "".join(" ".join(map(str, clause)) + " 0\n" for clause in formula["clauses"])
            cnf_path = path.parent / manifest["cnf"]
            actual_cnf = cnf_path.read_bytes()
            assert actual_cnf == regenerated.encode()
            assert hashlib.sha256(actual_cnf).hexdigest() == manifest["cnf_sha256"]
            assert len(formula["clauses"]) == manifest["clauses"]
            for name in ("minimum_K", "minimum_distinct_edges", "star_count", "variables"):
                assert formula[name] == manifest[name]
            review = {"manifest": str(path), "solver_status": manifest["status"],
                      "formula_regeneration": "passed", "cnf_sha256": manifest["cnf_sha256"],
                      "proof_replay": None, "witness_review": None}
            if manifest["status"] == "SAT":
                n = len(manifest["degrees"])
                template = manifest["template"]
                assert template["weights"] == [1] * n
                raw_edges = template["edges"]
                assert all(len(edge) == 3 and edge == sorted(edge) and edge[0] != edge[2]
                           and all(type(v) is int and 0 <= v < n for v in edge) for edge in raw_edges)
                edges = {tuple(edge) for edge in raw_edges}
                assert len(edges) == len(raw_edges) and direct_legal(n, edges)
                selected = set()
                for a, b, c in edges:
                    if a == b:
                        selected.add((a, c))
                    elif b == c:
                        selected.add((b, a))
                assert [sum(a == row for a, b in selected) for row in range(n)] == manifest["degrees"]
                saturated = direct_template(n, selected)
                assert edges <= saturated and len(saturated - edges) <= manifest["extra_deletions"]
                score = direct_score(n, edges)
                assert score == manifest["reception"]["K"] and score >= manifest["minimum_K"]
                if encoder_module == "eleven_label_exact_defect":
                    assert len(saturated - edges) == manifest["extra_deletions"] and score == manifest["minimum_K"]
                review["witness_review"] = {"status": "passed", "K": score}
            elif manifest["status"] == "UNSAT":
                assert manifest["proof_verified"]
                proof = gzip.decompress((path.parent / manifest["proof"]).read_bytes())
                assert hashlib.sha256(proof).hexdigest() == manifest["retained_proof_sha256"]
                proof_path = Path(temporary) / "retained.drat"
                proof_path.write_bytes(proof)
                usage = resource.getrusage(resource.RUSAGE_CHILDREN)
                spent = usage.ru_utime + usage.ru_stime - native_start.ru_utime - native_start.ru_stime
                seconds = min(10, int(native_budget - spent))
                assert seconds >= 1, "independent replay budget exhausted"
                checked = subprocess.run(["drat-trim", str(cnf_path), str(proof_path), "-t", str(seconds)],
                                         capture_output=True, text=True, timeout=seconds + 3)
                after = resource.getrusage(resource.RUSAGE_CHILDREN)
                assert checked.returncode == 0 and "s VERIFIED" in checked.stdout, (path, checked.returncode, checked.stdout)
                review["proof_replay"] = {"status": "verified", "retained_proof_sha256": manifest["retained_proof_sha256"],
                                          "checker_output": checked.stdout,
                                          "native_cpu_seconds": after.ru_utime + after.ru_stime - usage.ru_utime - usage.ru_stime}
            else:
                assert manifest["status"] == "UNKNOWN"
            completed.append(review)
            print(f"reviewed {path.name}: {manifest['status']}", flush=True)
    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"status": "passed", "result": completed, "wall_seconds": time.monotonic() - started,
            "python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
            "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime,
            "native_cpu_budget": native_budget}


def negative_row_audit() -> dict:
    from eleven_label_restriction import build_formula
    from eleven_label_vertex import build_formula as base_formula

    started = time.monotonic()
    usage_start = resource.getrusage(resource.RUSAGE_SELF)
    selected = {(0, 1), (1, 2), (2, 3), (3, 0)}
    degrees = (1, 1, 1, 1, 0)
    triples = list(itertools.combinations(range(5), 3))
    cached = {}
    count = rejected = 0
    for mask in range(1 << len(triples)):
        extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
        limit = min(6, len(extra))
        for symmetry in (False, True):
            key = (limit, symmetry)
            if key not in cached:
                formula = build_formula(list(degrees), limit, 3, 11, symmetry=symmetry)
                start = len(base_formula(list(degrees), limit, 3, symmetry=symmetry)["clauses"])
                cached[key] = (formula, formula["clauses"][start:])
            formula, clauses = cached[key]
            fixed = {i + 1: arc in selected for i, arc in enumerate(formula["arcs"])}
            fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
            expected = True
            for v in range(5):
                lhs = sum(2 * degrees[u] - 3 for u in range(5) if (u, v) in selected)
                lhs += 2 * sum(v in triple for triple in extra)
                rhs = 12 - (24 - 2 * limit) + 11 + degrees[v]
                expected = expected and lhs <= rhs
            assert auxiliary_extension(clauses, fixed) == expected
            count += 1
            rejected += not expected
    assert rejected > 0
    usage_end = resource.getrusage(resource.RUSAGE_SELF)
    return {"status": "passed", "isolated_full_vertex_cases": count, "rejected_assignments": rejected,
            "wall_seconds": time.monotonic() - started,
            "python_cpu_seconds": usage_end.ru_utime + usage_end.ru_stime - usage_start.ru_utime - usage_start.ru_stime}


def main() -> None:
    from eleven_label_restriction import build_formula, selected_pairs, weighted_atmost
    from eleven_label_vertex import build_formula as base_formula

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("eleven-label-restriction-review-result.json"))
    parser.add_argument("--negative-row-only", action="store_true")
    parser.add_argument("--result", type=Path, action="append", default=[])
    parser.add_argument("--replay-native-budget", type=float, default=14)
    parser.add_argument("--inventory", type=Path)
    args = parser.parse_args()
    if args.inventory is not None:
        result = json.loads(args.output.read_text())
        result["inventory_review"] = inventory_audit(args.inventory)
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result["inventory_review"], indent=2))
        return
    if args.result:
        result = json.loads(args.output.read_text())
        source = Path(__file__).with_name("eleven_label_restriction.py")
        assert result["encoder_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        result.setdefault("retained_result_review", []).append(retained_result_audit(args.result, args.replay_native_budget))
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        return
    if args.negative_row_only:
        result = json.loads(args.output.read_text())
        source = Path(__file__).with_name("eleven_label_restriction.py")
        assert result["encoder_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
        result["negative_row_review"] = negative_row_audit()
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result["negative_row_review"], indent=2))
        return
    started = time.monotonic()
    self_start = resource.getrusage(resource.RUSAGE_SELF)
    native_start = resource.getrusage(resource.RUSAGE_CHILDREN)
    counter_cases = 0
    patterns = [[(i + 1, coefficient) for i, coefficient in enumerate(coefficients)]
                for size in range(4) for coefficients in itertools.product((-3, -1, 0, 1, 3), repeat=size)]
    patterns.extend([[(1, 9), (2, 2), (-1, -1), (3, -3)],
                     [(1, 3), (1, -2), (-1, 4), (2, -1)],
                     [(-1, -3), (-2, 7), (3, -1), (3, 2)],
                     [(1, 5), (2, 7), (3, 9)]])
    for terms in patterns:
        size = max((abs(literal) for literal, _ in terms), default=0)
        lower = sum(min(0, coefficient) for _, coefficient in terms)
        upper = sum(max(0, coefficient) for _, coefficient in terms)
        for bound in range(lower - 1, upper + 2):
            clauses, _, metadata = weighted_atmost(terms, bound, size)
            assert metadata["normalized_bound"] == bound - sum(min(0, c) for _, c in terms)
            for mask in range(1 << size):
                fixed = {i + 1: bool(mask & (1 << i)) for i in range(size)}
                expected = sum(coefficient for literal, coefficient in terms
                               if fixed[abs(literal)] == (literal > 0)) <= bound
                assert auxiliary_extension(clauses, fixed) == expected, (terms, bound, mask)
                counter_cases += 1

    ordinary_previous = {1: 0, 2: 0, 3: 0, 4: 1, 5: 3, 6: 7}
    full_previous = {1: 0, 2: 0, 3: 1, 4: 5, 5: 11, 6: 22}
    ordinary_pair = {1: 0, 2: 0, 3: 0, 4: 0, 5: 1, 6: 3}
    cached = {}
    prefix_checks = 0

    def formula_for(degrees: tuple[int, ...], limit: int, symmetry: bool, mode: str | None) -> dict:
        nonlocal prefix_checks
        key = (degrees, limit, symmetry, mode)
        if key not in cached:
            n = len(degrees)
            formula = build_formula(list(degrees), limit, ordinary_previous[n], full_previous[n], symmetry=symmetry,
                                    ordinary_pair_bound=ordinary_pair[n] if mode else None, pair_selection=mode or "all")
            base = base_formula(list(degrees), limit, ordinary_previous[n], symmetry=symmetry)
            assert formula["clauses"][:len(base["clauses"])] == base["clauses"]
            assert formula["variables"] >= base["variables"]
            assert len(formula["clauses"]) == len(base["clauses"]) + formula["full_vertex_clauses"] + formula["pair_clauses"]
            formula["review_base_clause_count"] = len(base["clauses"])
            if mode:
                pairs = [tuple(row["pair"]) for row in formula["pair_rows"]]
                assert pairs == selected_pairs(list(degrees), mode)
                all_pairs = list(itertools.combinations(range(n), 2))
                assert set(pairs) <= set(all_pairs)
                if mode == "all":
                    assert pairs == all_pairs
                else:
                    kinds = [tuple(sorted((degrees[a], degrees[b]))) for a, b in pairs]
                    assert len(kinds) == len(set(kinds))
                    assert set(kinds) == {tuple(sorted((degrees[a], degrees[b]))) for a, b in all_pairs}
            cached[key] = formula
            prefix_checks += 1
        return cached[key]

    fixed_cases = 0
    for n in range(1, 5):
        pairs = list(itertools.combinations(range(n), 2))
        triples = list(itertools.combinations(range(n), 3))
        for states in itertools.product(range(3), repeat=len(pairs)):
            selected = {(a, b) if state == 1 else (b, a)
                        for (a, b), state in zip(pairs, states) if state}
            degrees = tuple(sum(a == row for a, b in selected) for row in range(n))
            saturated = direct_template(n, selected)
            for mask in range(1 << len(triples)):
                extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                for symmetry in (False, True):
                    formula = formula_for(degrees, len(extra), symmetry, None)
                    arcs = formula["arcs"]
                    fixed = {i + 1: arc in selected for i, arc in enumerate(arcs)}
                    fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
                    expected = direct_legal(n, saturated - extra) and (not symmetry or expected_lex(arcs, degrees, selected))
                    assert auxiliary_extension(formula["clauses"], fixed) == expected
                    fixed_cases += 1

    isolated_full_cases = 0
    isolated_full_rejections = 0
    patterns = [set(), {(0, 1), (1, 2), (2, 0)}, {(i, (i + 1) % 5) for i in range(5)},
                {(0, 1), (0, 2), (0, 3)}, {(0, 1), (0, 2), (1, 3), (1, 4)}]
    triples = list(itertools.combinations(range(5), 3))
    for selected in patterns:
        degrees = tuple(sum(a == row for a, b in selected) for row in range(5))
        stars = sum(d * (d - 1) // 2 for d in degrees)
        for mask in range(1 << len(triples)):
            extra = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
            limit = min(6, len(extra))
            for symmetry in (False, True):
                formula = formula_for(degrees, limit, symmetry, None)
                fixed = {i + 1: arc in selected for i, arc in enumerate(formula["arcs"])}
                fixed.update({variable: triple in extra for triple, variable in formula["deleted_id"].items()})
                start = formula["review_base_clause_count"]
                clauses = formula["clauses"][start:start + formula["full_vertex_clauses"]]
                target_w = sum(degrees) + 2 * (10 - stars - limit)
                expected = True
                for v in range(5):
                    bound = 12 - target_w + 11 + degrees[v] - degrees[v] * (degrees[v] - 1)
                    actual_sum = sum(2 * degrees[u] - 3 for u in range(5) if (u, v) in selected)
                    actual_sum += 2 * sum(v in triple for triple in extra)
                    expected = expected and actual_sum <= bound
                assert auxiliary_extension(clauses, fixed) == expected
                isolated_full_cases += 1
                isolated_full_rejections += not expected

    isolated_pair_cases = 0
    isolated_pair_rejections = 0
    generator = random.Random(20260911)
    for degrees in ((0,) * 6, (1,) * 6, (0, 1, 2, 3, 4, 5)):
        triples = list(itertools.combinations(range(6), 3))
        masks = {0, (1 << len(triples)) - 1}
        masks.update(1 << i for i in range(len(triples)))
        masks.update(generator.randrange(1 << len(triples)) for _ in range(240))
        for limit in (0, 2, 6):
            for mode in ("all", "degree-representative"):
                formula = formula_for(degrees, limit, True, mode)
                start = formula["review_base_clause_count"] + formula["full_vertex_clauses"]
                clauses = formula["clauses"][start:]
                target_t = 20 - sum(d * (d - 1) // 2 for d in degrees) - limit
                for mask in sorted(masks):
                    absent = {triple for i, triple in enumerate(triples) if mask & (1 << i)}
                    fixed = {variable: triple in absent for triple, variable in formula["absent_id"].items()}
                    expected = True
                    for row in formula["pair_rows"]:
                        a, b = row["pair"]
                        meeting = {t for t in triples if a in t or b in t}
                        assert len(meeting) == 16
                        expected = expected and len(meeting & absent) <= 16 - target_t + 3
                    assert auxiliary_extension(clauses, fixed) == expected
                    isolated_pair_cases += 1
                    isolated_pair_rejections += not expected

    expected_cases = json.loads(Path(__file__).with_name("eleven-label-defect-review-result.json").read_text())["native_cases"]
    native_cases = []
    with tempfile.TemporaryDirectory(prefix="eleven-label-restriction-review-") as temporary:
        directory = Path(temporary)
        for case in expected_cases:
            degrees = tuple(case["degrees"])
            for mode in (None, "all", "degree-representative"):
                actual = run_native(formula_for(degrees, case["limit"], case["symmetry"], mode), directory, "cadical")
                assert actual == (case["status"] == "SAT"), (case, mode)
                native_cases.append({**case, "pair_selection": mode})
    self_end = resource.getrusage(resource.RUSAGE_SELF)
    native_end = resource.getrusage(resource.RUSAGE_CHILDREN)
    source = Path(__file__).with_name("eleven_label_restriction.py")
    result = {"status": "passed", "encoder_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
              "signed_counter_cases": counter_cases, "preserved_base_prefix_checks": prefix_checks,
              "fixed_assignment_cases": fixed_cases, "isolated_full_vertex_cases": isolated_full_cases,
              "isolated_full_vertex_rejections": isolated_full_rejections,
              "isolated_pair_cases": isolated_pair_cases, "isolated_pair_rejections": isolated_pair_rejections,
              "native_case_count": len(native_cases), "native_cases": native_cases,
              "wall_seconds": time.monotonic() - started,
              "review_python_cpu_seconds": self_end.ru_utime + self_end.ru_stime - self_start.ru_utime - self_start.ru_stime,
              "native_cpu_seconds": native_end.ru_utime + native_end.ru_stime - native_start.ru_utime - native_start.ru_stime}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "native_cases"}, indent=2))


if __name__ == "__main__":
    main()
