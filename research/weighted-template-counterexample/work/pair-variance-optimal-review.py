"""Independent rational, polynomial, and literal-multiset review; no imports from producers."""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, combinations_with_replacement
import json
from math import factorial
from pathlib import Path
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
INPUTS = ("pair-variance-optimal.py", "pair-variance-optimal.json",
          "quantitative-pair-check.py", "template.py")
DIM = 6
ZERO = (0,) * DIM


class Polynomial:
    def __init__(self, data=0):
        if isinstance(data, Polynomial):
            data = data.c
        elif not isinstance(data, dict):
            data = {ZERO: F(data)}
        self.c = {k: F(v) for k, v in data.items() if v}

    @classmethod
    def variable(cls, i):
        return cls({tuple(int(j == i) for j in range(DIM)): F(1)})

    def __add__(self, other):
        result = self.c.copy()
        for e, v in Polynomial(other).c.items():
            result[e] = result.get(e, F(0)) + v
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({e: -v for e, v in self.c.items()})

    def __sub__(self, other):
        return self + -Polynomial(other)

    def __rsub__(self, other):
        return Polynomial(other) + -self

    def __mul__(self, other):
        result = Counter()
        for a, u in self.c.items():
            for b, v in Polynomial(other).c.items():
                result[tuple(i+j for i, j in zip(a, b))] += u*v
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        result = Polynomial(1)
        for _ in range(n):
            result = result*self
        return result

    def derivative(self, index):
        out = {}
        for e, v in self.c.items():
            if e[index]:
                reduced = list(e)
                reduced[index] -= 1
                out[tuple(reduced)] = v*e[index]
        return Polynomial(out)


def symbolic_checks():
    x, y, s, z, b, h = [Polynomial.variable(i) for i in range(DIM)]
    a, B, H = F(1, 3)+x, F(1, 3)+y, F(1, 3)-x-y
    tests = {"light_moment_identity": a**3+B**3+H**3-a*a-B*B-H*H+F(2, 9)+3*x*y*(x+y)}
    a, rho = 1-b, s
    mean = a*b
    raw_variance = rho*mean**2+(a-rho)*(b-mean)**2+b*(rho-mean)**2
    path_variance = b*(rho-F(1, 2)*b)**2+b**3*(F(3, 4)-b)
    tests["path_centered_variance"] = raw_variance-path_variance
    numerator, denominator = b-b*b-F(2, 9), b**3*(F(3, 4)-b)
    critical = 72*b**3-135*b*b+86*b-18
    tests["ratio_derivative"] = 36*(numerator.derivative(4)*denominator
                                  -numerator*denominator.derivative(4))+b*b*critical
    tests["critical_derivative"] = critical.derivative(4)-216*(b-F(5, 8))**2-F(13, 8)
    v = 2*b-1
    tests["uniform_strict_comparison"] = (72*(F(2, 3)*(1-b)*b**3-numerator)
                                           -18*(v+F(1, 6))**2-F(1, 2)+6*v**3+3*v**4)
    tests["strict_coefficient_improvement"] = 288*(denominator-numerator)-(1+9*v+45*v*v-45*v**3-18*v**4)
    tests["improvement_quadratic"] = 1+9*v+28*v*v-28*(v+F(9, 56))**2-F(31, 112)
    a, W, d = s+z, s+z+b, x
    pair_sum = s*z*(h-b)**2+s*b*(h-d)**2+z*b*(b-d)**2
    tests["compatible_centering"] = a*pair_sum-W*s*z*(b-h)**2-b*(a*d-s*h-z*b)**2
    t, A, rho, delta, center = x, y, s, z, b
    B, H = 1-A, F(1, 3)*(1-t)
    tests["cubic_moment_scaling"] = ((H+t*A)**3+(H+t*B)**3+H**3
                                     -(H+t*A)**2-(H+t*B)**2-H*H+F(2, 9)
                                     -t**3*(F(2, 9)-A*B))
    heavy = ((t*rho+delta)*(t*center)**2
             +(t*(A-rho)+H-delta)*(t*(B-center))**2
             +(t*B+H)*(t*(rho-center))**2)
    retained = t**3*(rho*center**2+(A-rho)*(B-center)**2+B*(rho-center)**2)
    discarded = t*t*(delta*center**2+(H-delta)*(B-center)**2+H*(rho-center)**2)
    tests["nonnegative_square_extraction"] = heavy-retained-discarded
    tests["path_zero_endpoint"] = B*(A-B*F(1, 2))**2+B**3*(A-F(1, 4))-A**3*B
    assert all(not poly.c for poly in tests.values()), [name for name, poly in tests.items() if poly.c]
    return list(tests)


def critical(b):
    return ((72*b-135)*b+86)*b-18


def isolate(record):
    lo, hi = F(11, 24), F(23, 50)
    assert critical(lo) == F(-1, 96) and critical(hi) == F(137, 62500)
    for _ in range(64):
        mid = (lo+hi)/2
        if critical(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert critical(lo) < 0 < critical(hi)
    assert [lo, hi] == list(map(F, record["root_interval"]))
    assert record["bisections"] == 64 and hi < F(1, 2)
    numerator = lambda b: b*(1-b)-F(2, 9)
    denominator = lambda b: b**3*(F(3, 4)-b)
    assert numerator(lo) > 0 and denominator(lo) > 0
    assert 1-2*hi > 0 and F(9, 4)-4*hi > 0
    lower_ratio, upper_ratio = numerator(lo)/denominator(hi), numerator(hi)/denominator(lo)
    bounds = [3-upper_ratio, 3-lower_ratio]
    assert list(map(F, record["ratio_interval"])) == [lower_ratio, upper_ratio]
    assert list(map(F, record["beta_interval"])) == bounds
    assert F(207, 100) < bounds[0] < bounds[1] < F(208, 100)
    return bounds


def literal_fixture(item, upper_beta):
    certificate = item["certificate"]
    weights = certificate["weights"]
    assert all(type(w) is int and w >= 0 for w in weights)
    size, total = len(weights), sum(weights)
    assert total > 0
    edges = [tuple(edge) for edge in certificate["edges"]]
    assert len(edges) == len(set(edges))
    assert all(len(e) == 3 and tuple(sorted(e)) == e and 0 <= e[0] <= e[-1] < size
               and e[0] != e[-1] for e in edges)
    edge_set = set(edges)
    arcs = set()
    for edge in edges:
        counts = Counter(edge)
        if len(counts) == 2:
            source = next(i for i in counts if counts[i] == 2)
            target = next(i for i in counts if counts[i] == 1)
            arcs.add((source, target))
    pairs = [pair for pair in combinations(range(size), 2) if pair != (0, 1)]
    code = item["orientation_code"]
    assert type(code) is int and 0 <= code < 2**len(pairs)
    expected_arcs = {(u, v) if (code // 2**i) % 2 else (v, u) for i, (u, v) in enumerate(pairs)}
    assert arcs == expected_arcs == set(map(tuple, item["arcs"]))
    expected_edges = {tuple(sorted((u, u, v))) for u, v in arcs}
    for triple in combinations(range(size), 3):
        if not any((u, v) in arcs and (u, w) in arcs
                   for u in triple for v, w in combinations([i for i in triple if i != u], 2)):
            expected_edges.add(triple)
    assert edge_set == expected_edges
    multisets = 0
    for vertices in combinations_with_replacement(range(size), 4):
        assert not all(vertices[:i]+vertices[i+1:] in edge_set for i in range(4))
        multisets += 1
    numerator = 0
    for edge in edges:
        multiplicity = factorial(3)
        for number in Counter(edge).values():
            multiplicity //= factorial(number)
        product = 1
        for label in edge:
            product *= weights[label]
        numerator += multiplicity*product
    scores = [sum(weights[v] for u, v in arcs if u == i) for i in range(size)]
    parts = [weights[0]+weights[1]]+weights[2:]
    q, r = sum(w*w for w in parts), sum(w**3 for w in parts)
    mean = F(sum(w*d for w, d in zip(weights, scores)), total)
    assert mean == F(total*total-q, 2*total)
    variance = sum(w*(d-mean)**2 for w, d in zip(weights, scores))
    energy = sum(w*d*d for w, d in zip(weights, scores))
    c = r-total*q+F(2*total**3, 9)
    moment = 3*total*(mean-F(total, 3))**2
    deficit = F(5*total**3, 9)-numerator
    assert variance >= 0 and numerator == total**3-r-3*energy
    assert deficit == c+moment+3*variance
    assert deficit >= moment+upper_beta*variance
    values = {"N": total, "Q_part": q, "R_part": r, "energy": energy,
              "variance": variance, "C_N": c, "moment_term": moment, "deficit": deficit}
    assert all(F(item[name]) == value for name, value in values.items())
    assert scores == item["scores"]
    received = {"valid": True, "checked_four_label_multisets": multisets,
                "violation_count": 0, "first_violation": None, "Q": total, "K": numerator,
                "density": str(F(numerator, total**3)), "margin_9K_minus_5Q3": 9*numerator-5*total**3,
                "double_edge_correction_L": sum(weights[u]*weights[v] for u, v in arcs),
                "counterexample": 9*numerator > 5*total**3}
    assert received == item["receiver"] and not received["counterexample"]
    heavy = [i for i, w in enumerate(parts) if 3*w > total]
    case = "at_most_one_heavy"
    if len(heavy) == 2:
        case = "uniform_heavy"
        if 0 in heavy:
            singleton = next(i+1 for i in heavy if i != 0)
            if ((0, singleton) in arcs) != ((1, singleton) in arcs):
                case = "mixed_heavy"
    assert case == item["case"]
    return {"templates": 1, "four_multisets": multisets, case: 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "pair-variance-optimal-review.json")
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    hashes = {name: sha256((HERE/name).read_bytes()).hexdigest() for name in INPUTS}
    record = json.loads((HERE/INPUTS[1]).read_text())
    assert record["status"] == "PASS" and not record["failures"] and not record["template_search"]
    assert record["source_sha256"] == hashes[INPUTS[0]]
    assert all(hashes[name] == value for name, value in record["dependency_sha256"].items())
    symbolic = symbolic_checks()
    assert len(symbolic) == len(record["identities"]) == 11
    bounds = isolate(record["isolation"])
    profiles = {3: [(11, 15, 22), (3, 4, 6), (1, 1, 2), (0, 1, 2)],
                4: [(2, 3, 4, 1), (5, 3, 6, 2)],
                5: [(4, 5, 8, 3, 2), (1, 6, 5, 1, 1)]}
    codes5 = [0, 1, 42, 85, 170, 255, 341, 511]
    assert record["fixture_configuration"] == {str(n): list(map(list, rows)) for n, rows in profiles.items()}
    assert record["five_label_orientation_codes"] == codes5
    expected = {(w, code) for n, rows in profiles.items() for w in rows
                for code in (range(2**(n*(n-1)//2-1)) if n < 5 else codes5)}
    counts = Counter()
    for item in record["retained"]:
        key = tuple(item["certificate"]["weights"]), item["orientation_code"]
        assert key in expected
        expected.remove(key)
        counts.update(literal_fixture(item, bounds[1]))
    assert not expected and dict(counts) == record["counts"]
    witness = record["rational_sharpness_witness"]
    assert witness in record["retained"]
    assert witness["certificate"]["weights"] == [11, 15, 22] and witness["arcs"] == [[1, 2], [2, 0]]
    upper = (F(witness["deficit"])-F(witness["moment_term"]))/F(witness["variance"])
    assert upper == F(record["rational_coefficient_upper_bound"]) == F(19311, 9317)
    assert all(sha256((HERE/name).read_bytes()).hexdigest() == value for name, value in hashes.items())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    assert rss < 200000000 and process_time() < 2
    output = {"status": "PASS", "scope": "Independent exact identities, root enclosure, and all retained literal receivers; arbitrary-support proof reviewed analytically",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "input_sha256": hashes,
              "producer_or_helper_modules_imported": False, "symbolic_identities": symbolic,
              "root_bisections": 64, "beta_interval": list(map(str, bounds)), "counts": dict(counts),
              "fixture_coverage_exact": True, "all_fixtures_verify_beta_upper": True,
              "rational_coefficient_upper_bound": str(upper), "program_run_count": 1,
              "failed_or_discarded_runs": 0, "process_cpu_seconds": process_time(), "peak_rss_bytes": rss}
    args.output.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
