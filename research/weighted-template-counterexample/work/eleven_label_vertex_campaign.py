"""Run a bounded, resumable inventory of the recorded eleven-label profiles."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from eleven_label_solver import digest
from eleven_label_vertex import solve


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, required=True)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=3)
    parser.add_argument("--solver-cpu-budget", type=float, default=80)
    parser.add_argument("--native-cpu-budget", type=float, default=95)
    args = parser.parse_args()
    source = json.loads(args.profiles.read_text())
    families = [f for f in source["degree_branch_family"] if f["n"] == 11 and (f["A"], f["T"]) in ((42, 102), (43, 101), (41, 102))]
    profiles = [p for f in families for p in f["profiles"] if p["ready_for_solver"]]
    records = {}
    for profile in profiles:
        path = args.directory / (profile["id"] + ".json")
        if path.exists():
            records[profile["id"]] = json.loads(path.read_text())

    def totals() -> tuple[float, float]:
        solver = sum(r["solver"]["cpu_seconds"] for r in records.values())
        checker = sum(r.get("checker", {}).get("cpu_seconds", 0) for r in records.values())
        return solver, solver + checker

    def save() -> None:
        solver, native = totals()
        summary = {
            "profile_source": str(args.profiles), "profile_source_sha256": digest(args.profiles),
            "profiles_expected": len(profiles), "profiles_attempted": len(records),
            "profiles_unattempted": [p["id"] for p in profiles if p["id"] not in records],
            "excluded_before_solver": [p["id"] for f in families for p in f["profiles"] if not p["ready_for_solver"]],
            "status_count": {s: sum(r["status"] == s for r in records.values()) for s in ("SAT", "UNSAT", "UNKNOWN")},
            "all_profiles_verified_unsat": len(records) == len(profiles) and all(r["status"] == "UNSAT" and r.get("proof_verified") for r in records.values()),
            "solver_cpu_seconds": solver, "native_cpu_seconds": native,
            "solver_cpu_budget": args.solver_cpu_budget, "native_cpu_budget": args.native_cpu_budget,
            "source_sha256": digest(Path(__file__)),
            "case": [{"profile": p, "result": str(args.directory / (p["id"] + ".json")),
                      "status": records[p["id"]]["status"] if p["id"] in records else "UNATTEMPTED"} for p in profiles],
        }
        args.manifest.write_text(json.dumps(summary, indent=2) + "\n")

    save()
    for profile in profiles:
        if profile["id"] in records:
            continue
        solver_used, native_used = totals()
        remaining = min(args.solver_cpu_budget - solver_used, (args.native_cpu_budget - native_used) / 2)
        if remaining < 1:
            break
        seconds = min(args.seconds, int(remaining))
        result = solve(profile["outdegrees"], profile["extra_missing_triples"], 75,
                       args.directory / profile["id"], seconds, True, seconds)
        assert result["minimum_K"] == profile["K"]
        records[profile["id"]] = result
        if result["status"] == "SAT":
            (args.directory / (profile["id"] + ".candidate.json")).write_text(json.dumps(result["template"], indent=2) + "\n")
        save()
        print(json.dumps({"profile": profile["id"], "status": result["status"],
                          "solver_cpu_seconds": result["solver"]["cpu_seconds"],
                          "proof_verified": result.get("proof_verified"),
                          "reception": result.get("reception")}), flush=True)
    save()


if __name__ == "__main__":
    main()
