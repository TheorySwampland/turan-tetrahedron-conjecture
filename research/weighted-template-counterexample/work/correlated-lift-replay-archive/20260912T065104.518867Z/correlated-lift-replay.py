#!/usr/bin/env python3
"""Replay only six literal fixtures; never import or rebuild the producer model."""

from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import combinations_with_replacement
from math import factorial, gcd, prod
from pathlib import Path
import json
import resource
import time


def main():
    cpu_start = time.process_time()
    wall_start = time.perf_counter()
    resource.setrlimit(resource.RLIMIT_CPU, (1, 1))
    source_path = Path(__file__).resolve()
    work = source_path.parent
    source_bytes = source_path.read_bytes()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    archive = work / "correlated-lift-replay-archive" / stamp
    archive.mkdir(parents=True, exist_ok=False)
    (archive / source_path.name).write_bytes(source_bytes)
    input_path = work / "correlated-lift-result.json"
    input_bytes = input_path.read_bytes()
    (archive / input_path.name).write_bytes(input_bytes)
    source_hash = sha256(source_bytes).hexdigest()
    input_hash = sha256(input_bytes).hexdigest()
    manifest = {
        "source_sha256": source_hash,
        "input_sha256": input_hash,
        "archived_before_fixture_calculation": True,
    }
    (archive / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )

    # From this point onward, consume only the serialized fixture objects.
    fixtures = json.loads(input_bytes)["fixture"]
    if len(fixtures) != 6:
        raise ValueError("Expected exactly six literal fixtures")
    replay = []
    for index, fixture in enumerate(fixtures):
        weights = fixture["weights"]
        if len(weights) != 9 or any(type(w) is not int or w < 0 for w in weights):
            raise ValueError("Each fixture must have nine nonnegative integer weights")
        denominator = sum(weights)
        if denominator == 0:
            raise ValueError("Weights must have positive total mass")
        literal_edges = fixture["edges"]
        edges = set()
        for raw_edge in literal_edges:
            if (
                len(raw_edge) != 3
                or any(type(v) is not int or not 0 <= v < 9 for v in raw_edge)
                or raw_edge != sorted(raw_edge)
                or len(set(raw_edge)) == 1
            ):
                raise ValueError("Malformed or forbidden literal template edge")
            edge = tuple(raw_edge)
            if edge in edges:
                raise ValueError("Duplicate literal edge")
            edges.add(edge)

        four_count = 0
        shape_count = Counter()
        violation = []
        for labels in combinations_with_replacement(range(9), 4):
            four_count += 1
            shape = "".join(map(str, sorted(Counter(labels).values(), reverse=True)))
            shape_count[shape] += 1
            faces = [labels[:omitted] + labels[omitted + 1:] for omitted in range(4)]
            if all(face in edges for face in faces):
                violation.append(list(labels))

        numerator = 0
        edge_shape_count = Counter()
        for edge in edges:
            multiplicity = Counter(edge)
            coefficient = factorial(3) // prod(factorial(v) for v in multiplicity.values())
            numerator += coefficient * prod(weights[v] for v in edge)
            edge_shape_count["distinct" if len(multiplicity) == 3 else "repeated"] += 1
        weight_gcd = 0
        for weight in weights:
            weight_gcd = gcd(weight_gcd, weight)
        computed = {
            "K": numerator,
            "Q": denominator,
            "margin": 9 * numerator - 5 * denominator ** 3,
            "support": sum(weight > 0 for weight in weights),
            "gcd": weight_gcd,
            "four_multisets": four_count,
        }
        mismatch = {
            key: {"literal_claim": fixture["receiver"].get(key), "recomputed": value}
            for key, value in computed.items()
            if fixture["receiver"].get(key) != value
        }
        literal_hash = sha256(json.dumps(
            {"edges": literal_edges, "weights": weights},
            sort_keys=True, separators=(",", ":"),
        ).encode("utf-8")).hexdigest()
        replay.append({
            "index": index,
            "phase": fixture["phase"],
            "weights": weights,
            "literal_fixture_sha256": literal_hash,
            "edge_count": len(edges),
            "edge_shape_count": dict(sorted(edge_shape_count.items())),
            "four_multiset_shape_count": dict(sorted(shape_count.items())),
            "tetrahedron_count": len(violation),
            "tetrahedron": violation,
            "computed": computed,
            "density": str(Fraction(numerator, denominator ** 3)),
            "claim_mismatch": mismatch,
            "verified": not violation and not mismatch,
        })

    result = {
        "status": "verified" if all(item["verified"] for item in replay) else "failed",
        "scope": "Six literal fixture edge lists and weights; no direction replay or model import",
        "source_sha256": source_hash,
        "input_sha256": input_hash,
        "archive": str(archive.relative_to(work)),
        "fixture_count": len(replay),
        "four_multiset_count": sum(item["computed"]["four_multisets"] for item in replay),
        "tetrahedron_count": sum(item["tetrahedron_count"] for item in replay),
        "claim_mismatch_count": sum(len(item["claim_mismatch"]) for item in replay),
        "fixture": replay,
        "process_cpu_seconds_before_export": time.process_time() - cpu_start,
        "wall_seconds_before_export": time.perf_counter() - wall_start,
        "mathematical_invocations": 1,
        "workers": 1,
        "cpu_limit_seconds": 1,
    }
    result_bytes = (json.dumps(result, indent=2) + "\n").encode("utf-8")
    (work / "correlated-lift-replay-result.json").write_bytes(result_bytes)
    (archive / "correlated-lift-replay-result.json").write_bytes(result_bytes)
    print(json.dumps({key: value for key, value in result.items() if key != "fixture"}, indent=2))
    print(json.dumps([item["computed"] for item in replay]))
    if result["status"] != "verified":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
