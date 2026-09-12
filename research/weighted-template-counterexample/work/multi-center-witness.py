#!/usr/bin/env python3
"""Check the analytic seven-label near-equality family without running a search."""

import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import resource
import sys
from time import process_time

import template


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    producer = Path(__file__).with_name("multi-center-check.py")
    spec = importlib.util.spec_from_file_location("multi_center_producer", producer)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    report = {"status": "running", "purpose": "analytic positive witness; no search",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "producer_sha256": sha256(producer.read_bytes()).hexdigest(),
              "examples": []}
    try:
        _, macro, inserted = module.PATTERNS[2]
        for s in (3, 4, 40):
            weights = [1, 1, s - 2, 1, s - 1, 1, s - 1]
            edges, repair = module.star_repair(module.baseline(macro), inserted, weights)
            checked = template.inspect(module.certificate(edges, weights))
            assert checked["valid"] and checked["K"] == 15 * s ** 3 - 6
            assert repair["delta_K"] == -6
            report["examples"].append({"s": s, "certificate": module.certificate(edges, weights),
                                       "inspection": checked, "repair": repair})
        report["status"] = "complete"
    except BaseException as error:
        report["status"] = "failed"
        report["error"] = repr(error)
        raise
    finally:
        report["total_process_cpu_seconds"] = process_time()
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        report["peak_rss_bytes"] = peak if sys.platform == "darwin" else 1024 * peak
        args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({k: report[k] for k in
                          ("status", "total_process_cpu_seconds", "peak_rss_bytes")}))


if __name__ == "__main__":
    main()
