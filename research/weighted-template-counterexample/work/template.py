"""Exact, dependency-free reception checker for weighted tetrahedron templates.

This module deliberately checks every four-label multiset directly. Search code
may use reduced constraints, but reception does not depend on that reduction.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path


def unpack(template: dict) -> tuple[tuple[int, ...], frozenset[tuple[int, int, int]]]:
    """Reject malformed certificates; labels are zero-based and triples sorted."""
    if not isinstance(template, dict):
        raise ValueError("template must be an object")
    weights = template.get("weights")
    if not isinstance(weights, list) or not weights:
        raise ValueError("weights must be a nonempty list")
    if any(type(z) is not int or z < 0 for z in weights) or sum(weights) <= 0:
        raise ValueError("weights must be nonnegative integers with positive sum")
    raw_edges = template.get("edges")
    if not isinstance(raw_edges, list):
        raise ValueError("edges must be a list")
    edges = set()
    for raw in raw_edges:
        if not isinstance(raw, list) or len(raw) != 3:
            raise ValueError("each edge must be a list of three labels")
        if any(type(v) is not int or not 0 <= v < len(weights) for v in raw):
            raise ValueError("edge label outside the integer label range")
        if raw != sorted(raw) or raw[0] == raw[2]:
            raise ValueError("edges must be sorted and aaa is forbidden")
        edge = tuple(raw)
        if edge in edges:
            raise ValueError("duplicate edge")
        edges.add(edge)
    return tuple(weights), frozenset(edges)


def validate(template: dict) -> dict:
    weights, edges = unpack(template)
    checked = 0
    violations = []
    for labels in combinations_with_replacement(range(len(weights)), 4):
        checked += 1
        if all(labels[:i] + labels[i + 1 :] in edges for i in range(4)):
            violations.append(list(labels))
    return {
        "valid": not violations,
        "checked_four_label_multisets": checked,
        "violation_count": len(violations),
        "first_violation": violations[0] if violations else None,
    }


def score(template: dict) -> dict:
    weights, edges = unpack(template)
    numerator = 0
    correction = 0
    for a, b, c in edges:
        if a < b < c:
            numerator += 6 * weights[a] * weights[b] * weights[c]
        else:
            repeated, other = (a, c) if a == b else (b, a)
            numerator += 3 * weights[repeated] ** 2 * weights[other]
            correction += weights[repeated] * weights[other]
    denominator = sum(weights)
    density = Fraction(numerator, denominator**3)
    return {
        "Q": denominator,
        "K": numerator,
        "density": str(density),
        "margin_9K_minus_5Q3": 9 * numerator - 5 * denominator**3,
        "double_edge_correction_L": correction,
    }


def blowup_count(template: dict, scale: int) -> dict:
    """Count actual edges using binomial coefficients, independently of K."""
    weights, edges = unpack(template)
    if type(scale) is not int or scale < 1:
        raise ValueError("scale must be a positive integer")
    size = [scale * z for z in weights]
    count = 0
    for a, b, c in edges:
        if a < b < c:
            count += size[a] * size[b] * size[c]
        else:
            repeated, other = (a, c) if a == b else (b, a)
            count += comb(size[repeated], 2) * size[other]
    n = sum(size)
    return {
        "scale": scale,
        "vertex_count": n,
        "edge_count": count,
        "finite_density": str(Fraction(count, comb(n, 3))) if n >= 3 else None,
    }


def inspect(template: dict) -> dict:
    result = {**validate(template), **score(template)}
    result["counterexample"] = result["valid"] and result["margin_9K_minus_5Q3"] > 0
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--scale", type=int)
    parser.add_argument("--require-counterexample", action="store_true")
    args = parser.parse_args()
    try:
        template = json.loads(args.certificate.read_text())
        result = inspect(template)
        if args.scale is not None:
            result["blowup"] = blowup_count(template, args.scale)
    except (ValueError, OSError) as error:
        parser.exit(2, f"invalid certificate: {error}\n")
    print(json.dumps(result, indent=2))
    if not result["valid"] or (args.require_counterexample and not result["counterexample"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
