"""Complete exact cofactor target for a variable-mass RBRB old-row link.

One symmetric four-by-four kernel serves all four triple supports and the
full support. No native process is launched here. The integer decoder and
prescribed oracle use Leibniz/Cramer determinants, not circuit arithmetic.
"""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
from pathlib import Path
import json
import time

HERE = Path(__file__).resolve().parent
DEPENDENCIES = {
    "row-cofactor-circuit.py": "1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a",
    "row-link-model.py": "2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17",
    "constructive-cayley.py": "732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b",
    "template.py": "49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db",
}


def load(name, filename):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


original = load("cofactor_frozen_link", "row-link-model.py")
digest, helper, emit_cnf = original.digest, original.helper, original.emit_cnf
for filename, expected in DEPENDENCIES.items():
    assert digest(HERE / filename) == expected, filename
Circuit = load("cofactor_boolean_arithmetic", "row-cofactor-circuit.py").Circuit
SUPPORTS = tuple(combinations(range(4), 3)) + ((0, 1, 2, 3),)
PAIRS = tuple(combinations(range(4), 2))


def base():
    return original.seed([0, 1, 0, 1], [1, 1, 1, 1])


def literal_value(literal, values):
    return values[abs(literal)] if literal > 0 else not values[abs(literal)]


def integer(word, values, signed=True):
    value = sum(int(literal_value(bit, values)) << i for i, bit in enumerate(word))
    return value - (1 << len(word)) if signed and value >> (len(word) - 1) else value


def sum_words(circuit, words, width, signed=False):
    result = circuit.const(0, width)
    for word in words:
        result = circuit.add(result, circuit.extend(word, width, signed=signed), width)
    return result


def at_most(circuit, word, bound):
    """Unsigned word <= constant, recursively adjoining more significant bits."""
    assert 0 <= bound < 1 << len(word)
    result = circuit.true
    for i, bit in enumerate(word):
        result = (circuit.or_(-bit, result) if (bound >> i) & 1
                  else circuit.and_(-bit, result))
    return result


def score_upper_clauses(word):
    assert len(word) == 8
    return [(-word[7],), (-word[6], -word[5]), (-word[6], -word[4])]


def selected_matrix(circuit, matrix):
    selectors = [circuit.newvar() for _ in SUPPORTS]
    circuit.clauses.append(tuple(selectors))
    circuit.clauses.extend((-a, -b) for a, b in combinations(selectors, 2))
    selected = [[None] * 4 for _ in range(4)]
    for r in range(4):
        for s in range(r, 4):
            branches = [matrix[I[r]][I[s]] if r < len(I) and s < len(I)
                        else circuit.const(-1 if r == s else 0, 4) for I in SUPPORTS]
            word = tuple(circuit.any(circuit.and_(selector, branch[bit])
                                     for selector, branch in zip(selectors, branches))
                         for bit in range(4))
            selected[r][s] = selected[s][r] = word
    return selectors, selected


def kernel(circuit, matrix):
    """Shared-minor determinant and adjugate row sums; matrix MUST be symmetric."""
    assert all(matrix[r][s] == matrix[s][r] for r, s in PAIRS)
    minors = []
    for a, b in ((0, 1), (2, 3)):
        minors.append({(i, j): circuit.sub(
            circuit.signed_mul(matrix[a][i], matrix[b][j]),
            circuit.signed_mul(matrix[a][j], matrix[b][i]), 7) for i, j in PAIRS})
    top, bottom = minors
    assert top[2, 3] == bottom[0, 1]
    products = []
    for pair, complement, sign in (((0, 1), (2, 3), 1), ((0, 2), (1, 3), -1),
                                   ((0, 3), (1, 2), 1), ((1, 2), (0, 3), 1),
                                   ((1, 3), (0, 2), -1), ((2, 3), (0, 1), 1)):
        product = circuit.signed_mul(top[pair], bottom[complement])
        products.append(product if sign > 0 else circuit.neg(product, len(product)))
    determinant = sum_words(circuit, products, 15, signed=True)

    def row_sum(row, minor):
        terms = []
        for a, b, pair in ((1, 0, (2, 3)), (0, 2, (1, 3)), (3, 0, (1, 2)),
                           (2, 1, (0, 3)), (1, 3, (0, 2)), (3, 2, (0, 1))):
            difference = circuit.sub(circuit.extend(row[a], 5), circuit.extend(row[b], 5), 5)
            terms.append(circuit.signed_mul(difference, minor[pair]))
        return sum_words(circuit, terms, 13, signed=True)

    adjugate = [row_sum(matrix[1], bottom), circuit.neg(row_sum(matrix[0], bottom), 13),
                row_sum(matrix[3], top), circuit.neg(row_sum(matrix[2], top), 13)]
    predicate = circuit.all([circuit.any(determinant)]
                            + [circuit.any(word) for word in adjugate]
                            + [circuit.xor(determinant[-1], word[-1]) for word in adjugate])
    return {"determinant": determinant, "adjugate": adjugate, "predicate": predicate}


def row_matrix(pairs, primary):
    matrix = [[0] * 4 for _ in range(4)]
    for (i, j), chosen in zip(pairs, primary):
        if chosen:
            r, s = i // 3, j // 3
            if r == s:
                matrix[r][r] += 1 if i == j else 2
            else:
                matrix[r][s] += 1
                matrix[s][r] += 1
    return matrix


def formula(candidate):
    pairs, _, legality = original.pair_data(candidate)
    assert len(pairs) == 78 and len(legality) == 184
    circuit = Circuit()
    circuit.clauses.extend(legality)
    counts = [[None] * 4 for _ in range(4)]
    for r in range(4):
        for s in range(r, 4):
            terms = [(circuit.false, variable) if r == s and i != j else (variable,)
                     for variable, (i, j) in enumerate(pairs, 1) if (i // 3, j // 3) == (r, s)]
            counts[r][s] = counts[s][r] = sum_words(circuit, terms, 4)
    score = sum_words(circuit, [counts[r][r] for r in range(4)]
                      + [(circuit.false,) + counts[r][s] for r, s in PAIRS], 8)
    # Exact selected-score upper bound: 0..63 or 64..79, never bit 7.
    circuit.clauses.extend(score_upper_clauses(score))
    matrix = [[circuit.sub(circuit.const(5, 4), counts[r][s], 4) for s in range(4)]
              for r in range(4)]
    selectors, selected = selected_matrix(circuit, matrix)
    # Proven necessary cuts; no ordinary finite-count frontier is imposed.
    for r in range(4):
        circuit.clauses.append((at_most(circuit, counts[r][r], 5),))
        for s in range(4):
            if s != r:
                circuit.clauses.append((at_most(circuit, sum_words(
                    circuit, [counts[r][r], counts[r][s]], 5), 10),))
    for I in SUPPORTS[:4]:
        cross = sum_words(circuit, [counts[r][s] for r, s in combinations(I, 2)], 5)
        circuit.clauses.append((at_most(circuit, cross, 21 if I == (0, 2, 3) else 18),))
    for selector, I in zip(selectors, SUPPORTS):
        for r in I:
            circuit.clauses.append((-selector, at_most(circuit, counts[r][r], 4)))
    circuit.clauses.append((at_most(circuit, sum_words(
        circuit, [counts[r][r] for r in range(4)], 6), 17),))
    arithmetic = kernel(circuit, selected)
    circuit.clauses.append((arithmetic["predicate"],))
    return {"variables": circuit.variables, "clauses": circuit.clauses, "circuit": circuit,
            "pairs": pairs, "legality": legality, "counts": counts, "score": score,
            "matrix": matrix, "selected_matrix": selected, "selectors": selectors,
            "supports": SUPPORTS, **arithmetic}


def determinant(matrix):
    n = len(matrix)
    value = 0
    for permutation in permutations(range(n)):
        term = -1 if sum(permutation[i] > permutation[j]
                         for i in range(n) for j in range(i + 1, n)) % 2 else 1
        for i, j in enumerate(permutation):
            term *= matrix[i][j]
        value += term
    return value


def integer_oracle(matrix):
    n = len(matrix)
    sums = [determinant([[1 if col == j else matrix[row][col] for col in range(n)]
                         for row in range(n)]) for j in range(n)]
    det = determinant(matrix)
    return det, sums, det != 0 and all(det * value < 0 for value in sums)


def embedded(matrix, support):
    return [[matrix[support[r]][support[s]] if r < len(support) and s < len(support)
             else -1 if r == s else 0 for s in range(4)] for r in range(4)]


def strict_extension(candidate, primary, support):
    assert len(primary) == 78 and tuple(support) in SUPPORTS
    pairs, _, legality = original.pair_data(candidate)
    assert helper.clauses_hold(legality, [False] + list(primary))
    counts = row_matrix(pairs, primary)
    assert sum(map(sum, counts)) <= 79
    matrix = [[5 - value for value in row] for row in counts]
    actual_support = [[matrix[r][s] for s in support] for r in support]
    det, sums, accepted = integer_oracle(actual_support)
    assert accepted
    witness = [(-1 if det > 0 else 1) * value for value in sums]
    assert all(value > 0 for value in witness)
    masses = [1] * 4
    lift = 20 * sum(witness) + 10 if len(support) == 3 else 1
    for r, value in zip(support, witness):
        masses[r] = lift * value
    total = sum(masses)
    gap = -sum(masses[r] * matrix[r][s] * masses[s] for r in range(4) for s in range(4))
    assert gap >= 1
    weighted = original.seed([0, 1, 0, 1], masses)
    multiplier = 2 * total
    actual = original.extend(weighted, primary, multiplier)
    received = original.inspect(actual)
    assert received["valid"] and received["counterexample"]
    assert received["margin_9K_minus_5Q3"] == 27 * gap * multiplier**2 - 45 * total * multiplier - 5 > 0
    return {"row_matrix": counts, "support": list(support), "determinant": det,
            "adjugate_row_sum": sums, "support_witness": witness, "triple_lift": lift,
            "old_row_masses": masses, "gap": gap, "multiplier": multiplier,
            "certificate": actual, "inspection": received}


def preflight(output):
    started = time.process_time()
    primitive = Circuit(2)
    gates = [(operation, sign_a, sign_b, getattr(primitive, operation)(sign_a, 2 * sign_b))
             for operation in ("and_", "xor", "or_") for sign_a in (-1, 1) for sign_b in (-1, 1)]
    for a in (False, True):
        for b in (False, True):
            values = primitive.evaluate([a, b])
            assert helper.clauses_hold(primitive.clauses, values)
            for operation, sign_a, sign_b, gate in gates:
                x, y = (a if sign_a > 0 else not a), (b if sign_b > 0 else not b)
                expected = x and y if operation == "and_" else x != y if operation == "xor" else x or y
                assert literal_value(gate, values) == expected
    multiply = Circuit(8)
    left, right = tuple(range(1, 5)), tuple(range(5, 9))
    product = multiply.signed_mul(left, right)
    addition, subtraction = multiply.add(left, right, 4), multiply.sub(left, right, 4)
    comparison = [at_most(multiply, left, bound) for bound in range(16)]
    for a in range(-8, 8):
        for b in range(-8, 8):
            values = multiply.evaluate([bool((v >> bit) & 1) for v in (a, b) for bit in range(4)])
            assert helper.clauses_hold(multiply.clauses, values)
            assert integer(product, values) == a * b
            assert integer(addition, values, False) == (a + b) % 16
            assert integer(subtraction, values, False) == (a - b) % 16
            assert all(literal_value(gate, values) == (a % 16 <= bound)
                       for bound, gate in enumerate(comparison))
            assert helper.clauses_hold(score_upper_clauses(left + right), values) == (a % 16 + 16 * (b % 16) <= 79)
    arithmetic = Circuit(40)
    raw, offset = [[None] * 4 for _ in range(4)], 1
    for r in range(4):
        for s in range(r, 4):
            raw[r][s] = raw[s][r] = tuple(range(offset, offset + 4))
            offset += 4
    selectors, selected = selected_matrix(arithmetic, raw)
    result_kernel = kernel(arithmetic, selected)
    controls = [
        ("identity", [[int(r == s) for s in range(4)] for r in range(4)], 1, [1]*4, False),
        ("negative_identity", [[-int(r == s) for s in range(4)] for r in range(4)], 1, [-1]*4, True),
        ("zero", [[0]*4 for _ in range(4)], 0, [0]*4, False),
        ("singular_nonzero_adjugate", [[1-4*int(r == s) for s in range(4)] for r in range(4)], 0, [-64]*4, False),
        ("negative_determinant", [[2*int(r == s)-1 for s in range(4)] for r in range(4)], -16, [8]*4, True),
        ("padded_star", [[1,-1,-1,0],[-1,1,0,0],[-1,0,1,0],[0,0,0,-1]], 1, [-3,-2,-2,-1], True),
        ("zero_coordinate", [[1,-1,0,0],[-1,0,-1,0],[0,-1,0,0],[0,0,0,-1]], 1, [0,-1,-1,-1], False),
        ("mixed_sign", [[(-1 if r < 3 else 1)*int(r == s) for s in range(4)] for r in range(4)], -1, [1,1,1,-1], False),
        ("nonzero_gate_isolation", [[1,-1,-1,-1],[-1,1,-1,0],[-1,-1,1,0],[-1,0,0,1]], -4, [4,4,4,0], False),
    ]

    def arithmetic_check(matrix, branch):
        primary = [bool((matrix[r][s] >> bit) & 1) for r in range(4) for s in range(r, 4) for bit in range(4)]
        values = arithmetic.evaluate(primary, {selector: i == branch for i, selector in enumerate(selectors)})
        assert helper.clauses_hold(arithmetic.clauses, values)
        expected_matrix = embedded(matrix, SUPPORTS[branch])
        assert [[integer(word, values) for word in row] for row in selected] == expected_matrix
        expected = integer_oracle(expected_matrix)
        actual = (integer(result_kernel["determinant"], values),
                  [integer(word, values) for word in result_kernel["adjugate"]],
                  literal_value(result_kernel["predicate"], values))
        assert actual == expected
        return actual

    control_records = []
    for name, matrix, det, sums, accepted in controls:
        assert arithmetic_check(matrix, 4) == (det, sums, accepted)
        control_records.append({"name": name, "matrix": matrix, "determinant": det,
                                "adjugate": sums, "accepted": accepted})
    star = [[1,-1,-1,5],[-1,1,0,5],[-1,0,1,5],[5,5,5,5]]
    for omitted in range(4):
        order = [r for r in range(4) if r != omitted] + [omitted]
        matrix = [[0]*4 for _ in range(4)]
        for r in range(4):
            for s in range(4):
                matrix[order[r]][order[s]] = star[r][s]
        for branch in range(5):
            actual = arithmetic_check(matrix, branch)
            if SUPPORTS[branch] == tuple(order[:3]):
                assert actual == (1, [-3,-2,-2,-1], True)
            if branch == 4:
                assert actual[0] == -180 and not actual[2]
    candidate = base()
    instance = formula(candidate)
    clone = original.clone_link(candidate, 0)
    crossing = [i // 3 == 0 and j // 3 == 2 for i, j in instance["pairs"]]
    primary_controls = [clone, crossing, [False]*78, [True]*78,
                        [index % 2 == 0 for index in range(78)]]
    for primary in primary_controls:
        counts = row_matrix(instance["pairs"], primary)
        matrix = [[5 - value for value in row] for row in counts]
        for branch in range(5):
            values = instance["circuit"].evaluate(primary, {
                selector: i == branch for i, selector in enumerate(instance["selectors"])})
            assert [[integer(word, values, False) for word in row] for row in instance["counts"]] == counts
            assert integer(instance["score"], values, False) == sum(map(sum, counts))
            assert [[integer(word, values) for word in row] for row in instance["matrix"]] == matrix
            selected_integer = embedded(matrix, SUPPORTS[branch])
            assert [[integer(word, values) for word in row] for row in instance["selected_matrix"]] == selected_integer
            expected = integer_oracle(selected_integer)
            assert (integer(instance["determinant"], values),
                    [integer(word, values) for word in instance["adjugate"]],
                    literal_value(instance["predicate"], values)) == expected
            legal = helper.clauses_hold(instance["legality"], [False] + primary)
            assert helper.clauses_hold(instance["clauses"], values) == (legal and sum(map(sum, counts)) <= 79 and expected[2])
    assert row_matrix(instance["pairs"], clone) == [[5]*4 for _ in range(4)]
    actual = original.extend(candidate, crossing, 1)
    received = original.inspect(actual)
    assert received["valid"] and not received["counterexample"]
    assert (received["Q"], received["K"], received["margin_9K_minus_5Q3"]) == (13, 1014, -1859)
    report = {"status": "PASS", "source_sha256": digest(__file__),
              "dependency_sha256": DEPENDENCIES, "cnf_variables": instance["variables"],
              "cnf_clauses": len(instance["clauses"]), "circuit_gates": len(instance["circuit"].gates),
              "primary_variables": 78, "legality_clauses": 184,
              "selectors": instance["selectors"], "supports": SUPPORTS,
              "primitive_gate_checks": 48, "signed_multiply_checks": 256,
              "modular_add_checks": 256, "modular_subtract_checks": 256,
              "unsigned_comparator_checks": 4096, "matrix_controls": control_records,
              "unit_score_cut_checks": 256,
              "synthetic_selector_checks": 20, "primary_selector_checks": 25,
              "receiver_objects": 1, "receiver_four_multisets": received["checked_four_label_multisets"],
              "fixture": {"certificate": actual, "inspection": received},
              "native_solver_invocations": 0,
              "process_cpu_seconds_before_export": time.process_time() - started}
    with Path(output).open("x") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    return report
