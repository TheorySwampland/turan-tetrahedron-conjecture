"""Independent retrospective endpoint and pair-moment arithmetic; no search.

No producer or optimizer is imported. This verifies the cubic endpoint bound;
the all-cut quadratic program and the underlying moment theorem are not rerun.
"""

from collections import defaultdict
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def supporting_line(mass, moment):
    assert mass > 0 and 0 < moment <= mass*mass
    k = mass*mass//moment
    return F((2*k+1)*mass*moment-mass**3, k*(k+1))


def main():
    start = time.process_time()
    bounds_path = HERE/"two-mark-exterior-bound-result.json"
    classify_path = HERE/"two-mark-exterior-classify-result.json"
    bounds, classify = json.loads(bounds_path.read_text()), json.loads(classify_path.read_text())
    pair = json.loads((HERE/"two-mark-exterior-pair-result.json").read_text())
    assert digest(HERE/"two-mark-exterior-bound.py") == bounds["source_sha256"]
    assert digest(HERE/"two-endpoint-bound.py") == bounds["endpoint_bound_source_sha256"]
    assert digest(HERE/"two-mark-exterior-pair-result.json") == bounds["input_sha256"]
    assert digest(HERE/"two-mark-exterior-classify.py") == classify["source_sha256"]
    assert digest(HERE/"quantitative-pair.md") == classify["theorem_sha256"]
    inputs = {}
    for name, expected in classify["input_sha256"].items():
        assert digest(HERE/name) == expected
        inputs[name] = json.loads((HERE/name).read_text())
    records = []
    assert list(bounds["records"]) == list(pair["records"]) == [str(n) for n in range(7, 13)]
    for n, row in pair["records"].items():
        saved = bounds["records"][n]
        w, rows = row["weights"], row["rows"]
        H, m, c = row["best_pair"]
        d = [sum(w[j] for j in range(len(w)) if rows[i] >> j & 1) for i in range(len(w))]
        N, s, z = sum(w), w[m], w[c]
        p, r = d[m]-z, d[c]
        tail = [i for i in range(len(w)) if i not in (m, c)]
        h = sum(w[i] for i in tail)
        q = sum(w[i]**2 for i in tail)
        groups = defaultdict(lambda: [0, 0, 0])
        for i in tail:
            a, b = rows[i] >> m & 1, rows[i] >> c & 1
            groups[a, b][0] += w[i]
            groups[a, b][1] += w[i]**2
            groups[a, b][2] = a*s+b*z
        assert list(map(F, saved["weights"])) == w
        assert (saved["mark"], saved["target"]) == (m, c)
        assert list(map(F, saved["s_z_p_r"])) == [s, z, p, r]
        assert [(tuple(g["incoming_bits"]), list(map(F, g["mass_moment_offset"]))) for g in saved["groups"]] == sorted(groups.items())
        tail_score = sum(w[i]*d[i] for i in tail)
        assert tail_score == (N*N-sum(x*x for x in w))//2-s*d[m]-z*d[c]
        tail_energy = F(tail_score**2, h)
        assert tail_energy == F(saved["endpoint_tail_energy"])
        assert tail_energy <= sum(w[i]*d[i]**2 for i in tail)
        lower = max(supporting_line(h, q), sum(supporting_line(mass, moment) for mass, moment, _ in groups.values()))
        assert lower <= sum(w[i]**3 for i in tail)
        threshold = F(4*N**3, 9)+3*z*p*p
        bound = s**3+z**3+lower+3*(s*d[m]**2+z*d[c]**2+tail_energy)
        gap = bound-threshold
        actual = sum(x**3 for x in w)+3*sum(x*v*v for x, v in zip(w, d))
        assert actual-threshold == F(H, 9) == F(saved["actual_minus_target"])
        assert 0 < gap <= actual-threshold and gap == F(saved["bound_minus_target"]["cubic_endpoint"])
        u = sum(w[i] for i in tail if rows[i] >> m & 1)
        assert u == N-s-z-p
        heavy = sum(3*x > N for x in [s+z]+[w[i] for i in tail])
        incoming_gap = s*u-z*(s+u)
        predicate = heavy <= 1 and incoming_gap >= 0
        assert saved["incoming_region_predicate"] == {
            "positive_parts_above_N_over_three": heavy,
            "incoming_mass_u": u,
            "s_times_u_minus_z_times_s_plus_u": incoming_gap,
            "at_most_one_heavy_and_z_le_su_over_s_plus_u": predicate,
            "classification_only_no_theorem_assumed_here": True}
        assert predicate == (int(n) <= 10)
        assert saved["new_summary_bound_certifies"] and saved["old_endpoint_bound_certifies"]
        records.append({"labels": int(n), "cubic_endpoint_minus_target": str(gap),
                        "incoming_predicate": predicate, "heavy_part_count": heavy,
                        "incoming_inequality_gap": incoming_gap})
    assert bounds["summary_bound_certificate_count"] == bounds["old_endpoint_certificate_count"] == 6
    classified = []
    for saved in classify["records"]:
        source = inputs[saved["input"]]
        if saved["record"].startswith("fractional_"):
            n = int(saved["record"].split("_")[-1])
            row = next(r for r in source["records"] if r["initial_size"] == n)
            m, c = row["mark"], row["target"]
        else:
            group, n = saved["record"].rsplit("_", 1)
            row = source[group][n]
            _, m, c = row["best_pair"]
        w = row["weights"]
        N = sum(w)
        pairq = (w[m]+w[c])**2+sum(x*x for i, x in enumerate(w) if i not in (m, c))
        sign = 3*pairq-N*N
        expected = {"input": saved["input"], "record": saved["record"], "mark": m, "target": c,
                    "N": N, "pair_q_numerator": pairq, "pair_q": str(F(pairq, N*N)),
                    "three_pair_q_minus_N_squared": sign, "excluded_by_new_theorem": sign <= 0}
        assert saved == expected
        assert (sign > 0) == (saved["input"] == "two-mark-exterior-pair-result.json") and sign != 0
        classified.append(expected)
    assert len(classified) == 27 and len({(r["input"], r["record"]) for r in classified}) == 27
    assert sum(r["excluded_by_new_theorem"] for r in classified) == classify["old_records_excluded"] == 21
    assert sum(not r["excluded_by_new_theorem"] for r in classified) == classify["new_campaign_records_above_threshold"] == 6
    for row in inputs["two-mark-exterior-diagnostic-result.json"]["records"]:
        old = inputs["two-mark-exterior-polish-result.json"]["records"][str(row["initial_size"])]
        _, m, c = old["best_pair"]
        before, after = old["weights"], row["weights"]
        expected = [120*x+int(i == m)-int(i == c) for i, x in enumerate(before)]
        assert after == expected
        assert sum(x*x for x in after)+2*after[m]*after[c] == 120**2*(sum(x*x for x in before)+2*before[m]*before[c])
    assert classify["endpoint_transfer_pair_moment_invariance_checks"] == 3
    producer_names = ["two-mark-exterior-result.json", "two-mark-exterior-polish-result.json",
                      "two-mark-exterior-diagnostic-result.json", "two-mark-exterior-pair-result.json",
                      "two-mark-exterior-classify-result.json", "two-mark-exterior-bound-result.json"]
    producer_cpu = {name: json.loads((HERE/name).read_text())["cpu_seconds"] for name in producer_names}
    old_review_cpu = {name: json.loads((HERE/name).read_text())["cpu_seconds"] for name in
                      ["two-mark-exterior-review.json", "two-mark-exterior-review-pair.json"]}
    result = {"passed": True, "records": records, "classification_count": 27,
              "old_strictly_below_pair_threshold": 21, "new_strictly_above_pair_threshold": 6,
              "endpoint_invariance_count": 3, "positive_cubic_endpoint_count": 6,
              "incoming_predicate_true_sizes": [7, 8, 9, 10], "incoming_predicate_false_sizes": [11, 12],
              "review_source_sha256": digest(Path(__file__)),
              "bound_result_sha256": digest(bounds_path), "classification_result_sha256": digest(classify_path),
              "bound_source_sha256": bounds["source_sha256"],
              "classification_source_sha256": classify["source_sha256"],
              "endpoint_bound_source_sha256": bounds["endpoint_bound_source_sha256"],
              "pair_theorem_sha256": classify["theorem_sha256"],
              "input_sha256": classify["input_sha256"], "producer_cpu_seconds": producer_cpu,
              "previous_review_cpu_seconds": old_review_cpu,
              "cpu_seconds": time.process_time()-start, "numerical_search_performed": False,
              "producer_routines_imported": False, "qp_solver_replayed": False,
              "scope": "Six exact cubic endpoint bounds, tail groups and incoming predicates; all 27 pair-moment classifications; three endpoint-transfer invariances. No QP certificate or incoming-theorem proof replay."}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
