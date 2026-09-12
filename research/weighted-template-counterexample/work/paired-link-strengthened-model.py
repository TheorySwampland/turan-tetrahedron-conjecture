"""Retain the original paired-link formula and add proved frontier constraints."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("paired_link_original", HERE / "paired-link-model.py")
original = module_from_spec(spec)
spec.loader.exec_module(original)
digest, helper = original.digest, original.helper
assert digest(HERE / "paired-link-model.py") == "23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad"
base, decode_strict, emit_cnf = original.base, original.decode_strict, original.emit_cnf


def lower(instance, literals, minimum, guard=None):
    clauses, count, merges = helper.weighted_upper_formula([1] * len(literals), len(literals) - minimum)
    size = len(literals)
    mapping = {i: lit for i, lit in enumerate(literals, 1)}
    mapping.update({i: instance["variables"] + i - size for i in range(size + 1, count + 1)})
    instance["variables"] += count - size

    def remap(literal):
        return mapping[abs(literal)] * (1 if literal > 0 else -1)

    for clause in clauses:
        instance["clauses"].append(tuple(([guard] if guard is not None else []) + [remap(lit) for lit in clause]))
    instance["merges"].extend(tuple([remap(lit) for lit in node] for node in merge) for merge in merges)


def interval(instance, variables, lo, hi, guard=None):
    lower(instance, variables, lo, guard)
    lower(instance, [-v for v in variables], len(variables) - hi, guard)


def formula(model):
    instance = original.formula(model)
    instance["original_variables"] = instance["variables"]
    instance["original_clauses"] = len(instance["clauses"])
    instance["variables"] += 1
    selector = instance["variables"]
    instance["frontier_selector"] = selector
    ids = model["ids"]
    lx = [ids[(i, i, 12)] for i in range(12)]
    ly = [ids[(i, i, 13)] for i in range(12)]
    rx = [ids[(i, 12, 12)] for i in range(12)]
    ry = [ids[(i, 13, 13)] for i in range(12)]
    cross = [ids[(i, 12, 13)] for i in range(12)]
    interval(instance, lx, 4, 4)
    # A positive guard activates its clauses when selector is false.
    interval(instance, ly, 4, 4, selector)
    interval(instance, cross, 9, 9, selector)
    interval(instance, rx, 5, 5, selector)
    interval(instance, ry, 4, 5, selector)
    # A negative guard activates its clauses when selector is true.
    interval(instance, ly, 6, 6, -selector)
    interval(instance, cross, 10, 10, -selector)
    interval(instance, rx, 4, 5, -selector)
    interval(instance, ry, 2, 3, -selector)
    lower(instance, rx + ry, 7, -selector)
    for i in range(12):
        local = [ids[(min(i, j), max(i, j), new)] for new in (12, 13)
                 for j in range(12) if j != i] + [cross[i]]
        assert len(local) == len(set(local)) == 23
        lower(instance, local, 13)
    for i, j in combinations(range(12), 2):
        px, py = ids[(i, j, 12)], ids[(i, j, 13)]
        instance["clauses"].append((-selector, -cross[i], -cross[j], px, py))
        instance["clauses"].append((-selector, cross[i], cross[j], -px))
        instance["clauses"].append((-selector, cross[i], cross[j], -py))
    for a, b in zip(lx, ly):
        instance["clauses"].append((-selector, -a, -b))
    return instance


def preflight(output):
    started = time.process_time()
    checks = 0
    for n, threshold in [(12, 4), (12, 6), (23, 13), (24, 7)]:
        for input_sign in (-1, 1):
            literals = [input_sign * i for i in range(1, n + 1)]
            for guard_sign in (-1, 1):
                for guard_value in (False, True):
                    for true_count in (threshold - 1, threshold, threshold + 1):
                        test = {"variables": n + 1, "clauses": [], "merges": []}
                        guard = guard_sign * (n + 1)
                        lower(test, literals, threshold, guard)
                        values = [False] + [(i < true_count) == (input_sign > 0) for i in range(n)] + [guard_value]
                        extended = helper.canonical_extension(values, test["merges"], test["variables"])
                        expected = (guard_value == (guard_sign > 0)
                                    or sum(values[abs(lit)] == (lit > 0) for lit in literals) >= threshold)
                        assert helper.clauses_hold(test["clauses"], extended) == expected
                        checks += 1
    model = base()
    instance = formula(model)
    assert instance["original_variables"] == 2056 and instance["original_clauses"] == 17558
    assert instance["frontier_selector"] == 2057 and checks == 96
    result = {"status": "PASS", "source_sha256": digest(__file__),
              "dependency_sha256": {name: digest(HERE / name) for name in
                                    ["paired-link-model.py", "row-link-model.py", "constructive-cayley.py", "template.py"]},
              "guarded_cardinality_controls": checks, "receiver_objects": 0,
              "old_model_receiver_replays": 0, "native_solver_invocations": 0,
              "original_variables": instance["original_variables"], "original_clauses": instance["original_clauses"],
              "frontier_selector": instance["frontier_selector"],
              "cnf_variables": instance["variables"], "cnf_clauses": len(instance["clauses"]),
              "process_cpu_seconds_before_export": time.process_time() - started}
    Path(output).write_text(json.dumps(result, indent=2) + "\n")
    return result
