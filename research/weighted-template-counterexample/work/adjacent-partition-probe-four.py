"""Bounded four-type continuation of the original partition relaxation."""

from __future__ import annotations

import argparse
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
from random import Random
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = spec_from_file_location("original_probe", HERE / "adjacent-partition-probe.py")
probe = module_from_spec(SPEC)
SPEC.loader.exec_module(probe)
probe.PARTITIONS[4] = tuple(probe.exact.partitions(range(4)))
assert len(probe.PARTITIONS[4]) == 15


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cpu-seconds", type=float, default=10.2)
    parser.add_argument("--wall-seconds", type=float, default=20)
    parser.add_argument("--seed", type=int, default=963041)
    parser.add_argument("--output", type=Path, default=HERE / "adjacent-partition-probe-four-result.json")
    args = parser.parse_args()
    rng = Random(args.seed)
    started, wall0 = time.process_time(), time.monotonic()
    families = list(combinations(range(8), 4))
    best, counts = {}, {s: {"started": 0, "completed": 0, "evaluations": 0} for s in families}
    evaluations = restarts = 0
    minmass = 1e-5

    def expired():
        return time.process_time()-started >= args.cpu_seconds or time.monotonic()-wall0 >= args.wall_seconds

    while not expired():
        types = families[restarts % len(families)]
        counts[types]["started"] += 1
        old = best.get(types)
        if old and rng.random() < .7:
            masses, ratios, parameters = [list(old[key]) for key in ("masses", "ratios", "parameters")]
        else:
            raw = [rng.random()**2+.001 for _ in range(7)]
            if restarts % 3 == 0:
                raw[:3] = [v*.02 for v in raw[:3]]
            masses = [minmass+(1-7*minmass)*v/sum(raw) for v in raw]
            ratios = [rng.choice((1.0, .5, 1/3, .25, rng.random())) for _ in range(4)]
            parameters = [rng.choice((-1.0, 1.0)) for _ in range(6)]
        value, _, _, _ = probe.evaluate(types, masses, ratios, parameters)
        evaluations += 1
        counts[types]["evaluations"] += 1
        if old is None or value > old["upper_value"]:
            best[types] = {"types": list(types), "masses": masses[:], "ratios": ratios[:],
                           "parameters": parameters[:], "upper_value": value}
        completed = True
        for step in range(400):
            scale = .06*(.00001/.06)**((step % 200)/199)
            mm, rr, ff = masses[:], ratios[:], parameters[:]
            category = rng.randrange(5)
            if category < 3:
                i, j = rng.sample(range(7), 2)
                change = max(minmass-mm[i], min(mm[j]-minmass, rng.uniform(-scale, scale)))
                mm[i] += change
                mm[j] -= change
            elif category == 3:
                i = rng.randrange(4)
                rr[i] = max(.00001, min(1.0, rr[i]+rng.uniform(-2*scale, 2*scale)))
            else:
                i = rng.randrange(6)
                ff[i] = max(-1.0, min(1.0, ff[i]+rng.uniform(-4*scale, 4*scale)))
                if rng.random() < .04:
                    ff[i] *= -1
            proposal, _, _, _ = probe.evaluate(types, mm, rr, ff)
            evaluations += 1
            counts[types]["evaluations"] += 1
            if proposal > value:
                masses, ratios, parameters, value = mm, rr, ff, proposal
            if value > best[types]["upper_value"]:
                best[types] = {"types": list(types), "masses": masses[:], "ratios": ratios[:],
                               "parameters": parameters[:], "upper_value": value}
            if evaluations % 32 == 0 and expired():
                completed = step == 399
                break
        counts[types]["completed"] += int(completed)
        restarts += 1
    search_cpu = time.process_time()-started
    winners = sorted(best.values(), key=lambda row: row["upper_value"], reverse=True)
    # Retain one exact rational incumbent for every visited support.
    exact_winners = [probe.verify(*probe.rationalize(row)) for row in winners]
    result = {
        "arguments": vars(args) | {"output": str(args.output)},
        "objective": "Original old-I energy relaxation; minimum over all 15 partitions; original core offset retained",
        "family_count": len(best), "possible_family_count": len(families),
        "restarts": restarts, "completed_restarts": sum(c["completed"] for c in counts.values()),
        "evaluations": evaluations,
        "per_family_counts": {",".join(map(str, s)): c for s, c in counts.items()},
        "floating_winners": winners, "exact_winners": exact_winners,
        "positive_exact_count": sum(row["positive_relaxation_gap"] for row in exact_winners),
        "search_cpu_seconds": search_cpu, "cpu_seconds": time.process_time()-started,
        "wall_seconds": time.monotonic()-wall0,
        "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "source_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in
            (Path(__file__).resolve(), HERE / "adjacent-partition-probe.py",
             HERE / "adjacent-flow-obstacle-check.py", HERE / "adjacent-type-energy-check.py")},
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({key: result[key] for key in
        ("family_count", "restarts", "completed_restarts", "evaluations", "cpu_seconds", "wall_seconds", "positive_exact_count")}
        | {"best_float": winners[0]["upper_value"], "best_exact_margin": exact_winners[0]["strongest_margin"]}, indent=2))


if __name__ == "__main__":
    main()
