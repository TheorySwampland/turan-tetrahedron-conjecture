"""Retrospective endpoint-cut evaluation of the six final exterior candidates."""

from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
SOURCE = HERE/"two-endpoint-bound.py"
SPEC = importlib.util.spec_from_file_location("frozen_endpoint_bound", SOURCE)
B = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(B)
INPUT = HERE/"two-mark-exterior-pair-result.json"
EXPECTED_INPUT = "e59744cda20a774674bda5725620f63e1c8cef9f32093c82e08ec3ea90439e49"


def main():
    started = time.process_time()
    assert hashlib.sha256(INPUT.read_bytes()).hexdigest() == EXPECTED_INPUT
    data = json.loads(INPUT.read_text())
    records = {}
    for n, row in data["records"].items():
        H, m, c = row["best_pair"]
        weights, rows = row["weights"], row["rows"]
        arcs = [(i, j) for i in range(len(weights)) for j in range(len(weights)) if rows[i] >> j & 1]
        checked = B.evaluate(weights, arcs, m, c)
        assert checked["actual_minus_target"] == Fraction(H, 9)
        N = sum(weights)
        s, z = weights[m], weights[c]
        p = row["scores"][m]-z
        u = N-s-z-p
        parts = [s+z]+[w for i, w in enumerate(weights) if i not in (m, c)]
        heavy = sum(3*w > N for w in parts)
        checked["incoming_region_predicate"] = {
            "positive_parts_above_N_over_three": heavy,
            "incoming_mass_u": u,
            "s_times_u_minus_z_times_s_plus_u": s*u-z*(s+u),
            "at_most_one_heavy_and_z_le_su_over_s_plus_u": heavy <= 1 and z*(s+u) <= s*u,
            "classification_only_no_theorem_assumed_here": True}
        records[n] = checked
    result = {"passed": True, "retrospective_only": True, "no_search": True,
              "records": records,
              "summary_bound_certificate_count": sum(r["new_summary_bound_certifies"] for r in records.values()),
              "old_endpoint_certificate_count": sum(r["old_endpoint_bound_certifies"] for r in records.values()),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "endpoint_bound_source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              "input_sha256": EXPECTED_INPUT,
              "cpu_seconds": time.process_time()-started,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    result = B.serializable(result)
    (HERE/"two-mark-exterior-bound-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "records"}, indent=2))
    for n, row in result["records"].items():
        print(n, row["bound_minus_target"], row["incoming_region_predicate"])


if __name__ == "__main__":
    main()
