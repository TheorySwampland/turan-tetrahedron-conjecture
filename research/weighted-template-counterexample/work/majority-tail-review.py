#!/usr/bin/env python3
"""Independent exact expansion of all four majority-tail completion bounds."""
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent


def add(a, b):
    result = dict(a)
    for power, coefficient in b.items():
        result[power] = result.get(power, F(0)) + coefficient
    return {p: c for p, c in result.items() if c}


def scale(a, value):
    return {p: c*value for p, c in a.items() if c*value}


def multiply(a, b):
    result = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            p = (i+k, j+l)
            result[p] = result.get(p, F(0)) + c*d
    return {p: c for p, c in result.items() if c}


def evaluate(poly, q, e):
    return sum((c*q**i*e**j for (i, j), c in poly.items()), F(0))


def box_upper(poly):
    # On 0<=Q<=4, 0<=E<=8/3, bound each nonconstant positive
    # monomial at the upper corner and each negative one by zero.
    return poly.get((0, 0), F(0)) + sum(
        (max(c, F(0))*F(4)**i*F(8, 3)**j
         for (i, j), c in poly.items() if (i, j)!=(0, 0)), F(0))


def encode(poly):
    return [{'Q_power': i, 'E_power': j, 'coefficient': str(c)}
            for (i, j), c in sorted(poly.items())]


def check():
    expected_variances = (
        (F(128, 9), F(14, 9), -F(1, 36), F(1)),
        (F(6), F(4, 3), -F(1, 36), F(1)),
        (F(56, 9), F(14, 9), -F(1, 36), F(1)),
        (F(0), F(4, 3), -F(1, 36), F(1)),
    )
    expected_joint = (
        (F(331, 9), F(13, 9), F(1, 36), F(2)),
        (F(15), F(5, 3), F(1, 36), F(2)),
        (F(187, 9), F(13, 9), F(1, 36), F(2)),
        (F(3), F(5, 3), F(1, 36), F(2)),
    )
    expected_variance_caps = (F(208, 9), F(14), F(136, 9), F(8))
    expected_joint_caps = (F(145, 3), F(247, 9), F(97, 3), F(139, 9))
    expected_final = (F(11291, 225), F(6427, 225), F(7547, 225), F(3619, 225))
    expected_seed = (F(223, 5), F(5171, 225), F(699, 25), F(2363, 225))
    powers = ((0, 0), (1, 0), (2, 0), (0, 1))
    rows = []
    for i, (arc, energy_constant, part_constant, payment) in enumerate(zip(
            ('ab', 'ac', 'ba', 'ca'), (128, 106, 120, 100),
            (17, 21, 17, 21), (72, 36, 48, 18))):
        full_energy = {(0, 0): F(energy_constant), (1, 0): F(-2), (0, 1): F(1)}
        mean = {(0, 0): F(81-part_constant, 18), (1, 0): -F(1, 18)}
        variance = add(full_energy, scale(multiply(mean, mean), F(-9)))
        centered_moment = {(0, 0): F(part_constant-27), (1, 0): F(1)}
        moment_term = scale(multiply(centered_moment, centered_moment), F(1, 12))
        joint = add(moment_term, scale(variance, F(2)))
        assert variance == {p: c for p, c in zip(powers, expected_variances[i]) if c}
        assert joint == {p: c for p, c in zip(powers, expected_joint[i]) if c}
        variance_cap, joint_cap = box_upper(variance), box_upper(joint)
        assert variance_cap == expected_variance_caps[i]
        assert joint_cap == expected_joint_caps[i]
        cap = joint_cap + F(2, 25)*variance_cap
        assert cap == expected_final[i] < payment
        seed = evaluate(moment_term, F(4), F(0)) + F(52, 25)*evaluate(variance, F(4), F(0))
        assert seed == expected_seed[i] < payment
        rows.append({'arc': arc, 'full_energy_constant': energy_constant,
                     'part_moment_constant': part_constant,
                     'variance_polynomial': encode(variance),
                     'joint_coefficient_two_polynomial': encode(joint),
                     'variance_upper': str(variance_cap), 'joint_coefficient_two_upper': str(joint_cap),
                     'joint_beta_star_strict_upper': str(cap),
                     'payment': payment, 'seed_joint_at_52_over_25': str(seed)})
    return {'status': 'PASS', 'scope': 'All four direct-completion joint-formula bounds for the actual arbitrary-U family',
            'producer_modules_imported': [], 'exact_polynomial_identities': 8,
            'domain': '0<=Q<=4 and 0<=E<=8/3; actual family also has positive reference variance',
            'beta_star_premise': '2<beta_star<52/25, with the part-moment term fixed',
            'rows': rows, 'search_runs': 0, 'failed_mathematical_process_runs': [],
            'source_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    started = time.process_time()
    report = check()
    report['checking_cpu_seconds'] = round(time.process_time()-started, 6)
    report['process_cpu_seconds'] = round(time.process_time(), 6)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    report['peak_rss_bytes'] = peak if sys.platform == 'darwin' else peak*1024
    output = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'majority-tail-review.json'
    output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: report[key] for key in ('status', 'exact_polynomial_identities',
                       'checking_cpu_seconds', 'process_cpu_seconds', 'peak_rss_bytes')}))


if __name__ == '__main__':
    main()
