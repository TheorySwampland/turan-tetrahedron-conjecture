"""Audit selected pure notebook functions without executing its search or cells."""

import ast
import hashlib
import itertools
import json
from pathlib import Path
import platform
import sys


UNIT = Path(__file__).resolve().parents[1]
NOTEBOOK = UNIT / "input/source/hypergraph_turan_tetrahedron.ipynb"
EXPECTED_SHA256 = "a0ad9476a4a09ebb2d437aee9c315e57197411ebd8bff7ebabc00878ea27d28c"


def main():
    data = NOTEBOOK.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256
    notebook = json.loads(data)
    tree = ast.parse("".join(notebook["cells"][1]["source"]))
    selected = [
        node for node in tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name in {"get_hypergraph_from_list", "remove_k4s"}
    ]
    assert len(selected) == 2
    namespace = {}
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(NOTEBOOK), "exec"), namespace)
    decode = namespace["get_hypergraph_from_list"]
    repair = namespace["remove_k4s"]
    result = []
    for n in range(1, 5):
        positions = [
            edge for edge in itertools.combinations_with_replacement(range(n), 3)
            if len(set(edge)) > 1
        ]
        face_sets = [
            frozenset(quad[:i] + quad[i + 1:] for i in range(4))
            for quad in itertools.combinations_with_replacement(range(n), 4)
        ]
        length = len(positions)
        assert length == (n - 1) * n * (n + 4) // 6
        basis_edges = []
        for i in range(length):
            sequence = [0] * length
            sequence[i] = 1
            edges = decode(sequence, n)
            assert len(edges) == 1
            basis_edges.extend(edges)
        assert set(basis_edges) == set(positions)
        legal_input_count = 0
        maximum_removed_count = 0
        for bits in range(1 << length):
            sequence = [(bits >> i) & 1 for i in range(length)]
            raw = decode(sequence, n)
            saved = raw.copy()
            repaired = repair(raw, n)
            raw_edges = set(raw)
            repaired_edges = set(repaired)
            assert raw == saved, "source repair mutated its argument"
            assert repaired_edges <= raw_edges
            assert not any(faces <= repaired_edges for faces in face_sets)
            assert repair(repaired, n) == repaired
            legal_input = not any(faces <= raw_edges for faces in face_sets)
            if legal_input:
                legal_input_count += 1
                assert repaired == raw
            maximum_removed_count = max(maximum_removed_count, len(raw) - len(repaired))
        result.append({
            "label_count": n,
            "edge_position_count": length,
            "four_multiset_count": len(face_sets),
            "raw_template_count": 1 << length,
            "legal_input_count": legal_input_count,
            "maximum_removed_count": maximum_removed_count,
        })
    print(json.dumps({
        "notebook_sha256": digest,
        "python": sys.version,
        "platform": platform.platform(),
        "scope": "all binary templates on one through four labels; selected pure source functions only",
        "checks": ["decoder bijection", "input preservation", "deletion only", "full multiset legality", "idempotence", "legal input fixed point"],
        "result": result,
    }, indent=2))


if __name__ == "__main__":
    main()
