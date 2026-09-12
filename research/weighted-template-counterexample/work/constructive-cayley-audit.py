"""Independent finite model audit; never launches a native executable."""

from collections import Counter
import ast
from fractions import Fraction
import hashlib
import importlib.util
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import resource
import sys
import time

HERE = Path(__file__).resolve().parent
PRODUCER = HERE / "constructive-cayley.py"
REVIEWED_PRODUCER_SHA256 = "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_producer():
    sys.path.insert(0, str(HERE))
    spec = importlib.util.spec_from_file_location("constructive_cayley_audited", PRODUCER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def shifted(edge, amount, action):
    if action == "regular":
        return tuple(sorted((v + amount) % 12 for v in edge))
    return tuple(sorted(3 * (v // 3) + (v % 3 + amount) % 3 for v in edge))


def literal_edges():
    result = set()
    for edge in product(range(12), repeat=3):
        if len(set(edge)) > 1:
            result.add(tuple(sorted(edge)))
    return result


def audit_action(producer, action):
    instance = producer.model(action)
    edges = literal_edges()
    order = 12 if action == "regular" else 3
    independent_partition = {
        frozenset(shifted(edge, k, action) for k in range(order))
        for edge in edges
    }
    assert independent_partition == {frozenset(o) for o in instance["orbits"]}
    assert set(instance["edge_id"]) == edges
    assert len(edges) == 352

    ordered_count = Counter()
    for edge in product(range(12), repeat=3):
        if len(set(edge)) > 1:
            ordered_count[instance["edge_id"][tuple(sorted(edge))]] += 1
    assert [ordered_count[i] for i in range(1, len(instance["orbits"]) + 1)] == instance["coefficients"]

    literal_clauses = set()
    multiset_type = Counter()
    for four in combinations_with_replacement(range(12), 4):
        multiset_type[tuple(sorted(Counter(four).values(), reverse=True))] += 1
        faces = [tuple(four[j] for j in range(4) if j != i) for i in range(4)]
        if any(len(set(face)) == 1 for face in faces):
            continue
        literal_clauses.add(tuple(sorted(set(-instance["edge_id"][face] for face in faces))))
    assert literal_clauses == set(instance["clauses"])
    assert sum(multiset_type.values()) == 1365

    control_edges = set()
    for edge in edges:
        macro = Counter(v % 3 for v in edge)
        if len(macro) == 3:
            control_edges.add(edge)
        elif len(macro) == 2:
            repeated = next(v for v, count in macro.items() if count == 2)
            if macro[(repeated + 1) % 3] == 1:
                control_edges.add(edge)
    control = producer.baseline(instance)
    assert control_edges == {tuple(e) for e in control["edges"]}
    assert control["weights"] == [1] * 12
    for four in combinations_with_replacement(range(12), 4):
        assert any(tuple(four[j] for j in range(4) if j != i) not in control_edges for i in range(4))
    ordered_k = sum(tuple(sorted(edge)) in control_edges for edge in product(range(12), repeat=3))
    assert ordered_k == 960
    assert Fraction(ordered_k, 12**3) == Fraction(5, 9)
    reception = producer.inspect(control)
    assert reception["valid"] and reception["K"] == ordered_k
    assert reception["checked_four_label_multisets"] == 1365
    assert not reception["counterexample"]

    target = producer.target_formula(instance)
    assert target["effective_minimum_k"] == (972 if action == "regular" else 963)
    return {
        "action": action,
        "edge_position_count": len(edges),
        "orbit_count": len(independent_partition),
        "orbit_histogram": [
            {"edge_label_count": size, "orbit_size": length, "count": count}
            for (size, length), count in sorted(Counter((len(set(next(iter(o)))), len(o)) for o in independent_partition).items())
        ],
        "multiset_type_count": {"".join(map(str, kind)): count for kind, count in sorted(multiset_type.items())},
        "complete_four_multiset_count": 1365,
        "legality_clause_count": len(literal_clauses),
        "literal_control_edge_count": len(control_edges),
        "literal_control_ordered_K": ordered_k,
        "effective_strict_K": target["effective_minimum_k"],
        "target_variable_count": target["variables"],
        "target_clause_count": len(target["clauses"]),
    }


def audit_totalizer(producer):
    checks = 0
    for weights in ([1], [2], [1, 1], [2, 3], [1, 2, 1]):
        for bound in range(-1, sum(weights) + 1):
            clauses, nvar, _ = producer.weighted_upper_formula(weights, bound)
            for bits in product((False, True), repeat=len(weights)):
                found = False
                for auxiliary in product((False, True), repeat=nvar - len(weights)):
                    assignment = (False,) + bits + auxiliary
                    if all(any(assignment[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses):
                        found = True
                        break
                expected = sum(w for w, present in zip(weights, bits) if not present) <= bound
                assert found == expected
                checks += 1
    return checks


def main():
    started = time.process_time()
    producer = load_producer()
    record = {
        "status": "PASS" if sha(PRODUCER) == REVIEWED_PRODUCER_SHA256 else "MATH_PASS_SOURCE_REVIEW_REQUIRED",
        "producer_source_sha256": sha(PRODUCER),
        "audit_source_sha256": sha(Path(__file__)),
        "receiver_source_sha256": sha(HERE / "template.py"),
        "native_solver_calls": 0,
        "package_installation": False,
        "action": [audit_action(producer, action) for action in ("regular", "four-cycle3")],
        "totalizer_exhaustive_primary_assignments": audit_totalizer(producer),
        "mathematical_scope": "Exact equivalence to all four-label multisets, complete orbit partition, independently counted ordered objective, and literal equality control. No exhaustive construction search.",
        "finite_bound_scope": "The retained literature-dependent finite bound excludes the regular action. The semiregular action permits only A=51,T=135,K=963 under the retained bound; its aggregate necessary conditions are consistent.",
        "totalizer_proof": "At every merge, each true child threshold forces the corresponding summed output threshold. Thus true missing weight above the bound forces the forbidden root threshold. Conversely, assigning outputs to the exact capped subtree sums satisfies every implication whenever the bound holds.",
        "full_multiset_equivalence": {
            "aaaa_aaab": "Automatically safe because an aaa face is absent.",
            "aabb": "Exactly the clause forbidding simultaneous aab and abb, hence reciprocal arcs.",
            "aabc": "Exactly the clause forbidding aab, aac, and abc simultaneously, hence selected triples have no outgoing two-star.",
            "abcd": "Exactly the clause requiring at least one of the four distinct triple faces absent.",
        },
        "resource_control_review": {
            "one_pilot": "Exclusive x-mode reservation is written before a native solve; interruptions retain the reservation.",
            "source_binding": "Pilot requires PASS for the exact producer and receiver source hashes.",
            "cpu": "One solver process has 6-second native CPU and 7-second outer wall caps. The corrected invocation has preparation's 3-second admission gate, the optional checker's 8.5-second gate, the active-child aggregate watchdog at 9.5 seconds, and a final 10-second current-invocation comparison. The route allocation was revised to 20 seconds before native execution; unmeasured historical and total-route CPU remain null, with no inferred numeric charge.",
            "memory": "The rejected macOS RLIMIT_RSS call is removed. The 200000000-byte combined-memory boundary is polled and checked after execution; this is not a hard operating-system memory cap.",
            "exception_scope": "A ps timeout, parse error, or operating-system error is caught, the native process is killed, then waited for, and a censor reason is retained.",
            "proof": "UNSAT is labeled verified only if the retained CNF/proof check returns zero and contains s VERIFIED. UNKNOWN and unchecked UNSAT make no certified exclusion claim.",
            "execution_scope": "Static control-flow review only; this audit launches no native solver or proof checker.",
        },
        "strict_semiregular_structure": {
            "A": 51, "T": 135, "K": 963,
            "row_outdegree_multiset": [4, 4, 4, 5],
            "forced_missing_distinct_triples": 84,
            "additional_missing_distinct_triples": 1,
            "selected_arc_orbits": 17,
            "selected_size_three_distinct_orbits": 44,
            "selected_fixed_distinct_orbits": 3,
            "scope": "Necessary conditions from retained finite-bound premises plus invariance and star counting; they are not imposed as extra assumptions by the producer.",
        },
    }
    record["cpu_seconds_before_export"] = time.process_time() - started
    record["maximum_rss_bytes_before_export"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    output = HERE / "constructive-cayley-audit.json"
    output.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({key: record[key] for key in ("status", "producer_source_sha256", "totalizer_exhaustive_primary_assignments", "cpu_seconds_before_export", "maximum_rss_bytes_before_export")}))


def resource_revision():
    started = time.process_time()
    frozen_source = HERE / "constructive-cayley-launch-failed.py"
    frozen_audit = HERE / "constructive-cayley-launch-failed-audit.json"
    record = json.loads(frozen_audit.read_text())
    assert record["status"] == "PASS"
    assert record["producer_source_sha256"] == sha(frozen_source)
    assert record["receiver_source_sha256"] == sha(HERE / "template.py")
    assert sha(PRODUCER) == REVIEWED_PRODUCER_SHA256
    old_tree = ast.parse(frozen_source.read_text())
    new_tree = ast.parse(PRODUCER.read_text())
    functions = lambda tree: {node.name: ast.dump(node, include_attributes=False) for node in tree.body if isinstance(node, ast.FunctionDef)}
    old_functions, new_functions = functions(old_tree), functions(new_tree)
    assert old_functions.keys() == new_functions.keys()
    unchanged = sorted(set(old_functions) - {"subprocess_limit", "pilot"})
    assert all(old_functions[name] == new_functions[name] for name in unchanged)
    record["mathematical_audit_inherited_from"] = {
        "file": frozen_audit.name,
        "sha256": sha(frozen_audit),
        "source_file": frozen_source.name,
        "source_sha256": sha(frozen_source),
        "unchanged_function_count": len(unchanged),
        "unchanged_function": unchanged,
        "mathematical_replay_performed": False,
        "original_cpu_seconds_before_export": record["cpu_seconds_before_export"],
    }
    record["producer_source_sha256"] = sha(PRODUCER)
    record["audit_source_sha256"] = sha(Path(__file__))
    record["resource_control_review"].update({
        "one_pilot": "The fresh corrected pilot has an exclusive x-mode reservation. The failed before-exec pilot, source, audit, CNF, and log are preserved; their hashes are recorded by the corrected pilot.",
        "cpu": "The corrected invocation keeps preparation's 3-second admission gate, the optional checker's 8.5-second gate, the active-child aggregate watchdog at 9.5 seconds, and a final 10-second current-invocation comparison. Native caps remain 6 seconds for the solver and 1 second for a checker. The route allocation was revised to 20 seconds before native execution; historical and total-route CPU remain null, with no inferred numeric charge or claim that the unknown historical total lies below a numeric cap.",
        "memory": "The rejected macOS RLIMIT_RSS call is removed. The 200000000-byte combined-memory boundary remains polled and checked after execution; this is not a hard operating-system memory cap.",
        "revision_scope": "Only resource and artifact-integrity changes were reviewed. AST comparison certifies every producer function except subprocess_limit and pilot is unchanged from the retained mathematical PASS.",
    })
    record["cpu_seconds_before_export"] = time.process_time() - started
    record["maximum_rss_bytes_before_export"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    (HERE / "constructive-cayley-audit.json").write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps({key: record[key] for key in ("status", "producer_source_sha256", "cpu_seconds_before_export", "maximum_rss_bytes_before_export")}))


if __name__ == "__main__":
    resource_revision() if sys.argv[1:] == ["--resource-only"] else main()
