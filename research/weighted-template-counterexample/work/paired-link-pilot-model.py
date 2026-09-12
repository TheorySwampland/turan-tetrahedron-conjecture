"""Two new labels at a fixed equality seed; pure model and fixed preflight."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location("paired_link_seed", HERE / "row-link-model.py")
row = module_from_spec(spec)
spec.loader.exec_module(row)
helper = row.helper
digest = row.digest
inspect = row.inspect


def base():
    old = row.seed([0, 1, 0, 1], [1, 1, 1, 1])
    pairs, coefficients, old_clauses = row.pair_data(old)
    edge = ([tuple(pair) + (12,) for pair in pairs]
            + [tuple(pair) + (13,) for pair in pairs]
            + [(i, 12, 12) for i in range(12)]
            + [(i, 13, 13) for i in range(12)]
            + [(i, 12, 13) for i in range(12)])
    ids = {triple: index for index, triple in enumerate(edge, 1)}
    assert len(ids) == len(edge) == 192
    clauses = []
    for new, offset in [(12, 0), (13, 78)]:
        clauses.extend(tuple(lit - offset for lit in clause) for clause in old_clauses)
        for i in range(12):
            clauses.append((-ids[(i, new, new)], -ids[(i, i, new)]))
        for i, j in combinations(range(12), 2):
            clauses.append((-ids[(i, new, new)], -ids[(j, new, new)], -ids[(i, j, new)]))
    for i, j in pairs:
        clauses.append(tuple({-ids[(i, j, 12)], -ids[(i, j, 13)],
                              -ids[(i, 12, 13)], -ids[(j, 12, 13)]}))
    clauses = sorted({tuple(sorted(clause)) for clause in clauses})
    assert len(clauses) == 602
    return {"old": old, "edge": edge, "ids": ids, "pairs": pairs,
            "coefficients": coefficients, "legality": clauses}


def literal_clauses(model):
    old = {tuple(e) for e in model["old"]["edges"]}
    variables = model["ids"]
    clauses = set()
    four_count = 0
    for four in combinations_with_replacement(range(14), 4):
        four_count += 1
        faces = {four[:i] + four[i + 1:] for i in range(4)}
        if any(face not in old and face not in variables for face in faces):
            continue
        clause = tuple(sorted(-variables[face] for face in faces if face in variables))
        assert clause, "old seed is illegal"
        clauses.add(clause)
    return sorted(clauses), four_count


def formula(model, minimum_b=27):
    clauses = list(model["legality"])
    merges = []
    count = 192

    def lower(ids, weights, minimum):
        nonlocal count
        encoded, local_count, local_merges = helper.weighted_upper_formula(weights, sum(weights) - minimum)
        n = len(ids)
        mapping = {i: var for i, var in enumerate(ids, 1)}
        mapping.update({i: count + i - n for i in range(n + 1, local_count + 1)})
        count += local_count - n

        def remap(literal):
            return mapping[abs(literal)] * (1 if literal > 0 else -1)

        clauses.extend(tuple(remap(lit) for lit in clause) for clause in encoded)
        merges.extend(tuple([remap(lit) for lit in node] for node in merge) for merge in local_merges)

    lower(list(range(1, 79)), model["coefficients"], 80)
    lower(list(range(79, 157)), model["coefficients"], 80)
    lower(list(range(157, 193)), [1] * 24 + [2] * 12, minimum_b)
    return {"clauses": clauses, "variables": count, "merges": merges,
            "minimum_link_score": 80, "minimum_b": minimum_b}


def score(model, values):
    assert len(values) == 193 and not values[0]
    wx = sum(c for i, c in enumerate(model["coefficients"], 1) if values[i])
    wy = sum(c for i, c in enumerate(model["coefficients"], 79) if values[i])
    dx, dy, e = sum(values[157:169]), sum(values[169:181]), sum(values[181:193])
    return {"Wx": wx, "Wy": wy, "Dx": dx, "Dy": dy, "E": e,
            "B": dx + dy + 2 * e,
            "loop_x": sum(values[model["ids"][(i, i, 12)]] for i in range(12)),
            "loop_y": sum(values[model["ids"][(i, i, 13)]] for i in range(12))}


def construct(model, values, multiplier):
    assert type(multiplier) is int and multiplier > 0
    edges = model["old"]["edges"] + [list(e) for e, chosen in zip(model["edge"], values[1:]) if chosen]
    return {"weights": [multiplier] * 12 + [1, 1], "edges": sorted(edges)}


def clone_assignment(model, first, second):
    old = {tuple(e) for e in model["old"]["edges"]}
    alias = list(range(12)) + [first, second]
    return [False] + [tuple(sorted(alias[v] for v in e)) in old for e in model["edge"]]


def decode_strict(model, values):
    assert helper.clauses_hold(model["legality"], values)
    scores = score(model, values)
    assert scores["Wx"] >= 80 and scores["Wy"] >= 80 and scores["B"] >= 27
    actual = construct(model, values, 5)
    received = inspect(actual)
    expected = 960 * 125 + 75 * (scores["Wx"] + scores["Wy"]) + 15 * scores["B"]
    assert received["K"] == expected and received["Q"] == 62
    assert received["counterexample"]
    return {"score": scores, "certificate": actual, "inspection": received}


def emit_cnf(instance, path):
    row.emit_cnf(instance, path)


def preflight(output):
    started = time.process_time()
    model = base()
    literal, count = literal_clauses(model)
    assert literal == model["legality"] and count == 2380
    strict = formula(model)
    control = formula(model, 24)
    records = []
    for first, second, expected_e in [(0, 0, 4), (0, 1, 8), (0, 3, 7)]:
        values = clone_assignment(model, first, second)
        scores = score(model, values)
        assert scores["Wx"] == scores["Wy"] == 80
        assert scores["Dx"] == scores["Dy"] == 4 and scores["E"] == expected_e
        assert helper.clauses_hold(model["legality"], values)
        actual = construct(model, values, 1)
        received = inspect(actual)
        assert received["valid"] and received["K"] == 1464 + 6 * expected_e
        expanded = helper.canonical_extension(values, strict["merges"], strict["variables"])
        assert not helper.clauses_hold(strict["clauses"], expanded)
        relaxed = helper.canonical_extension(values, control["merges"], control["variables"])
        assert helper.clauses_hold(control["clauses"], relaxed) == (scores["B"] >= 24)
        records.append({"clone_pair": [first, second], "score": scores,
                        "certificate": actual, "inspection": received})
    result = {"status": "PASS", "source_sha256": digest(__file__),
              "dependency_sha256": {name: digest(HERE / name) for name in
                                    ["row-link-model.py", "constructive-cayley.py", "template.py"]},
              "edge_variables": 192, "legality_clauses": 602,
              "literal_clause_four_multisets": count, "cnf_variables": strict["variables"],
              "cnf_clauses": len(strict["clauses"]), "minimum_link_score": 80, "minimum_b": 27,
              "fixture": records, "receiver_objects": 3, "receiver_four_multisets": 7140,
              "native_solver_invocations": 0,
              "process_cpu_seconds_before_export": time.process_time() - started}
    Path(output).write_text(json.dumps(result, indent=2) + "\n")
    return result
