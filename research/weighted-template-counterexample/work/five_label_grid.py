"""Exact positive-weight grid search over all five-label maximal classes.

All compositions, including permutations, are visited. Consequently one
representative per edge-isomorphism class suffices for the complete grid.
"""

import argparse
from itertools import combinations_with_replacement
import json
from math import comb
from pathlib import Path
import platform
from time import process_time

from template import inspect


HERE = Path(__file__).resolve().parent


def run(max_q):
    started = process_time()
    classification = json.loads((HERE / "five-label-class.json").read_text())
    representatives = classification["representative"]
    assert classification["m"] == 5 and len(representatives) == 254
    positions = [e for e in combinations_with_replacement(range(5), 3) if e[0] != e[2]]
    rows = [tuple(i for i in range(30) if item["mask"] >> i & 1) for item in representatives]
    coefficients = [3 if a == b or b == c else 6 for a, b, c in positions]
    result = []
    total = 0
    for q in range(5, max_q + 1):
        best_k, best_index, best_weights = -1, None, None
        compositions = 0
        for a in range(1, q - 3):
            for b in range(1, q - a - 2):
                for c in range(1, q - a - b - 1):
                    for d in range(1, q - a - b - c):
                        z = (a, b, c, d, q - a - b - c - d)
                        assert z[-1] > 0
                        costs = [coefficient * z[i] * z[j] * z[k]
                                 for coefficient, (i, j, k) in zip(coefficients, positions)]
                        for index, selected in enumerate(rows):
                            k = sum(costs[j] for j in selected)
                            if k > best_k:
                                best_k, best_index, best_weights = k, index, z
                        compositions += 1
        assert compositions == comb(q - 1, 4)
        total += compositions * len(rows)
        witness = {"name": f"five-label-positive-grid-Q{q}", "weights": list(best_weights),
                   "edges": representatives[best_index]["edges"]}
        received = inspect(witness)
        assert received["valid"] and received["K"] == best_k
        row = {"Q": q, "positive_weight_composition_count": compositions,
               "representative_weight_pair_count": compositions * len(rows),
               "best_class_mask": representatives[best_index]["mask"],
               "reception": received, "witness": witness}
        result.append(row)
        print(json.dumps({"Q": q, "K": best_k, "margin": received["margin_9K_minus_5Q3"],
                          "compositions": compositions}), flush=True)
        if received["counterexample"]:
            break
    return {
        "scope": "all legal five-label templates at all positive integer weights with 5 <= Q <= completed_max_Q",
        "requested_max_Q": max_q,
        "completed_max_Q": result[-1]["Q"],
        "all_requested_weights_complete": result[-1]["Q"] == max_q,
        "representative_weight_pair_count": total,
        "python_version": platform.python_version(),
        "cpu_seconds": round(process_time() - started, 6),
        "result": result,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-q", type=int, default=30)
    parser.add_argument("--output", type=Path, default=HERE / "five-label-grid.json")
    args = parser.parse_args()
    if args.max_q < 5:
        parser.error("max-q must be at least five")
    result = run(args.max_q)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "result"}))


if __name__ == "__main__":
    main()
