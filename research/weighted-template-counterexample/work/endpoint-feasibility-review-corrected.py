"""Independent corrected-profile replay using frozen independent arithmetic."""

import time
START_WALL = time.monotonic()
import hashlib
import importlib.util
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import resource
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "failures": []}
SOURCE = "81e52b0412aff174a2caabef817572bca001590e573fdcde8d643bad7078b2e8"
BASE = "70b11665f8153b4017485df3f352dd994247b203a5bd619bdb968b78b2f99e01"
REVIEW = "c9bbe2966d9d6ac67a94890fbe93eb411e56788f3ac7ba06d83eabe1418fae99"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def save():
    STATE.update(total_process_cpu_seconds=time.process_time(),
                 wall_seconds_since_first_import=time.monotonic()-START_WALL,
                 peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                 review_source_sha256=digest(Path(__file__)))
    Path(__file__).with_suffix(".json").write_text(json.dumps(STATE, indent=2)+"\n")


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (4, 5))
    assert digest(HERE/"endpoint-feasibility-corrected.py") == SOURCE
    assert digest(HERE/"endpoint-feasibility.py") == BASE
    assert digest(HERE/"endpoint-feasibility-review.py") == REVIEW
    previous = json.loads((HERE/"endpoint-feasibility-review.json").read_text())
    assert previous["status"] == "PASS_WITH_SCOPE_DEFECT" and previous["failures"] == []
    assert previous["total_process_cpu_seconds"] == 0.131261
    assert digest(HERE/"endpoint-feasibility-profile-result.json") == previous["producer_result_sha256"]
    for name, expected in previous["independent_helper_sha256"].items():
        assert digest(HERE/name) == expected
    R = load("initial_independent_endpoint_review", HERE/"endpoint-feasibility-review.py")
    R.I = load("independent_residual_arithmetic", HERE/"two-mark-residual-review.py")
    old = json.loads((HERE/"endpoint-feasibility-profile-result.json").read_text())
    path = HERE/"endpoint-feasibility-corrected.json"
    result = json.loads(path.read_text())
    assert result["source_sha256"] == SOURCE and result["base_source_sha256"] == BASE
    assert result["dependencies"]["endpoint-feasibility.py"] == BASE
    for name, expected in result["dependencies"].items():
        assert digest(HERE/name) == expected
    assert result["configuration"] == old["configuration"]
    assert result["beta"] == "2" and result["status"] == "COMPLETED"
    assert result["completed_coarse"] and result["completed_coordinate_sweeps"] == 8
    assert result["stop_reason"] == "planned_sweeps_completed"
    c = result["count"]
    assert c["coarse_profiles_started"] == c["coarse_profiles_completed"] == 1696
    assert c["coordinate_proposals_completed"] == 7413
    assert c["profile_requests"] == 1696+7413 == c["cache_hit"]+c["unique_profile_evaluations"]
    assert c["unique_profile_evaluations"] == c["profile_with_endpoint_assignment"]+sum(v for k, v in c.items() if k.startswith("profile_rejected_"))
    assert c["unique_profile_evaluations"] == 4431 and c["profile_with_endpoint_assignment"] == 3555
    assert c.get("negative_envelope_profiles", 0) == result["candidate_envelope_negative_count"] == 0
    cc = result["calibration"]["count"]
    assert result["calibration"]["passed"]
    assert {k: v for k, v in cc.items() if k not in ("single_heavy_cyclic_incoming", "two_heavy_marked_outneighbor")} == old["calibration"]["count"]
    assert cc["single_heavy_cyclic_incoming"] == cc["two_heavy_marked_outneighbor"] == 1
    counts, records = Counter(), []
    STATE.update(status="RUNNING", counts=counts, records=records)
    for key, entry in result["candidates"].items():
        assert time.process_time() < 3.7
        w = entry["weights"]
        assert len(w) == int(key) and min(w) > 0 and sum(w) == 720
        n, s, z, h, q, cube, qp, rp, W = R.moments(w)
        assert 3*qp > n*n and not R.I.R.small_q(q, n) and 5*q < 3*n*n
        heavy = [i for i, x in enumerate(w) if 3*x > n]
        assert not(len(heavy) == 2 and 0 not in heavy)
        forced = sum(1 << (i-2) for i in heavy if i >= 2) if len(heavy) == 2 and 0 in heavy else 0
        best, minimizers, table, pc, mc, nc = R.exhaustive(w, forced, counts)
        assert best == F(*entry["score"]) and (entry["p"], entry["r"]) in minimizers
        assert entry["P_mask"] in table[entry["p"]] and entry["C_mask"] in table[entry["r"]]
        assert entry["P_mask"] & forced == forced
        assert entry["attainable_sum_count"] == len(table)
        assert entry["P_witness_count"] == sum(mask & forced == forced for mask in table[entry["p"]])
        assert entry["C_witness_count"] == len(table[entry["r"]])
        assert (entry["p_sums_examined"], entry["eligible_P_masks"], entry["endpoint_pairs_evaluated"]) == (pc, mc, nc)
        values = R.scalar(w, entry["p"], entry["r"])
        assert values == {name: F(*value) for name, value in entry["margins"].items()}
        R.template(entry, counts)
        counts["saved_envelope_bounds"] += len(values)
        original = old["candidates"][key]
        records.append({"labels": int(key), "weights": w, "p": entry["p"], "r": entry["r"],
                        "exact_global_endpoint_envelope_minimum": str(best), "minimizing_mass_pairs": minimizers,
                        "forced_heavy_tail_mask": forced, "full_template_H": entry["H"],
                        "same_weights_as_initial": w == original["weights"],
                        "same_complete_certificate_as_initial": entry["template"] == original["template"],
                        "global_rejection": entry["global_exterior_rejection"], "cheap_rejection": entry["cheap_screen_rejection"]})
    assert counts["retained_templates"] == 6 and counts["four_multisets"] == result["checked_four_multisets"] == 5726
    fixtures, fc = [], Counter()
    for w in result["calibration"]["scope_correction_profiles"]:
        heavy = [i for i, x in enumerate(w) if 3*x > sum(w)]
        forced = sum(1 << (i-2) for i in heavy if i >= 2) if len(heavy) == 2 and 0 in heavy else 0
        best, mins, table, *_ = R.exhaustive(w, forced, fc)
        assert best is not None
        if len(heavy) == 1:
            assert heavy == [2] and w == [10, 10, 35, 4, 4, 4, 4]
            wrong_best = R.exhaustive(w, 1, Counter())[0]
            assert wrong_best is None
            assert any(any(mask & 1 for mask in table[r]) for p, r in mins)
            assert all(not mask & 1 for p, r in mins for mask in table[p])
        else:
            assert heavy == [0, 2] and w == [35, 3, 30, 1, 1, 1, 1]
            assert forced == 1 and all(any(mask & 1 for mask in table[p]) for p, r in mins)
        fixtures.append({"weights": w, "heavy_vertices": heavy, "forced_tail_mask": forced,
                         "exact_minimum": str(best), "minimizing_mass_pairs": mins})
    counts["scope_calibration_mass_pairs"] = fc["all_attainable_mass_pairs"]
    counts["scope_calibration_fixtures"] = len(fixtures)
    all_certificates = [row["template"] for dataset in (old, result) for row in dataset["candidates"].values()]
    distinct = {json.dumps(cert, sort_keys=True) for cert in all_certificates}
    aggregate = {key: value+previous["counts"].get(key, 0) for key, value in counts.items()}
    STATE.update(status="PASS", corrected_source_sha256=SOURCE,
                 corrected_result_sha256=digest(path), dependencies=result["dependencies"],
                 previous_review_source_sha256=REVIEW,
                 previous_review_result_sha256=digest(HERE/"endpoint-feasibility-review.json"),
                 initial_producer_result_sha256=previous["producer_result_sha256"],
                 scope_calibration=fixtures, aggregate_saved_counts=aggregate,
                 saved_collection_records=len(all_certificates), distinct_complete_certificates=len(distinct),
                 producer_count=c, producer_total_process_cpu_seconds=result["total_process_cpu_seconds"],
                 numerical_profile_campaign_rerun=False, producer_routines_imported=False,
                 scope="All six corrected fixed-profile minima by direct enumeration of every attainable mass pair under valid stated mass/row filters; all saved envelope and completed-template bounds, full receivers, predicates, and both new scope fixtures. Original six independently replayed in frozen first review. Stream counter consistency only; no weight campaign replay or all-weight exhaustion claim.")
    save()
    print(json.dumps({key: value for key, value in STATE.items() if key not in ("records", "dependencies", "producer_count")}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except BaseException as exc:
        STATE["status"] = "FAILED"
        STATE["failures"].append({"exception": repr(exc), "traceback": traceback.format_exc(),
                                  "total_process_cpu_seconds": time.process_time()})
        save()
        raise
