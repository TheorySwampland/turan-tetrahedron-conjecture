"""Independent literal integer-neighborhood replay; no optimization or search.

The producer's polynomial interval and critical-root routines are not imported.
Every integer transfer is examined, with direct cubic interpolation and an
independent full receiver for every retained converted certificate.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from math import isqrt
from pathlib import Path
import time

from template import inspect


HERE = Path(__file__).resolve().parent
INITIAL = HERE / "two-mark-exterior-result.json"
POLISHED = HERE / "two-mark-exterior-polish-result.json"
DIAGNOSTIC = HERE / "two-mark-exterior-diagnostic-result.json"
EXPECTED_INITIAL = "aba2380a54f6c09e29553c383fba6506a72e0df55da618e88848127537eb7097"
EXPECTED_POLISHED = "00d535c810bbac2666a99b752cf3d5b753f04421b37832fd1d7017c55a203f53"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def energy(w, rows):
    d = [sum(w[j] for j in range(len(w)) if row >> j & 1) for row in rows]
    return d, sum(x**3 + 3*x*v*v for x, v in zip(w, d))


def triangles(rows):
    return [t for t in combinations(range(len(rows)), 3)
            if all(sum(rows[i] >> j & 1 for j in t) == 1 for i in t)]


def distance(w, cc):
    N = sum(w)
    return min((2*(N-sum(min(w[i], N//3) for i in t)), t) for t in cc) if cc else (None, None)


def small_q(Q, N):
    a = 9*N*N-21*Q
    return a >= 0 and a*a >= 32*N**4


def global_reasons(w, S, cc):
    N, Q = sum(w), sum(x*x for x in w)
    dist = distance(w, cc)[0]
    return (["cycle_ball"] if dist is not None and 30*dist <= N else []) + (
        ["energy"] if 9*S >= 5*N**3 else []) + (
        ["small_q"] if small_q(Q, N) else []) + (
        ["large_q"] if 5*Q >= 3*N*N else [])


def pair_reason(w, rows, d, m, c):
    p = d[m]-w[c]
    if not rows[m] >> c & 1 or not 0 < p < w[m]:
        return "ineligible"
    if w[m]+d[m] == sum(w):
        return "source"
    y = w[m]-p
    if 5*y**3+27*w[c]*(w[m]*(w[c]-2*d[c])-y*y) >= 0:
        return "marked_reversal"
    return None


def selection(w, rows, d, S, filtered):
    if filtered and global_reasons(w, S, triangles(rows)):
        return None
    candidates = []
    for m, row in enumerate(rows):
        for c in range(len(w)):
            p = d[m]-w[c]
            if row >> c & 1 and 0 < p < w[m]:
                if not filtered or pair_reason(w, rows, d, m, c) is None:
                    candidates.append((9*S-4*sum(w)**3-27*w[c]*p*p, m, c))
    return min(candidates) if candidates else None


def as_list(value):
    return list(value) if value is not None else None


def check_record(row, counts):
    w, rows = row["weights"], row["rows"]
    n, N = len(w), sum(w)
    assert min(w) > 0 and N == row["N"] and N % 3 == 0
    assert len(rows) == n and all(0 <= r < 1 << n and not r >> i & 1 for i, r in enumerate(rows))
    assert all(((rows[i] >> j) & 1)+((rows[j] >> i) & 1) == 1 for i, j in combinations(range(n), 2))
    d, S = energy(w, rows)
    assert d == row["scores"] and S == row["S"]
    assert sum(x*x for x in w) == row["q_numerator"]
    cc = triangles(rows)
    dist, closest = distance(w, cc)
    assert dist == row["minimum_cycle_distance"] and as_list(closest) == row["closest_cycle"]
    assert dist is None or 30*dist > N
    assert global_reasons(w, S, cc) == row["global_rejection"]
    assert as_list(selection(w, rows, d, S, True)) == row["filtered_best_pair"]
    H, m, c = row["best_pair"]
    p = d[m]-w[c]
    assert rows[m] >> c & 1 and 0 < p < w[m]
    assert H == 9*S-4*N**3-27*w[c]*p*p
    assert pair_reason(w, rows, d, m, c) == row["pair_rejection"]
    cert = row["template"]
    reception = inspect({"weights": cert["weights"], "edges": cert["edges"]})
    assert reception["valid"] and reception["Q"] == cert["N"] == N
    assert reception["K"] == cert["K"] == N**3-S+3*w[c]*p*p
    assert reception["margin_9K_minus_5Q3"] == cert["margin"] == -H
    assert reception["density"] == cert["density"]
    assert reception["checked_four_label_multisets"] == cert["four_multiset_count"]
    tail = [j for j in range(n) if j not in (m, c)]
    assert cert["weights"] == [p, w[m]-p, w[c]] + [w[j] for j in tail]
    parent = [m, m, c]+tail
    expected_arcs = {(1, 2)}
    for a, b in combinations(range(n+1), 2):
        if a < 3 and b < 3:
            continue
        expected_arcs.add((a, b) if rows[parent[a]] >> parent[b] & 1 else (b, a))
    assert set(map(tuple, cert["arcs"])) == expected_arcs
    repeated = {tuple(sorted((a, a, b))) for a, b in expected_arcs}
    distinct = {t for t in combinations(range(n+1), 3)
                if all(sum((a, b) in expected_arcs for b in t) <= 1 for a in t)}
    assert set(map(tuple, cert["edges"])) == repeated | distinct
    counts["retained_certificates"] += 1
    counts["retained_four_multisets"] += reception["checked_four_label_multisets"]
    return d, S, cc


def cubic(samples):
    v0, v1, v2, v3 = samples
    six_a = v3-3*v2+3*v1-v0
    assert six_a % 6 == 0
    a = six_a//6
    twice_b = v2-2*v1+v0-6*a
    assert twice_b % 2 == 0
    b = twice_b//2
    return [v0, v1-v0-a-b, b, a]


def evaluate(poly, t):
    return ((poly[3]*t+poly[2])*t+poly[1])*t+poly[0]


def intervals(points):
    result = []
    for t in points:
        if result and result[-1][1]+1 == t:
            result[-1][1] = t
        else:
            result.append([t, t])
    return result


def check_neighborhood(row, counts, deadline):
    w, rows = row["weights"], row["rows"]
    d, S = energy(w, rows)
    cc, n, N = triangles(rows), len(w), sum(w)
    stationarity = row["stationarity"]
    assert stationarity["complete"]
    pairs = list(combinations(range(n), 2))
    assert [r["labels"] for r in stationarity["coordinates"]] == list(map(list, pairs))
    assert [r["labels"] for r in stationarity["arc_flips"]] == list(map(list, pairs))
    best_H, best_move = row["best_pair"][0], {"kind": "stay"}
    cap, Q0 = N//3, sum(x*x for x in w)
    q_lower = (9*N*N-isqrt(32*N**4)+20)//21
    assert small_q(q_lower-1, N) and not small_q(q_lower, N)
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
            samples.append(9*energy(trial, rows)[1])
        base = cubic(samples)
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
            nineS = evaluate(base, t)
            if nineS >= 5*N**3:
                continue
            ca = min(w[a]+t, cap)-clipped[a]
            cb = min(w[b]-t, cap)-clipped[b]
            if categories and 60*(N-max(v+ia*ca+ib*cb for (ia, ib), v in categories.items())) <= N:
                continue
            global_points.append((t, nineS))
        advertised = {(r["mark"], r["target"]): r for r in saved["pieces"]}
        assert len(advertised) == len(saved["pieces"])
        expected_pieces = set()
        line_minimum = None
        for m, c in marked_arcs:
            p0, slope = d[m]-w[c], eps[m]-eta[c]
            feasible = []
            minimum = None
            for t, nineS in global_points:
                s, z, p = w[m]+eta[m]*t, w[c]+eta[c]*t, p0+slope*t
                if p < 1 or s-p < 1:
                    continue
                y, dc = s-p, d[c]+eps[c]*t
                if 5*y**3+27*z*(s*(z-2*dc)-y*y) >= 0:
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
            assert piece["intervals"] == intervals(feasible)
            polynomial = cubic([evaluate(base, t)-4*N**3-27*(w[c]+eta[c]*t)*(p0+slope*t)**2 for t in range(4)])
            assert piece["polynomial"] == polynomial
            assert piece["minimum"] == list(minimum)
            candidate = (*minimum, m, c)
            line_minimum = candidate if line_minimum is None or candidate < line_minimum else line_minimum
        assert expected_pieces == set(advertised)
        assert as_list(line_minimum) == saved["minimum"]
        if line_minimum is not None and line_minimum[0] < best_H:
            best_H = line_minimum[0]
            best_move = {"kind": "coordinate", "labels": [a, b], "transfer": line_minimum[2],
                         "selected_mark": list(line_minimum[3:])}
        counts["complete_coordinate_lines"] += 1
    for (a, b), saved in zip(pairs, stationarity["arc_flips"]):
        rr = rows[:]
        rr[a] ^= 1 << b
        rr[b] ^= 1 << a
        ds, SS = energy(w, rr)
        raw = selection(w, rr, ds, SS, False)
        chosen = selection(w, rr, ds, SS, True)
        assert as_list(chosen) == saved["minimum"] and as_list(raw) == saved["raw_minimum"]
        assert global_reasons(w, SS, triangles(rr)) == saved["global_rejection"]
        assert saved["raw_pair_rejection"] == (pair_reason(w, rr, ds, raw[1], raw[2]) if raw else "no_eligible_pair")
        if chosen is not None and chosen[0] < best_H:
            best_H, best_move = chosen[0], {"kind": "single_arc", "labels": [a, b]}
        counts["complete_single_arc_neighbors"] += 1
    assert stationarity["minimum_neighbor_H"] == best_H
    assert stationarity["minimum_delta"] == best_H-row["best_pair"][0]
    assert stationarity["best_move"] == best_move
    assert stationarity["coordinate_and_single_arc_stationary"] == (best_H == row["best_pair"][0])
    counts["complete_stationarity_records"] += 1


def main():
    started = time.process_time()
    assert digest(INITIAL) == EXPECTED_INITIAL and digest(POLISHED) == EXPECTED_POLISHED
    initial, polished = json.loads(INITIAL.read_text()), json.loads(POLISHED.read_text())
    assert digest(HERE/"two-mark-exterior.py") == initial["source_sha256"] == polished["exterior_source_sha256"]
    assert digest(HERE/"two-mark-exterior-polish.py") == polished["source_sha256"]
    assert polished["initial_result_sha256"] == EXPECTED_INITIAL
    for name, expected in initial["dependencies"].items():
        assert digest(HERE/name) == expected
    counts = Counter()
    for collection in (initial["records"], initial["raw_records"], polished["records"]):
        for record in collection.values():
            assert record["N"] == 720
            check_record(record, counts)
    assert counts["retained_four_multisets"] == initial["exact_saved_four_multiset_count"]+polished["exact_saved_four_multiset_count"]
    diagnostic = json.loads(DIAGNOSTIC.read_text())
    assert diagnostic["input_sha256"] == EXPECTED_POLISHED
    assert digest(HERE/"two-mark-exterior-diagnostic.py") == diagnostic["source_sha256"]
    assert diagnostic["exterior_source_sha256"] == initial["source_sha256"]
    pair_moments = []
    for n, record in polished["records"].items():
        w, (_, m, c) = record["weights"], record["best_pair"]
        pair_q = sum(x*x for x in w)+2*w[m]*w[c]
        assert 3*pair_q < sum(w)**2
        pair_moments.append({"kind": "polished", "labels": int(n),
                             "pair_moment": str(Fraction(pair_q, sum(w)**2))})
    before_diagnostic = counts["retained_four_multisets"]
    for record in diagnostic["records"]:
        w, rows, m, c = record["weights"], record["rows"], record["mark"], record["target"]
        old = polished["records"][str(record["initial_size"])]
        assert rows == old["rows"] and [m, c] == old["best_pair"][1:]
        expected = [120*x for x in old["weights"]]
        expected[m] += 1
        expected[c] -= 1
        assert w == expected and record["step_in_old_units"] == "1/120"
        N, cc = sum(w), triangles(rows)
        d, S = energy(w, rows)
        H = 9*S-4*N**3-27*w[c]*(d[m]-w[c])**2
        assert (d, S, H) == (record["scores"], record["S"], record["H"])
        assert H > 0 and Fraction(H, 120**3) < old["best_pair"][0] == record["original_H"]
        assert record["H_change_in_old_units"] == str(Fraction(H, 120**3)-record["original_H"])
        assert record["normalized_H"] == str(Fraction(H, N**3))
        assert global_reasons(w, S, cc) == [] and pair_reason(w, rows, d, m, c) is None
        dist, closest = distance(w, cc)
        assert record["minimum_cycle_distance"] == dist and record["all_screens_pass"]
        a, b = sorted((m, c))
        signed = 1 if m == a else -1
        assert record["original_coordinate_direction"] == signed
        line = next(r for r in old["stationarity"]["coordinates"] if r["labels"] == [a, b])
        piece = next(r for r in line["pieces"] if (r["mark"], r["target"]) == (m, c))
        assert record["original_coordinate_polynomial"] == piece["polynomial"]
        assert H == sum(coefficient*signed**i*120**(3-i) for i, coefficient in enumerate(piece["polynomial"]))
        wrapper = dict(record, N=N, best_pair=[H, m, c],
                       filtered_best_pair=as_list(selection(w, rows, d, S, True)),
                       q_numerator=sum(x*x for x in w), global_rejection=[], pair_rejection=None,
                       closest_cycle=as_list(closest))
        check_record(wrapper, counts)
        pair_q = sum(x*x for x in w)+2*w[m]*w[c]
        old_pair_q = sum(x*x for x in old["weights"])+2*old["weights"][m]*old["weights"][c]
        assert pair_q == 120**2*old_pair_q and 3*pair_q < N*N
        pair_moments.append({"kind": "fractional_descent", "labels": record["initial_size"],
                             "pair_moment": str(Fraction(pair_q, N*N))})
    assert counts["retained_four_multisets"]-before_diagnostic == diagnostic["exact_four_multiset_count"]
    completed = []
    cutoff = None
    try:
        for n, record in polished["records"].items():
            check_neighborhood(record, counts, started+2.70)
            completed.append(int(n))
    except TimeoutError as error:
        cutoff = str(error)
    result = {"passed": cutoff is None, "cpu_cutoff": cutoff, "count": dict(counts),
              "completed_stationarity_sizes": completed,
              "initial_result_sha256": EXPECTED_INITIAL, "polished_result_sha256": EXPECTED_POLISHED,
              "producer_sha256": initial["source_sha256"], "polish_producer_sha256": polished["source_sha256"],
              "dependency_sha256": initial["dependencies"], "review_source_sha256": digest(Path(__file__)),
              "diagnostic_result_sha256": digest(DIAGNOSTIC),
              "diagnostic_source_sha256": diagnostic["source_sha256"],
              "retrospective_pair_moments": pair_moments,
              "pair_moment_filter_used_by_campaign": False,
              "cpu_seconds": time.process_time()-started, "numerical_search_performed": False,
              "primary_interval_or_neighborhood_routines_called": False,
              "scope": "All 21 retained templates, including three fractional descents; literal integer-transfer and single-arc neighborhoods at six polished states."}
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
