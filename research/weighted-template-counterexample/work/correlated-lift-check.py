"""One fixed boundary diagnostic; archives exact source before model execution."""

import hashlib
import importlib.util
import itertools
import json
import math
from pathlib import Path
import resource
import shutil
import time

START_CPU = time.process_time()
START_WALL = time.monotonic()
HERE = Path(__file__).resolve().parent
STAMP = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
ARCHIVE = HERE / "correlated-lift-archive" / STAMP
ARCHIVE.mkdir(parents=True, exist_ok=False)
source_paths = [Path(__file__).resolve(), HERE / "correlated-lift-model.py"]
source_hashes = {}
for source in source_paths:
    target = ARCHIVE / source.name
    shutil.copyfile(source, target)
    source_hashes[source.name] = hashlib.sha256(target.read_bytes()).hexdigest()
resource.setrlimit(resource.RLIMIT_CPU, (1, 2))
spec = importlib.util.spec_from_file_location("correlated_lift_frozen", ARCHIVE / "correlated-lift-model.py")
model_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model_module)


def receive(weights, edges):
    """Literal receiver, independently counting multinomial multiplicities."""
    edge_set = {tuple(sorted(t)) for t in edges}
    assert len(edge_set) == len(edges)
    assert all(len(t) == 3 and len(set(t)) > 1 for t in edge_set)
    checked = 0
    for four in itertools.combinations_with_replacement(range(len(weights)), 4):
        faces = [four[:i] + four[i + 1:] for i in range(4)]
        assert not all(face in edge_set for face in faces), four
        checked += 1
    total = 0
    for triple in edge_set:
        multiplicities = [triple.count(v) for v in set(triple)]
        coefficient = math.factorial(3)
        for multiplicity in multiplicities:
            coefficient //= math.factorial(multiplicity)
        total += coefficient * math.prod(weights[v] for v in triple)
    denominator = sum(weights)
    return {"K": total, "Q": denominator, "margin": 9 * total - 5 * denominator ** 3,
            "support": sum(w > 0 for w in weights), "gcd": math.gcd(*weights),
            "four_multisets": checked}


models = [model_module.make_model(phase) for phase in (1, 2)]
records = []
for model in models:
    shift = model_module.shifts(model["phase"])
    for first, second in ((0, 1), (1, 2), (2, 0)):
        absent = next(r for r in range(3) if r not in (first, second))
        for split in itertools.product(range(3), repeat=3):
            base = [0] * 9
            for i in range(3):
                base[3 * first + i] = split[i]
            for j in range(3):
                base[3 * second + j] = 2 - split[(j + shift[first, second] + 1) % 3]
            assert sum(base) == 6
            base_k = model_module.numerator(model, base)
            assert 9 * base_k == 5 * 6 ** 3
            for new_color in range(3):
                vertex = 3 * absent + new_color
                one, two = base.copy(), base.copy()
                one[vertex], two[vertex] = 1, 2
                k1 = model_module.numerator(model, one)
                k2 = model_module.numerator(model, two)
                twice_linear = 4 * k1 - k2 - 3 * base_k
                twice_quadratic = k2 - 2 * k1 + base_k
                assert twice_linear % 2 == 0 and twice_quadratic % 2 == 0
                linear = twice_linear // 2
                quadratic = twice_quadratic // 2
                records.append({"phase": model["phase"], "face": [first, second],
                                "split": list(split), "weights": base, "new_vertex": vertex,
                                "K0": base_k, "K_linear": linear, "K_quadratic": quadratic,
                                "margin_linear": 9 * linear - 15 * 6 ** 2,
                                "margin_quadratic": 9 * quadratic - 15 * 6,
                                "margin_cubic": -5})

fixtures = []
fixture_weights = ([1] * 9, [4] + [1] * 8, [2] * 6 + [1, 0, 0])
for model in models:
    for weights in fixture_weights:
        edges = model_module.template(model, weights)
        check = receive(weights, edges)
        assert check["K"] == model_module.numerator(model, weights)
        fixtures.append({"phase": model["phase"], "weights": weights,
                         "edges": edges, "receiver": check})

flat = [r for r in records if r["margin_linear"] == 0]
result = {"status": "complete", "scope": "Two phases; three two-block faces; 27 balanced splits; three absent colors",
          "source_sha256": source_hashes, "archive": str(ARCHIVE.relative_to(HERE)),
          "direction_count": len(records), "positive_linear_count": sum(r["margin_linear"] > 0 for r in records),
          "flat_linear_count": len(flat), "max_margin_linear": max(r["margin_linear"] for r in records),
          "max_flat_margin_quadratic": max(r["margin_quadratic"] for r in flat),
          "derivative_histogram": {str(d): sum(r["margin_linear"] == d for r in records)
                                   for d in sorted({r["margin_linear"] for r in records})},
          "model": [{"phase": m["phase"], "available": m["available"], "conflicts": m["conflicts"]} for m in models],
          "direction": records, "fixture": fixtures,
          "process_cpu_seconds_before_export": time.process_time() - START_CPU,
          "wall_seconds_before_export": time.monotonic() - START_WALL,
          "peak_rss_bytes": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "mathematical_invocations": 1, "workers": 1, "cpu_limit_seconds": 1}
rendered = json.dumps(result, indent=2) + "\n"
(ARCHIVE / "result.json").write_text(rendered)
(HERE / "correlated-lift-result.json").write_text(rendered)
print(json.dumps({k: result[k] for k in ("status", "direction_count", "positive_linear_count",
                                      "flat_linear_count", "max_margin_linear", "max_flat_margin_quadratic",
                                      "derivative_histogram", "process_cpu_seconds_before_export", "peak_rss_bytes")}))
print(json.dumps([f["receiver"] for f in fixtures]))
