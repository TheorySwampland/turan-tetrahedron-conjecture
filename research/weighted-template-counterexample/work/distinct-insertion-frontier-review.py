"""Independent retained-state replay; no hitting-set or weight search."""

import resource
resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
import time
START_WALL = time.monotonic()
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement as multisets
import json
from pathlib import Path
import sys
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failure": [], "record": []}
COUNTS = {"receiver_occurrences": 0, "four_multiset_occurrences": 0,
          "pair_cover_rows": 0, "pullback_positions": 0, "repair_records": 0,
          "transfer_records": 0, "repeated_dominators": 0}
UNIQUE = {}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def mass(edge, weights):
    product = weights[edge[0]]*weights[edge[1]]*weights[edge[2]]
    return product*(6 if len(set(edge)) == 3 else 3)


def baseline(macro):
    result = set()
    for edge in multisets(range(len(macro)), 3):
        count = [sum(macro[i] == g for i in edge) for g in range(3)]
        if count == [1, 1, 1] or any(count[g] == 2 and count[(g+1)%3] == 1
                                     for g in range(3)):
            result.add(edge)
    return result


def score(edges, weights):
    N = sum(weights)
    K = sum(mass(edge, weights) for edge in edges)
    correction = sum(weights[edge[0]]*weights[edge[2]] for edge in edges
                     if len(set(edge)) == 2)
    return {"Q": N, "K": K, "density": str(F(K, N**3)),
            "margin_9K_minus_5Q3": 9*K-5*N**3,
            "double_edge_correction_L": correction}


def certificate(edges, weights):
    return {"weights": list(weights), "edges": [list(edge) for edge in sorted(edges)]}


def receive(cert, saved):
    weights = cert["weights"]
    assert weights and all(type(w) is int and w >= 0 for w in weights) and sum(weights) > 0
    raw = cert["edges"]
    edges = {tuple(edge) for edge in raw}
    assert len(edges) == len(raw)
    for edge in edges:
        assert len(edge) == 3 and tuple(sorted(edge)) == edge and edge[0] != edge[2]
        assert all(type(i) is int and 0 <= i < len(weights) for i in edge)
    checked = 0
    for quad in multisets(range(len(weights)), 4):
        checked += 1
        assert any(quad[:i]+quad[i+1:] not in edges for i in range(4)), quad
    result = dict(score(edges, weights), valid=True, checked_four_label_multisets=checked,
                  violation_count=0, first_violation=None)
    result["counterexample"] = result["margin_9K_minus_5Q3"] > 0
    assert result == saved, (result, saved)
    COUNTS["receiver_occurrences"] += 1
    COUNTS["four_multiset_occurrences"] += checked
    key = json.dumps(cert, sort_keys=True, separators=(",", ":"))
    UNIQUE[key] = checked
    return edges


def check_repair(row, old, added, weights):
    deleted = {tuple(edge) for edge in row["deleted"]}
    assert deleted <= old and not (old & added)
    gain = sum(mass(edge, weights) for edge in added)
    loss = sum(mass(edge, weights) for edge in deleted)
    assert (row["gain"], row["loss"], row["delta_K"]) == (gain, loss, gain-loss)
    receive(certificate((old | added)-deleted, weights), row["reception"])
    clauses = set()
    for quad in multisets(range(len(weights)), 4):
        faces = frozenset(quad[:i]+quad[i+1:] for i in range(4))
        if faces <= old | added:
            clause = faces & old
            assert clause and clause & deleted
            clauses.add(clause)
    reduced = [c for c in clauses if not any(d < c for d in clauses)]
    assert row["clause_count"] == len(reduced)
    assert type(row["hitting_set_states"]) is int and row["hitting_set_states"] > 0
    COUNTS["repair_records"] += 1
    return deleted


def pullback(weights, fine, coarse, mapping, saved_count):
    assert coarse["weights"] == [sum(w for w, g in zip(weights, mapping) if g == j)
                                 for j in range(len(coarse["weights"]))]
    coarse_edges = {tuple(edge) for edge in coarse["edges"]}
    count = 0
    for edge in multisets(range(len(weights)), 3):
        if len(set(edge)) == 1:
            continue
        assert (edge in fine) == (tuple(sorted(mapping[i] for i in edge)) in coarse_edges)
        count += 1
    assert count == saved_count
    COUNTS["pullback_positions"] += count


def same_formula(weights, macro, internal, reverse):
    a, b = sorted(weights[:2])
    y, z = sum(weights[i] for i in internal), sum(weights[i] for i in reverse)
    B = sum(w for w, g in zip(weights, macro) if g == 1)
    return 6*a*b*(y+z)-6*a*B*min(b, y+z)-3*a*z*z


def common(row):
    weights, macro = row["weights"], row["macro"]
    old = baseline(macro)
    assert score(old, weights) == row["baseline"]
    assert weights == row["certificate"]["weights"]
    fine = receive(row["certificate"], row["reception"])
    added, deleted = ({tuple(edge) for edge in row[key]} for key in ("added", "deleted"))
    assert deleted <= old and not (old & added) and fine == (old | added)-deleted
    if row["kind"] == "same_class_pair":
        internal, reverse = row["internal"], row["reverse"]
        assert all(macro[i] == 0 and i not in (0, 1) for i in internal)
        assert all(macro[i] == 2 for i in reverse)
        assert added == {tuple(sorted((0, 1, i))) for i in internal+reverse}
        delta = same_formula(weights, macro, internal, reverse)
        a, b = sorted(weights[:2])
        y, z = sum(weights[i] for i in internal), sum(weights[i] for i in reverse)
        B = sum(w for w, g in zip(weights, macro) if g == 1)
        assert [row[k] for k in ("a", "b", "y", "z", "B")] == [a, b, y, z, B]
        assert row["branch"] == ("common" if b <= y+z else "spoke")
        mapping = [0 if i == 0 else 1 if i == 1 else
                   (2 if i in internal else 3) if g == 0 else
                   4 if g == 1 else (5 if i in reverse else 6)
                   for i, g in enumerate(macro)]
    else:
        assert row["kind"] == "cross_class_pair"
        a, c, y = weights[0], weights[6], weights[1]+weights[2]
        B = weights[4]+weights[5]
        assert [row[k] for k in ("a", "c", "y", "B")] == [a, c, y, B]
        delta = 6*a*c*y-6*B*min(a*c, min(a, c)*y)-3*c*c*min(a, y)
        assert added == {(0, 1, 6), (0, 2, 6)}
        assert row["successor_branch"] == ("common" if a*c <= min(a, c)*y else "spoke")
        assert row["reverse_branch"] == ("common" if a <= y else "spoke")
        mapping = [0, 1, 1, 2, 3, 3, 4, 5]
    assert delta == row["delta_K"] == row["reception"]["K"]-row["baseline"]["K"]
    optimal = row["literal_minimum_repair"]
    check_repair(optimal, old, added, weights)
    assert optimal["delta_K"] == delta
    grouped = row["grouped_certificate"]
    receive(grouped, row["grouped_reception"])
    pullback(weights, fine, grouped, mapping, row["pullback_positions"])
    if "terminal_transfer" in row:
        assert delta > 0 and row["kind"] == "same_class_pair"
        term = row["terminal_transfer"]
        ww = grouped["weights"].copy()
        lo, hi = (0, 1) if ww[0] <= ww[1] else (1, 0)
        amount = min(ww[3], ww[hi]-ww[lo])
        ww[lo] += amount
        ww[3] -= amount
        assert term["amount"] == amount and term["weights"] == ww
        cc = certificate({tuple(edge) for edge in grouped["edges"]}, ww)
        receive(cc, term["reception"])
        delta2 = same_formula(ww, [0, 0, 0, 0, 1, 2, 2], [2], [5])
        assert delta2 == term["delta_K"] and delta2 >= delta
        COUNTS["transfer_records"] += 1
        if term["reason"] == "six_positive_groups":
            assert ww[3] == 0 and sum(w > 0 for w in ww) <= 6
        else:
            assert term["reason"] == "equal_endpoint_repeated_fan_dominates"
            assert ww[0] == ww[1] and ww[3] > 0
            rep = term["repeated_dominator"]
            rw = [ww[0]+ww[1], ww[2], ww[3], ww[4], ww[5], ww[6]]
            assert term["repeated_certificate"]["weights"] == rw
            re = receive(term["repeated_certificate"], rep["reception"])
            x, y, B, z = rw[0], rw[1], rw[3], rw[4]
            rd = 3*x*x*(y+z)-3*x*B*min(x, 2*(y+z))-3*x*z*z
            assert rd == rep["delta_K"] == 2*delta2
            assert score(re, rw)["K"] > term["reception"]["K"]
            assert re == (baseline(rep["macro"]) | {tuple(e) for e in rep["added"]})-{tuple(e) for e in rep["deleted"]}
            receive(rep["six_group_certificate"], rep["six_group_reception"])
            pullback(rw, re, rep["six_group_certificate"], list(range(6)),
                     rep["six_group_pullback_positions_checked"])
            COUNTS["repeated_dominators"] += 1
    assert row["reception"]["margin_9K_minus_5Q3"] < 0
    STATE["record"].append({"name": row["name"], "delta_K": delta,
                            "margin": row["reception"]["margin_9K_minus_5Q3"]})


def internal(row):
    weights, macro = row["weights"], row["macro"]
    old = baseline(macro)
    added = {tuple(e) for e in row["added"]}
    assert all(len({macro[i] for i in e}) == 1 for e in added)
    deleted = check_repair(row["optimal_repair"], old, added, weights)
    fine = receive(row["certificate"], row["reception"])
    assert fine == (old | added)-deleted
    totals = [sum(w for w, g in zip(weights, macro) if g == j) for j in range(3)]
    assert len(set(totals)) == 1 and all(w > 0 for w in weights)
    records, bound = [], F(0)
    for group in range(3):
        labels = [i for i, g in enumerate(macro) if g == group]
        successors = [i for i, g in enumerate(macro) if g == (group+1)%3]
        ins = {e for e in added if macro[e[0]] == group}
        J = sum(mass(e, weights) for e in ins)
        if not J:
            continue
        A, mu = totals[group], min(weights[i] for i in labels)
        loss = 0
        for x in successors:
            pairs = {(i, j) for i, j in multisets(labels, 2)
                     if tuple(sorted((i, j, x))) in deleted}
            L = sum(weights[i]*weights[j]*(1 if i == j else 2) for i, j in pairs)
            slack = sum(3*weights[i]**3 if i == j else
                        3*weights[i]*weights[j]*(weights[i]+weights[j]) for i, j in pairs)
            assert all(any(tuple(sorted(pair)) in pairs for pair in combinations(e, 2)) for e in ins)
            assert J <= 3*A*L-slack <= 3*(A-mu)*L
            loss += 3*weights[x]*L
            records.append({"class": group, "successor": x, "deleted_pairs": [list(p) for p in sorted(pairs)],
                            "L": L, "J": J, "explicit_slack": slack, "minimum_atom": mu})
        assert loss >= F(totals[(group+1)%3]*J, A-mu)
        bound -= F(mu*J, A-mu)
    assert records == row["pair_cover"]
    assert bound == F(row["strict_change_upper_bound"])
    assert row["optimal_repair"]["delta_K"] <= bound < 0
    assert row["reception"]["margin_9K_minus_5Q3"] < 0
    COUNTS["pair_cover_rows"] += len(records)
    STATE["record"].append({"name": row["name"], "delta_K": row["optimal_repair"]["delta_K"],
                            "strict_change_upper_bound": str(bound),
                            "margin": row["reception"]["margin_9K_minus_5Q3"]})


def main():
    STATE["status"] = "RUNNING"
    path = HERE/"distinct-insertion-frontier-result.json"
    data = json.loads(path.read_text())
    assert data["status"] == "PASS"
    assert data["source_sha256"] == digest(HERE/"distinct-insertion-frontier.py")
    for name, expected in data["dependency_sha256"].items():
        assert digest(HERE/name) == expected
    assert len(data["record"]) == 7 and len(data["internal"]) == 2
    assert sum(row["kind"] == "same_class_pair" for row in data["record"]) == 5
    for row in data["record"]:
        common(row)
    for row in data["internal"]:
        internal(row)
    STATE.update(status="PASS", source_sha256=digest(Path(__file__)),
                 primary_source_sha256=data["source_sha256"], primary_result_sha256=digest(path),
                 dependency_sha256=data["dependency_sha256"], counts=COUNTS,
                 unique_certificate_count=len(UNIQUE), unique_four_multiset_count=sum(UNIQUE.values()),
                 scope="Nine named fixtures, saved repair feasibility and clause counts, formula optimality for seven fans, two internal quantitative bounds, pullbacks and prescribed transfers. No hitting-set solver or campaign replay.")


if __name__ == "__main__":
    try:
        main()
    except BaseException as error:
        STATE.update(status="FAILED")
        STATE["failure"].append({"error": repr(error), "traceback": traceback.format_exc()})
        raise
    finally:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        STATE.update(process_cpu_before_export=time.process_time(),
                     body_wall_before_export=time.monotonic()-START_WALL,
                     peak_rss_bytes=peak if sys.platform == "darwin" else peak*1024,
                     resource_limits={"hard_cpu_seconds": 1, "memory_ceiling_bytes": 200000000, "workers": 1},
                     timing_scope="Total process CPU through finally measurement; excludes subsequent JSON export and teardown. Imports before the main guard are outside its failure recorder.")
        assert STATE["peak_rss_bytes"] < 200000000
        (HERE/"distinct-insertion-frontier-review.json").write_text(json.dumps(STATE, indent=2)+"\n")
        print(json.dumps({key: STATE[key] for key in ("status", "process_cpu_before_export", "peak_rss_bytes")}))
