#!/usr/bin/env python3
"""Exact private-cover identities and deterministic legality fixtures."""
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import combinations
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("private_core_dependency", HERE / "adjacent-two-type-check.py")
dependency = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dependency)
Poly = dependency.Poly
variables = dependency.VARIABLES
x, y, z, u, v, q0, q1, w, s = variables
from template import inspect


def derivative(polynomial, index):
    result = {}
    for powers, coefficient in polynomial.terms.items():
        if powers[index]:
            reduced = list(powers)
            reduced[index] -= 1
            result[tuple(reduced)] = coefficient * powers[index]
    return Poly(result)


def replace(polynomial, values):
    substitution = list(variables)
    for index, value in values.items():
        substitution[index] = Poly(value)
    return polynomial.substitute(substitution)


def zero(polynomial, name, identities):
    assert not polynomial.terms, (name, polynomial.terms)
    identities.append(name)


def symbolic_checks():
    identities = []
    constant = v * s**2 + q0 * s + 2 * w * s
    general = {}
    for partner in (1, 2):
        pair = (partner, 5)
        saturated = dependency.core_part(
            pair, (x, y, z), {partner: u, 5: v}, {partner: q0, 5: q1},
            {(5, partner): w, (partner, 5): u * v - w},
        )
        private = replace(F(1, 3) * saturated - 2 * y * z * v, {0: s - y - z})
        if partner == 1:
            a0 = 2 * u * s - q0 - 2 * w
            b = q1 - 2 * w
            reduced = constant + a0 * z + b * y - u * z**2 - v * y**2 + 2 * (s - v) * y * z - y**2 * z - 2 * y * z**2
        else:
            ell = 2 * u * s - q0 + q1 + 2 * u * v - 4 * w
            reduced = constant + ell * y - (u + v) * y**2 + y * z * (2 * (s - u - v) - y - 2 * z)
        zero(private - reduced, "general_private_core_" + str(partner), identities)
        general[partner] = private

    t = u + v
    ell = 2 * u * s - q0 + q1 + 2 * u * v - 4 * w
    aa = ell + F(1, 2) * (s - t)**2
    zstar = F(1, 4) * (2 * (s - t) - y)
    h = aa * y - F(1, 2) * (s + t) * y**2 + F(1, 8) * y**3
    zero(general[2] - constant - h + 2 * y * (z - zstar)**2, "010_completed_square", identities)
    zero(derivative(derivative(h, 1), 1) + s + t - F(3, 4) * y, "010_scalar_second_derivative", identities)
    zero(general[2] - replace(general[2], {2: 0}) - y * z * (2 * (s - y - z) + y - 2 * t), "010_boundary_comparison", identities)

    a0 = 2 * u * s - q0 - 2 * w
    b = q1 - 2 * w
    ellz = b + 2 * z * (s - v - z)
    zero(general[1] - constant - (a0 * z - u * z**2 + ellz * y - (v + z) * y**2), "001_quadratic_in_y", identities)
    zero(ellz - 2 * (v + z) * (s - z) - b + 2 * v * s, "001_upper_clip_identity", identities)
    numerator = 4 * (v + z) * (a0 * z - u * z**2) + ellz**2
    quartic = 4 * (v + z)**2 * (a0 - 2 * u * z) + 2 * (v + z) * ellz * derivative(ellz, 2) - ellz**2
    zero(derivative(numerator, 2) * (v + z) - numerator - quartic, "001_frontier_derivative", identities)
    assert max(powers[2] for powers in quartic.terms) == 4

    fixed = {3: 4, 4: 14, 5: 16, 6: 98, 7: 56, 8: 22}
    gbc = 146 * y - 18 * y**2 + y * z * (8 - y - 2 * z)
    gabc = 146 * y - 18 * y**2 + y * z * (y - 8)
    gab = -470 * y + 10 * y**2 + y * z * (64 - y - 2 * z)
    gac = 146 * y - 18 * y**2 + z * (64 * y - y**2 - 616) + 2 * (14 - y) * z**2
    full = general[2] + 2 * y * z * v
    covers = {
        "bc": (full - 2 * y * z * v, gbc),
        "abc": (full - 2 * (s - y - z) * y * z, gabc),
        "ab": (full - 2 * (s - y - z) * y * v, gab),
        "ac": (full - 2 * (s - y - z) * z * v, gac),
    }
    for name, (actual, displayed) in covers.items():
        zero(replace(actual, fixed) - 9592 - displayed, "fixture_cover_" + name, identities)
    reduced_bc = 154 * y - 20 * y**2 + F(1, 8) * y**3
    reduced_ab = 42 * y - 6 * y**2 + F(1, 8) * y**3
    zero(derivative(reduced_bc, 1) - F(3, 8) * (y - 4) * (y - F(308, 3)), "fixture_bc_derivative", identities)
    zero(derivative(reduced_ab, 1) - F(3, 8) * (y - 4) * (y - 28), "fixture_ab_derivative", identities)
    zero(replace(gbc, {2: 2 - F(1, 4) * y}) - reduced_bc, "fixture_bc_vertex", identities)
    zero(replace(gab, {2: 16 - F(1, 4) * y}) - reduced_ab, "fixture_ab_vertex", identities)
    zero(replace(derivative(gac, 2), {2: 22 - y}) - (3 * y**2 - 80 * y + 616), "fixture_ac_endpoint_derivative", identities)
    boundary = -30 * y + 12 * y**2 - y**3
    for name, polynomial in (("abc", gabc), ("ab", gab), ("ac", gac)):
        zero(replace(polynomial, {2: 22 - y}) - boundary, "fixture_x_zero_" + name, identities)
    return identities


def build(core, tail_weights, types, tail_arcs):
    weights = list(core) + list(tail_weights)
    arcs = {(1, 2)}
    for index, sigma in enumerate(types, 3):
        for vertex in range(3):
            arcs.add((vertex, index) if dependency.bit(sigma, vertex) else (index, vertex))
    arcs.update((i + 3, j + 3) for i, j in tail_arcs)
    return weights, arcs


def receiver(weights, arcs, counts):
    edges, branch = dependency.maximum_edges(weights, arcs)
    certificate = dependency.artifact(weights, edges)
    checked = inspect(certificate)
    assert checked["valid"]
    counts["templates"] += 1
    counts["four_label_multisets"] += checked["checked_four_label_multisets"]
    counts["repair_" + branch] += 1
    return checked["K"], certificate, branch


def reverse(weights, arcs):
    changed = (arcs - {(1, 2)}) | {(2, 1)}
    permutation = [0, 2, 1] + list(range(3, len(weights)))
    mapping = {old: new for new, old in enumerate(permutation)}
    return [weights[old] for old in permutation], {(mapping[i], mapping[j]) for i, j in changed}


def fixture_variable_values(y, z):
    return (
        146 * y - 18 * y*y + y*z * (8-y-2*z),
        146 * y - 18 * y*y + y*z * (y-8),
        -470 * y + 10 * y*y + y*z * (64-y-2*z),
        146 * y - 18 * y*y + z * (64*y-y*y-616) + 2 * (14-y) * z*z,
    )


def actual_checks():
    counts = Counter()
    retained = {}
    small_tail = [4, 7, 7]
    small_types = [2, 5, 5]
    small_arcs = {(1, 0), (2, 0), (1, 2)}
    largest = -1
    maximizers = []
    for yweight in range(23):
        for zweight in range(23-yweight):
            core = [22-yweight-zweight, yweight, zweight]
            weights, arcs = build(core, small_tail, small_types, small_arcs)
            numerator, certificate, branch = receiver(weights, arcs, counts)
            assert numerator == 3 * (10327 + max(fixture_variable_values(yweight, zweight)))
            counts["integer_core_splits"] += 1
            if numerator > largest:
                largest, maximizers = numerator, [core]
            elif numerator == largest:
                maximizers.append(core)
            if min(core) == 0:
                assert F(numerator) <= F(191215, 6)
                counts["integer_core_boundary_splits"] += 1
            if core == [17, 4, 1]:
                assert branch == "local_bc" and numerator == 31893
                retained["small_original"] = {"certificate": certificate, "numerator": numerator, "total": 40}
                changed_weights, changed_arcs = reverse(weights, arcs)
                changed, changed_certificate, _ = receiver(changed_weights, changed_arcs, counts)
                assert changed == 31953 and changed - numerator == 60
                retained["small_reversed"] = {"certificate": changed_certificate, "numerator": changed, "total": 40}
    assert largest == 31893 and maximizers == [[17, 4, 1]]

    large_v = [20, 14, 6, 11, 9, 10, 10]
    large_types = [2] + [5] * len(large_v)
    large_tail_arcs = {(i, 0) for i in range(1, len(large_v)+1)}
    large_tail_arcs |= set(combinations(range(1, len(large_v)+1), 2))
    weights, arcs = build([143, 76, 61], [40] + large_v, large_types, large_tail_arcs)
    original, certificate, branch = receiver(weights, arcs, counts)
    assert original == 28918203 and branch == "local_bc"
    retained["large_original"] = {"certificate": certificate, "numerator": original, "total": 400}
    changed_weights, changed_arcs = reverse(weights, arcs)
    changed, certificate, _ = receiver(changed_weights, changed_arcs, counts)
    assert changed - original == 904020
    retained["large_reversed"] = {"certificate": certificate, "numerator": changed, "total": 400}

    for pair in combinations(range(8), 2):
        for core in ([1, 2, 3], [5, 2, 1], [1, 1, 1], [0, 2, 1]):
            for tail_arcs in ({(0, 1)}, {(1, 0)}):
                weights, arcs = build(core, [2, 3], pair, tail_arcs)
                original, _, _ = receiver(weights, arcs, counts)
                changed_weights, changed_arcs = reverse(weights, arcs)
                changed, _, _ = receiver(changed_weights, changed_arcs, counts)
                xw, yw, zw = core
                masses = {sigma: sum(weight for weight, kind in zip([2, 3], pair) if sigma == kind) for sigma in range(8)}
                minimum = min(xw*yw, xw*zw, yw*zw)
                predicted = (
                    3*yw*zw*(zw-yw)
                    + 6*yw*zw*(masses[2]+masses[6]-masses[1]-masses[5])
                    + 6*min(xw*yw*zw, minimum*masses[5])
                    - 6*min(xw*yw*zw, minimum*masses[6])
                )
                assert changed - original == predicted
                counts["general_reversal_identities"] += 1
    return dict(counts), retained


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    started = time.process_time()
    identities = symbolic_checks()
    counts, retained = actual_checks()
    cpu = time.process_time() - started
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    mib = rss / (1024**2 if sys.platform == "darwin" else 1024)
    dependencies = ["adjacent-two-type-check.py", "adjacent-two-type.md", "template.py"]
    result = {
        "status": "PASS",
        "scope": "Exact identities, deterministic implementation fixtures, and independently proved real core optimization; no universal private-family bound.",
        "identities": identities,
        "counts": counts,
        "retained": retained,
        "small_exact_boundary_maximum_numerator": "191215/6",
        "small_exact_boundary_deficit_numerator": "143/6",
        "primary_resource": {
            "cpu_seconds_before_json_export": round(cpu, 6),
            "peak_rss_mib_before_json_export": round(mib, 6),
            "cpu_allocation_seconds": 20,
            "memory_allocation_mib": 250,
        },
        "preliminary_review_helper": {
            "successful_cpu_seconds": 0.004471,
            "successful_peak_rss_bytes": 21889024,
            "startup_failures": 1,
            "startup_failure": "Local module import-path failure before any fixture check; process CPU was not retained.",
        },
        "sha256": {Path(__file__).name: sha256(Path(__file__)), **{name: sha256(HERE/name) for name in dependencies}},
    }
    assert cpu < 20 and mib < 250
    (HERE / "private-repair-frontier-result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "retained"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
