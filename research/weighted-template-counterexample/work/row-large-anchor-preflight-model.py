"""Exact realization of 24 placements of a formal positive-proper-minor anchor.

The frozen frontier contributes its unchanged 1188 variables and 4121 clauses.
Twenty-four fresh selectors choose the distinct simultaneous row permutations of
ANCHOR. Each selector implies all ten counts exactly, via the existing signed
thresholds count>=a and NOT(count>=a+1). At the unique zero diagonal the lower
bound count>=0 is a tautology for the retained unsigned count, so only this
bound is omitted; NOT(count>=1) remains. All other nineteen bounds per profile
are nonconstant. One at-least-one clause and 24*19 binary clauses give 1212
variables and 4578 clauses.
No at-most-one clause is needed: distinct exact matrices cannot both hold.

The anchor is formal, not a known legal primary assignment. Its unique count-zero
and count-one rows are fixed by every automorphism. The two count-three rows
have different incidences to each, so all 24 simultaneous placements are distinct.
The fixed RBRB seed is never permuted: each target places aggregate counts and
their associated masses into its four ordered physical rows. The former anchor
is only a source architecture reference, not a passing preflight prerequisite.

The base instance is retained separately. Selector variables are deliberately
not allocated in its canonical circuit. Reception checks the entire native
assignment, evaluates and checks the original base circuit, recounts actual
primary pairs, and matches the exact selected profile before literal decoding.
The independent retained template.py receiver then checks all four multisets
and exact density. No cached cone, cofactor search, or completion is used.

Import defines helpers only. Formula generation, file export, and candidate
reception require explicit calls. Native execution belongs to the launcher.
"""

from collections.abc import Mapping
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-frontier-model.py": "7619ab7fea190da73da913cb6022349cf77e21f3103d32ed2de2bccc309ac232",
    "row-link-model.py": "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17",
    "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db",
}
ARCHITECTURE_SOURCE_SHA256 = "ad80573a615c2e608ef345c89f2d839a8dac3150d0322b14b1d88d66661fb0b6"
ANCHOR = ((3, 7, 5, 6), (7, 0, 6, 5), (5, 6, 3, 7), (6, 5, 7, 1))
VECTOR = (57, 35, 62, 45)
ENTRIES = tuple((r, s) for r in range(4) for s in range(r, 4))
BASE_VARIABLES, BASE_CLAUSES = 1188, 4121
VARIABLES, CLAUSES = 1212, 4578
_modules = {}


def _load(filename):
    path = HERE / filename
    if sha256(path.read_bytes()).hexdigest() != DEPENDENCIES[filename]:
        raise RuntimeError("changed pinned source: " + filename)
    if filename not in _modules:
        spec = spec_from_file_location("row_large_anchor_" + filename.replace("-", "_"), path)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        _modules[filename] = module
    return _modules[filename]


def profiles():
    """Lexicographic simultaneous placements; new row r uses old p[r]."""
    result, seen = [], set()
    for permutation in permutations(range(4)):
        matrix = tuple(tuple(ANCHOR[i][j] for j in permutation) for i in permutation)
        if matrix in seen:
            raise RuntimeError("the new anchor unexpectedly has a row automorphism")
        seen.add(matrix)
        result.append({"permutation": permutation, "matrix": matrix,
                       "vector": tuple(VECTOR[i] for i in permutation)})
    if len(result) != 24:
        raise RuntimeError("expected 24 distinct anchor placements")
    return tuple(result)


def formula():
    """Return a native CNF and its unmodified canonical base as separate objects."""
    base = _load("row-frontier-model.py").formula()
    if base["variables"] != BASE_VARIABLES or len(base["clauses"]) != BASE_CLAUSES:
        raise RuntimeError("unexpected frozen frontier dimensions")
    targets = profiles()
    selectors = tuple(range(BASE_VARIABLES + 1, VARIABLES + 1))
    suffix = [selectors]
    for selector, target in zip(selectors, targets):
        for r, s in ENTRIES:
            count = target["matrix"][r][s]
            upper = base["thresholds"][r, s, count + 1]
            bounds = ([base["thresholds"][r, s, count]] if count > 0 else []) + [-upper]
            for literal in bounds:
                if (type(literal) is not int or not 1 <= abs(literal) <= BASE_VARIABLES
                        or abs(literal) == abs(base["circuit"].true)):
                    raise RuntimeError("anchor bound is not a nonconstant base literal")
            suffix.extend((-selector, literal) for literal in bounds)
    clauses = list(base["clauses"]) + suffix
    if len(suffix) != 457 or len(clauses) != CLAUSES:
        raise RuntimeError("unexpected exact-anchor suffix dimensions")
    return {"base": base, "variables": VARIABLES, "clauses": clauses,
            "selectors": selectors, "profiles": targets, "anchor_clauses": tuple(suffix)}


def emit_cnf(instance, path):
    """Export the extended CNF without replacing an existing artifact."""
    with Path(path).open("x", encoding="utf-8") as stream:
        stream.write(f"p cnf {instance['variables']} {len(instance['clauses'])}\n")
        for clause in instance["clauses"]:
            stream.write(" ".join(map(str, clause)) + " 0\n")


def _assignment(values, maximum):
    if isinstance(values, Mapping):
        if (any(type(key) is not int for key in values)
                or set(values) != set(range(1, maximum + 1))
                or any(type(value) not in (bool, int) or value not in (0, 1)
                       for value in values.values())):
            raise ValueError("SAT mapping must assign every variable exactly")
        return {key: bool(value) for key, value in values.items()}
    result = {}
    for literal in values:
        if (type(literal) is not int or not 1 <= abs(literal) <= maximum
                or abs(literal) in result):
            raise ValueError("invalid, duplicate, or out-of-range SAT literal")
        result[abs(literal)] = literal > 0
    if set(result) != set(range(1, maximum + 1)):
        raise ValueError("SAT literal sequence is incomplete")
    return result


def _literal(literal, values):
    return values[abs(literal)] if literal > 0 else not values[abs(literal)]


def _check_clauses(clauses, values, maximum):
    for clause in clauses:
        if any(type(literal) is not int or not 1 <= abs(literal) <= maximum for literal in clause):
            raise ValueError("invalid or unallocated clause literal")
        if not any(_literal(literal, values) for literal in clause):
            raise ValueError("assignment fails a retained clause")


def _unsigned(word, values):
    return sum(int(_literal(literal, values)) << bit for bit, literal in enumerate(word))


def checked_assignment(instance, values):
    """Check native CNF, canonical base, literal pair counts, and exact profile."""
    assignment = _assignment(values, instance["variables"])
    _check_clauses(instance["clauses"], assignment, instance["variables"])
    base = instance["base"]
    primary = [assignment[index] for index in range(1, 79)]
    canonical = base["circuit"].evaluate(primary)
    if (set(canonical) != set(range(1, BASE_VARIABLES + 1))
            or any(canonical[index] != assignment[index] for index in canonical)):
        raise ValueError("native base values differ from the canonical primary assignment")
    _check_clauses(base["clauses"], canonical, BASE_VARIABLES)
    expected_pairs = tuple((i, j) for i in range(12) for j in range(i, 12))
    if tuple(base["pairs"]) != expected_pairs:
        raise ValueError("unexpected primary pair order")
    link = [[False] * 12 for _ in range(12)]
    for (i, j), chosen in zip(base["pairs"], primary):
        link[i][j] = link[j][i] = chosen
    matrix = [[sum(link[i][j] for i in range(3 * r, 3 * r + 3)
                   for j in range(3 * s, 3 * s + 3)) for s in range(4)] for r in range(4)]
    for r, s in ENTRIES:
        if _unsigned(base["counts"][r][s], canonical) != matrix[r][s]:
            raise ValueError("canonical and literal row counts disagree")
    if _unsigned(base["score"], canonical) != sum(map(sum, matrix)):
        raise ValueError("canonical and literal unit scores disagree")
    for (r, s, minimum), literal in base["thresholds"].items():
        if _literal(literal, canonical) != (matrix[r][s] >= minimum):
            raise ValueError("canonical and literal threshold meanings disagree")
    selected = [i for i, selector in enumerate(instance["selectors"]) if assignment[selector]]
    matching = [i for i, target in enumerate(instance["profiles"])
                if tuple(map(tuple, matrix)) == target["matrix"]]
    if len(matching) != 1 or selected != matching:
        raise ValueError("native selectors do not identify the unique exact row profile")
    index = matching[0]
    target = instance["profiles"][index]
    vector = target["vector"]
    if any(sum((5 - matrix[r][s]) * vector[s] for s in range(4)) != -1 for r in range(4)):
        raise ValueError("the matched profile lost its exact negative witness")
    return {"primary": primary, "row_matrix": matrix, "profile_index": index,
            "permutation": list(target["permutation"]), "vector": list(vector),
            "row_weights": [2 * value for value in vector],
            "canonical_base_checked": True, "full_native_assignment_checked": True}


def decode_candidate(instance, values):
    """Return a literal counterexample only after complete assignment reception."""
    checked = checked_assignment(instance, values)
    old = _load("row-link-model.py").seed([0, 1, 0, 1], checked["row_weights"])
    candidate = {"weights": old["weights"] + [1],
                 "edges": old["edges"] + [[i, j, 12]
                     for (i, j), chosen in zip(instance["base"]["pairs"], checked["primary"])
                     if chosen]}
    received = _load("template.py").inspect(candidate)
    if (not received["valid"] or not received["counterexample"]
            or received["Q"] != 1195 or received["K"] != 948050328
            or received["margin_9K_minus_5Q3"] != 3577
            or received["checked_four_label_multisets"] != 1820):
        raise ValueError("literal receiver rejected the exact anchor extension")
    return {"assignment_check": checked, "certificate": candidate, "inspection": received}
