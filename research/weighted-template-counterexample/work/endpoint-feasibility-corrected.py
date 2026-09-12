"""Same planned profile campaign, correcting the single-heavy row restriction."""

import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import signal
import time
import traceback

HERE = Path(__file__).resolve().parent
BASE_HASH = "70b11665f8153b4017485df3f352dd994247b203a5bd619bdb968b78b2f99e01"
BASE_PATH = HERE/"endpoint-feasibility.py"
assert hashlib.sha256(BASE_PATH.read_bytes()).hexdigest() == BASE_HASH
SPEC = importlib.util.spec_from_file_location("frozen_initial_profile", BASE_PATH)
G = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(G)


def evaluate_profile(weights, beta, constraints=True):
    param = G.parameters(weights, beta)
    n, s, z, h, Q, Qp, W = (param[key] for key in ("N", "s", "z", "h", "Q", "Qp", "W"))
    mass, witness, sums = G.subset_table(weights[2:])
    heavy = [i for i, w in enumerate(weights) if 3*w > n]
    if constraints:
        if 3*Qp <= n*n:
            return {"rejected": "small_pair_moment"}
        if Q <= G.P.E.q_threshold(n) or 5*Q >= 3*n*n:
            return {"rejected": "outer_individual_moment"}
        if len(heavy) == 2 and 0 not in heavy:
            return {"rejected": "two_heavy_mark_excluded"}
    # The theorem requires this only when there are TWO individual heavy atoms.
    forced = sum(1 << (i-2) for i in heavy if i >= 2) if constraints and len(heavy) == 2 and 0 in heavy else 0
    part_heavy = sum(3*w > n for w in weights[2:])+int(3*(s+z) > n)
    global_bound = G.T.internal_lower(n, Q)
    best, rows_tested, p_tested, eligible_p_masks = None, 0, 0, 0
    for p in sums:
        if not 0 < p < min(s, h):
            continue
        pmasks = [mask for mask in witness[p] if mask & forced == forced]
        if not pmasks:
            continue
        eligible_p_masks += len(pmasks)
        p_tested += 1
        lower_index = 0
        if constraints:
            if s-p >= 2*(z+p):
                continue
            minimum_r = z//2+1
            reversal_constant = 5*(s-p)**3+27*z*(s*z-(s-p)**2)
            minimum_r = max(minimum_r, reversal_constant//(54*z*s)+1)
            lower_index = G.bisect_left(sums, minimum_r)
        r_options = G.nearest(sums, W-s*(p+z), n-s, lower_index)
        mb = G.mass_bounds(param, p, global_bound, part_heavy) if constraints else {}
        for r in r_options:
            rows_tested += 1
            nums, den = G.endpoint_numerators(param, p, r)
            entries = {key: (value, den) for key, value in nums.items()}
            if constraints:
                entries.update(mb)
            else:
                entries = {"actual_cubic_endpoint": entries["actual_cubic_endpoint"]}
            envelope = G.maximum(list(entries.values()))
            if best is None or G.less(envelope, best["score"]):
                pmask = pmasks[0]
                cmask = next((mask for mask in witness[r] if mask & ~pmask), witness[r][0])
                best = {"weights": list(weights), "p": p, "r": r, "P_mask": pmask, "C_mask": cmask,
                        "score": envelope, "margins": entries, "attainable_sum_count": len(sums),
                        "P_witness_count": len(pmasks), "C_witness_count": len(witness[r]),
                        "beta": str(beta), "row_selection": "nearest attainable r for the complete stated envelope"}
    if best is None:
        return {"rejected": "no_eligible_endpoint_rows", "p_sums_examined": p_tested}
    best["endpoint_pairs_evaluated"] = rows_tested
    best["p_sums_examined"] = p_tested
    best["eligible_P_masks"] = eligible_p_masks
    return best


ORIGINAL_EVALUATE = G.evaluate_profile
ORIGINAL_CALIBRATION = G.calibration


def calibration(beta):
    checked = ORIGINAL_CALIBRATION(beta)
    started = time.process_time()
    # One heavy tail atom must be allowed to lie in C\P.
    one_heavy = [10, 10, 35, 4, 4, 4, 4]
    assert ORIGINAL_EVALUATE(one_heavy, beta)["rejected"] == "no_eligible_endpoint_rows"
    row = evaluate_profile(one_heavy, beta)
    assert "score" in row and not row["P_mask"] & 1 and row["C_mask"] & 1
    # With two individual heavy atoms, the other one must be in M's out-row.
    two_heavy = [35, 3, 30, 1, 1, 1, 1]
    row = evaluate_profile(two_heavy, beta)
    assert "score" in row and row["P_mask"] & 1
    mass, _, _ = G.subset_table(two_heavy[2:])
    assert mass[row["P_mask"]] < two_heavy[0]
    checked["count"]["single_heavy_cyclic_incoming"] = 1
    checked["count"]["two_heavy_marked_outneighbor"] = 1
    checked["cpu_seconds"] += time.process_time()-started
    checked["scope_correction_profiles"] = [one_heavy, two_heavy]
    return checked


def checkpoint():
    G.STATE["total_process_cpu_seconds"] = time.process_time()
    G.STATE["wall_seconds_since_first_import"] = time.monotonic()-G.START_WALL
    G.STATE["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    G.STATE["source_sha256"] = G.digest(Path(__file__))
    G.STATE["base_source_sha256"] = BASE_HASH
    G.STATE["scope_correction"] = "Forced heavy tail membership only with two individual heavy atoms and a heavy marked endpoint."
    G.STATE.setdefault("dependencies", {})["endpoint-feasibility.py"] = BASE_HASH
    G.OUT.write_text(json.dumps(G.serial(G.STATE), indent=2)+"\n")


G.evaluate_profile = evaluate_profile
G.calibration = calibration
G.checkpoint = checkpoint
G.OUT = HERE/"endpoint-feasibility-corrected.json"


if __name__ == "__main__":
    signal.signal(signal.SIGXCPU, G.interrupted)
    signal.signal(signal.SIGTERM, G.interrupted)
    try:
        G.main()
    except BaseException as exc:
        G.STATE["status"] = "FAILED"
        G.STATE["exception"] = repr(exc)
        G.STATE["traceback"] = traceback.format_exc()
        checkpoint()
        raise
