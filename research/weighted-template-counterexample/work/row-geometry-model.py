"""Encode the proved joint-pair and fixed 012-star geometry implications.

This wrapper adds 67 clauses to row-completion.formula(): 4075 clauses on the
same 1188 variables. It uses only the 74 existing exact row-threshold literals.
The mathematical premises and their independent review are retained in
row-count-geometry.md and row-count-geometry-review.md.

For each unordered row pair, the implications are b>=7 => a+c<=4,
b>=8 => a+c<=1, and b>=9 => a+c=0. For (k,L)=(7,4),(8,1),(9,0), forbid
all minimal threshold triples b>=k,a>=u,c>=v with u+v=L+1 and u,v>=0.
A zero threshold is true: omit its negated false literal, but keep the clause.
These families have 6, 3, and 2 clauses respectively, hence 66 for six pairs.
If a+c>L, nonnegative u<=a,v<=c summing to L+1 exist; conversely every
forbidden threshold conjunction implies a+c>L. The encoding is exact.

The last clause forbids a0,a1,a2>=4, b01,b02>=6, b12>=5. The retained ordered
pair bounds force a0=a1=a2=4 and b01=b02=6 in this orthant. The proved star
implication then gives b12<=4. Only this fixed 012 ordering is encoded.

Every new clause follows from original legality. Thus on actual primary
assignments, frozen completion's old direct guards remain equivalent to the
enlarged base CNF: failing the old guards already falsifies the old CNF,
whereas passing them implies legality and therefore all new clauses. The
unchanged greedy trial checks are sufficient, and its initial/final canonical
audits already check the new clauses. Synthetic count matrices need the
separate structural_reasons() predicate because they may not be realizable.

complete() returns the frozen completion record unchanged after independently
recounting its final matrix and checking all new predicates and clause truth
values from integer thresholds. It adds no canonical circuit evaluation, so
the existing provenance schema and canonical_audits=2 remain accurate.
Import defines helpers only; formula generation is explicit. No solver or
file write is performed by this module.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent
COMPLETION_SHA256 = "fdabfff206255abdc083bbae369390f2a708c3526261bf7221adcc210014996c"
PAIR_RULES = ((7, 4), (8, 1), (9, 0))
STAR_THRESHOLDS = ((0, 0, 4), (1, 1, 4), (2, 2, 4),
                   (0, 1, 6), (0, 2, 6), (1, 2, 5))
_completion_module = None


class GeometryError(RuntimeError):
    """A frozen source, clause contract, or final geometry check failed."""


def _completion():
    global _completion_module
    path = HERE / "row-completion.py"
    if sha256(path.read_bytes()).hexdigest() != COMPLETION_SHA256:
        raise GeometryError("the frozen completion source changed")
    if _completion_module is None:
        spec = spec_from_file_location("row_geometry_frozen_completion", path)
        module = module_from_spec(spec)
        spec.loader.exec_module(module)
        _completion_module = module
    return _completion_module


def structural_clauses(instance):
    """Return 66 joint-pair clauses followed by the one fixed star clause.

    Order is lexicographic row pair, cross threshold 7/8/9, and increasing u;
    v=L+1-u. Negation applies to the stored signed threshold literal itself.
    No variable or clause in the supplied instance is allocated or changed.
    """
    thresholds = instance["thresholds"]

    def threshold(r, s, minimum):
        literal = thresholds[r, s, minimum]
        if type(literal) is not int or not 1 <= abs(literal) <= instance["variables"]:
            raise GeometryError("invalid or unallocated threshold literal")
        return literal

    clauses = []
    for r, s in combinations(range(4), 2):
        for minimum, bound in PAIR_RULES:
            for u in range(bound + 2):
                v = bound + 1 - u
                clause = [-threshold(r, s, minimum)]
                if u:
                    clause.append(-threshold(r, r, u))
                if v:
                    clause.append(-threshold(s, s, v))
                clauses.append(tuple(clause))
    clauses.append(tuple(-threshold(r, s, minimum) for r, s, minimum in STAR_THRESHOLDS))
    if len(clauses) != 67:
        raise GeometryError("expected 66 joint-pair clauses and one star clause")
    return tuple(clauses)


def formula():
    """Build the frozen completion base plus 67 clauses, with no new variables."""
    instance = _completion().formula()
    if instance["variables"] != 1188 or len(instance["clauses"]) != 4008:
        raise GeometryError("unexpected frozen completion instance dimensions")
    clauses = structural_clauses(instance)
    instance["clauses"].extend(clauses)
    instance["geometry_pair_clauses"] = clauses[:-1]
    instance["geometry_star_clause"] = clauses[-1]
    instance["geometry_clauses"] = clauses
    return instance


def structural_reasons(matrix):
    """Return every failed geometry predicate on a symmetric count matrix.

    Entries must be nonnegative integers; realizability and old count cuts
    are separate conditions. Pair reasons follow structural_clauses order.
    The star values/minimum arrays use a0,a1,a2,b01,b02,b12 in that order.
    """
    if len(matrix) != 4 or any(len(row) != 4 for row in matrix):
        raise ValueError("row matrix must have shape 4x4")
    for r in range(4):
        for s in range(4):
            value = matrix[r][s]
            if type(value) is not int or value < 0 or value != matrix[s][r]:
                raise ValueError("row matrix must be symmetric with nonnegative integer entries")
    reasons = []
    for r, s in combinations(range(4), 2):
        cross = matrix[r][s]
        diagonal_sum = matrix[r][r] + matrix[s][s]
        for minimum, bound in PAIR_RULES:
            if cross >= minimum and diagonal_sum > bound:
                reasons.append({"kind": "joint_pair", "rows": [r, s],
                                "cross_value": cross, "cross_minimum": minimum,
                                "diagonal_sum": diagonal_sum, "bound": bound})
    values = [matrix[r][s] for r, s, _ in STAR_THRESHOLDS]
    minima = [minimum for _, _, minimum in STAR_THRESHOLDS]
    if all(value >= minimum for value, minimum in zip(values, minima)):
        reasons.append({"kind": "star_012", "values": values, "minimum": minima})
    return reasons


def complete(instance, primary, extra_clauses=()):
    """Delegate frozen completion, then independently audit final geometry.

    All retained cone clauses must be passed separately in extra_clauses.
    The returned row-completion-v1 record and its counters are unmodified.
    Geometry disagreement is an implementation error, never an ordinary
    rejected greedy addition. The input instance and primary remain unchanged.
    """
    clauses = structural_clauses(instance)
    base = {tuple(clause) for clause in instance["clauses"]}
    if not set(clauses).issubset(base):
        raise GeometryError("the supplied base omits a geometry clause")
    result = _completion().complete(instance, primary, extra_clauses=extra_clauses)
    matrix = [[0] * 4 for _ in range(4)]
    for (i, j), chosen in zip(instance["pairs"], result["final_primary"]):
        if chosen:
            r, s = i // 3, j // 3
            if r == s:
                matrix[r][r] += 1 if i == j else 2
            else:
                matrix[r][s] += 1
                matrix[s][r] += 1
    if matrix != result["final_row_matrix"]:
        raise GeometryError("independent final row recount disagrees with completion")
    if structural_reasons(matrix):
        raise GeometryError("completed legal primary violates a proved geometry predicate")
    predicates = {}
    for (r, s, minimum), literal in instance["thresholds"].items():
        value = matrix[r][s] >= minimum
        if literal in predicates and predicates[literal] != value:
            raise GeometryError("shared threshold literal has inconsistent integer meanings")
        predicates[literal] = value
    if any(not any(not predicates[-literal] for literal in clause) for clause in clauses):
        raise GeometryError("completed integer thresholds falsify a geometry clause")
    return result
