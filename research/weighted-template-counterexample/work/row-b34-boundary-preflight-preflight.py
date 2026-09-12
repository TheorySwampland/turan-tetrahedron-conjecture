"""One compact, complete source-controlled preflight of the 468-profile union.

The actual frontier PASS and saved 4121-clause base are retained prerequisites.
The 24 normalized types are reconstructed from the grouped proof tables and
placed by their intrinsic edge roles, independently of the producer's
simultaneous-permutation loop. All 468 matrices and transported witnesses must
agree. Six singular 333 types remain; proper triple minors may equal zero.

The entire 9193-clause suffix is specified and compared once. Every binary
clause has exactly a negative selector guard and its prescribed consequent.
Thus inactive groups are tautological. Positives and one-count shifts inspect
only the selected 19/20 bounds; all 218556 ordered wrong selectors get an actual
false bound at their first differing entry. No full-suffix quadratic scan or
sampling is substituted. Compact counters replace verbose shift records.

All 468 placements receive exact raw-witness, scaling and proper-minor checks;
only 24 normalized arithmetic records are retained. There is no model import,
formula generation, arithmetic work, or output until run_preflight is called
by the separately bounded controller. No native solver, candidate decoder,
literal receiver, historical certificate or old preflight is invoked here.
"""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, permutations
from pathlib import Path
import json
import time


HERE = Path(__file__).resolve().parent
ARCHITECTURE_SOURCE_SHA256 = "0258e8e633ed8e6537fdd2b5cc20123304be0bae6d655666826305495e8d9906"
DEPENDENCIES = {
    "row-b34-boundary-model.py": "317c1765d62e4fc7347cdcedeb66cf312c61fd615a1ef5a672fe4e1a57e431b6",
    "row-frontier-model.py": "7619ab7fea190da73da913cb6022349cf77e21f3103d32ed2de2bccc309ac232",
    "row-frontier-preflight.py": "7382a0c39f0b63ea349dd4705a860d1024dfc75b299ba938f3580baca0dd1be6",
    "row-frontier-preflight-result.json": "6de72bb0f559a7d8b57cbeada2a1a2d344853a1ff93bd28f7a4d1b044e1820b0",
    "row-frontier-preflight-run.json": "b99550202702322a67e588eefadcb116d498def6f19607cb6365173044c00e45",
    "row-frontier-source.json": "b5078b2fb86ddf8b9369dfbfc017415f50f4bd7a63d0330b009e425cb549060b",
    "row-frontier-pilot-base.cnf": "8021e3ebb2da4691dbca6d5f93b8d78574bce65f3458b37e12c82b259f565d8c",
}
FAMILY_COUNTS = {"one_four": 108, "adjacent_fives": 264, "disjoint_fives": 96}
SINGULAR_TAGS = {"F05", "F06", "F07", "A01", "A02", "A03"}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def profile_digest(profiles):
    result = sha256()
    for profile in profiles:
        result.update(json.dumps(profile, sort_keys=True, separators=(",", ":")).encode())
        result.update(b"\n")
    return result.hexdigest()


def normalized_cases():
    """Grouped hand table, not the producer's literal anchor list."""
    four = [(1, 3, 4, 4), (1, 3, 4, 5), (1, 4, 3, 3), (1, 4, 3, 4)]
    four += [(2, 2, 2, s) for s in (3, 4, 5)]
    adjacent = [(2, q, 2, 2) for q in (3, 4, 5)]
    adjacent += [(3, 1, 1, 4), (2, 1, 2, 4)]
    adjacent += [(1, q, 3, 4) for q in (2, 3, 4, 5)]
    adjacent += [(1, q, 3, 5) for q in (2, 3)]
    adjacent += [(1, 2, 4, 4), (1, 2, 4, 5)]
    disjoint = [(1, q, 2, s) for q, s in ((2, 4), (2, 5), (3, 3), (4, 3))]
    for prefix, family, rows in (("F", "one_four", four), ("A", "adjacent_fives", adjacent),
                                  ("D", "disjoint_fives", disjoint)):
        for index, deficits in enumerate(rows, 1):
            yield prefix + f"{index:02d}", family, deficits


def determinant(matrix):
    size, result = len(matrix), 0
    for ordering in permutations(range(size)):
        sign = -1 if sum(ordering[i] > ordering[j] for i in range(size)
                        for j in range(i + 1, size)) % 2 else 1
        for row in range(size):
            sign *= matrix[row][ordering[row]]
        result += sign
    return result


def independent_case(tag, family, deficits):
    p, q, r, s = deficits
    matrix = [[-1] * 4 for _ in range(4)]
    for i, value in enumerate(deficits):
        matrix[i][i] = value
    m, hub = r * s - 1, p + q + 2
    if family == "one_four":
        matrix[2][3] = matrix[3][2] = 1
        det = m * (p * q - 1) - (r + s - 2) * hub
        raw = (m * (q + 1), m * (p + 1), hub * (s - 1), hub * (r - 1))
        expected_product, expected_gap = (det, det, 0, 0), -m * hub * det
        count = 24 // ((2 if p == q else 1) * (2 if r == s else 1))
    elif family == "adjacent_fives":
        matrix[1][2] = matrix[2][1] = matrix[1][3] = matrix[3][1] = 0
        det = q * (p * m - r - s - 2) - m
        raw = (q * m, m, q * (s + 1), q * (r + 1))
        expected_product, expected_gap = (det, 0, 0, 0), -q * m * det
        count = 12 if r == s else 24
    else:
        require(family == "disjoint_fives" and p == 1 and q > 1 and r < s,
                "unexpected new disjoint family")
        matrix[0][1] = matrix[1][0] = matrix[2][3] = matrix[3][2] = 0
        det = p * q * r * s - (p + q) * (r + s)
        raw = (q * (r + s), p * (r + s), p * q * s, p * q * r)
        expected_product, expected_gap = (0, 0, det, det), -p * q * (r + s) * det
        count = 24
    actual_product = tuple(sum(matrix[i][j] * raw[j] for j in range(4)) for i in range(4))
    gap = -sum(raw[i] * actual_product[i] for i in range(4))
    total = sum(raw)
    require(all(type(value) is int and value > 0 for value in raw)
            and actual_product == expected_product and gap == expected_gap > 0
            and determinant(matrix) == det < 0, "normalized raw identity failed")
    scale = (45 * total + 5) // (27 * gap) + 1
    require(27 * gap * (scale - 1) <= 45 * total + 5 < 27 * gap * scale,
            "normalization floor convention changed")
    weights = tuple(scale * value for value in raw)
    mass = 3 * scale * total + 1
    numerator = 15 * (scale * total)**3 + 3 * scale**2 * (5 * total**2 + gap)
    margin = 27 * scale**2 * gap - 45 * scale * total - 5
    require(9 * numerator - 5 * mass**3 == margin > 0, "normalized strict margin failed")
    pairs = [determinant([[matrix[i][j] for j in support] for i in support])
             for support in combinations(range(4), 2)]
    triples = [determinant([[matrix[i][j] for j in support] for i in support])
               for support in combinations(range(4), 3)]
    zeros = sum(value == 0 for value in triples)
    require(all(value > 0 for value in pairs) and all(value >= 0 for value in triples)
            and zeros == int(tag in SINGULAR_TAGS), "normalized proper-face condition changed")
    return {"tag": tag, "family": family, "deficits": deficits, "placements": count,
            "raw_row_weights": raw, "raw_gap": gap, "old_scale": scale, "old_row_weights": weights,
            "expected_Q": mass, "expected_K": numerator, "expected_margin": margin,
            "raw_Cw": actual_product, "determinant": det,
            "pair_minors": pairs, "triple_minors": triples, "singular_proper_triples": zeros}


def physical_roles(family, deficits):
    """Canonical role->physical maps from the exceptional edge geometry."""
    p, q, r, s = deficits
    if family == "one_four":
        for leaves in combinations(range(4), 2):
            hubs = tuple(i for i in range(4) if i not in leaves)
            for first in (hubs,) if p == q else (hubs, hubs[::-1]):
                for second in (leaves,) if r == s else (leaves, leaves[::-1]):
                    yield first + second
    elif family == "adjacent_fives":
        for pendant in range(4):
            for center in range(4):
                if center == pendant:
                    continue
                leaves = tuple(i for i in range(4) if i not in (center, pendant))
                for second in (leaves,) if r == s else (leaves, leaves[::-1]):
                    yield (center, pendant) + second
    else:
        for one in range(4):
            for mate in range(4):
                if mate == one:
                    continue
                remaining = tuple(i for i in range(4) if i not in (one, mate))
                for second in (remaining, remaining[::-1]):
                    yield (one, mate) + second


def independent_profiles():
    normalized, profiles = [], []
    for tag, family, deficits in normalized_cases():
        control = independent_case(tag, family, deficits)
        normalized.append(control)
        group = []
        for roles in physical_roles(family, deficits):
            matrix = [[6] * 4 for _ in range(4)]
            permutation, raw, weights = [None] * 4, [None] * 4, [None] * 4
            for role, row in enumerate(roles):
                matrix[row][row] = 5 - deficits[role]
                permutation[row] = role
                raw[row] = control["raw_row_weights"][role]
                weights[row] = control["old_row_weights"][role]
            edges = (((2, 3, 4),) if family == "one_four" else
                     ((1, 2, 5), (1, 3, 5)) if family == "adjacent_fives" else
                     ((0, 1, 5), (2, 3, 5)))
            for first, second, count in edges:
                i, j = roles[first], roles[second]
                matrix[i][j] = matrix[j][i] = count
            group.append({"tag": tag, "family": family, "deficits": deficits,
                          "permutation": tuple(permutation), "matrix": tuple(map(tuple, matrix)),
                          "raw_row_weights": tuple(raw), "raw_gap": control["raw_gap"],
                          "old_scale": control["old_scale"], "old_row_weights": tuple(weights),
                          "expected_Q": control["expected_Q"], "expected_K": control["expected_K"],
                          "expected_margin": control["expected_margin"]})
        require(len(group) == len({item["matrix"] for item in group}) == control["placements"],
                "independent role count disagrees with orbit size")
        profiles.extend(sorted(group, key=lambda item: item["permutation"]))
    return tuple(profiles), normalized


def semantic_values(base, matrix):
    values = {}
    for (r, s, minimum), literal in base["thresholds"].items():
        value = matrix[r][s] >= minimum
        value = value if literal > 0 else not value
        require(abs(literal) not in values or values[abs(literal)] == value,
                "inconsistent meanings for shared signed thresholds")
        values[abs(literal)] = value
    return values


def truth(literal, values):
    return values[abs(literal)] if literal > 0 else not values[abs(literal)]


def run_preflight(output):
    started = time.process_time()
    report = {"status": "FAIL", "source_sha256": digest(__file__), "dependency_sha256": dict(DEPENDENCIES),
              "model_source_sha256": DEPENDENCIES["row-b34-boundary-model.py"],
              "formula_generation_count": 0, "old_preflight_replays": 0,
              "historical_certificate_replays": 0, "candidate_decoder_invocations": 0,
              "literal_receiver_invocations": 0, "native_solver_invocations": 0,
              "native_proof_checker_invocations": 0, "strict_candidates": []}
    with Path(output).open("x", encoding="utf-8") as stream:
        try:
            for filename, expected in DEPENDENCIES.items():
                require(digest(HERE / filename) == expected, "changed dependency: " + filename)
            prior = json.loads((HERE / "row-frontier-preflight-result.json").read_text())
            prior_run = json.loads((HERE / "row-frontier-preflight-run.json").read_text())
            require(prior["status"] == prior_run["status"] == "PASS"
                    and prior_run["final_resource_guard_pass"] is True
                    and prior_run["result_sha256"] == DEPENDENCIES["row-frontier-preflight-result.json"]
                    and prior_run["source_manifest_sha256"] == DEPENDENCIES["row-frontier-source.json"]
                    and prior["source_sha256"] == DEPENDENCIES["row-frontier-preflight.py"]
                    and prior["dependency_sha256"]["row-frontier-model.py"] == DEPENDENCIES["row-frontier-model.py"],
                    "actual passing frontier prerequisite changed")
            spec = spec_from_file_location("row_b34_boundary_delta_model", HERE / "row-b34-boundary-model.py")
            model = module_from_spec(spec)
            spec.loader.exec_module(model)
            report["formula_generation_count"] += 1
            instance = model.formula()
            base = instance["base"]
            require(base["variables"] == base["circuit"].variables == 1188
                    and len(base["clauses"]) == 4121 and instance["variables"] == 1656
                    and len(instance["clauses"]) == 13314
                    and instance["clauses"] is not base["clauses"]
                    and instance["clauses"][:4121] == base["clauses"], "base or new dimensions changed")
            saved = (HERE / "row-frontier-pilot-base.cnf").read_text().splitlines()
            require(saved == ["p cnf 1188 4121"] +
                    [" ".join(map(str, clause)) + " 0" for clause in base["clauses"]], "saved base changed")
            targets, normalized = independent_profiles()
            require(len(normalized) == 24 and len(targets) == len({item["matrix"] for item in targets}) == 468
                    and targets == instance["profiles"], "independent exact union changed")
            require({family: sum(item["family"] == family for item in targets) for family in FAMILY_COUNTS}
                    == FAMILY_COUNTS, "physical family counts changed")
            controls = {item["tag"]: item for item in normalized}
            selectors = tuple(range(1189, 1657))
            require(instance["selectors"] == selectors, "selector allocation changed")
            entries = tuple((r, s) for r in range(4) for s in range(r, 4))
            expected, groups, boundary_index = [selectors], [], {}
            omitted = 0
            for index, (selector, target) in enumerate(zip(selectors, targets)):
                group = []
                zero_count = sum(target["matrix"][r][s] == 0 for r, s in entries)
                require(zero_count in (0, 1), "unexpected zero-count pattern")
                omitted += zero_count
                for r, s in entries:
                    count = target["matrix"][r][s]
                    for delta in ((1,) if count == 0 else (-1, 1)):
                        literal = (base["thresholds"][r, s, count] if delta == -1
                                   else -base["thresholds"][r, s, count + 1])
                        require(type(literal) is int and 1 <= abs(literal) <= 1188
                                and abs(literal) != abs(base["circuit"].true), "constant or invalid bound")
                        clause_index = len(expected)
                        expected.append((-selector, literal))
                        group.append((clause_index, literal))
                        boundary_index[index, r, s, delta] = (clause_index, literal)
                groups.append(tuple(group))
            require(omitted == 168 and len(boundary_index) == 9192 and len(expected) == 9193
                    and tuple(expected) == instance["anchor_clauses"]
                    and expected == instance["clauses"][4121:], "complete suffix specification changed")

            positive = all_false = wrong = arithmetic = singular = 0
            shifts_seen, histogram = set(), {entry: 0 for entry in entries}
            compact = {item["tag"]: [item["tag"], 0, 0, 0, 0] for item in normalized}
            for index, target in enumerate(targets):
                matrix = target["matrix"]
                semantic = semantic_values(base, matrix)
                active = groups[index]
                require(all(truth(literal, semantic) for _, literal in active), "active positive bound failed")
                chosen = {selector: i == index for i, selector in enumerate(selectors)}
                require(any(chosen[selector] for selector in expected[0]), "positive selector OR failed")
                positive += 1
                none = {selector: False for selector in selectors}
                require(not any(none[selector] for selector in expected[0]), "all-false OR accepted")
                all_false += 1
                for other, alternative in enumerate(targets):
                    if other == index:
                        continue
                    entry = next(entry for entry in entries
                                 if matrix[entry[0]][entry[1]] != alternative["matrix"][entry[0]][entry[1]])
                    r, s = entry
                    direction = -1 if matrix[r][s] < alternative["matrix"][r][s] else 1
                    clause_index, literal = boundary_index[other, r, s, direction]
                    require(expected[clause_index] == (-selectors[other], literal)
                            and not truth(literal, semantic), "wrong-selector false consequent failed")
                    histogram[entry] += 1
                    wrong += 1
                for r, s in entries:
                    for delta in ((1,) if matrix[r][s] == 0 else (-1, 1)):
                        shifted = [list(row) for row in matrix]
                        shifted[r][s] += delta
                        shifted[s][r] = shifted[r][s]
                        values = semantic_values(base, shifted)
                        failed = [number for number, literal in active if not truth(literal, values)]
                        wanted = boundary_index[index, r, s, delta][0]
                        require(failed == [wanted] and wanted not in shifts_seen,
                                "one-count shift failed another or repeated active bound")
                        shifts_seen.add(wanted)
                reference = controls[target["tag"]]
                deficit = [[5 - matrix[r][s] for s in range(4)] for r in range(4)]
                raw, weights, scale = target["raw_row_weights"], target["old_row_weights"], target["old_scale"]
                product = [sum(deficit[r][s] * raw[s] for s in range(4)) for r in range(4)]
                gap = -sum(raw[r] * product[r] for r in range(4))
                total = sum(raw)
                weighted = sum(matrix[r][s] * raw[r] * raw[s] for r in range(4) for s in range(4))
                pair_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                               for support in combinations(range(4), 2)]
                triple_minors = [determinant([[deficit[r][s] for s in support] for r in support])
                                 for support in combinations(range(4), 3)]
                require(tuple(product) == tuple(reference["raw_Cw"][role] for role in target["permutation"])
                        and gap == target["raw_gap"] == reference["raw_gap"] > 0
                        and weighted == 5 * total**2 + gap
                        and all(type(value) is int and value > 0 for value in raw + weights)
                        and weights == tuple(scale * value for value in raw)
                        and scale == reference["old_scale"] == (45 * total + 5) // (27 * gap) + 1
                        and determinant(deficit) == reference["determinant"] < 0
                        and sorted(pair_minors) == sorted(reference["pair_minors"])
                        and sorted(triple_minors) == sorted(reference["triple_minors"])
                        and all(value > 0 for value in pair_minors)
                        and all(value >= 0 for value in triple_minors), "transported raw/minor control failed")
                q = 3 * sum(weights) + 1
                k = 15 * sum(weights)**3 + 3 * scale**2 * weighted
                margin = 27 * scale**2 * gap - 45 * scale * total - 5
                require((q, k, 9 * k - 5 * q**3) ==
                        tuple(target[key] for key in ("expected_Q", "expected_K", "expected_margin"))
                        == tuple(reference[key] for key in ("expected_Q", "expected_K", "expected_margin"))
                        and margin == target["expected_margin"] > 0, "transported extension control failed")
                zeros = sum(value == 0 for value in triple_minors)
                require(zeros == int(target["tag"] in SINGULAR_TAGS), "singular proper face was changed")
                singular += zeros
                arithmetic += 1
                row = compact[target["tag"]]
                row[1] += 1
                row[2] += int(len(active) == 19)
                row[3] += len(active)
                row[4] += len(targets) - 1
            require(positive == all_false == arithmetic == 468 and wrong == 218556
                    and singular == 72 and shifts_seen == set(range(1, 9193))
                    and sum(histogram.values()) == wrong, "complete focused control counts changed")
            report.update({"status": "PASS", "old_preflight_prerequisite": "PASS",
                           "cnf_variables": 1656, "cnf_clauses": 13314,
                           "unchanged_prefix_clauses": 4121, "new_selector_variables": 468,
                           "new_suffix_clauses": 9193, "binary_exact_bounds": 9192,
                           "omitted_zero_lower_bounds": omitted, "normalized_type_count": 24,
                           "family_profile_counts": FAMILY_COUNTS, "profile_sha256": profile_digest(targets),
                           "synthetic_positive_controls": positive, "all_false_selector_controls": all_false,
                           "wrong_selector_controls": wrong, "one_count_shift_controls": len(shifts_seen),
                           "formal_arithmetic_controls": arithmetic, "singular_profile_controls": singular,
                           "shift_suffix_clause_extent": [min(shifts_seen), max(shifts_seen)],
                           "wrong_witness_histogram": [[r, s, histogram[r, s]] for r, s in entries],
                           "control_table_columns": ["tag", "profiles", "omitted_zero_lower", "bounds_and_shifts", "wrong_witnesses"],
                           "control_table": list(compact.values()), "normalized_controls": normalized,
                           "synthetic_scope": "Complete suffix topology once; active bounds only for all positives/shifts; one false prescribed consequent for every ordered wrong selector. Inactive negative guards are tautologies. No legal SAT fixture asserted."})
        except BaseException as error:
            report["error_type"], report["error"] = type(error).__name__, str(error)
            raise
        finally:
            report["process_cpu_seconds_before_export"] = time.process_time() - started
            json.dump(report, stream, indent=2)
            stream.write("\n")
    return report
