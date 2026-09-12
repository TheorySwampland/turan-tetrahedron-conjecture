"""Independent exact replay of six saved fixtures; no optimization rerun."""

import resource
resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
import time
START_WALL = time.monotonic()
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
from itertools import combinations_with_replacement as multisets
import json
from math import comb
from pathlib import Path
import sys
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failure": [], "record": []}
MACRO = [0, 0, 0, 1, 1, 1, 2, 2]
ADDED = {(0, 1, 6), (0, 3, 4)}
COUNTS = {"formula_rows": 0, "literal_grouped_clauses": 0,
          "convex_certificates": 0, "single_insertion_leaves": 0,
          "positive_support_leaves": 0}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def literal_clauses(old, added, n):
    result = set()
    for quad in multisets(range(n), 4):
        faces = frozenset(quad[:i]+quad[i+1:] for i in range(4))
        if faces <= old | added:
            assert faces & old
            result.add(frozenset(faces & old))
    return result


def check_formula(row):
    weights = row["weights"]
    assert row["macro"] == MACRO and len(weights) == 8
    assert {tuple(e) for e in row["added"]} == ADDED
    x, y, alpha, u, v, beta, z, gamma = weights
    old = R.baseline(MACRO)
    assert row["baseline"] == R.score(old, weights)
    assert row["certificate"]["weights"] == weights
    edges = R.receive(row["certificate"], row["reception"])
    deleted = {tuple(e) for e in row["deleted"]}
    assert deleted <= old and edges == (old | ADDED)-deleted
    clauses = literal_clauses(old, ADDED, 8)
    saved = {frozenset(tuple(e) for e in clause) for clause in row["clause"]}
    assert saved == clauses and len(clauses) == 7
    assert all(clause & deleted for clause in clauses)
    # Independent lower bound: four ways to satisfy the three coupled clauses,
    # plus independent minima for residual successor and reciprocal clauses.
    L, V, T = y*min(x, z), x*z, u*v*z
    h, m, k = u+v, min(u, v), min(x*y, x*z, y*z)
    ell = min(u*v, x*u, x*v)
    choices = [T+h*L, u*V+v*L, v*V+u*L, h*V]
    M = min(choices)
    assert M == h*k+min(T, max(V-L, 0)*m)
    assert row["core_cost_candidates"] == [6*c for c in choices]
    branch = row["chosen_core_branch"]
    assert branch in range(4) and choices[branch] == M
    assert [row[key] for key in ("q", "V", "k", "ell", "core_loss")] == [L, V, k, ell, 6*M]
    gain = 6*x*y*z+6*x*u*v
    loss = 6*beta*k+6*gamma*ell+3*z*z*min(x, y)+3*x*x*m+6*M
    assert gain == sum(R.mass(e, weights) for e in ADDED)
    assert loss == sum(R.mass(e, weights) for e in deleted)
    assert [row[key] for key in ("gain", "loss", "delta_K")] == [gain, loss, gain-loss]
    assert row["reception"]["K"]-row["baseline"]["K"] == gain-loss
    COUNTS["formula_rows"] += 1
    COUNTS["literal_grouped_clauses"] += len(clauses)
    return edges


def totals(weights):
    return [sum(w for w, group in zip(weights, MACRO) if group == g) for g in range(3)]


def single_leaf(row, weights, macro, inserted):
    assert row["certificate"]["weights"] == weights and len(weights) <= 6
    old = R.baseline(macro)
    edges = R.receive(row["certificate"], row["reception"])
    assert inserted in edges and edges <= old | {inserted}
    clauses = literal_clauses(old, {inserted}, len(weights))
    saved = {frozenset(tuple(e) for e in c) for c in row["clause"]}
    assert clauses == saved
    seen, lower = set(), 0
    for clause in clauses:
        assert not seen & clause
        seen |= clause
        lower += min(R.mass(e, weights) for e in clause)
    deleted = old-edges
    assert lower == sum(R.mass(e, weights) for e in deleted)
    assert row["reception"]["margin_9K_minus_5Q3"] <= 0
    COUNTS["single_insertion_leaves"] += 1


def convex(row):
    weights = row["weights"]
    x, y, alpha, u, v, beta, z, gamma = weights
    Y, U = y+alpha, u+beta
    assert Y > 0 and U > 0
    cc = row["convex_certificate"]
    intermediate = cc["intermediate_y_full"]
    leaves, reduced = cc["leaf"], cc["reduced_leaf"]
    assert len(leaves) == len(reduced) == 3
    expected = [[x, 0, Y, u, v, beta, z, gamma],
                [x, Y, 0, 0, v, U, z, gamma],
                [x, Y, 0, U, v, 0, z, gamma]]
    assert intermediate["weights"] == [x, Y, 0, u, v, beta, z, gamma]
    assert [leaf["weights"] for leaf in leaves] == expected
    for point in [intermediate]+leaves:
        assert totals(point["weights"]) == totals(weights)
        check_formula(point)
    K = lambda point: point["reception"]["K"]
    coeff = [F(alpha, Y), F(y*beta, Y*U), F(y*u, Y*U)]
    assert [F(c) for c in cc["coefficients"]] == coeff
    assert sum(coeff) == 1 and min(coeff) >= 0
    assert K(row) <= F(alpha, Y)*K(leaves[0])+F(y, Y)*K(intermediate)
    assert K(intermediate) <= F(beta, U)*K(leaves[1])+F(u, U)*K(leaves[2])
    upper = sum(c*K(leaf) for c, leaf in zip(coeff, leaves))
    assert upper == F(cc["convex_upper_K"])
    assert upper-K(row) == F(cc["convex_slack"])
    assert K(row) <= upper <= F(5*sum(weights)**3, 9)
    single_leaf(reduced[0], [x, Y, u, v, beta, z+gamma], [0, 0, 1, 1, 1, 2], (0, 2, 3))
    single_leaf(reduced[1], [x, Y, v+U, z, gamma], [0, 0, 1, 2, 2], (0, 1, 3))
    full = leaves[2]["certificate"]
    positive = [i for i, w in enumerate(full["weights"]) if w > 0]
    mapping = {old: new for new, old in enumerate(positive)}
    expected_cert = {"weights": [full["weights"][i] for i in positive],
                     "edges": [[mapping[i] for i in e] for e in full["edges"]
                               if all(i in mapping for i in e)]}
    assert len(positive) <= 6 and expected_cert == reduced[2]["certificate"]
    R.receive(reduced[2]["certificate"], reduced[2]["reception"])
    for leaf, small in zip(leaves, reduced):
        assert K(leaf) == K(small)
        assert leaf["reception"]["Q"] == small["reception"]["Q"]
        assert small["reception"]["margin_9K_minus_5Q3"] <= 0
    COUNTS["positive_support_leaves"] += 1
    COUNTS["convex_certificates"] += 1


def main():
    global R
    STATE["status"] = "RUNNING"
    independent = HERE/"distinct-insertion-frontier-review.py"
    assert digest(independent) == "12a1d0178c461a2de3120ad28b944d2508899435805e01c06419d3909567002d"
    spec = importlib.util.spec_from_file_location("independent_literal_receiver", independent)
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    source, result = HERE/"cross-class-pair-insertion.py", HERE/"cross-class-pair-insertion-result.json"
    assert digest(source) == "60d4aa11af51d73bcbcdc8e1c323b7eeba49920fcc0c45011ff073bb89735aa2"
    assert digest(result) == "fb6d99ab1e26b59367ff0472239c9b97566e99718688c00597c7294036f678a5"
    data = json.loads(result.read_text())
    assert data["status"] == "PASS" and data["failure"] == []
    assert data["source_sha256"] == digest(source)
    for name, expected in data["dependency_sha256"].items():
        assert digest(HERE/name) == expected
    assert len(data["record"]) == 6
    branches = set()
    tie_count = 0
    for row in data["record"]:
        check_formula(row)
        branches.add(row["chosen_core_branch"])
        tie_count += row["core_cost_candidates"].count(min(row["core_cost_candidates"])) > 1
        fw, mapping = row["fine_weights"], row["group_map"]
        assert row["fine_certificate"]["weights"] == fw
        assert len(fw) == len(mapping) and all(g in range(8) for g in mapping)
        assert all(mapping.count(g) == 1 for g in (0, 1, 3, 4, 6))
        fine = R.receive(row["fine_certificate"], row["fine_reception"])
        R.pullback(fw, fine, row["certificate"], mapping, comb(len(fw)+2, 3)-len(fw))
        fm = [MACRO[g] for g in mapping]
        old = R.baseline(fm)
        inserted = {tuple(sorted(mapping.index(i) for i in e)) for e in ADDED}
        R.check_repair(row["exact_repair"], old, inserted, fw)
        assert row["exact_repair"]["delta_K"] == row["delta_K"]
        assert row["fine_reception"]["K"] == row["reception"]["K"]
        assert row["fine_reception"]["margin_9K_minus_5Q3"] < 0
        convex(row)
        STATE["record"].append({"name": row["name"], "delta_K": row["delta_K"],
                                "margin": row["reception"]["margin_9K_minus_5Q3"],
                                "core_branch": row["chosen_core_branch"],
                                "convex_slack": row["convex_certificate"]["convex_slack"]})
    assert branches == set(range(4)) and tie_count >= 1
    assert sum(row["delta_K"] > 0 for row in data["record"]) == 1
    STATE.update(status="PASS", source_sha256=digest(Path(__file__)),
                 primary_source_sha256=digest(source), primary_result_sha256=digest(result),
                 dependency_sha256={**data["dependency_sha256"], independent.name: digest(independent)},
                 counts={**R.COUNTS, **COUNTS, "core_branch_count": len(branches), "tied_original_rows": tie_count},
                 unique_certificate_count=len(R.UNIQUE), unique_four_multiset_count=sum(R.UNIQUE.values()),
                 scope="All six originals, grouped pullbacks, stored repairs, four transfer points and three reduced leaves per fixture; exact clauses, formula lower bounds, and Jensen coefficients. No producer or hitting-set rerun.")


if __name__ == "__main__":
    try:
        main()
    except BaseException as error:
        STATE["status"] = "FAILED"
        STATE["failure"].append({"error": repr(error), "traceback": traceback.format_exc()})
        raise
    finally:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        STATE.update(process_cpu_before_export=time.process_time(),
                     body_wall_before_export=time.monotonic()-START_WALL,
                     peak_rss_bytes=peak if sys.platform == "darwin" else peak*1024,
                     resource_limits={"hard_cpu_seconds": 1, "memory_ceiling_bytes": 200000000, "workers": 1},
                     timing_scope="Process CPU through finally measurement; export and teardown follow. Initial standard-library imports precede the main failure recorder; the local independent receiver import is inside it.")
        assert STATE["peak_rss_bytes"] <= 200000000
        (HERE/"cross-class-pair-insertion-review.json").write_text(json.dumps(STATE, indent=2)+"\n")
        print(json.dumps({key: STATE[key] for key in ("status", "process_cpu_before_export", "peak_rss_bytes")}))
