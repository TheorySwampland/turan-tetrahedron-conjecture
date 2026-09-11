"""Deterministic completion of the frozen exterior incumbents; no new seeds."""

import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("exterior", HERE/"two-mark-exterior.py")
E = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(E)
INPUT = HERE/"two-mark-exterior-result.json"
EXPECTED_INPUT = "aba2380a54f6c09e29553c383fba6506a72e0df55da618e88848127537eb7097"
MAX_SWEEPS = 120
CPU_LIMIT = 12.0
WALL_LIMIT = 30.0


def main():
    started, wall = time.process_time(), time.monotonic()
    assert hashlib.sha256(INPUT.read_bytes()).hexdigest() == EXPECTED_INPUT
    original = json.loads(INPUT.read_text())
    points = {n: E.state(d["weights"], d["rows"]) for n, d in original["records"].items()}
    history = []
    stop = None
    search_started, search_wall = time.process_time(), time.monotonic()
    for n, point in points.items():
        row = {"n": int(n), "completed_sweeps": 0, "initial_H": point[-1][0], "moves": []}
        history.append(row)
        for sweep in range(MAX_SWEEPS):
            # Check between complete neighborhoods: no partial minimum is discarded.
            if time.process_time()-search_started >= CPU_LIMIT:
                stop = "cpu_limit"
                break
            if time.monotonic()-search_wall >= WALL_LIMIT:
                stop = "wall_limit"
                break
            improved, move, _ = E.neighborhood(point)
            row["completed_sweeps"] += 1
            if improved[-1][0] == point[-1][0]:
                row["termination"] = "exact_coordinate_and_single_arc_stationary"
                break
            assert improved[-1][0] < point[-1][0]
            point = improved
            points[n] = point
            row["moves"].append({"move": move, "H": point[-1][0]})
            if point[-1][0] < 0:
                certificate = E.OLD.convert(point[0], point[1], point[-1])
                candidate = {"point": E.serialize(point, {"polish_n": n, "sweep": sweep}),
                             "template": certificate}
                (HERE/"two-mark-exterior-strict-candidate.json").write_text(json.dumps(candidate, indent=2)+"\n")
                print(json.dumps({"strict_counterexample": candidate}), flush=True)
                stop = "strict_counterexample"
                break
        else:
            row["termination"] = "sweep_limit"
        row["final_H"] = point[-1][0]
        if stop:
            row["termination"] = "stopped_between_complete_sweeps_"+stop
            break
    search_cpu = time.process_time()-search_started
    search_elapsed = time.monotonic()-search_wall
    search_counts = dict(E.COUNT)
    records, four_count = {}, 0
    final_started = time.process_time()
    for n, point in points.items():
        data = E.serialize(point, {"initial_result": INPUT.name, "polished": True})
        data["template"] = E.OLD.convert(point[0], point[1], point[-1])
        four_count += data["template"]["four_multiset_count"]
        neighbor, move, detail = E.neighborhood(point, detailed=True)
        data["stationarity"] = {"minimum_neighbor_H": neighbor[-1][0],
                                "minimum_delta": neighbor[-1][0]-point[-1][0],
                                "best_move": move, "complete": True,
                                "coordinate_and_single_arc_stationary": neighbor[-1][0] == point[-1][0],
                                **detail}
        records[n] = data
    result = {"passed": True, "counterexample_found": any(p[-1][0] < 0 for p in points.values()),
              "initial_result_sha256": EXPECTED_INPUT,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "exterior_source_sha256": hashlib.sha256((HERE/"two-mark-exterior.py").read_bytes()).hexdigest(),
              "history": history, "records": records, "stop_reason": stop or "planned_points_completed",
              "search_count": search_counts, "exact_saved_four_multiset_count": four_count,
              "search_cpu_seconds": search_cpu, "search_wall_seconds": search_elapsed,
              "final_check_cpu_seconds": time.process_time()-final_started,
              "cpu_seconds": time.process_time()-started, "wall_seconds": time.monotonic()-wall,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "new_random_seeds": 0, "maximum_sweeps_per_point": MAX_SWEEPS,
              "partial_neighborhoods": 0}
    (HERE/"two-mark-exterior-polish-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("records", "history")}, indent=2))


if __name__ == "__main__":
    main()
