"""Independent exact replay of the fresh pair-moment exterior campaign.

Reuses only the earlier independent receiver and arithmetic helpers. The
producer's interval, minimization, and neighborhood routines are never imported.
Every permitted integer weight transfer is examined literally.
"""

from collections import Counter
from fractions import Fraction
import importlib.util
from itertools import combinations
import json
from math import isqrt
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("independent_exterior_review", HERE/"two-mark-exterior-review.py")
R = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(R)
OLD_PAIR_REASON = R.pair_reason
EXPECTED_REVIEW = "3a62180ae9b7a2d058d1c7dc893e599e6ef61d6141119c48ab9966340da6a204"
EXPECTED_SOURCE = "624af184770e7aef6cca7b8eefdfa4666d7b3b3a304b32ba13192c1d16070af3"


def pair_reason(w, rows, d, m, c):
    reason = OLD_PAIR_REASON(w, rows, d, m, c)
    if reason is not None:
        return reason
    if 3*(sum(x*x for x in w)+2*w[m]*w[c]) <= sum(w)**2:
        return "pair_moment"
    return None


# This changes only the independent receiver's in-memory predicate.
R.pair_reason = pair_reason


def check_neighborhood(row, counts, deadline):
    w, rows = row["weights"], row["rows"]
    d, S = R.energy(w, rows)
    cc, n, N = R.triangles(rows), len(w), sum(w)
    stationarity = row["stationarity"]
    assert stationarity["complete"]
    pairs = list(combinations(range(n), 2))
    assert [r["labels"] for r in stationarity["coordinates"]] == list(map(list, pairs))
    assert [r["labels"] for r in stationarity["arc_flips"]] == list(map(list, pairs))
    best_H, best_move = row["best_pair"][0], {"kind": "stay"}
    cap, Q0 = N//3, sum(x*x for x in w)
    q_lower = (9*N*N-isqrt(32*N**4)+20)//21
    assert R.small_q(q_lower-1, N) and not R.small_q(q_lower, N)
    clipped = [min(x, cap) for x in w]
    marked_arcs = [(m, c) for m in range(n) for c in range(n)
                   if rows[m] >> c & 1 and rows[m].bit_count() != n-1]
    for (a, b), saved in zip(pairs, stationarity["coordinates"]):
        if time.process_time() > deadline:
            raise TimeoutError("independent replay CPU allocation reached")
        samples = []
        for t in range(4):
            trial = w[:]
            trial[a] += t
            trial[b] -= t
            samples.append(9*R.energy(trial, rows)[1])
        base = R.cubic(samples)
        eta = [int(i == a)-int(i == b) for i in range(n)]
        eps = [(r >> a & 1)-(r >> b & 1) for r in rows]
        categories = {}
        for tri in cc:
            key = (a in tri, b in tri)
            categories[key] = max(categories.get(key, -1), sum(clipped[j] for j in tri))
        global_points = []
        for t in range(1-w[a], w[b]):
            counts["literal_integer_transfers"] += 1
            Q = Q0+2*(w[a]-w[b])*t+2*t*t
            if Q < q_lower or 5*Q >= 3*N*N:
                continue
            nineS = R.evaluate(base, t)
            if nineS >= 5*N**3:
                continue
            ca = min(w[a]+t, cap)-clipped[a]
            cb = min(w[b]-t, cap)-clipped[b]
            if categories and 60*(N-max(v+ia*ca+ib*cb for (ia, ib), v in categories.items())) <= N:
                continue
            global_points.append((t, nineS, Q))
        advertised = {(r["mark"], r["target"]): r for r in saved["pieces"]}
        assert len(advertised) == len(saved["pieces"])
        expected_pieces = set()
        line_minimum = None
        for m, c in marked_arcs:
            p0, slope = d[m]-w[c], eps[m]-eta[c]
            feasible, minimum = [], None
            for t, nineS, Q in global_points:
                s, z, p = w[m]+eta[m]*t, w[c]+eta[c]*t, p0+slope*t
                if p < 1 or s-p < 1:
                    continue
                y, dc = s-p, d[c]+eps[c]*t
                if 5*y**3+27*z*(s*(z-2*dc)-y*y) >= 0:
                    continue
                if 3*(Q+2*s*z) <= N*N:
                    counts["marked_integer_points_removed_by_pair_moment"] += 1
                    continue
                feasible.append(t)
                candidate = (nineS-4*N**3-27*z*p*p, abs(t), t)
                minimum = candidate if minimum is None or candidate < minimum else minimum
            if not feasible:
                continue
            counts["feasible_marked_integer_points"] += len(feasible)
            counts["complete_marked_transfer_domains"] += 1
            expected_pieces.add((m, c))
            piece = advertised[m, c]
            assert piece["intervals"] == R.intervals(feasible)
            polynomial = R.cubic([R.evaluate(base, t)-4*N**3-27*(w[c]+eta[c]*t)*(p0+slope*t)**2 for t in range(4)])
            assert piece["polynomial"] == polynomial
            pairq_samples = [Q0+2*(w[a]-w[b])*t+2*t*t+2*(w[m]+eta[m]*t)*(w[c]+eta[c]*t) for t in range(4)]
            pairq_poly = R.cubic(pairq_samples)
            assert pairq_poly[-1] == 0 and piece["pair_moment_polynomial"] == pairq_poly[:3]
            assert piece["minimum"] == list(minimum)
            candidate = (*minimum, m, c)
            line_minimum = candidate if line_minimum is None or candidate < line_minimum else line_minimum
        assert expected_pieces == set(advertised)
        assert R.as_list(line_minimum) == saved["minimum"]
        if line_minimum is not None and line_minimum[0] < best_H:
            best_H = line_minimum[0]
            best_move = {"kind": "coordinate", "labels": [a, b], "transfer": line_minimum[2],
                         "selected_mark": list(line_minimum[3:])}
        counts["complete_coordinate_lines"] += 1
    for (a, b), saved in zip(pairs, stationarity["arc_flips"]):
        rr = rows[:]
        rr[a] ^= 1 << b
        rr[b] ^= 1 << a
        ds, SS = R.energy(w, rr)
        raw = R.selection(w, rr, ds, SS, False)
        chosen = R.selection(w, rr, ds, SS, True)
        assert R.as_list(chosen) == saved["minimum"] and R.as_list(raw) == saved["raw_minimum"]
        assert R.global_reasons(w, SS, R.triangles(rr)) == saved["global_rejection"]
        assert saved["raw_pair_rejection"] == (pair_reason(w, rr, ds, raw[1], raw[2]) if raw else "no_eligible_pair")
        if chosen is not None and chosen[0] < best_H:
            best_H, best_move = chosen[0], {"kind": "single_arc", "labels": [a, b]}
        counts["complete_single_arc_neighbors"] += 1
    assert stationarity["minimum_neighbor_H"] == best_H
    assert stationarity["minimum_delta"] == best_H-row["best_pair"][0]
    assert stationarity["best_move"] == best_move
    assert stationarity["coordinate_and_single_arc_stationary"] == (best_H == row["best_pair"][0])
    counts["complete_stationarity_records"] += 1


def check_history(result, counts):
    history = result["history"]
    assert result["planned_seed_slots"] == result["started_seed_slots"] == result["screen_passing_starts"] == len(history) == 6
    assert [h["n"] for h in history] == list(range(7, 13))
    total_lines = 0
    for h in history:
        record = result["records"][str(h["n"])]
        assert h["termination"] == "exact_coordinate_and_single_arc_stationary"
        assert h["completed_sweeps"] == len(h["moves"])+1 <= result["maximum_sweeps_per_start"]
        assert 1 <= h["seed_attempts"] <= 256
        assert h["final_H"] == record["best_pair"][0]
        previous = h["initial_H"]
        for move in h["moves"]:
            assert move["H"] < previous
            previous = move["H"]
        assert previous == h["final_H"]
        total_lines += h["completed_sweeps"]*h["n"]*(h["n"]-1)//2
        counts["reported_completed_sweeps"] += h["completed_sweeps"]
        counts["reported_seed_attempts"] += h["seed_attempts"]
        counts["reported_accepted_moves"] += len(h["moves"])
    assert result["search_count"] == {"coordinate_lines": total_lines, "single_arc_neighbors": total_lines}
    assert result["partial_neighborhoods"] == 0 and result["stop_reason"] == "planned_points_completed"


def main():
    started = time.process_time()
    assert R.digest(HERE/"two-mark-exterior-review.py") == EXPECTED_REVIEW
    path = HERE/"two-mark-exterior-pair-result.json"
    result = json.loads(path.read_text())
    previous = json.loads((HERE/"two-mark-exterior-review.json").read_text())
    assert R.digest(HERE/"two-mark-exterior-pair.py") == result["source_sha256"] == EXPECTED_SOURCE
    assert R.digest(HERE/"two-mark-exterior.py") == result["exterior_source_sha256"] == previous["producer_sha256"]
    for name, expected in previous["dependency_sha256"].items():
        assert R.digest(HERE/name) == expected
    counts, records = Counter(), []
    check_history(result, counts)
    for n, record in result["records"].items():
        assert record["N"] == 720 and len(record["weights"]) == int(n)
        R.check_record(record, counts)
        w, (H, m, c) = record["weights"], record["best_pair"]
        pairq = sum(x*x for x in w)+2*w[m]*w[c]
        assert pairq == record["pair_q_numerator"] and 3*pairq > 720**2 and H > 0
        check_neighborhood(record, counts, started+0.90)
        records.append({"labels": int(n), "H": H, "pair_moment": str(Fraction(pairq, 720**2)),
                        "density": record["template"]["density"], "integer_stationary": True})
    assert counts["retained_four_multisets"] == result["exact_saved_four_multiset_count"]
    assert result["passed"] and not result["counterexample_found"]
    answer = {"passed": True, "count": dict(counts), "records": records,
              "result_sha256": R.digest(path), "producer_sha256": EXPECTED_SOURCE,
              "exterior_producer_sha256": result["exterior_source_sha256"],
              "review_source_sha256": R.digest(Path(__file__)),
              "independent_helper_sha256": EXPECTED_REVIEW,
              "dependency_sha256": previous["dependency_sha256"],
              "cpu_seconds": time.process_time()-started,
              "numerical_search_performed": False, "producer_routines_imported": False,
              "scope": "All six retained certificates and every saved integer-transfer/marked-arc domain, polynomial, minimum, and single-arc neighbor. Search history counters and monotonicity checked; intermediate search states and calibration were not replayed."}
    Path(__file__).with_suffix(".json").write_text(json.dumps(answer, indent=2)+"\n")
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    main()
