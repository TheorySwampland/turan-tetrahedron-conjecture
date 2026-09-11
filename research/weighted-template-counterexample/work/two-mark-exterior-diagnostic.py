"""Exact fractional descent fixtures from integer-stationary exterior points."""

from fractions import Fraction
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
INPUT = HERE/"two-mark-exterior-polish-result.json"
EXPECTED_INPUT = "00d535c810bbac2666a99b752cf3d5b753f04421b37832fd1d7017c55a203f53"
DENOMINATOR = 120


def main():
    started = time.process_time()
    assert hashlib.sha256(INPUT.read_bytes()).hexdigest() == EXPECTED_INPUT
    original = json.loads(INPUT.read_text())
    records = []
    for n in ("8", "10", "11"):
        data = original["records"][n]
        oldH, m, c = data["best_pair"]
        weights = [DENOMINATOR*w for w in data["weights"]]
        # Increase M by 1/120 and decrease c by 1/120 in the old normalization.
        weights[m] += 1
        weights[c] -= 1
        rows = data["rows"]
        scores = [sum(weights[j] for j in range(len(weights)) if rows[i] >> j & 1)
                  for i in range(len(weights))]
        S = sum(w**3+3*w*d*d for w, d in zip(weights, scores))
        N = sum(weights)
        p = scores[m]-weights[c]
        H = 9*S-4*N**3-27*weights[c]*p*p
        assert min(weights) > 0 and 0 < p < weights[m]
        assert H > 0 and Fraction(H, DENOMINATOR**3) < oldH
        assert not E.status(weights, rows, scores, S)
        assert E.pair_reason(weights, rows, scores, m, c) is None
        a, b = sorted((m, c))
        signed_step = 1 if m == a else -1
        line = next(v for v in data["stationarity"]["coordinates"] if v["labels"] == [a, b])
        piece = next(v for v in line["pieces"] if v["mark"] == m and v["target"] == c)
        poly = piece["polynomial"]
        predicted = sum(coefficient*signed_step**i*DENOMINATOR**(3-i)
                        for i, coefficient in enumerate(poly))
        assert predicted == H
        certificate = E.OLD.convert(weights, rows, (H, m, c))
        records.append({"initial_size": int(n), "original_H": oldH,
                        "step_in_old_units": str(Fraction(1, DENOMINATOR)),
                        "weights": weights, "rows": rows, "mark": m, "target": c,
                        "scores": scores, "S": S, "H": H,
                        "H_change_in_old_units": str(Fraction(H, DENOMINATOR**3)-oldH),
                        "original_coordinate_polynomial": poly,
                        "original_coordinate_direction": signed_step,
                        "normalized_H": str(Fraction(H, N**3)),
                        "minimum_cycle_distance": E.distance(weights, E.cycles(rows))[0],
                        "all_screens_pass": True, "template": certificate})
    result = {"passed": True, "numerical_search": False,
              "interpretation": "integer coordinate stationarity does not imply real stationarity",
              "records": records, "input_sha256": EXPECTED_INPUT,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "exterior_source_sha256": hashlib.sha256((HERE/"two-mark-exterior.py").read_bytes()).hexdigest(),
              "cpu_seconds": time.process_time()-started,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "exact_four_multiset_count": sum(r["template"]["four_multiset_count"] for r in records)}
    (HERE/"two-mark-exterior-diagnostic-result.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "records"}, indent=2))


if __name__ == "__main__":
    main()
