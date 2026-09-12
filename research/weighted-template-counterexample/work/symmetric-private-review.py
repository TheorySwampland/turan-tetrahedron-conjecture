#!/usr/bin/env python3
"""Independent exact reconstruction of the stationary private-ac certificate."""
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
ZERO = (0, 0, 0)


class Polynomial:
    def __init__(self, value=0):
        self.terms = ({p: Fraction(c) for p, c in value.items() if c}
                      if isinstance(value, dict) else
                      ({ZERO: Fraction(value)} if value else {}))

    @staticmethod
    def convert(value):
        return value if isinstance(value, Polynomial) else Polynomial(value)

    def __add__(self, other):
        result = dict(self.terms)
        for p, c in self.convert(other).terms.items():
            result[p] = result.get(p, 0) + c
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({p: -c for p, c in self.terms.items()})

    def __sub__(self, other):
        return self + -self.convert(other)

    def __rsub__(self, other):
        return self.convert(other) + -self

    def __mul__(self, other):
        result = {}
        for p, c in self.terms.items():
            for q, d in self.convert(other).terms.items():
                powers = tuple(a + b for a, b in zip(p, q))
                result[powers] = result.get(powers, 0) + c * d
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        result = Polynomial(1)
        for _ in range(n):
            result = result * self
        return result

    def substitute(self, values):
        result = Polynomial()
        for powers, coefficient in self.terms.items():
            term = Polynomial(coefficient)
            for value, power in zip(values, powers):
                term = term * value ** power
            result = result + term
        return result


def variables():
    return tuple(Polynomial({tuple(int(i == j) for i in range(3)): 1})
                 for j in range(3))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check():
    # Construct the actual marked-tournament deficit from its defining formula.
    x, d, h = variables()
    z = x + d
    u = Fraction(1, 2) - h * d
    v = 1 - h
    t = u + v
    mass = 1 + t
    total = mass + x + z
    extension = z + 2*x*z + t*(x+z)**2 + 2*t*x + 2*z*v*(1-x)
    gap = 5*(total**3 - mass**3) - 27*extension + 5*(1-u)**3

    saved = json.loads((HERE/'symmetric-private-algebra.json').read_text())
    saved_terms = {}
    for x_power, terms in saved['polynomial_by_x_power'].items():
        for term in terms:
            powers = (int(x_power), term['d'], term['h'])
            assert powers not in saved_terms
            saved_terms[powers] = Fraction(term['coefficient'])
    assert gap.terms == saved_terms

    # Clear the positive denominator after the cube map, then change each
    # half-cell to a unit cube. This does not use producer subdivision code.
    h, q, r = variables()
    denominator = 1 + 2*h
    cleared = Polynomial()
    for (i, j, k), coefficient in gap.terms.items():
        assert j <= 3
        cleared += coefficient*(1-q)**i*r**i*q**j*h**k*denominator**(3-j)
    degrees = tuple(max(p[i] for p in cleared.terms) for i in range(3))
    assert degrees == (5, 3, 3)
    indices = tuple(product(*(range(n+1) for n in degrees)))
    cells = []
    for offset in (0, 1):
        cell = cleared.substitute(((h+offset)*Fraction(1, 2), q, r))
        coefficients = []
        for index in indices:
            value = Fraction()
            for power, coefficient in cell.terms.items():
                if all(e <= i for e, i in zip(power, index)):
                    factor = coefficient
                    for e, i, n in zip(power, index, degrees):
                        factor *= Fraction(comb(i, e), comb(n, e))
                    value += factor
            assert value > 0, (offset, index, value)
            coefficients.append(str(value))
        cells.append({'path': str(offset), 'coefficient_count': len(coefficients),
                      'min_coefficient': str(min(map(Fraction, coefficients))),
                      'coefficients': coefficients})

    certificate = json.loads((HERE/'symmetric-private-certificate.json').read_text())
    assert certificate['status'] == 'PASS'
    assert certificate['degrees'] == list(degrees)
    assert certificate['nodes'] == 3 and certificate['unresolved'] == []
    assert certificate['accepted'] == [
        {key: cell[key] for key in ('path', 'min_coefficient')} for cell in cells]
    assert [cell['min_coefficient'] for cell in cells] == ['5/8', '59/40']

    # Also check the two large-u square-completion identities independently.
    p, beta, alpha = variables()
    h = p*(1-p)
    linear = -24*beta - 12 + 54*h
    constant = 15*beta**2 + (15-81*h)*beta + 5
    remainder = (27*beta**2 + 27*(1-7*h)*beta
                 + 13 + 108*h - 243*h**2)*Fraction(1, 5)
    assert (constant - linear**2*Fraction(1, 60) - remainder).terms == {}
    minimum = (Fraction(25, 4)+Fraction(405, 2)*h
               - Fraction(2295, 4)*h**2)*Fraction(1, 5)
    assert (remainder - Fraction(27, 5)*(beta+(1-7*h)*Fraction(1, 2))**2
            - minimum).terms == {}

    sources = ('symmetric-private-algebra.py', 'symmetric-private-algebra.json',
               'symmetric-private-certificate.py', 'symmetric-private-certificate.json')
    assert saved['source_sha256'] == digest(HERE/sources[0])
    assert certificate['source_sha256'] == digest(HERE/sources[2])
    for name, expected in certificate['dependencies'].items():
        assert digest(HERE/name) == expected, name
    return {'status': 'PASS', 'scope': 'Stationary private-ac marked deficit and large-u square identities',
            'producer_modules_imported': [], 'independent_identities': 3,
            'degrees': list(degrees), 'covered_h_intervals': [['0', '1/2'], ['1/2', '1']],
            'other_coordinates': '[0,1]^2', 'coverage': 'Two closed half-cubes cover the whole cube',
            'cells': cells, 'positive_coefficients': sum(cell['coefficient_count'] for cell in cells),
            'minimum_coefficient': '5/8',
            'primary_artifact_hashes': {name: digest(HERE/name) for name in sources},
            'source_sha256': digest(Path(__file__)), 'search_runs': 0,
            'failed_numerical_process_runs': []}


def main():
    started = time.process_time()
    report = check()
    report['checking_cpu_seconds'] = round(time.process_time()-started, 6)
    report['process_cpu_seconds'] = round(time.process_time(), 6)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    report['peak_rss_bytes'] = peak if sys.platform == 'darwin' else peak*1024
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE/'symmetric-private-review.json'
    output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: report[key] for key in
                     ('status', 'independent_identities', 'positive_coefficients',
                      'minimum_coefficient', 'checking_cpu_seconds',
                      'process_cpu_seconds', 'peak_rss_bytes')}))


if __name__ == '__main__':
    main()
