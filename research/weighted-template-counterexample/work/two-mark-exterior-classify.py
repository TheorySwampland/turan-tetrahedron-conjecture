"""Retrospective exact classification by the new missing-pair moment theorem."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
THEOREM = HERE/"quantitative-pair.md"
THEOREM_HASH = "ed26ca1bdab756476069ea1cd0176630068b138de0187311bad5e407ebc9b1cc"


def main():
    started = time.process_time()
    assert hashlib.sha256(THEOREM.read_bytes()).hexdigest() == THEOREM_HASH
    names = ("two-mark-exterior-result.json", "two-mark-exterior-polish-result.json",
             "two-mark-exterior-diagnostic-result.json", "two-mark-exterior-pair-result.json")
    data = {name: json.loads((HERE/name).read_text()) for name in names}
    fixtures = []
    for name in (names[0], names[1], names[3]):
        for group in ("records", "raw_records"):
            for key, row in data[name].get(group, {}).items():
                _, mark, target = row["best_pair"]
                fixtures.append((name, group+"_"+key, row["weights"], mark, target))
    for row in data[names[2]]["records"]:
        fixtures.append((names[2], "fractional_"+str(row["initial_size"]),
                         row["weights"], row["mark"], row["target"]))
    records = []
    for name, key, weights, mark, target in fixtures:
        N = sum(weights)
        s, z = weights[mark], weights[target]
        qpart = sum(w*w for w in weights)+2*s*z
        assert qpart == (s+z)**2+sum(w*w for i, w in enumerate(weights) if i not in (mark, target))
        difference = 3*qpart-N*N
        assert (difference > 0) == (name == names[3])
        records.append({"input": name, "record": key, "mark": mark, "target": target,
                        "N": N, "pair_q_numerator": qpart, "pair_q": str(Fraction(qpart, N*N)),
                        "three_pair_q_minus_N_squared": difference,
                        "excluded_by_new_theorem": difference <= 0})
    for row in data[names[2]]["records"]:
        old = data[names[1]]["records"][str(row["initial_size"])]
        oldw = old["weights"]
        _, m, c = old["best_pair"]
        oldpart = sum(w*w for w in oldw)+2*oldw[m]*oldw[c]
        w = row["weights"]
        newpart = sum(x*x for x in w)+2*w[row["mark"]]*w[row["target"]]
        assert Fraction(newpart, sum(w)**2) == Fraction(oldpart, sum(oldw)**2)
    result = {"passed": True, "records": records,
              "old_records_excluded": sum(r["excluded_by_new_theorem"] for r in records),
              "new_campaign_records_above_threshold": sum(not r["excluded_by_new_theorem"] for r in records),
              "endpoint_transfer_pair_moment_invariance_checks": 3,
              "retrospective_only_for_old_campaigns": True,
              "new_theorem_was_not_an_old_campaign_filter": True,
              "theorem_sha256": THEOREM_HASH,
              "input_sha256": {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in names},
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "cpu_seconds": time.process_time()-started,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (HERE/"two-mark-exterior-classify-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
