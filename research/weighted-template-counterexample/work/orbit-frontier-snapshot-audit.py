"""Single bounded independent preflight of the compact diagonal-C3 frontier."""

from collections import Counter
import hashlib
import importlib.util
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path
import resource
import time

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "orbit-frontier-model.py"
RECEIVER_PATH = HERE / "template.py"
RUN_PATH = HERE / "orbit-frontier-run.py"
REVIEWED_MODEL_SHA256 = "dbc2dbeec64acd2e616bc7e3898b8aa370e790fa1f4878f5e08f854d2a6a83c7"
REVIEWED_RUN_SHA256 = "7125ce1498c3f7541276a03ce7a497e65a4ecd98517054346ffbedab4412e49a"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def module_from_file(name, path):
    specification = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def shifted(vertices, step):
    return tuple(sorted(3 * (v // 3) + (v % 3 + step) % 3 for v in vertices))


def independent_arc_id(a, b, arc_ids):
    return arc_ids[(a // 3, b // 3, (b % 3 - a % 3) % 3)]


def clause_holds(clause, values):
    return any(values[abs(literal)] if literal > 0 else not values[abs(literal)] for literal in clause)


def independent_edges(chosen_arcs, deleted_row, arc_ids):
    arcs = {(a, b) for a, b in product(range(12), repeat=2)
            if a != b and independent_arc_id(a, b, arc_ids) in chosen_arcs}
    result = set()
    for edge in combinations_with_replacement(range(12), 3):
        multiplicity = Counter(edge)
        if len(multiplicity) == 1:
            continue
        if len(multiplicity) == 2:
            repeated = next(v for v, count in multiplicity.items() if count == 2)
            singleton = next(v for v, count in multiplicity.items() if count == 1)
            if (repeated, singleton) in arcs:
                result.add(edge)
        elif deleted_row is None or any(v // 3 != deleted_row for v in edge):
            if all(sum((a, b) in arcs for b in edge if b != a) < 2 for a in edge):
                result.add(edge)
    return {"weights": [1] * 12, "edges": [list(edge) for edge in sorted(result)]}


def literal_reception(template):
    edges = {tuple(edge) for edge in template["edges"]}
    bad = []
    checked = 0
    for four in combinations_with_replacement(range(12), 4):
        checked += 1
        if all(tuple(four[j] for j in range(4) if j != i) in edges for i in range(4)):
            bad.append(four)
    numerator = sum(tuple(sorted(edge)) in edges for edge in product(range(12), repeat=3))
    return {"valid": not bad, "K": numerator, "four_multisets_checked": checked,
            "violation_count": len(bad), "first_violation": list(bad[0]) if bad else None}


def literal_baseline():
    edges = []
    for edge in combinations_with_replacement(range(12), 3):
        multiplicity = Counter(v % 3 for v in edge)
        if len(multiplicity) == 3:
            edges.append(list(edge))
        elif len(multiplicity) == 2:
            repeated = next(v for v, count in multiplicity.items() if count == 2)
            if multiplicity[(repeated + 1) % 3] == 1:
                edges.append(list(edge))
    return {"weights": [1] * 12, "edges": edges}


def formula_audit(model, instance, arc_ids):
    expected_keys = tuple(key for key in product(range(4), range(4), range(3))
                          if key[0] != key[1] or key[2] != 0)
    assert model.ARC_KEY == expected_keys and len(expected_keys) == 44
    for a, b in permutations(range(12), 2):
        assert model.arc_id(a, b) == independent_arc_id(a, b, arc_ids)
    expected_opposite = {
        tuple(sorted((-independent_arc_id(a, b, arc_ids), -independent_arc_id(b, a, arc_ids))))
        for a, b in combinations(range(12), 2)
    }
    assert len(expected_opposite) == 22
    assert expected_opposite == set(instance["opposite_clauses"])

    def pair(a, b, c):
        return tuple(sorted((independent_arc_id(a, b, arc_ids), independent_arc_id(a, c, arc_ids))))

    all_fans = {pair(a, b, c) for a in range(12)
                for b, c in combinations([v for v in range(12) if v != a], 2)}
    impossible = {tuple(-v for v in reversed(clause)) for clause in expected_opposite}
    impossible &= all_fans
    assert len(all_fans) == 220 and len(impossible) == 4
    assert impossible == set(instance["impossible_fans"])
    assert all_fans - impossible == set(instance["fan_ids"])
    assert len(instance["fan_ids"]) == 216
    expected_fan_clauses = []
    truth_checks = 0
    for (a, b), h in instance["fan_ids"].items():
        local = [(-h, a), (-h, b), (h, -a, -b)]
        expected_fan_clauses.extend(local)
        for av, bv, hv in product((False, True), repeat=3):
            assignment = {a: av, b: bv, h: hv}
            accepted = all(clause_holds(clause, assignment) for clause in local)
            assert accepted == (hv == (av and bv))
            truth_checks += 1
    assert Counter(expected_fan_clauses) == Counter(instance["fan_clauses"])

    expected_degree = []
    for row, degree in enumerate((5, 4, 4, 4)):
        outgoing = tuple(independent_arc_id(3 * row, v, arc_ids) for v in range(12) if v != 3 * row)
        assert len(set(outgoing)) == 11
        expected_degree.extend(tuple(sorted(-v for v in chosen)) for chosen in combinations(outgoing, degree + 1))
        expected_degree.extend(tuple(sorted(chosen)) for chosen in combinations(outgoing, 12 - degree))
    assert Counter(expected_degree) == Counter(tuple(sorted(clause)) for clause in instance["degree_clauses"])
    assert len(expected_degree) == 2673

    expected_quartet = {}
    multiset_types = Counter()
    for four in combinations_with_replacement(range(12), 4):
        pattern = tuple(sorted(Counter(four).values(), reverse=True))
        multiset_types[pattern] += 1
        if pattern[0] >= 3:
            assert any(len(set(four[:i] + four[i + 1:])) == 1 for i in range(4))
        elif pattern == (2, 2):
            a, b = sorted(set(four))
            assert tuple(sorted((-independent_arc_id(a, b, arc_ids), -independent_arc_id(b, a, arc_ids)))) in expected_opposite
        elif pattern == (2, 1, 1):
            repeated = next(v for v, count in Counter(four).items() if count == 2)
            b, c = sorted(set(four) - {repeated})
            assert pair(repeated, b, c) in all_fans
        else:
            assert pattern == (1, 1, 1, 1)
            terms = set()
            for face in combinations(four, 3):
                for center in face:
                    leaves = [v for v in face if v != center]
                    fan = pair(center, *leaves)
                    if fan not in impossible:
                        terms.add(instance["fan_ids"][fan])
                if set(face) == {0, 1, 2}:
                    terms.add(-instance["selector"])
                if set(face) == {3, 4, 5}:
                    terms.add(instance["selector"])
            representative = min(shifted(four, step) for step in range(3))
            clause = tuple(sorted(terms))
            if representative in expected_quartet:
                assert expected_quartet[representative] == clause
            expected_quartet[representative] = clause
    assert sum(multiset_types.values()) == 1365
    assert len(expected_quartet) == 165
    assert expected_quartet == dict(instance["quartet_record"])
    assert Counter(expected_quartet.values()) == Counter(instance["quartet_clauses"])

    selector = instance["selector"]
    for value in (False, True):
        fixed = model.model(deletion=int(value))
        reduced = []
        for clause in instance["clauses"]:
            if any(abs(v) == selector and (v > 0) == value for v in clause):
                continue
            reduced.append(tuple(v for v in clause if abs(v) != selector))
        assert Counter(reduced) == Counter(fixed["clauses"])
        assert model.selected_row(instance, value) == int(value)

    for high, deleted in product(range(4), repeat=2):
        witness = next(p for p in permutations(range(4)) if p[high] == 0 and p[deleted] == (0 if deleted == high else 1))
        for vertex in range(12):
            relabel = lambda v: 3 * witness[v // 3] + v % 3
            assert relabel(shifted((vertex,), 1)[0]) == shifted((relabel(vertex),), 1)[0]
    assert instance["variables"] == 261 and len(instance["clauses"]) == 3508
    return {"arc_variables": 44, "rooted_fan_orbits": 220, "impossible_fan_orbits": 4,
            "fan_auxiliaries": 216, "fan_truth_table_cases": truth_checks,
            "degree_clauses": 2673, "quartet_orbits": 165,
            "four_multiset_basis_count": 1365,
            "four_multiset_type_count": {str(pattern): count for pattern, count in sorted(multiset_types.items())},
            "selector_relative_cases": 2, "row_symmetry_cases": 16,
            "variables": instance["variables"], "clauses": len(instance["clauses"])}


def control_audit(model, receiver, instance, arc_ids):
    control = []

    def retain(name, actual, expected_valid, expected_k):
        own = literal_reception(actual)
        existing = receiver.inspect(actual)
        assert own["valid"] == expected_valid and own["K"] == expected_k
        assert existing["valid"] == own["valid"] and existing["K"] == own["K"]
        assert existing["checked_four_label_multisets"] == own["four_multisets_checked"] == 1365
        control.append({"name": name, "template": actual, "independent_reception": own,
                        "receiver_reception": existing})

    baseline = literal_baseline()
    retain("literal_cyclic_equality", baseline, True, 960)
    baseline_arcs = {var for key, var in arc_ids.items() if key[2] == 1}
    assert model.orbit_arcs_from_template(baseline) == baseline_arcs
    assert model.row_degrees(baseline_arcs) == (4, 4, 4, 4)
    assert not all(clause_holds(clause, model.extension(instance, baseline_arcs)) for clause in instance["degree_clauses"])

    tournament_arcs = {var for key, var in arc_ids.items() if key[0] < key[1] or key[0] == key[1] and key[2] == 1}
    assert tournament_arcs == model.tournament_control()
    tournament = model.model(degrees=(10, 7, 4, 1), deletion=None)
    tournament_values = model.extension(tournament, tournament_arcs)
    assert all(clause_holds(clause, tournament_values) for clause in tournament["clauses"])
    actual = independent_edges(tournament_arcs, None, arc_ids)
    assert actual == model.decode(tournament_arcs, None)
    retain("complete_tournament", actual, True, 222)

    near_arcs = baseline_arcs | {arc_ids[(0, 1, 0)]}
    assert model.row_degrees(near_arcs) == (5, 4, 4, 4)
    for deleted in (0, 1):
        values = model.extension(instance, near_arcs, bool(deleted))
        for name in ("opposite_clauses", "degree_clauses", "fan_clauses"):
            assert all(clause_holds(clause, values) for clause in instance[name])
        assert not all(clause_holds(clause, values) for clause in instance["quartet_clauses"])
        actual = independent_edges(near_arcs, deleted, arc_ids)
        assert actual == model.decode(near_arcs, deleted)
        retain("strict_score_but_illegal_deleted_row_" + str(deleted), actual, False, 963)
    return control


def main():
    resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
    started = time.process_time()
    model_hash = sha(MODEL_PATH)
    assert model_hash == REVIEWED_MODEL_SHA256, "model changed after static review"
    run_hash = sha(RUN_PATH)
    assert run_hash == REVIEWED_RUN_SHA256, "launcher changed after static review"
    receiver_hash = sha(RECEIVER_PATH)
    model = module_from_file("orbit_frontier_model_reviewed", MODEL_PATH)
    receiver = module_from_file("orbit_frontier_receiver_reviewed", RECEIVER_PATH)
    arc_ids = {key: i for i, key in enumerate(model.ARC_KEY, 1)}
    instance = model.model()
    formula = formula_audit(model, instance, arc_ids)
    controls = control_audit(model, receiver, instance, arc_ids)
    for invalid in (False, True, -1, 4, "invalid"):
        try:
            model.model(deletion=invalid)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid deletion accepted: " + repr(invalid))
    assert sha(MODEL_PATH) == model_hash and sha(RECEIVER_PATH) == receiver_hash and sha(RUN_PATH) == run_hash
    control_path = HERE / "orbit-frontier-control.json"
    with control_path.open("x") as stream:
        json.dump(controls, stream, indent=2)
        stream.write("\n")
    result = {"status": "PASS", "model_source_sha256": model_hash,
              "audit_source_sha256": sha(Path(__file__)), "receiver_source_sha256": receiver_hash,
              "run_source_sha256": run_hash,
              "model_file": MODEL_PATH.name, "auditor_file": Path(__file__).name,
              "receiver_file": RECEIVER_PATH.name, "formula": formula,
              "control_file": control_path.name, "control_sha256": sha(control_path),
              "literal_control_count": len(controls), "literal_four_multisets_checked": 1365 * len(controls),
              "native_invocations": 0, "mathematical_preflight_invocations": 1,
              "cpu_seconds_before_export": time.process_time() - started,
              "maximum_rss_bytes_before_export": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "scope": "One deterministic source preflight: symbolic multiset coverage, exact degree and fan clauses, both selector branches, row symmetry, and four fixed literal controls. No search, random grid, or native solve."}
    output = HERE / "orbit-frontier-audit.json"
    with output.open("x") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps({key: result[key] for key in ("status", "model_source_sha256", "audit_source_sha256", "receiver_source_sha256", "cpu_seconds_before_export", "maximum_rss_bytes_before_export")}))


if __name__ == "__main__":
    main()
