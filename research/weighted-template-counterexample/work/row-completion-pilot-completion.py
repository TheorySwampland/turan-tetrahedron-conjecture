"""Deterministic legal upward completion for a frozen row-cone instance.

The sweep tries false primary bits once, in the fixed lexicographic pair
order. It preserves the original 184 all-negative legality clauses and every
integer upper cut: unit score 79, diagonal sum 17, each diagonal 5, each
ordered diagonal-plus-cross sum 10, and every triple cross sum 18. The formula
wrapper strengthens the frozen model's former bound 21 on rows (0, 2, 3).
No lower bound or maximality clause is added.

For x=A02, y=A03, z=A23 in 0..9, impose (-[x>=a], -[y>=b], -[z>=c])
for 1<=a,b,c<=9 and a+b+c=19. There are C(18,2)-3*C(9,2)=45 such triples;
two coordinates cannot both exceed 9 in the unbounded positive count. If
x+y+z<=18, every clause is true. Otherwise each count is positive, and one
can choose positive a<=x,b<=y,c<=z summing to 19, falsifying its clause.
Thus the 45 clauses encode exactly x+y+z<=18 without allocating variables.
For the inequality itself, write Ui, Vi, Wi for cell i in rows 0, 2, 3.
For every i modulo 3, (Ui,Vi,W[i-1]), (Ui,V[i-1],Wi), and (U[i-1],Vi,Wi)
are original old edges. Their nine triples partition the 27 cross pairs.
Each legality clause permits at most two selected pairs in its triple;
summing gives A02+A03+A23<=18.

Hand proof: every primary addition increases the row counts componentwise.
A violated all-negative clause stays violated under later additions, as does
each nonnegative linear upper bound. Thus a rejected trial can never become
feasible later. One sweep therefore gives an inclusion-maximal extension in
this constrained base family. This is not a maximum-score claim. Each extra
cone clause is a disjunction of exact positive row-threshold predicates, so
initially satisfied cone clauses remain true throughout an upward extension.
Their DIMACS literals may be negative; exact signed membership is checked.

Only the initial and final canonical assignments receive full CNF and count
audits. Individual trials use the direct integer guards below, avoiding a
canonical circuit evaluation per trial. An observed direct/canonical mismatch
raises CompletionError; it is never converted into a rejected addition.
Source review and the separate prescribed omitted-bit controls audit the
rejection logic. No solver or file write occurs here. Import defines helpers
only; formula() explicitly loads the pinned frozen model and builds a fresh
strengthened instance. complete() does not generate or mutate that instance.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent
MODEL_SHA256 = "88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9"


class CompletionError(RuntimeError):
    """An implementation invariant or direct/canonical agreement failed."""


def _strengthening(instance):
    thresholds = instance["thresholds"]
    return tuple((-thresholds[0, 2, a], -thresholds[0, 3, b], -thresholds[2, 3, c])
                 for a in range(1, 10) for b in range(1, 10) for c in range(1, 10)
                 if a + b + c == 19)


def formula():
    """Build the pinned 3963-clause base plus the 45 exact new triple clauses."""
    path = HERE / "row-cone-model.py"
    if sha256(path.read_bytes()).hexdigest() != MODEL_SHA256:
        raise CompletionError("the frozen row-cone model source changed")
    spec = spec_from_file_location("row_completion_frozen_model", path)
    model = module_from_spec(spec)
    spec.loader.exec_module(model)
    instance = model.formula()
    clauses = _strengthening(instance)
    if len(instance["clauses"]) != 3963 or len(clauses) != 45:
        raise CompletionError("unexpected frozen or strengthening clause count")
    instance["clauses"].extend(clauses)
    instance["completion_triple_clauses"] = clauses
    return instance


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
    bound("diagonal_sum", sum(matrix[r][r] for r in range(4)), 17)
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
    if not set(_strengthening(instance)).issubset(set(base_clauses)):
        raise CompletionError("base CNF omits the 45 strengthened triple clauses")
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
