"""Exact full-box Bernstein certificate for the large incoming scalar gap."""

import resource
resource.setrlimit(resource.RLIMIT_CPU, (5, 5))
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import sys
from time import process_time
import traceback

HERE = Path(__file__).resolve().parent
STATE = {"status": "INITIALIZING", "search_runs": 0,
         "prior_failed_invocations": [], "mathematical_invocation": 1}
ZERO = (0, 0, 0)


class Poly:
    def __init__(self, value=0):
        self.c = ({a: F(c) for a, c in value.items() if c}
                  if isinstance(value, dict) else ({ZERO: F(value)} if value else {}))

    @staticmethod
    def variable(j):
        a = [0, 0, 0]
        a[j] = 1
        return Poly({tuple(a): 1})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        values = dict(self.c)
        for a, c in other.c.items():
            values[a] = values.get(a, F(0)) + c
        return Poly(values)

    __radd__ = __add__

    def __neg__(self):
        return Poly({a: -c for a, c in self.c.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, Poly) else Poly(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        values = {}
        for a, c in self.c.items():
            for b, d in other.c.items():
                k = tuple(x+y for x, y in zip(a, b))
                values[k] = values.get(k, F(0)) + c*d
        return Poly(values)

    __rmul__ = __mul__

    def __pow__(self, n):
        result = Poly(1)
        for _ in range(n):
            result = result*self
        return result

    def substitute(self, coordinates):
        out = Poly()
        for a, c in self.c.items():
            term = Poly(c)
            for v, n in zip(coordinates, a):
                term = term*(v**n)
            out = out+term
        return out


def polynomial_record(poly):
    return [{"power": list(a), "coefficient": str(c)} for a, c in sorted(poly.c.items())]


def bernstein(power):
    degree = tuple(max((a[j] for a in power.c), default=0) for j in range(3))
    indices = list(product(*(range(n+1) for n in degree)))
    values = {}
    for i in indices:
        value = F(0)
        for a, c in power.c.items():
            if all(a[j] <= i[j] for j in range(3)):
                for j in range(3):
                    c *= F(comb(i[j], a[j]), comb(degree[j], a[j]))
                value += c
        values[i] = value
    # Reconstruct every tensor power coefficient by a separate inverse formula.
    rebuilt = {}
    for a in indices:
        value = F(0)
        for i in product(*(range(n+1) for n in a)):
            term = values[i]
            for j in range(3):
                term *= comb(degree[j], a[j])*comb(a[j], i[j])*(-1)**(a[j]-i[j])
            value += term
        if value:
            rebuilt[a] = value
    assert rebuilt == power.c
    return degree, values


def box_certificate(poly, bounds):
    coordinates = [lo+(hi-lo)*Poly.variable(j) for j, (lo, hi) in enumerate(bounds)]
    mapped = poly.substitute(coordinates)
    degree, values = bernstein(mapped)
    return {"bounds_u_z_p": bounds, "tensor_degree": degree,
            "power": polynomial_record(mapped),
            "bernstein": [{"index": i, "coefficient": str(c)} for i, c in values.items()],
            "minimum": min(values.values()),
            "negative_count": sum(c < 0 for c in values.values()),
            "zero_count": sum(c == 0 for c in values.values()),
            "positive_count": sum(c > 0 for c in values.values()),
            "inverse_conversion_passed": True}


def main():
    u, z, p = [Poly.variable(i) for i in range(3)]
    D = u+p+z
    flow = z*(u+p)+u*(1+p)
    numerator = (45*D*(1+z**3+u**3+p**3+3*(z+p)**2)
                 +135*flow**2-u*D*(5*u-9)**2-20*D*(1+D)**3-135*D*z*p**2)
    bounds = [(F(2), F(3)), (F(4, 9), F(1, 2)), (F(12, 25), F(1))]
    STATE.update(status="RUNNING", polynomial=polynomial_record(numerator),
                 original_box_u_z_p=bounds,
                 method="Full box, then only if needed its eight midpoint subboxes; no further search")
    root = box_certificate(numerator, bounds)
    STATE["full_box"] = root
    if root["minimum"] > 0:
        leaves = [root]
        STATE["subdivision"] = "none"
    else:
        intervals = [[(lo, (lo+hi)/2), ((lo+hi)/2, hi)] for lo, hi in bounds]
        leaves = [box_certificate(numerator, list(box)) for box in product(*intervals)]
        STATE["subdivision"] = "all three midpoint axes, eight complete subboxes"
    lower = min(leaf["minimum"] for leaf in leaves)
    STATE.update(status="PASS" if lower > 0 else "INCOMPLETE", certificates=leaves,
                 certificate_count=len(leaves), coefficient_count=sum(len(row["bernstein"]) for row in leaves),
                 numerator_lower_bound=lower, gap_lower_bound=2*lower/405,
                 exact_conversion_checks=1+(len(leaves) if STATE["subdivision"] != "none" else 0))
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert (rss if sys.platform == "darwin" else rss*1024) < 200_000_000
    assert process_time() < 5


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


if __name__ == "__main__":
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/"endpoint-cube-large-result.json"
    try:
        main()
    except BaseException:
        STATE.update(status="FAIL", traceback=traceback.format_exc())
        raise
    finally:
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        STATE.update(process_cpu_before_export=process_time(),
                     peak_rss_bytes=rss if sys.platform == "darwin" else rss*1024,
                     source_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                     resource_limit={"process_cpu_seconds": 5, "rss_bytes": 200_000_000, "workers": 1},
                     timing_scope="Process CPU including startup through snapshot, excluding final export and teardown")
        output.write_text(json.dumps(encode(STATE), indent=2)+"\n")
        print(json.dumps(encode({k: STATE.get(k) for k in
              ("status", "certificate_count", "coefficient_count", "numerator_lower_bound",
               "gap_lower_bound", "process_cpu_before_export", "peak_rss_bytes")})))
