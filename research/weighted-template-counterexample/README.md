# Weighted-template counterexample exploration

## Status

Active exploration of a strict counterexample to the ordinary tetrahedron Turán-density conjecture. The [entry](ENTRY.md) defines the task and the [statement](input/statement.md) gives the exact certificate criterion. No counterexample has been established.

## Current campaign

The first campaign develops an exact reception checker, audits the supplied notebook and relevant primary literature, derives structural restrictions, and runs bounded exhaustive and heuristic searches. Computation uses standard-library Python through `uv`, one worker per search, with at most two search workers concurrently. Each heuristic invocation has a 180-second limit and the initial heuristic allocation is five CPU-minutes; exact enumeration is separately bounded to 120 seconds per invocation. These are local campaign limits, not the nonbinding resource scenario archived in `input/atlas/`.

## Artifact

* [Exact template foundation](work/foundation.md): complete legality criterion and ordinary blow-up proof.
* [Reception checker](work/template.py): direct multiset validation and exact rational score.
* [Semantic verification](work/check_template.py): independent reduced constraints, explicit blow-ups and adversarial cases.
* [Three-class equality baseline](output/turan-three-class.json): a legal template of limiting density exactly \(5/9\).

## Reproduction

Run from this unit directory. No third-party Python package is needed. The temporary cache variables avoid writing to protected user caches.

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/check_template.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/template.py output/turan-three-class.json --scale 10
```

For a proposed counterexample, add `--require-counterexample` to the checker command. Equality fails that strict mode. New findings and remaining gaps will be recorded as the campaign completes.
