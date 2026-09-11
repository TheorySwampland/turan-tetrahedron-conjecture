"""Bounded catalog and sample review for seven labels with four missing pairs."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import importlib.util
from itertools import combinations, permutations
import json
from math import comb, factorial
import mmap
from pathlib import Path
import re
import resource
import sys
from time import process_time


HERE = Path(__file__).resolve().parent
HELPER = HERE / "seven-label-adjacent-review.py"
SPEC = importlib.util.spec_from_file_location("independent_seven_review", HELPER)
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
LABELS = tuple(range(7))
PAIRS = tuple(combinations(LABELS, 2))
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
GROUP = tuple(permutations(LABELS))
SHAPES = {
    ((1, 1, 2, 2, 2),): "path5",
    ((1, 1, 1, 1, 4),): "star4",
    ((1, 1, 1, 2, 3),): "fork",
    ((2, 2, 2, 2),): "cycle4",
    ((1, 2, 2, 3),): "paw",
    ((1, 1), (2, 2, 2)): "triangle_pair",
    ((1, 1), (1, 1, 1, 3)): "star_pair",
    ((1, 1), (1, 1, 2, 2)): "path_pair",
    ((1, 1, 2), (1, 1, 2)): "two_path",
    ((1, 1), (1, 1), (1, 1, 2)): "path_two_pair",
}
RECORD = re.compile(rb'\[(\d+),(\d+),(null|\["extend",\d+,\d+\])\]')
ALIAS = {"two_paths": "two_path", "path_two_pairs": "path_two_pair"}


def shape(missing):
    neighbors = {i: set() for i in LABELS}
    for a, b in missing:
        neighbors[a].add(b)
        neighbors[b].add(a)
    remaining = {i for i in LABELS if neighbors[i]}
    parts = []
    while remaining:
        pending = {min(remaining)}
        component = set()
        while pending:
            vertex = pending.pop()
            if vertex in component:
                continue
            component.add(vertex)
            pending.update(neighbors[vertex] - component)
        remaining.difference_update(component)
        parts.append(tuple(sorted(len(neighbors[i]) for i in component)))
    signature = tuple(sorted(parts, key=lambda row: (len(row), row)))
    return SHAPES[signature], [list(row) for row in signature]


def burnside(missing, automorphisms):
    present = [pair for pair in PAIRS if pair not in missing]
    assert len(present) == 17
    index = {pair: i for i, pair in enumerate(present)}
    histogram = Counter()
    for p in automorphisms:
        mapping = [index[tuple(sorted((p[a], p[b])))] for a, b in present]
        flips = [p[a] > p[b] for a, b in present]
        remaining = set(range(17))
        cycles, compatible = 0, True
        while remaining:
            first = min(remaining)
            position, parity = first, False
            while position in remaining:
                remaining.remove(position)
                parity ^= flips[position]
                position = mapping[position]
            assert position == first
            cycles += 1
            compatible &= not parity
        histogram[(1 << cycles) if compatible else 0] += 1
    total = sum(count * number for count, number in histogram.items())
    assert total % len(automorphisms) == 0
    return {"labeled_orientation_count": 1 << 17, "orientation_class_count": total // len(automorphisms),
            "fixed_orientation_count_histogram": dict(sorted(histogram.items()))}


def catalog(deadline):
    remaining = {sum(1 << i for i in selected) for selected in combinations(range(21), 4)}
    assert len(remaining) == comb(21, 4) == 5985
    records = []
    while remaining:
        assert process_time() < deadline, "Catalog CPU cap reached"
        canonical = min(remaining)
        missing = {pair for i, pair in enumerate(PAIRS) if canonical & (1 << i)}
        orbit, automorphisms = set(), []
        for p in GROUP:
            image = {tuple(sorted((p[a], p[b]))) for a, b in missing}
            orbit.add(sum(1 << PAIR_INDEX[pair] for pair in image))
            if image == missing:
                automorphisms.append(p)
        assert orbit <= remaining and min(orbit) == canonical
        remaining.difference_update(orbit)
        assert len(orbit) * len(automorphisms) == factorial(7)
        name, signature = shape(missing)
        records.append({"family": name, "graph_mask": canonical, "missing_pair": sorted(map(list, missing)),
                        "component_degree_signature": signature, "labeled_missing_graph_count": len(orbit),
                        "automorphism_count": len(automorphisms), **burnside(missing, automorphisms)})
    assert len(records) == 10 and {row["family"] for row in records} == set(SHAPES.values())
    assert sum(row["labeled_missing_graph_count"] for row in records) == 5985
    return {"all_four_edge_missing_graphs_partitioned": True, "labeled_missing_graph_count": 5985,
            "missing_graph_class_count": 10, "family": records}


def stream_class(path, sample_limit, deadline):
    """Check all compact record tokens while retaining only bounded samples."""
    with path.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
        marker = b'"record":'
        start = data.find(marker) + len(marker)
        assert start >= len(marker) and data[start:start+1] == b'['
        end = data.find(b'],"class_count":', start)
        assert end >= start
        metadata = json.loads(data[:start] + b'[]' + data[end+1:])
        assert metadata["record"] == []
        metadata.pop("record")
        count = metadata["class_count"]
        wanted = {i * (count - 1) // (min(count, sample_limit) - 1) for i in range(min(count, sample_limit))} if count > 1 else set(range(count))
        samples = []
        total = extension_count = orbit_sum = 0
        previous_mask = -1
        position = start + 1
        for index, match in enumerate(RECORD.finditer(data, start + 1, end)):
            if index % 10000 == 0:
                assert process_time() < deadline, "Streaming review CPU cap reached"
            assert data[position:match.start()] == (b'' if index == 0 else b',')
            position = match.end()
            mask, size = int(match.group(1)), int(match.group(2))
            assert mask > previous_mask and 0 < size <= metadata["automorphism_count"]
            assert metadata["automorphism_count"] % size == 0
            previous_mask = mask
            total += 1
            orbit_sum += size
            extension_count += match.group(3) != b'null'
            if index in wanted:
                samples.append([index, json.loads(match.group(0))])
        assert data[position:end] == b'' and total == count
        assert extension_count == metadata.get("extension_class_count", 0)
        assert total - extension_count == metadata.get("survivor_class_count", 0)
        assert orbit_sum == metadata.get("maximal_H_labeled_count", 0)
        view = memoryview(data)[start:end+1]
        record_digest = sha256(view).hexdigest()
        view.release()
        assert record_digest == metadata["record_sha256"]
        return {"metadata": metadata, "sample": samples, "file_sha256": sha256(data).hexdigest(),
                "all_record_tokens_counts_orbit_sums_and_digest_checked": True,
                "all_record_masks_strictly_increasing": True, "streamed_record_count": count,
                "extension_record_count": extension_count, "survivor_record_count": total - extension_count,
                "file_bytes": len(data)}


def review_class(path, graph_catalog, deadline):
    started = process_time()
    streamed = stream_class(path, 128, deadline)
    meta = streamed["metadata"]
    assert meta["schema"] == "compact-seven-four-missing-class-v1" and meta["m"] == 7
    missing = set(map(tuple, meta["missing_pair"]))
    assert len(missing) == 4
    name, signature = shape(missing)
    assert name == ALIAS.get(meta["family"], meta["family"])
    catalog_row = next(row for row in graph_catalog["family"] if row["family"] == name)
    group = [p for p in GROUP if {tuple(sorted((p[a], p[b]))) for a, b in missing} == missing]
    assert len(group) == meta["automorphism_count"] == catalog_row["automorphism_count"]
    independent_orientations = burnside(missing, group)
    assert independent_orientations["orientation_class_count"] == meta["orientation_class_total"] == catalog_row["orientation_class_count"]
    assert independent_orientations["fixed_orientation_count_histogram"] == {int(k): v for k, v in catalog_row["fixed_orientation_count_histogram"].items()}
    assert sum(int(size) * count for size, count in meta["orientation_orbit_size_histogram"].items()) == meta["labeled_orientation_examined"]
    assert meta["labeled_orientation_examined"] + meta["unexamined_orientation_count"] == 1 << 17
    if meta["all_classes_examined"]:
        assert meta["orientation_class_count"] == meta["orientation_class_total"]
        assert meta["unexamined_orientation_count"] == 0
    else:
        assert meta["orientation_class_count"] <= meta["orientation_class_total"]
    pairs = [pair for pair in PAIRS if pair not in missing]
    index = {pair: i for i, pair in enumerate(pairs)}
    maps = [tuple(BASE.POSITION[tuple(sorted(p[a] for a in edge))] for edge in BASE.POSITIONS) for p in group]
    generic_orientations = set()
    audited = []
    for number, record in streamed["sample"]:
        assert process_time() < deadline, "Sample audit CPU cap reached"
        mask, orbit_size, proof = record
        assert 0 <= mask < (1 << 77) and BASE.literal(mask)
        arcs = set()
        actual_missing = set()
        for a, b in PAIRS:
            forward, reverse = bool(mask & BASE.repeated_bit(a, b)), bool(mask & BASE.repeated_bit(b, a))
            assert not (forward and reverse)
            if forward:
                arcs.add((a, b))
            elif reverse:
                arcs.add((b, a))
            else:
                actual_missing.add((a, b))
        assert actual_missing == missing and len(arcs) == 17
        code = sum(1 << index[(b, a)] for a, b in arcs if a > b)
        images = [sum(1 << index[tuple(sorted((p[a], p[b])))] for a, b in arcs if p[a] > p[b]) for p in group]
        assert min(images) == code
        full_orbit = {BASE.transform(mask, mapping) for mapping in maps}
        assert len(full_orbit) == orbit_size
        kept = sum(1 << i for i, position in enumerate(BASE.DISTINCT) if mask & (1 << position))
        h_stabilizer = [tuple(BASE.TINDEX[tuple(sorted(p[a] for a in edge))] for edge in BASE.TRIPLES)
                        for p, image in zip(group, images) if image == code]
        assert min(BASE.transform(kept, mapping) for mapping in h_stabilizer) == kept
        for edge in BASE.TRIPLES:
            bit = 1 << BASE.POSITION[edge]
            if not mask & bit:
                assert not BASE.literal(mask | bit)
        extensions = []
        for a, b in sorted(missing):
            for i, j in ((a, b), (b, a)):
                if BASE.literal(mask | BASE.repeated_bit(i, j)):
                    extensions.append((i, j))
        assert proof == (["extend", *extensions[0]] if extensions else None)
        generic = False
        if len(generic_orientations) < 4 and code not in generic_orientations:
            repeated = sum(BASE.repeated_bit(a, b) for a, b in arcs)
            eligible = sum(1 << i for i, position in enumerate(BASE.DISTINCT) if BASE.literal(repeated | (1 << position)))
            assert kept in BASE.maximal_h(eligible)
            generic_orientations.add(code)
            generic = True
        audited.append({"record_index": number, "mask": mask, "orbit_size": orbit_size,
                        "extension": proof, "generic_deletion_membership_checked": generic})
    BASE.maximal_h.cache_clear()
    return {key: value for key, value in streamed.items() if key != "sample"} | {
        "sample_count": len(audited), "sample": audited,
        "sample_full_literal_legality_and_H_maximality_checked": True,
        "sample_all_eight_missing_arc_additions_checked": True,
        "sample_full_orbit_size_and_staged_canonical_convention_checked": True,
        "generic_deletion_sample_orientation_count": len(generic_orientations),
        "full_classification_independently_reproduced": False,
        "cpu_seconds": round(process_time() - started, 6)}


def review_pilot(result, deadline):
    started = process_time()
    path = HERE / "seven-label-four-missing-pilot.json"
    raw = path.read_bytes()
    primary = json.loads(raw)
    assert primary["schema"] == "seven-four-missing-pilot-v1"
    assert sha256((HERE / "seven_label_four_missing.py").read_bytes()).hexdigest() == primary["source_sha256"]
    assert set(primary["family"]) == {"star4", "fork"}
    reviewed = {}
    matrices = {}
    for kind, family in primary["family"].items():
        checked = result["class_review"][kind]
        class_path = HERE / f"seven-label-four-missing-{kind}-class.json"
        missing = set(map(tuple, checked["metadata"]["missing_pair"]))
        for key, value in family["class_metadata"].items():
            assert checked["metadata"][key] == value
        assert family["record_scan_complete"] and family["record_scanned"] == checked["streamed_record_count"]
        assert family["class_sha256"] == checked["file_sha256"]
        proofs = family["sample"]
        assert len(proofs) == family["sample_requested"] == 128
        assert len({row[0] for row in proofs}) == len(proofs)
        assert not family["candidate_search"] and family["strict_candidate"] is None
        targets = {checked["survivor_record_count"] * i // 128 for i in range(128)}
        transfer = [(a, b, [(BASE.repeated_bit(a, k), BASE.repeated_bit(b, k),
                            1 << BASE.POSITION[tuple(sorted((a, b, k)))])
                           for k in LABELS if k not in (a, b)]) for a, b in sorted(missing)]
        missing_bits = sum(BASE.repeated_bit(a, b) | BASE.repeated_bit(b, a) for a, b in missing)
        merges = survivor_ordinal = 0
        sampled_masks = []
        with class_path.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
            assert sha256(data).hexdigest() == checked["file_sha256"]
            begin = data.find(b'"record":[') + len(b'"record":[')
            end = data.find(b'],"class_count":', begin)
            for record_index, match in enumerate(RECORD.finditer(data, begin, end)):
                if record_index % 10000 == 0:
                    assert process_time() < deadline, "Pilot merge scan CPU cap reached"
                if match.group(3) != b'null':
                    continue
                mask = int(match.group(1))
                assert not mask & missing_bits
                # Along w_a+t,w_b-t, the t^2 coefficient contributed by
                # w_k is 3*(1_aak+1_bbk-2*1_abk); cubic terms vanish.
                convex_pair = next(((a, b) for a, b, tests in transfer
                                    if all(bool(mask & x) + bool(mask & y) >= 2 * bool(mask & z)
                                           for x, y, z in tests)), None)
                merges += convex_pair is not None
                if survivor_ordinal in targets:
                    sampled_masks.append(mask)
                survivor_ordinal += 1
        assert sampled_masks == [row[0] for row in proofs]
        assert survivor_ordinal == checked["survivor_record_count"]
        assert merges == family["merge_count"]
        assert survivor_ordinal - merges == family["nonmerge_count"]
        methods, maxima = Counter(), Counter()
        remainders = 0
        for mask, status, proof in proofs:
            assert process_time() < deadline, "Pilot certificate CPU cap reached"
            assert status == "certified" and BASE.literal(mask)
            actual_missing = {pair for pair in PAIRS if not mask & (BASE.repeated_bit(*pair) | BASE.repeated_bit(*reversed(pair)))}
            assert actual_missing == missing
            for edge in BASE.TRIPLES:
                bit = 1 << BASE.POSITION[edge]
                if not mask & bit:
                    assert not BASE.literal(mask | bit)
            assert all(not BASE.literal(mask | BASE.repeated_bit(i, j))
                       for a, b in missing for i, j in ((a, b), (b, a)))
            edges = [edge for i, edge in enumerate(BASE.POSITIONS) if mask & (1 << i)]
            method = proof[0]
            if method == "merge":
                assert len(proof) == 3
                _, i, j = proof
                assert type(i) is int and type(j) is int and tuple(sorted((i, j))) in missing
                direction = [int(a == i) - int(a == j) for a in LABELS]
                assert BASE.density(edges, direction) == 0
                for k in LABELS:
                    if k in (i, j):
                        continue
                    base = [int(a == k) for a in LABELS]
                    plus = [a + b for a, b in zip(base, direction)]
                    minus = [a - b for a, b in zip(base, direction)]
                    assert BASE.density(edges, plus) + BASE.density(edges, minus) - 2 * BASE.density(edges, base) >= 0
            else:
                assert method == "ray" and len(proof) == 8
                direction = proof[1:]
                assert all(type(value) is int and value >= 0 for value in direction) and any(direction)
                maxima[max(direction)] += 1
                for minimum, value in enumerate(direction):
                    if not value:
                        continue
                    matrix = BASE.expanded_remainder(edges, direction, minimum)
                    if matrix not in matrices:
                        matrices[matrix] = BASE.copositive(matrix)
                    remainders += 1
            methods[method] += 1
        assert methods["merge"] == family["count"].get("merge", 0)
        assert methods["ray"] == family["count"]["certified"]
        assert remainders == family["count"]["remainder_count"]
        assert maxima[2] == family["count"].get("direction_with_two", 0)
        reviewed[kind] = {"all_stored_survivors_scanned_for_transfer_convexity": True,
                          "merge_count": merges, "nonmerge_count": survivor_ordinal - merges,
                          "sample_selection_exactly_reproduced": True, "sample_count": len(proofs),
                          "all_sample_templates_literal_checked_and_fully_maximal": True,
                          "all_sample_proofs_independently_checked": True, "method_count": dict(methods),
                          "ray_maximum_coordinate_count": dict(maxima), "remainder_count": remainders}
    return {"pilot_sha256": sha256(raw).hexdigest(), "producer_source_sha256": primary["source_sha256"],
            "family": reviewed, "sample_proof_count": sum(row["sample_count"] for row in reviewed.values()),
            "remainder_count": sum(row["remainder_count"] for row in reviewed.values()),
            "distinct_sample_matrix_count": len(matrices),
            "distinct_sample_matrix_method_count": dict(Counter(value[0] for value in matrices.values())),
            "singular_principal_face_count": sum(value[1] for value in matrices.values()),
            "nonsingular_principal_face_count": sum(value[2] for value in matrices.values()),
            "negative_principal_face_count": 0, "full_family_weight_bound_reviewed": False,
            "cpu_seconds": round(process_time() - started, 6)}


def review_manifest(result):
    path = HERE / "seven-label-four-missing-feasibility.json"
    raw = path.read_bytes()
    primary = json.loads(raw)
    independent = {row["family"]: row for row in result["catalog"]["family"]}
    catalog = primary["catalog"]
    assert catalog["all_graphs_classified"] and catalog["labeled_four_edge_graph_count"] == 5985
    assert catalog["missing_graph_class_count"] == len(independent) == 10
    assert {ALIAS.get(name, name) for name in catalog["family"]} == set(independent)
    for name, row in catalog["family"].items():
        canonical_name, signature = shape(set(map(tuple, row["missing_pair"])))
        assert canonical_name == ALIAS.get(name, name)
        reference = independent[canonical_name]
        assert row["missing_graph_orbit_size"] == reference["labeled_missing_graph_count"]
        assert row["automorphism_count"] == reference["automorphism_count"]
        assert row["orientation_class_count"] == reference["orientation_class_count"]
        assert row["signed_action_fixed_count_histogram"] == {str(k): v for k, v in reference["fixed_orientation_count_histogram"].items()}
        family = primary["family"][name]
        if name in result["class_review"]:
            reviewed = result["class_review"][name]
            assert family["sha256"] == reviewed["file_sha256"]
            class_path = HERE / family["file"]
            with class_path.open("rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as data:
                assert sha256(data).hexdigest() == family["sha256"] and len(data) == family["bytes"]
            for key, value in family["metadata"].items():
                assert reviewed["metadata"][key] == value
            assert (family["status"] == "complete producer classification") == reviewed["metadata"]["all_classes_examined"]
        else:
            assert family["status"] == "unexamined"
            assert family["orientation_class_total"] == reference["orientation_class_count"]
            assert not (HERE / f"seven-label-four-missing-{name}-class.json").exists()
    assert primary["pilot_sha256"] == result["pilot_review"]["pilot_sha256"]
    assert sha256((HERE / primary["pilot_file"]).read_bytes()).hexdigest() == primary["pilot_sha256"]
    assert sha256((HERE / "seven_label_four_missing.py").read_bytes()).hexdigest() == result["pilot_review"]["producer_source_sha256"]
    initial = primary["initial_attempt"]
    assert sha256((HERE / initial["source"]).read_bytes()).hexdigest() == initial["source_sha256"]
    assert initial["historical_peak_rss_bytes"] == max(row["metadata"]["max_rss_bytes"] for row in result["class_review"].values())
    assert initial["historical_peak_rss_bytes"] > initial["rss_cap_bytes"] and initial["peak_exceeded_cap"]
    assert initial["actual_end_to_end_cpu_seconds"] is None and initial["classification_not_resumed"]
    charge = sum(Fraction(str(value)) for value in (initial["conservative_cpu_charge_seconds"], primary["pilot_cpu_seconds"],
                                                   primary["catalog_recovery_and_manifest_cpu_seconds"]))
    assert charge == Fraction(str(primary["conservative_total_producer_cpu_charge_seconds"]))
    assert charge <= Fraction(str(primary["approved_producer_cpu_seconds"]))
    assert not primary["producer_classification_scope_complete"] and not primary["whole_family_continuous_bound_claimed"]
    assert all(sha256((HERE / name).read_bytes()).hexdigest() == digest for name, digest in primary["dependency_sha256"].items())
    assert sha256(HELPER.read_bytes()).hexdigest() == result["helper_sha256"]
    return {"manifest_sha256": sha256(raw).hexdigest(), "complete_catalog_exactly_matches": True,
            "all_source_and_data_hashes_rechecked": True, "partial_classification_scope_exactly_matches": True,
            "historical_memory_overrun_explicitly_preserved": True,
            "conservative_producer_cpu_charge_exactly_reconciles": True,
            "whole_family_weight_bound_claimed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("catalog", "sample", "pilot", "manifest", "all"), default="all")
    parser.add_argument("--cpu-limit", type=float, default=15)
    parser.add_argument("--output", type=Path, default=HERE / "seven-label-four-missing-review.json")
    args = parser.parse_args()
    started = process_time()
    if args.phase in ("sample", "pilot", "manifest"):
        result = json.loads(args.output.read_text())
        assert result["helper_sha256"] == sha256(HELPER.read_bytes()).hexdigest()
    else:
        result = {"scope": "Feasibility: exhaustive missing-graph/Burnside catalog, not a full template or arithmetic review",
                  "helper_sha256": sha256(HELPER.read_bytes()).hexdigest(), "catalog": catalog(started + args.cpu_limit), "run": []}
    deadline = started + min(args.cpu_limit, 15 - result.get("campaign_cpu_seconds", 0)) - 0.2
    if args.phase in ("sample", "all"):
        result.setdefault("class_review", {})
        for path in sorted(HERE.glob("seven-label-four-missing-*-class.json")):
            kind = path.name.removeprefix("seven-label-four-missing-").removesuffix("-class.json")
            if kind in result["class_review"]:
                continue
            review = review_class(path, result["catalog"], deadline)
            result["class_review"][kind] = review
            print(json.dumps({"family": kind, "streamed_record_count": review["streamed_record_count"],
                              "sample_count": review["sample_count"], "cpu_seconds": review["cpu_seconds"]}), flush=True)
    if args.phase in ("pilot", "all") and (HERE / "seven-label-four-missing-pilot.json").exists():
        result["arithmetic_fixture"] = BASE.arithmetic_fixture()
        result["pilot_review"] = review_pilot(result, deadline)
        print(json.dumps(result["pilot_review"], indent=2), flush=True)
    if args.phase in ("manifest", "all") and (HERE / "seven-label-four-missing-feasibility.json").exists():
        result["manifest_review"] = review_manifest(result)
        print(json.dumps(result["manifest_review"], indent=2), flush=True)
    result["review_source_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    elapsed = round(process_time() - started, 6)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["run"].append({"phase": args.phase, "cpu_seconds": elapsed,
                         "max_rss_bytes": rss if sys.platform == "darwin" else rss * 1024})
    result["campaign_cpu_seconds"] = round(sum(row["cpu_seconds"] for row in result["run"]), 6)
    result["max_rss_bytes"] = max(row["max_rss_bytes"] for row in result["run"])
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"campaign_cpu_seconds": result["campaign_cpu_seconds"], "max_rss_bytes": result["max_rss_bytes"]}), flush=True)


if __name__ == "__main__":
    main()
