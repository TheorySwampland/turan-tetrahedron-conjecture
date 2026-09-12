"""Exact 468-placement realization union at crossing sum 34 and maximum six.

The frozen actual frontier base remains 1188 variables and 4121 clauses. The 24
explicit normalized types below give 108/264/96 distinct placements in the
one-four/adjacent-five/disjoint-five families. Only the historical A0/A1 types
are omitted. Six types with singular 333 proper faces remain, giving 72 profiles.
No positive-triple-determinant filter or new geometric clause is introduced.

Each fresh selector fixes all ten counts through existing signed thresholds.
There are 168 profiles with one zero diagonal: only their tautological count>=0
lower bound is omitted. Thus 9192 binary bounds plus one selector disjunction
give 1656 variables and 13314 clauses. Distinct exact matrices cannot both hold,
so no at-most-one clause is needed. Targets are placed into the fixed physical
RBRB rows; the seed itself is not permuted.

Every type has an explicit strictly positive raw integer witness from the
reviewed row-crossing-34-low.md identities. With delta=-wCw>0 and S=sum(w),
L=(45S+5)//(27delta)+1 gives final old cell masses Lw and new mass one.
The exact margin is 27L^2 delta-45LS-5. No common Cw=-lambda*1 is assumed.

Reception checks the complete native CNF assignment, all 1188 canonical base
values, 78 literal pair indicators, all ten counts, unit score, 74 threshold
meanings, every actual old-edge clause including repeated labels, and the
unique selected profile. Only then does template.py inspect the actual
thirteen-label extension and all 1820 four-label multisets. No cached cone,
completion, old preflight replay, or native call occurs in this module.
Import defines constants and helpers only; all mathematical work needs an
explicit call under the separately frozen controller allocation.
"""

from collections.abc import Mapping
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement, permutations
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-frontier-model.py": "7619ab7fea190da73da913cb6022349cf77e21f3103d32ed2de2bccc309ac232",
    "row-link-model.py": "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17",
    "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db",
}
ARCHITECTURE_SOURCE_SHA256 = "59fb5265924deea496996b46adf74ef025fecb094ee12fa682feb7592e5cc4d0"
ANCHORS = (
    ("F01", "one_four", (1, 3, 4, 4), 12),
    ("F02", "one_four", (1, 3, 4, 5), 24),
    ("F03", "one_four", (1, 4, 3, 3), 12),
    ("F04", "one_four", (1, 4, 3, 4), 24),
    ("F05", "one_four", (2, 2, 2, 3), 12),
    ("F06", "one_four", (2, 2, 2, 4), 12),
    ("F07", "one_four", (2, 2, 2, 5), 12),
    ("A01", "adjacent_fives", (2, 3, 2, 2), 12),
    ("A02", "adjacent_fives", (2, 4, 2, 2), 12),
    ("A03", "adjacent_fives", (2, 5, 2, 2), 12),
    ("A04", "adjacent_fives", (3, 1, 1, 4), 24),
    ("A05", "adjacent_fives", (2, 1, 2, 4), 24),
    ("A06", "adjacent_fives", (1, 2, 3, 4), 24),
    ("A07", "adjacent_fives", (1, 3, 3, 4), 24),
    ("A08", "adjacent_fives", (1, 4, 3, 4), 24),
    ("A09", "adjacent_fives", (1, 5, 3, 4), 24),
    ("A10", "adjacent_fives", (1, 2, 3, 5), 24),
    ("A11", "adjacent_fives", (1, 3, 3, 5), 24),
    ("A12", "adjacent_fives", (1, 2, 4, 4), 12),
    ("A13", "adjacent_fives", (1, 2, 4, 5), 24),
    ("D01", "disjoint_fives", (1, 2, 2, 4), 24),
    ("D02", "disjoint_fives", (1, 2, 2, 5), 24),
    ("D03", "disjoint_fives", (1, 3, 2, 3), 24),
    ("D04", "disjoint_fives", (1, 4, 2, 3), 24),
)
ENTRIES = tuple((r, s) for r in range(4) for s in range(r, 4))
BASE_VARIABLES, BASE_CLAUSES = 1188, 4121
VARIABLES, CLAUSES = 1656, 13314
_modules = {}


def _load(filename):
    path = HERE / filename
    if sha256(path.read_bytes()).hexdigest() != DEPENDENCIES[filename]:
        raise RuntimeError("changed pinned source: " + filename)
    if filename not in _modules:
        spec = spec_from_file_location("row_b34_boundary_" + filename.replace("-", "_"), path)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        _modules[filename] = module
    return _modules[filename]


def anchor_data(anchor):
    """Construct one prescribed normalized matrix and its exact raw extension."""
    tag, family, deficits, placements = anchor
    p, q, r, s = deficits
    matrix = [[6] * 4 for _ in range(4)]
    for i, value in enumerate(deficits):
        matrix[i][i] = 5 - value
    m = r * s - 1
    if family == "one_four":
        matrix[2][3] = matrix[3][2] = 4
        total_hub = p + q + 2
        raw = (m * (q + 1), m * (p + 1), total_hub * (s - 1), total_hub * (r - 1))
    elif family == "adjacent_fives":
        matrix[1][2] = matrix[2][1] = matrix[1][3] = matrix[3][1] = 5
        raw = (q * m, m, q * (s + 1), q * (r + 1))
    elif family == "disjoint_fives":
        matrix[0][1] = matrix[1][0] = matrix[2][3] = matrix[3][2] = 5
        raw = (q * (r + s), p * (r + s), p * q * s, p * q * r)
    else:
        raise RuntimeError("unknown prescribed crossing family")
    if any(type(value) is not int or value <= 0 for value in raw):
        raise RuntimeError("raw witness is not a positive integer vector")
    raw_total = sum(raw)
    raw_score = sum(matrix[i][j] * raw[i] * raw[j] for i in range(4) for j in range(4))
    gap = raw_score - 5 * raw_total**2
    if gap <= 0:
        raise RuntimeError("prescribed raw witness is not strictly improving")
    scale = (45 * raw_total + 5) // (27 * gap) + 1
    weights = tuple(scale * value for value in raw)
    total = sum(weights)
    mass = 3 * total + 1
    numerator = 15 * total**3 + 3 * scale**2 * raw_score
    margin = 27 * scale**2 * gap - 45 * scale * raw_total - 5
    if margin <= 0 or 9 * numerator - 5 * mass**3 != margin:
        raise RuntimeError("prescribed scale failed its exact strict extension")
    return {"tag": tag, "family": family, "deficits": deficits, "placements": placements,
            "matrix": tuple(map(tuple, matrix)), "raw_row_weights": raw,
            "raw_gap": gap, "old_scale": scale, "old_row_weights": weights,
            "expected_Q": mass, "expected_K": numerator, "expected_margin": margin}


def profiles():
    """Tag order then first lexicographic placement; new row r uses old p[r]."""
    result, all_seen = [], set()
    for specification in ANCHORS:
        anchor = anchor_data(specification)
        seen = {}
        for permutation in permutations(range(4)):
            matrix = tuple(tuple(anchor["matrix"][i][j] for j in permutation) for i in permutation)
            weights = tuple(anchor["old_row_weights"][i] for i in permutation)
            raw = tuple(anchor["raw_row_weights"][i] for i in permutation)
            if matrix in seen:
                if seen[matrix] != (weights, raw):
                    raise RuntimeError("an anchor automorphism changes its associated masses")
                continue
            if matrix in all_seen:
                raise RuntimeError("distinct anchor tags overlap")
            seen[matrix] = (weights, raw)
            all_seen.add(matrix)
            result.append({"tag": anchor["tag"], "family": anchor["family"],
                           "deficits": anchor["deficits"], "permutation": permutation, "matrix": matrix,
                           "raw_row_weights": raw, "raw_gap": anchor["raw_gap"],
                           "old_scale": anchor["old_scale"], "old_row_weights": weights,
                           "expected_Q": anchor["expected_Q"],
                           "expected_K": anchor["expected_K"], "expected_margin": anchor["expected_margin"]})
        if len(seen) != anchor["placements"]:
            raise RuntimeError("unexpected anchor automorphism count")
    if len(result) != 468:
        raise RuntimeError("expected 468 distinct boundary placements")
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
    if len(suffix) != 9193 or len(clauses) != CLAUSES:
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
    literal_model = _load("row-link-model.py")
    old_edge_count = 0
    for i, j, k in combinations_with_replacement(range(12), 3):
        if literal_model.present((i, j, k), [0, 1, 0, 1]):
            old_edge_count += 1
            if link[i][j] and link[i][k] and link[j][k]:
                raise ValueError("actual old-edge clause failed, including repeated labels")
    if old_edge_count != 184:
        raise ValueError("unexpected literal old-edge count")
    selected = [i for i, selector in enumerate(instance["selectors"]) if assignment[selector]]
    matching = [i for i, target in enumerate(instance["profiles"])
                if tuple(map(tuple, matrix)) == target["matrix"]]
    if len(matching) != 1 or selected != matching:
        raise ValueError("native selectors do not identify the unique exact row profile")
    index = matching[0]
    target = instance["profiles"][index]
    weights = target["old_row_weights"]
    raw, scale, gap = target["raw_row_weights"], target["old_scale"], target["raw_gap"]
    if (type(scale) is not int or scale <= 0 or type(gap) is not int or gap <= 0
            or len(raw) != 4 or len(weights) != 4
            or any(type(weight) is not int or weight <= 0 for weight in raw + weights)
            or tuple(weights) != tuple(scale * value for value in raw)):
        raise ValueError("the matched profile has invalid integer witness data")
    actual_gap = -sum((5 - matrix[r][s]) * raw[r] * raw[s] for r in range(4) for s in range(4))
    if actual_gap != gap or scale != (45 * sum(raw) + 5) // (27 * gap) + 1:
        raise ValueError("the matched profile lost its exact negative witness")
    if target["expected_margin"] != 27 * scale**2 * gap - 45 * scale * sum(raw) - 5:
        raise ValueError("the matched profile lost its exact extension margin")
    return {"primary": primary, "row_matrix": matrix, "profile_index": index,
            "tag": target["tag"], "permutation": list(target["permutation"]),
            "row_weights": list(weights), "raw_row_weights": list(raw), "old_scale": scale,
            "raw_gap": gap, "family": target["family"], "deficits": list(target["deficits"]),
            "expected_Q": target["expected_Q"],
            "expected_K": target["expected_K"], "expected_margin": target["expected_margin"],
            "canonical_base_checked": True, "full_native_assignment_checked": True,
            "literal_old_edges_checked": True, "literal_old_edge_count": old_edge_count,
            "literal_old_triple_positions": 364}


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
            or received["Q"] != checked["expected_Q"] or received["K"] != checked["expected_K"]
            or received["margin_9K_minus_5Q3"] != checked["expected_margin"]
            or received["checked_four_label_multisets"] != 1820):
        raise ValueError("literal receiver rejected the exact anchor extension")
    return {"assignment_check": checked, "certificate": candidate, "inspection": received}
