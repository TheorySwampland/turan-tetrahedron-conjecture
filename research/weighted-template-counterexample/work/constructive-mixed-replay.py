"""Replay retained mixed-cycle certificates without importing the producer."""

from __future__ import annotations

import resource

resource.setrlimit(resource.RLIMIT_CPU, (1, 1))

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

from template import inspect


ROOT = Path(__file__).resolve().parent
INSERTED = {
    (0, 0, 6), (0, 3, 3), (3, 6, 6),
    (0, 1, 1), (3, 4, 4), (6, 7, 7),
    (0, 1, 6), (0, 3, 4), (3, 6, 7),
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def retained(value, path="root"):
    if isinstance(value, dict):
        if "certificate" in value:
            yield path, value
        for key, child in value.items():
            if key != "certificate":
                yield from retained(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from retained(child, f"{path}[{index}]")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "constructive-mixed-result.json")
    parser.add_argument("--output", type=Path, default=ROOT / "constructive-mixed-replay-result.json")
    args = parser.parse_args()
    started = time.monotonic()
    record = {
        "status": "running",
        "scope": "literal replay of retained certificates only; no producer import or grid rerun",
        "resource_plan": {"cpu_hard_seconds": 1, "worker_count": 1},
        "invocation": list(sys.argv),
        "certificate_checks": [],
    }
    try:
        payload = args.input.read_bytes()
        source = json.loads(payload)
        record["producer_result_sha256"] = hashlib.sha256(payload).hexdigest()
        record["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        receiver_hash = hashlib.sha256((ROOT / "template.py").read_bytes()).hexdigest()
        require(receiver_hash == source["receiver_sha256"], "receiver source changed after producer")
        producer_hash = hashlib.sha256((ROOT / "constructive-mixed.py").read_bytes()).hexdigest()
        require(producer_hash == source["source_sha256"], "producer source changed after invocation")
        record["receiver_sha256"] = receiver_hash
        record["producer_reported_status"] = source["status"]
        record["producer_reported_visited_states"] = source["visited_states"]
        record["producer_reported_positive_delta_states"] = source.get("positive_delta_state_count")
        for path, node in retained(source):
            certificate = node["certificate"]
            received = inspect(certificate)
            require(received["valid"], f"{path}: literal tetrahedron violation")
            require(received == node["inspection"], f"{path}: recorded inspection differs")
            weights = certificate["weights"]
            require(len(weights) == 9, f"{path}: wrong label count")
            totals = [sum(weights[i:i+3]) for i in (0, 3, 6)]
            require(totals[0] == totals[1] == totals[2], f"{path}: unbalanced macroclasses")
            require(INSERTED <= {tuple(e) for e in certificate["edges"]}, f"{path}: missing protected insertion")
            change = received["K"] - 15 * totals[0] ** 3
            require(change == node["formula"]["delta"], f"{path}: recorded delta differs")
            require(received["margin_9K_minus_5Q3"] == 9 * change, f"{path}: margin differs")
            record["certificate_checks"].append({
                "path": path, "weights": weights, "delta": change, "inspection": received,
            })
        require(record["certificate_checks"], "producer retained no full certificate")
        if source["status"] == "complete":
            require(source["visited_states"] == source["resource_plan"]["planned_states"] == 166375,
                    "complete producer counters disagree")
            require(len(record["certificate_checks"]) == 10, "unexpected retained certificate count")
            require(source["best_seen"]["weights"] == source["best"]["certificate"]["weights"],
                    "best_seen weights differ from retained best")
            require(source["best_seen"]["delta"] == source["best"]["formula"]["delta"],
                    "best_seen delta differs from retained best")
            require((source["positive_delta_state_count"] > 0) == (source["best_seen"]["delta"] > 0),
                    "best sign and positive-state counter disagree")
        record["retained_certificate_count"] = len(record["certificate_checks"])
        record["checked_four_label_multisets"] = sum(
            item["inspection"]["checked_four_label_multisets"] for item in record["certificate_checks"]
        )
        record["status"] = "pass"
    except BaseException as error:
        record["status"] = "failed"
        record["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        record["process_cpu_seconds_before_export"] = time.process_time()
        record["wall_seconds_before_export"] = time.monotonic() - started
        record["peak_rss_bytes"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        args.output.write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({key: record[key] for key in (
            "status", "process_cpu_seconds_before_export", "peak_rss_bytes",
        )}))


if __name__ == "__main__":
    main()
