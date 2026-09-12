"""Exact row-count CNF for externally certified downward-cone removal.

The fixed RBRB seed has 78 link inputs and 184 original legality clauses.
This module adds counts, score <= 79, and only unconditional necessary cuts.
There is no determinant circuit, support selector, maximality restriction,
denominator grid, or positive lower score cutoff. Import defines the model
and checks its frozen dependencies; formula generation is explicit.

support_record produces evidence, not permission to remove a cone. An
independent checker must certify that record before clause_above is added.
strict_candidate is the candidate-receiving entry point: it checks the full
SAT assignment, including supplied cone clauses, before the exact receiver.
No native process, file export, or preflight is launched by this module.
"""

from collections.abc import Mapping
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-cofactor-model.py": "c30bc3327fb9ed40c36bae8c44e0301703415d900e0d3350b7a1e822b5074656",
    "row-cofactor-circuit.py": "1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a",
    "row-link-model.py": "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17",
    "constructive-cayley.py": "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b",
    "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db",
}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


for filename, expected in DEPENDENCIES.items():
    if digest(HERE / filename) != expected:
        raise RuntimeError("changed frozen dependency: " + filename)
_spec = spec_from_file_location("row_cone_frozen_cofactor", HERE / "row-cofactor-model.py")
cofactor = module_from_spec(_spec)
_spec.loader.exec_module(cofactor)
Circuit = cofactor.Circuit
SUPPORTS = cofactor.SUPPORTS
PAIRS = cofactor.PAIRS
ENTRIES = tuple((r, s) for r in range(4) for s in range(r, 4))
base = cofactor.base
literal_value = cofactor.literal_value
integer = cofactor.integer
emit_cnf = cofactor.emit_cnf


def threshold_literals(circuit, counts):
    """Return all 74 exact A[r,s] >= t literals, keyed by (r,s,t).

    Comparisons are unsigned and exact on every four-bit input. Legal model
    diagonals are <= 5 and crossing counts <= 9. A threshold above those
    maxima is false within the model and need not be allocated.
    """
    return {(r, s, t): -cofactor.at_most(circuit, counts[r][s], t - 1)
            for r, s in ENTRIES for t in range(1, (5 if r == s else 9) + 1)}


def count_constraints(circuit, counts, score):
    """Build unconditional cut clauses; return them without asserting them.

    Counts must be unsigned four-bit words with actual integer values 0..9.
    A pair sum is <= 18, a triple cross sum <= 27, and the diagonal sum <= 36;
    widths five, five, and six therefore lose no carry. This helper also
    permits an isolated, prescribed cut-control circuit in a later preflight.
    """
    clauses = list(cofactor.score_upper_clauses(score))
    for r in range(4):
        clauses.append((cofactor.at_most(circuit, counts[r][r], 5),))
        for s in range(4):
            if s != r:
                pair_sum = cofactor.sum_words(circuit, [counts[r][r], counts[r][s]], 5)
                clauses.append((cofactor.at_most(circuit, pair_sum, 10),))
    for support in SUPPORTS[:4]:
        cross = cofactor.sum_words(
            circuit, [counts[r][s] for r, s in combinations(support, 2)], 5)
        bound = 21 if support == (0, 2, 3) else 18
        clauses.append((cofactor.at_most(circuit, cross, bound),))
    diagonal_sum = cofactor.sum_words(circuit, [counts[r][r] for r in range(4)], 6)
    clauses.append((cofactor.at_most(circuit, diagonal_sum, 17),))
    return clauses


def formula():
    """Construct the fixed seed's count model, without calling cofactor.formula."""
    candidate = base()
    pairs, _, legality = cofactor.original.pair_data(candidate)
    if len(pairs) != 78 or len(legality) != 184:
        raise RuntimeError("unexpected fixed-seed primary model")
    circuit = Circuit(78)
    circuit.clauses.extend(legality)
    counts = [[None] * 4 for _ in range(4)]
    for r, s in ENTRIES:
        terms = [(circuit.false, variable) if r == s and i != j else (variable,)
                 for variable, (i, j) in enumerate(pairs, 1)
                 if (i // 3, j // 3) == (r, s)]
        counts[r][s] = counts[s][r] = cofactor.sum_words(circuit, terms, 4)
    score = cofactor.sum_words(
        circuit, [counts[r][r] for r in range(4)]
        + [(circuit.false,) + counts[r][s] for r, s in PAIRS], 8)
    cuts = count_constraints(circuit, counts, score)
    circuit.clauses.extend(cuts)
    thresholds = threshold_literals(circuit, counts)
    return {"variables": circuit.variables, "clauses": circuit.clauses,
            "circuit": circuit, "pairs": pairs, "legality": legality,
            "counts": counts, "score": score, "thresholds": thresholds,
            "count_cut_clauses": cuts, "supports": SUPPORTS}


def _primary(primary):
    if len(primary) != 78 or any(type(v) not in (bool, int) or v not in (0, 1)
                                 for v in primary):
        raise ValueError("primary must contain exactly 78 Boolean or 0/1 values")
    return [bool(value) for value in primary]


def canonical(instance, primary):
    """Evaluate all gates; this alone does not assert model satisfaction."""
    return instance["circuit"].evaluate(_primary(primary))


def reconstructed_matrix(instance, primary):
    """Recount the full symmetric integer A directly from the original pairs."""
    return cofactor.row_matrix(instance["pairs"], _primary(primary))


def _matrix(matrix, legal_ranges=False):
    if len(matrix) != 4 or any(len(row) != 4 for row in matrix):
        raise ValueError("row matrix must be four by four")
    for r in range(4):
        for s in range(4):
            value = matrix[r][s]
            maximum = 5 if legal_ranges and r == s else 9
            if type(value) is not int or not 0 <= value <= maximum:
                raise ValueError("row count outside the required integer range")
            if value != matrix[s][r]:
                raise ValueError("row matrix must be symmetric")
    return matrix


def unconditional_counts_hold(matrix):
    """Direct integer counterpart of the model's unconditional count cuts."""
    _matrix(matrix)
    if sum(map(sum, matrix)) > 79 or sum(matrix[r][r] for r in range(4)) > 17:
        return False
    for r in range(4):
        if matrix[r][r] > 5:
            return False
        if any(matrix[r][r] + matrix[r][s] > 10 for s in range(4) if r != s):
            return False
    for support in SUPPORTS[:4]:
        bound = 21 if support == (0, 2, 3) else 18
        if sum(matrix[r][s] for r, s in combinations(support, 2)) > bound:
            return False
    return True


def clause_above(instance, matrix):
    """Return the dominance clause without mutating the formula.

    The caller must first obtain an independent non-improvement certificate
    for this legal anchor. Range and shape validation here is not a proof of
    legality or copositivity. Every one of the ten unique entries contributes
    its next threshold unless that threshold exceeds its model maximum.
    """
    _matrix(matrix, legal_ranges=True)
    return tuple(instance["thresholds"][r, s, matrix[r][s] + 1]
                 for r, s in ENTRIES if matrix[r][s] < (5 if r == s else 9))


def checked_primary(instance, values, extra_clauses=()):
    """Check a complete SAT assignment and return its 78 primary Booleans.

    values is an exact ID-to-Boolean mapping or a DIMACS signed-literal
    sequence assigning each allocated variable exactly once. extra_clauses
    must contain every added cone clause not already in instance['clauses'].
    """
    maximum = instance["variables"]
    if isinstance(values, Mapping):
        if (any(type(key) is not int for key in values)
                or set(values) != set(range(1, maximum + 1))
                or any(type(v) not in (bool, int) or v not in (0, 1)
                       for v in values.values())):
            raise ValueError("SAT mapping must assign every variable exactly")
        assignment = {key: bool(value) for key, value in values.items()}
    else:
        assignment = {}
        for literal in values:
            if (type(literal) is not int or not 1 <= abs(literal) <= maximum
                    or abs(literal) in assignment):
                raise ValueError("invalid, duplicate, or out-of-range SAT literal")
            assignment[abs(literal)] = literal > 0
        if set(assignment) != set(range(1, maximum + 1)):
            raise ValueError("SAT literal sequence is incomplete")
    for clauses in (instance["clauses"], extra_clauses):
        for clause in clauses:
            clause = tuple(clause)
            if any(type(lit) is not int or not 1 <= abs(lit) <= maximum for lit in clause):
                raise ValueError("clause names an invalid or unallocated literal")
            if not any(literal_value(lit, assignment) for lit in clause):
                raise ValueError("SAT assignment fails a retained clause")
    return [assignment[index] for index in range(1, 79)]


def support_record(instance, primary):
    """Produce row-cone-v1 evidence using exact Leibniz/Cramer arithmetic.

    This is not the independent certificate checker. In particular, an
    all-rejected record does not itself authorize adding a dominance clause.
    """
    primary = _primary(primary)
    if not cofactor.helper.clauses_hold(instance["legality"], [False] + primary):
        raise ValueError("primary link violates original legality")
    matrix = reconstructed_matrix(instance, primary)
    if not unconditional_counts_hold(matrix):
        raise ValueError("primary link is outside the remaining count target")
    deficit = [[5 - value for value in row] for row in matrix]
    records = []
    for support in SUPPORTS:
        selected = [[deficit[r][s] for s in support] for r in support]
        determinant, sums, accepted = cofactor.integer_oracle(selected)
        records.append({"support": list(support), "determinant": determinant,
                        "adjugate_row_sum": sums, "accepted": accepted})
    return {"schema": "row-cone-v1", "primary": primary, "row_matrix": matrix,
            "unit_score": sum(map(sum, matrix)), "support_records": records}


def strict_candidate(instance, values, extra_clauses=()):
    """Return an exactly received strict candidate, or None if no support passes.

    The frozen decoder repeats original legality, exact support arithmetic,
    the full quadratic gap, and the literal receiver. It accepts only a legal
    positive-integer template with a strictly positive exact density margin.
    """
    primary = checked_primary(instance, values, extra_clauses)
    record = support_record(instance, primary)
    for support in record["support_records"]:
        if support["accepted"]:
            received = cofactor.strict_extension(base(), primary, support["support"])
            return {"producer_record": record, "strict_extension": received}
    return None
