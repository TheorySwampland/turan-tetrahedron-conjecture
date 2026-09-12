"""Independently verify one exact downward-cone certificate.

This module imports only the Python standard library. It does not import the
SAT producer, its circuit, or its Leibniz/Cramer arithmetic. The fixed RBRB
edge predicate is transcribed from the reviewed row-link model identified
below. Exact Fraction Gaussian elimination checks determinants and all
cofactor minors, including singular matrices with nonzero adjugates.

Importing this file performs no verification, enumeration, or native work.
Only score-at-most-79 certificates belong to schema ``row-cone-v1``.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import argparse
import json


SCHEMA = "row-cone-v1"
MAX_JSON_BYTES = 65_536
FROZEN_SEED_SOURCE_SHA256 = "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17"
SUPPORTS = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3), (0, 1, 2, 3))


class CertificateError(ValueError):
    """The supplied record does not verify a safe downward cone."""


class PositiveSupportError(CertificateError):
    """A recomputed support is improving, so it cannot authorize a cone."""

    def __init__(self, support, data):
        determinant = data["determinant"]
        row_sums = data["adjugate_row_sum"]
        witness = [(-1 if determinant > 0 else 1) * value for value in row_sums]
        self.details = {
            "status": "POSITIVE_SUPPORT",
            "support": list(support),
            "determinant": determinant,
            "adjugate_row_sum": list(row_sums),
            "integer_witness": witness,
        }
        super().__init__(f"support {list(support)} has a strict positive-mass witness")


def require(condition, message):
    if not condition:
        raise CertificateError(message)


def exact_keys(value, keys, label):
    require(type(value) is dict, f"{label} must be an object")
    require(set(value) == set(keys), f"{label} has missing or unexpected keys")


def bounded_integer(value, lower, upper, label):
    require(type(value) is int and lower <= value <= upper,
            f"{label} must be an integer in [{lower}, {upper}]")


def square_matrix(value, size, lower, upper, label):
    require(type(value) is list and len(value) == size, f"{label} has wrong row count")
    for r, row in enumerate(value):
        require(type(row) is list and len(row) == size, f"{label} row {r} has wrong length")
        for s, entry in enumerate(row):
            bounded_integer(entry, lower, upper, f"{label}[{r}][{s}]")


def old_edge(triple):
    """Literal fixed RBRB rule, including repeated old labels.

    Labels 3*r+c have row r and cyclic column c. Natural label order is the
    reviewed (row, column) order; even rows are red and odd rows are blue.
    """
    require(type(triple) in (list, tuple) and len(triple) == 3, "old triple must have three labels")
    require(all(type(v) is int and 0 <= v < 12 for v in triple), "old triple label out of range")
    positions = sorted(triple)
    columns = [v % 3 for v in positions]
    occupied = set(columns)
    if len(occupied) == 3:
        return True
    if len(occupied) == 1:
        return (positions[0] // 3) % 2 != (positions[1] // 3) % 2
    repeated = next(c for c in occupied if columns.count(c) == 2)
    pair = [v for v in positions if v % 3 == repeated]
    singleton = next(v for v in positions if v % 3 != repeated)
    high_pair_color = (pair[0] // 3) % 2
    if high_pair_color == 0 and singleton % 3 == (repeated + 1) % 3:
        return False
    if high_pair_color == 1 and singleton % 3 == (repeated - 1) % 3:
        return False
    left = next(c for c in occupied if (c + 1) % 3 in occupied)
    right = (left + 1) % 3
    high_left = next(v for v in positions if v % 3 == left)
    high_right = next(v for v in positions if v % 3 == right)
    if ((high_left // 3) % 2 == 1 and (high_right // 3) % 2 == 0
            and columns[1] == columns[2]):
        return False
    return True


def reconstruct_link(primary):
    """Recompute the row matrix and directly check all old-edge link clauses."""
    require(type(primary) is list and len(primary) == 78, "primary must contain 78 entries")
    require(all(type(value) is bool for value in primary), "primary entries must be actual Booleans")
    pairs = tuple(combinations_with_replacement(range(12), 2))
    chosen = dict(zip(pairs, primary))
    matrix = [[0] * 4 for _ in range(4)]
    for (i, j), selected in zip(pairs, primary):
        if not selected:
            continue
        r, s = i // 3, j // 3
        if r == s:
            matrix[r][r] += 1 if i == j else 2
        else:
            matrix[r][s] += 1
            matrix[s][r] += 1
    edge_count = 0
    for a, b, c in combinations_with_replacement(range(12), 3):
        if old_edge((a, b, c)):
            edge_count += 1
            require(not (chosen[a, b] and chosen[a, c] and chosen[b, c]),
                    f"illegal link completes the old edge {[a, b, c]}")
    require(edge_count == 184, "fixed old-edge predicate has an unexpected edge count")
    return matrix, edge_count


def gaussian_determinant(matrix):
    """Exact determinant by Fraction Gaussian elimination with row pivoting.

    Input is an integer square matrix of order at most four. No permutation
    expansion, Cramer replacement, or producer arithmetic is used.
    """
    require(type(matrix) is list and len(matrix) <= 4, "Gaussian matrix order must be at most four")
    size = len(matrix)
    for row in matrix:
        require(type(row) is list and len(row) == size, "Gaussian matrix must be square")
        require(all(type(value) is int and -5 <= value <= 5 for value in row),
                "Gaussian matrix entries must be integers of absolute value at most five")
    if size == 0:
        return 1
    work = [[Fraction(value) for value in row] for row in matrix]
    value = Fraction(1)
    for column in range(size):
        pivot_row = next((r for r in range(column, size) if work[r][column]), None)
        if pivot_row is None:
            return 0
        if pivot_row != column:
            work[column], work[pivot_row] = work[pivot_row], work[column]
            value = -value
        pivot = work[column][column]
        value *= pivot
        for r in range(column + 1, size):
            factor = work[r][column] / pivot
            work[r][column] = Fraction(0)
            for s in range(column + 1, size):
                work[r][s] -= factor * work[column][s]
    require(value.denominator == 1, "integer determinant unexpectedly has a denominator")
    return value.numerator


def support_oracle(matrix):
    """Return determinant, adjugate row sums, and strict-support acceptance.

    Cofactor (j,i) contributes to adjugate row i. All minors are checked even
    when the full determinant is zero, preserving singular adjugate data.
    """
    require(type(matrix) is list and len(matrix) in (3, 4), "support matrix must have order three or four")
    size = len(matrix)
    square_matrix(matrix, size, -5, 5, "support matrix")
    determinant = gaussian_determinant(matrix)
    row_sums = []
    for i in range(size):
        total = 0
        for j in range(size):
            minor = [[matrix[r][s] for s in range(size) if s != i]
                     for r in range(size) if r != j]
            value = gaussian_determinant(minor)
            total += value if (i + j) % 2 == 0 else -value
        row_sums.append(total)
    accepted = determinant != 0 and all(determinant * value < 0 for value in row_sums)
    return {"determinant": determinant, "adjugate_row_sum": row_sums, "accepted": accepted}


def verify_certificate(record):
    """Verify a schema-v1 score<=79 cone; no unverified record authorizes a cut."""
    exact_keys(record, ("schema", "primary", "row_matrix", "unit_score", "support_records"), "certificate")
    require(type(record["schema"]) is str and record["schema"] == SCHEMA, "unsupported certificate schema")
    matrix, edge_count = reconstruct_link(record["primary"])
    square_matrix(record["row_matrix"], 4, 0, 9, "row_matrix")
    require(record["row_matrix"] == matrix, "declared row matrix disagrees with the primary link")
    score = sum(sum(row) for row in matrix)
    bounded_integer(record["unit_score"], 0, 79, "unit_score")
    require(score == record["unit_score"], "declared unit score disagrees with the primary link")
    require(score <= 79, "schema row-cone-v1 only accepts unit score at most 79")
    for r in range(4):
        require(matrix[r][r] <= 5, f"diagonal row bound fails at {r}")
        for s in range(4):
            if s != r:
                require(matrix[r][r] + matrix[r][s] <= 10, f"ordered pair bound fails at {(r, s)}")
    claimed = record["support_records"]
    require(type(claimed) is list and len(claimed) == 5, "exactly five support records are required")
    difference = [[5 - value for value in row] for row in matrix]
    checked = []
    for support, supplied in zip(SUPPORTS, claimed):
        exact_keys(supplied, ("support", "determinant", "adjugate_row_sum", "accepted"), "support record")
        indices = supplied["support"]
        require(type(indices) is list and all(type(r) is int for r in indices)
                and tuple(indices) == support, "support order or membership is incorrect")
        size = len(support)
        bound_determinant, bound_row_sum = (750, 150) if size == 3 else (15000, 3000)
        bounded_integer(supplied["determinant"], -bound_determinant, bound_determinant, "support determinant")
        sums = supplied["adjugate_row_sum"]
        require(type(sums) is list and len(sums) == size, "wrong adjugate row-sum length")
        for value in sums:
            bounded_integer(value, -bound_row_sum, bound_row_sum, "adjugate row sum")
        require(type(supplied["accepted"]) is bool, "support accepted flag must be Boolean")
        actual = support_oracle([[difference[r][s] for s in support] for r in support])
        if actual["accepted"]:
            raise PositiveSupportError(support, actual)
        require(supplied["determinant"] == actual["determinant"], "support determinant mismatch")
        require(sums == actual["adjugate_row_sum"], "support adjugate row-sum mismatch")
        require(supplied["accepted"] == actual["accepted"], "support accepted flag mismatch")
        checked.append({"support": list(support), **actual})
    clause = [{"rows": [r, s], "minimum": matrix[r][s] + 1}
              for r in range(4) for s in range(r, 4)
              if matrix[r][s] < (5 if r == s else 9)]
    return {
        "status": "CONE_VERIFIED",
        "schema": SCHEMA,
        "seed_source_sha256": FROZEN_SEED_SOURCE_SHA256,
        "row_matrix": matrix,
        "unit_score": score,
        "checked_old_edges": edge_count,
        "support_checks": len(checked),
        "support_records": checked,
        "clause_specification": clause,
    }


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate JSON object key")
        result[key] = value
    return result


def reject_constant(value):
    raise CertificateError(f"non-finite JSON constant {value}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    try:
        with args.certificate.open("rb") as stream:
            payload = stream.read(MAX_JSON_BYTES + 1)
        require(len(payload) <= MAX_JSON_BYTES, "certificate exceeds the 65536-byte limit")
        record = json.loads(payload.decode("utf-8"),
                            object_pairs_hook=unique_object, parse_constant=reject_constant)
        result = verify_certificate(record)
    except PositiveSupportError as error:
        print(json.dumps(error.details, sort_keys=True))
        return 3
    except (CertificateError, OSError, UnicodeError, json.JSONDecodeError) as error:
        print(json.dumps({"status": "REJECTED_CERTIFICATE", "error": str(error)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
