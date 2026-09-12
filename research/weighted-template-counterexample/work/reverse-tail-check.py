"""Exact collapse identities and fixed actual fixtures for the 010/111 theorem."""

from fractions import Fraction as F
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
from time import process_time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from template import inspect

DEPENDENCY = HERE / "quantitative-pair-check.py"
spec = spec_from_file_location("reverse_tail_exact_polynomial", DEPENDENCY)
poly_module = module_from_spec(spec)
spec.loader.exec_module(poly_module)
P = poly_module.Poly


def symbolic_checks():
    x, y, z, t, sr = (P.var(i) for i in range(5))
    r = x + z + t
    n = y + r
    fr = r**3 - sr
    original = fr + 3*y*(y+2*x)*(z+t)
    ft = n**3-y**3-3*y*r*r-sr
    square = 6*y*(x-F(1,2)*r+F(1,4)*y)**2
    positive = F(1,72)*y*(13*y*y+12*y*r+12*r*r)
    identities = {
        "source_collapse_correction": original-ft-3*x*y*(2*r-y-2*x),
        "exact_deficit_decomposition": F(5,9)*n**3-original
            -(sr-F(4,9)*r**3)-square-positive,
    }
    assert all(not value.c for value in identities.values())
    return list(identities)


def saturation(weights, arcs):
    edges = {tuple(sorted((i, i, j))) for i, j in arcs}
    edges.update(triple for triple in combinations(range(len(weights)), 3)
                 if not any(all((i, j) in arcs for j in triple if j != i)
                            for i in triple))
    return edges


def receive(weights, arcs, counts):
    edges = saturation(weights, arcs)
    payload = {"weights": weights, "edges": [list(edge) for edge in sorted(edges)]}
    if not sum(weights):
        counts["zero_total_homogeneous_objects"] += 1
        return 0, {"certificate": payload, "status": "homogeneous zero; no density or receiver call"}
    answer = inspect(payload)
    assert answer["valid"]
    direct = sum((6 if len(set(edge)) == 3 else 3)
                 * weights[edge[0]]*weights[edge[1]]*weights[edge[2]] for edge in edges)
    assert answer["K"] == direct
    counts["receiver_objects"] += 1
    counts["four_label_multisets"] += answer["checked_four_label_multisets"]
    return direct, {"certificate": payload, "receiver": answer}


def fixture(name, core, incoming, outgoing, cross, counts):
    x, y, z = core
    tail = incoming + outgoing
    ni = len(incoming)
    types = [2]*ni + [7]*len(outgoing)
    tail_arcs = set()
    for group in (list(range(ni)), list(range(ni, len(tail)))):
        for k, i in enumerate(group):
            for j in group[k+1:]:
                tail_arcs.add((j, i) if len(group) == 3 and i == group[0] and j == group[2]
                              else (i, j))
    assert len(cross) == ni and all(len(row) == len(outgoing) for row in cross)
    for i, row in enumerate(cross):
        for k, forward in enumerate(row):
            j = ni + k
            tail_arcs.add((i, j) if forward else (j, i))

    original_arcs = {(1, 2)} | {(i+3, j+3) for i, j in tail_arcs}
    for k, sigma in enumerate(types, 3):
        for i in range(3):
            original_arcs.add((i, k) if sigma >> (2-i) & 1 else (k, i))
    original_weights = list(core) + tail
    value, original = receive(original_weights, original_arcs, counts)

    s = x + z
    r = s + sum(tail)
    n = y + r
    r_weights = [s] + tail
    r_arcs = {(i+1, j+1) for i, j in tail_arcs}
    r_arcs.update((i+1, 0) if sigma == 2 else (0, i+1)
                  for i, sigma in enumerate(types))
    fr, remainder = receive(r_weights, r_arcs, counts)
    scores = [sum(r_weights[j] for a, j in r_arcs if a == i)
              for i in range(len(r_weights))]
    sr = sum(w**3+3*w*d*d for w, d in zip(r_weights, scores))
    assert fr == r**3-sr

    t_weights = [y] + r_weights
    t_arcs = {(i+1, j+1) for i, j in r_arcs} | {(0, j) for j in range(1, len(t_weights))}
    ft, source_tournament = receive(t_weights, t_arcs, counts)
    assert ft == n**3-y**3-3*y*r*r-sr
    assert value == fr+3*y*(y+2*x)*(z+sum(tail))
    assert value-ft == 3*x*y*(2*r-y-2*x)

    ordinary_gap = sr-F(4,9)*r**3
    square = 6*y*(F(x)-F(r,2)+F(y,4))**2
    positive = F(y*(13*y*y+12*y*r+12*r*r), 72)
    deficit = F(5,9)*n**3-value
    assert ordinary_gap >= 0 and square >= 0 and positive >= 0
    assert deficit == ordinary_gap+square+positive
    if y > 0:
        assert deficit > 0
    counts["fixtures"] += 1
    if deficit == 0:
        counts["homogeneous_equality_fixtures"] += 1
    return {"name": name, "tail_types": types, "tail_arcs": sorted(tail_arcs),
            "original": original, "remainder_tournament": remainder, "source_tournament": source_tournament,
            "x": x, "y": y, "z": z, "r": r, "N": n, "S_R": sr,
            "ordinary_gap": ordinary_gap, "square": square, "positive_term": positive,
            "deficit": deficit}


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(item) for item in value]
    return value


def main():
    started = process_time()
    identities = symbolic_checks()
    counts = {"fixtures": 0, "receiver_objects": 0, "four_label_multisets": 0,
              "zero_total_homogeneous_objects": 0, "homogeneous_equality_fixtures": 0}
    specifications = [
        ("empty_tail", (1, 2, 3), [], [], []),
        ("only_010", (2, 3, 1), [1, 2], [], [[], []]),
        ("only_111", (2, 3, 1), [], [1, 2], []),
        ("cross_010_to_111", (3, 2, 1), [2], [1], [[True]]),
        ("cross_111_to_010", (3, 2, 1), [2], [1], [[False]]),
        ("mixed_cross_and_internal_cycle", (3, 4, 2), [1, 2, 3], [2, 1],
         [[True, False], [False, True], [True, True]]),
        ("zero_a", (0, 2, 3), [2], [1], [[False]]),
        ("zero_c", (3, 2, 0), [2], [1], [[True]]),
        ("zero_b_balanced_cycle_equality", (1, 0, 1), [2], [2], [[False]]),
        ("only_b_positive", (0, 2, 0), [], [], []),
        ("zero_total_homogeneous", (0, 0, 0), [], [], []),
    ]
    fixtures = [fixture(*args, counts) for args in specifications]
    assert fixtures[8]["deficit"] == fixtures[10]["deficit"] == 0
    usage = resource.getrusage(resource.RUSAGE_SELF)
    process_cpu = usage.ru_utime + usage.ru_stime
    peak = usage.ru_maxrss if sys.platform == "darwin" else 1024*usage.ru_maxrss
    assert process_cpu < 5 and peak < 200_000_000
    result = {"status": "PASS", "scope": "Two exact identities and eleven deliberately fixed actual fixtures; no search",
              "identities": identities, "counts": counts, "fixtures": fixtures,
              "process_cpu_seconds_before_export": process_cpu,
              "checking_cpu_seconds": process_time()-started, "peak_rss_bytes": peak,
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "dependencies": {name: sha256((HERE/name).read_bytes()).hexdigest()
                               for name in ("quantitative-pair-check.py", "template.py")},
              "successful_mathematical_invocation": 1, "failed_mathematical_invocations": [],
              "search_runs": 0, "native_solver_runs": 0}
    (HERE / "reverse-tail-result.json").write_text(json.dumps(encode(result), indent=2)+"\n")
    print(json.dumps({key: result[key] for key in ("status", "counts", "process_cpu_seconds_before_export", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
