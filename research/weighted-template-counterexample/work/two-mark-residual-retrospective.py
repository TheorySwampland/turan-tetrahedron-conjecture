"""Exact retrospective classification; never changes the as-run conjunction."""

from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


P = module("residual_frozen", "two-mark-residual.py")
A = module("transfer_frozen", "arc-transfer-envelope-check.py")


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def main():
    started = time.process_time()
    records, count = [], Counter()
    for phase in ("probe", "guided"):
        source = json.loads((HERE/f"two-mark-residual-{phase}-result.json").read_text())
        for n, entry in sorted(source["boundary_fixtures"].items(), key=lambda item: int(item[0])):
            w, rows = entry["weights"], entry["rows"]
            m, c = entry["mark"], entry["target"]
            arcs = {(i, j) for i in range(len(w)) for j in range(len(w)) if rows[i] >> j & 1}
            scores, S = P.E.OLD.energy(w, rows)
            N, s, z, p = sum(w), w[m], w[c], entry["p"]
            u, delta = N-s-z-p, s-p
            assert (m, c) in arcs and 0 < p < s and z > 0
            actual_gap = F(S)-F(4*N**3, 9)-3*z*p*p
            assert actual_gap == F(entry["H"], 9) > 0
            gg = P.groups(w, rows, scores, m, c)
            coefficient = A.coefficients(w, arcs, m, c)
            envelope = A.lower_gap(w, arcs, m, c)
            assert envelope <= actual_gap
            merged = w.copy()
            merged[m], merged[c] = s+z, 0
            _, merged_S = P.E.OLD.energy(merged, rows)
            merged_slack = F(merged_S)-F(4*N**3, 9)-F(5*coefficient["k"]**3, 9)
            assert merged_slack >= 0 and actual_gap == envelope+merged_slack
            heavy = [i for i, mass in enumerate(w) if 3*mass > N]
            heavy_applies = len(heavy) == 2 and (m not in heavy or any(i != m and (i, m) in arcs for i in heavy))
            heavy_margin = None
            if heavy_applies:
                tau = sum(w[i] for i in heavy)-F(2*N, 3)
                heavy_margin = F(7*N, 36)*tau*tau
                assert actual_gap > heavy_margin > 0
            cyclic_mass = gg.get(1, {}).get("h", 0)
            G = 2*p*p+2*p*z+5*z*z+(p-4*z)*delta+F(5*delta*delta, 3)+u*(2*p+10*z+5*delta)-4*u*u
            small_cyclic_margin = G-18*z*cyclic_mass
            small_cyclic_applies = u <= s and small_cyclic_margin >= 0
            actual_B = sum(w[i]*(scores[i]-s) for i in range(len(w)) if i != c and (i, m) in arcs)
            shifted = w.copy()
            shifted[m] = p
            _, shifted_S = P.E.OLD.energy(shifted, rows)
            matching_endpoint_gap = F(shifted_S)-F(4*sum(shifted)**3, 9)-3*z*p*p
            actual_shift = F(delta*G, 3)+6*(actual_B-u*z)*delta
            assert matching_endpoint_gap >= 0
            assert actual_gap == matching_endpoint_gap+actual_shift
            assert actual_shift >= F(delta*small_cyclic_margin, 3)
            alternating_sequential = set(gg) == {1, 6} and (
                (2*s >= u+p and 2*z >= p) or (2*z >= u+p and 2*s >= u))
            uniform_i_to_p = uniform_p_to_i = False
            if set(gg) == {1, 7}:
                labels_i, labels_p = gg[1]["labels"], gg[7]["labels"]
                uniform_i_to_p = all((i, j) in arcs for i in labels_i for j in labels_p) and u <= 2*(s+p)
                uniform_p_to_i = all((j, i) in arcs for i in labels_i for j in labels_p) and u <= 2*s and p <= 2*u
            classifications = {
                "transfer_envelope": envelope >= 0,
                "transfer_uniform_condition": 10*coefficient["L"] >= -11*coefficient["k"]**2,
                "full_heavy_vertex_region": heavy_applies,
                "dominating_arc": cyclic_mass == 0,
                "small_cyclic_shift_region": small_cyclic_applies,
                "nonnegative_actual_shift_from_matching_endpoint": actual_shift >= 0,
                "alternating_sequential_compression": alternating_sequential,
                "001_111_uniform_I_to_P_region": uniform_i_to_p,
                "001_111_uniform_P_to_I_region": uniform_p_to_i,
            }
            for name, applies in classifications.items():
                count[name] += int(applies)
            record = {
                "phase": phase, "n": int(n), "mark": m, "target": c,
                "weights": w, "rows": rows, "tail_types": sorted(gg),
                "s": s, "z": z, "p": p, "u": u,
                "original_margin_9K_minus_5N3": -entry["H"],
                "actual_energy_gap": actual_gap,
                "cubic_endpoint_gap": F(entry["bound_minus_target"]["cubic_endpoint"]),
                "maximum_as_run_bound_gap": F(entry["maximum_bound_margin"]),
                "transfer_coefficient": coefficient, "transfer_gap": envelope,
                "merged_marked_slack": merged_slack,
                "heavy_vertices": heavy, "heavy_gap_lower": heavy_margin,
                "cyclic_intermediate_mass": cyclic_mass,
                "G": G, "small_cyclic_shift_bracket": small_cyclic_margin,
                "actual_B": actual_B, "actual_shift": actual_shift,
                "matching_endpoint_gap": matching_endpoint_gap,
                "classification": classifications,
            }
            assert record["cubic_endpoint_gap"] > 0
            records.append(record)
    paths = ("two-mark-residual-retrospective.py", "two-mark-residual.py",
             "two-mark-residual-probe-result.json", "two-mark-residual-guided-result.json",
             "arc-transfer-envelope-check.py", "arc-transfer-envelope.md",
             "pair-heavy-bound.md", "dominating-arc.md", "dominating-arc-review.md",
             "alternating-extension.md", "alternating-extension-child-review.md")
    output = {"passed": True, "scope": "retrospective on the twelve retained boundary fixtures only",
              "changed_as_run_filters": False, "numerical_search": False,
              "count": dict(count), "record": records,
              "cpu_seconds": time.process_time()-started,
              "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "timing_scope": "main body; excludes interpreter/import startup",
              "sha256": {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in paths}}
    (HERE/"two-mark-residual-retrospective.json").write_text(json.dumps(serial(output), indent=2)+"\n")
    print(json.dumps(serial(output), indent=2))


if __name__ == "__main__":
    main()
