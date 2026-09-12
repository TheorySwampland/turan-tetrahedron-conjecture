"""Encode the proved improving frontier and complete inside its retained cuts.

formula() appends 46 clauses to the pinned 4075-clause geometry instance:
35 clauses for total diagonal count <=15, then eleven missing centered-star
clauses. It retains every old clause and all 1188 variables. The source proofs
are row-star-frontier.md and row-low-diagonal.md, with their separate reviews.

The diagonal bound is a necessary condition for strict improvement, not for
legality alone. A diagonal-five coordinate has nonnegative row in C=5J-A and
can be removed from a negative nonnegative witness. Thus a minimal negative
support has no such coordinate; pair copositivity requires at least three
coordinates. On three coordinates, the proved exclusions of (4,4,4) and
(3,4,4) give selected diagonal sum <=10. Its omitted fourth row contributes
at most 5. On four coordinates, the all-diagonal-four exclusion gives total
<=15 directly. Both cases therefore imply the global bound 15 encoded here.
No bound conditional on a chosen support is imposed unconditionally.

For 0<=a_r<=5, forbid every a_r>=u_r with 1<=u_r<=5 and sum(u)=16.
Writing d_r=5-u_r leaves four nonnegative deficits summing to 4, hence
C(7,3)=35 clauses. Every u_r is automatically >=1. A violating diagonal
vector contains a coordinatewise subvector of sum 16 and therefore falsifies
one clause; any falsified clause implies total >=16. The retained individual
diagonal bounds supply the range premise. These are four-literal clauses.

For each three-row support and each chosen center r, forbid all three
diagonals >=4, both center-leaf counts >=6, and the leaf-leaf count >=5.
The retained ordered pair bounds force the three diagonals to equal 4 and
the incident counts to equal 6 in this orthant. The universal star theorem
then bounds the leaf-leaf count by 4. There are four supports and three
centers each. The 012 support centered at 0 is already in the geometry base;
the other eleven six-literal clauses are added here. Stored thresholds are
signed DIMACS literals, so each negation applies to the actual stored value.

The completion core below is copied from frozen row-completion.py, whose
source hash is recorded here, with its direct diagonal-sum bound changed
from 17 to 15 and required-clause/semantic audits extended for this base.
It is not delegated to the frozen bound-17 completion. All other direct
guards, the fixed pair order, and the row-completion-v1 trace remain intact.
Joint-pair and star clauses follow from original legality, so checking the
184 original legality clauses plus the updated integer guards is equivalent
to checking the enlarged canonical base on actual primary assignments.
Synthetic matrices need structural_reasons() separately.

Every primary addition increases counts componentwise. Negative legality
clauses and nonnegative linear upper bounds stay false once violated, so
one sweep gives an inclusion-maximal extension in this constrained family.
It makes no maximum-score claim. Extra cones contain only positive semantic
threshold predicates and remain satisfied under every accepted addition.
Their signed literal membership is validated explicitly. All failed direct
guards are retained in each attempt record. Only the initial and final
assignments receive full canonical CNF/count audits; an observed mismatch
raises CompletionError and is never recorded as an ordinary rejection.
Independent integer geometry checks reuse these same two audit stages.

Import defines helpers only. Formula generation is explicit. This module
performs no solver call or file write and does not mutate completion inputs.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIAGONAL_BOUND = 15
DIAGONAL_CLAUSE_COUNT = 35
GEOMETRY_SHA256 = "1d7ad19fe17ec0bb27bd2c12205d4625a7bdfc0cb99bcb725a6941c0b1bf9a60"
COPIED_COMPLETION_SHA256 = "fdabfff206255abdc083bbae369390f2a708c3526261bf7221adcc210014996c"
STAR_FRONTIER_SHA256 = "ebb11ecbe4fa910f973ee1cfe4f44fb1f77e74e7dd988f3dfa7958a5d8e982bb"
STAR_FRONTIER_REVIEW_SHA256 = "6cc52715a7cee938f2b4fb612ec6c849d4e1761a3b25a06bec90545c43c0052e"
LOW_DIAGONAL_SHA256 = "c631044c62c387be43ee38285ed1248855abaaa0112a9a22d2fbcc633571ef23"
LOW_DIAGONAL_REVIEW_SHA256 = "cb034b2d885b6a8eb0ce2d194f5ef9bb9a58cabd4dcb66939b0c315274aa3c43"
_geometry_module = None


class CompletionError(RuntimeError):
    """A frozen-source invariant or direct/canonical agreement failed."""


def _geometry():
    global _geometry_module
    path = HERE / "row-geometry-model.py"
    if sha256(path.read_bytes()).hexdigest() != GEOMETRY_SHA256:
        raise CompletionError("the frozen geometry model source changed")
    if _geometry_module is None:
        spec = spec_from_file_location("row_frontier_frozen_geometry", path)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        _geometry_module = module
    return _geometry_module


def _strengthening(instance):
    thresholds = instance["thresholds"]
    return tuple((-thresholds[0, 2, a], -thresholds[0, 3, b], -thresholds[2, 3, c])
                 for a in range(1, 10) for b in range(1, 10) for c in range(1, 10)
                 if a + b + c == 19)


def _star_specs():
    """Yield the eleven new stars, in lexicographic support then center order."""
    for support in combinations(range(4), 3):
        for center in support:
            if support == (0, 1, 2) and center == 0:
                continue
            leaves = tuple(row for row in support if row != center)
            thresholds = tuple((row, row, 4) for row in support)
            thresholds += tuple((min(center, leaf), max(center, leaf), 6) for leaf in leaves)
            thresholds += ((leaves[0], leaves[1], 5),)
            yield support, center, thresholds


def frontier_clauses(instance):
    """Return 35 diagonal clauses, then eleven missing centered-star clauses.

    Diagonal tuples are lexicographic in 1..5 with sum 16. Within each star,
    literals are sorted-support diagonals, center-to-sorted-leaf counts, then
    the leaf-pair count. No variable, clause, or supplied instance is mutated.
    """
    thresholds = instance["thresholds"]

    def threshold(key):
        literal = thresholds[key]
        if type(literal) is not int or not 1 <= abs(literal) <= instance["variables"]:
            raise CompletionError("invalid or unallocated threshold literal")
        return literal

    clauses = [tuple(-threshold((r, r, minimum)) for r, minimum in enumerate(minima))
               for minima in product(range(1, 6), repeat=4)
               if sum(minima) == DIAGONAL_BOUND + 1]
    if len(clauses) != DIAGONAL_CLAUSE_COUNT:
        raise CompletionError("unexpected diagonal-frontier clause count")
    clauses.extend(tuple(-threshold(key) for key in keys) for _, _, keys in _star_specs())
    if len(clauses) != DIAGONAL_CLAUSE_COUNT + 11:
        raise CompletionError("expected eleven additional centered-star clauses")
    return tuple(clauses)


def formula():
    """Build 4121 clauses on the same 1188 variables as the frozen geometry."""
    instance = _geometry().formula()
    if instance["variables"] != 1188 or len(instance["clauses"]) != 4075:
        raise CompletionError("unexpected frozen geometry instance dimensions")
    clauses = frontier_clauses(instance)
    instance["clauses"].extend(clauses)
    instance["frontier_diagonal_clauses"] = clauses[:DIAGONAL_CLAUSE_COUNT]
    instance["frontier_star_clauses"] = clauses[DIAGONAL_CLAUSE_COUNT:]
    instance["frontier_clauses"] = clauses
    return instance


def structural_reasons(matrix):
    """Return failed NEW frontier predicates on any symmetric count matrix.

    The diagonal reason matches integer_guard_reasons(). Star reasons follow
    the eleven-clause order, with rows/center and values/minimum arrays in the
    exact literal order documented by frontier_clauses(). Old geometry
    predicates, including the already encoded 012 center-0 star, are separate.
    """
    if (len(matrix) != 4 or any(len(row) != 4 for row in matrix)
            or any(type(value) is not int or value < 0 for row in matrix for value in row)
            or any(matrix[r][s] != matrix[s][r] for r in range(4) for s in range(4))):
        raise ValueError("row matrix must be symmetric, nonnegative, integer, and 4x4")
    total = sum(matrix[r][r] for r in range(4))
    reasons = ([] if total <= DIAGONAL_BOUND else
               [{"kind": "diagonal_sum", "value": total, "bound": DIAGONAL_BOUND}])
    for support, center, keys in _star_specs():
        values = [matrix[r][s] for r, s, _ in keys]
        minima = [minimum for _, _, minimum in keys]
        if all(value >= minimum for value, minimum in zip(values, minima)):
            reasons.append({"kind": "star", "rows": list(support), "center": center,
                            "values": values, "minimum": minima})
    return reasons


def integer_guard_reasons(matrix):
    """Return every failed integer upper cut in a fixed, auditable order.

    This direct checker accepts any symmetric nonnegative integer 4x4 matrix;
    realizability by primary bits is established separately in complete().
    """
    if (len(matrix) != 4 or any(len(row) != 4 for row in matrix)
            or any(type(value) is not int or value < 0 for row in matrix for value in row)
            or any(matrix[r][s] != matrix[s][r] for r in range(4) for s in range(4))):
        raise ValueError("row matrix must be symmetric, nonnegative, integer, and 4x4")
    reasons = []

    def bound(kind, value, maximum, rows=None):
        if value > maximum:
            reason = {"kind": kind, "value": value, "bound": maximum}
            if rows is not None:
                reason["rows"] = list(rows)
            reasons.append(reason)

    bound("unit_score", sum(map(sum, matrix)), 79)
    bound("diagonal_sum", sum(matrix[r][r] for r in range(4)), DIAGONAL_BOUND)
    for r in range(4):
        bound("diagonal", matrix[r][r], 5, (r,))
        for s in range(4):
            if s != r:
                bound("ordered_pair", matrix[r][r] + matrix[r][s], 10, (r, s))
    for support in combinations(range(4), 3):
        value = sum(matrix[r][s] for r, s in combinations(support, 2))
        bound("triple", value, 18, support)
    return reasons


def _matrix(pairs, primary):
    matrix = [[0] * 4 for _ in range(4)]
    for pair, chosen in zip(pairs, primary):
        if chosen:
            _add_pair(matrix, pair)
    return matrix


def _add_pair(matrix, pair):
    i, j = pair
    r, s = i // 3, j // 3
    if r == s:
        matrix[r][r] += 1 if i == j else 2
    else:
        matrix[r][s] += 1
        matrix[s][r] += 1


def _reasons(primary, matrix, legality):
    reasons = [{"kind": "legality", "clause_index": index, "clause": list(clause)}
               for index, clause in enumerate(legality)
               if all(primary[-literal - 1] for literal in clause)]
    return reasons + integer_guard_reasons(matrix)


def _literal(literal, values):
    return values[abs(literal)] if literal > 0 else not values[abs(literal)]


def _unsigned(word, values):
    return sum(int(_literal(literal, values)) << bit for bit, literal in enumerate(word))


def _hold(clauses, values, maximum):
    answer = True
    for clause in clauses:
        if any(type(literal) is not int or not 1 <= abs(literal) <= maximum for literal in clause):
            raise CompletionError("CNF contains an invalid or unallocated literal")
        if not any(_literal(literal, values) for literal in clause):
            answer = False
    return answer


def _audit(instance, primary, matrix, legality, base_clauses, extras, stage):
    values = instance["circuit"].evaluate(primary)
    maximum = instance["variables"]
    if set(values) != set(range(1, maximum + 1)):
        raise CompletionError("canonical assignment does not cover every variable")
    for r in range(4):
        for s in range(4):
            if _unsigned(instance["counts"][r][s], values) != matrix[r][s]:
                raise CompletionError("direct and canonical row counts disagree")
    if _unsigned(instance["score"], values) != sum(map(sum, matrix)):
        raise CompletionError("direct and canonical unit scores disagree")
    for (r, s, threshold), literal in instance["thresholds"].items():
        if _literal(literal, values) != (matrix[r][s] >= threshold):
            raise CompletionError("direct and canonical threshold predicates disagree")
    direct_ok = not _reasons(primary, matrix, legality)
    if direct_ok and (_geometry().structural_reasons(matrix) or structural_reasons(matrix)):
        raise CompletionError("directly admissible primary violates a proved frontier predicate")
    if _hold(base_clauses, values, maximum) != direct_ok:
        raise CompletionError("direct guards and canonical base CNF disagree")
    if not direct_ok or not _hold(extras, values, maximum):
        if stage == "initial":
            raise ValueError("initial primary assignment fails the base or retained cone clauses")
        raise CompletionError("completed assignment fails a required base or cone clause")


def complete(instance, primary, extra_clauses=()):
    """Return a deterministic upward completion with a complete attempt trace.

    primary must contain exactly 78 Boolean or integer 0/1 values. The caller
    must supply every retained cone clause in extra_clauses, separately from
    the instance returned by formula(). Each such literal must be an actual signed
    value in instance['thresholds']; arbitrary additional clauses are refused.
    No supplied primary, matrix, clause, circuit, or instance is mutated.

    accepted_additions and each attempt's index are zero-based primary indices.
    Attempts cover precisely the initially false bits. All failed guards are
    recorded, not merely the first; initially true bits are counted as skipped.
    The return value contains no auxiliary assignment from before completion.
    """
    initial = list(primary)
    if (len(initial) != 78
            or any(type(value) not in (bool, int) or value not in (0, 1) for value in initial)):
        raise ValueError("primary must contain exactly 78 Boolean or 0/1 values")
    initial = [bool(value) for value in initial]
    pairs = tuple(tuple(pair) for pair in instance["pairs"])
    expected_pairs = tuple((i, j) for i in range(12) for j in range(i, 12))
    if (pairs != expected_pairs
            or any(type(label) is not int for pair in pairs for label in pair)):
        raise CompletionError("instance does not use the fixed lexicographic primary pair order")
    legality = tuple(tuple(clause) for clause in instance["legality"])
    if (len(legality) != 184 or len(set(legality)) != 184
            or any(not clause or any(type(lit) is not int or not -78 <= lit <= -1
                                    for lit in clause) for clause in legality)):
        raise CompletionError("expected the 184 distinct all-negative primary legality clauses")
    base_clauses = tuple(tuple(clause) for clause in instance["clauses"])
    if not set(legality).issubset(set(base_clauses)):
        raise CompletionError("base CNF omits an original legality clause")
    expected_keys = {(r, s, t) for r in range(4) for s in range(r, 4)
                     for t in range(1, (5 if r == s else 9) + 1)}
    if set(instance["thresholds"]) != expected_keys:
        raise CompletionError("instance does not provide the 74 exact row thresholds")
    required = (_strengthening(instance) + _geometry().structural_clauses(instance)
                + frontier_clauses(instance))
    if not set(required).issubset(set(base_clauses)):
        raise CompletionError("base CNF omits a required triple, geometry, or frontier clause")
    known_thresholds = set(instance["thresholds"].values())
    extras = tuple(tuple(clause) for clause in extra_clauses)
    if any(type(lit) is not int or lit not in known_thresholds for clause in extras for lit in clause):
        raise ValueError("extra clauses must contain exact signed upward-threshold literals")
    initial_matrix = _matrix(pairs, initial)
    _audit(instance, initial, initial_matrix, legality, base_clauses, extras, "initial")

    final = initial.copy()
    matrix = [row.copy() for row in initial_matrix]
    attempts, additions = [], []
    for index, pair in enumerate(pairs):
        if final[index]:
            continue
        trial = [row.copy() for row in matrix]
        _add_pair(trial, pair)
        final[index] = True
        reasons = _reasons(final, trial, legality)
        accepted = not reasons
        attempts.append({"index": index, "pair": list(pair), "accepted": accepted,
                         "trial_unit_score": sum(map(sum, trial)), "reasons": reasons})
        if accepted:
            matrix = trial
            additions.append(index)
        else:
            final[index] = False
    if _matrix(pairs, final) != matrix:
        raise CompletionError("incremental and reconstructed final row matrices disagree")
    _audit(instance, final, matrix, legality, base_clauses, extras, "final")
    return {"schema": "row-completion-v1", "strategy": "lexicographic-greedy-upward-v1",
            "initial_primary": initial, "final_primary": final,
            "accepted_additions": additions, "attempts": attempts,
            "initial_row_matrix": initial_matrix, "final_row_matrix": matrix,
            "initial_unit_score": sum(map(sum, initial_matrix)),
            "final_unit_score": sum(map(sum, matrix)),
            "attempted_count": len(attempts), "accepted_count": len(additions),
            "rejected_count": len(attempts) - len(additions),
            "skipped_initial_true_count": sum(initial), "extra_clause_count": len(extras),
            "canonical_audits": 2, "per_addition_canonical_audits": 0}
