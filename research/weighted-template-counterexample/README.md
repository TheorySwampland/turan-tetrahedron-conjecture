# Weighted-template counterexample exploration

## Status

The first bounded exploration campaign is complete; the counterexample goal remains unresolved. The best verified limiting density is exactly \(5/9\). Read the [result and continuation direction](output/report.md), with [independent review](work/review.md). The [entry](ENTRY.md) defines the task and the [statement](input/statement.md) gives the exact certificate criterion.

## Established scope

* Arbitrary real weights on at most four positive-weight labels cannot exceed \(5/9\).
* Complete pair orientations cannot exceed \(5/9\), at any support size.
* Uniform templates through six labels, and rational templates with total integer denominator at most six, cannot exceed \(5/9\).
* Every single-edge insertion at the balanced 30-label split construction loses density under an optimal deletion repair that retains the inserted edge.
* The 612 seeded weighted searches found no strict improvement. This search result is not an exclusion theorem.

A counterexample therefore needs at least five positive-weight labels and a pair carrying neither repeated-edge orientation. The complete objective remains the strict integer test \(9K>5Q^3\) on a fully legal template.

## Artifact

* [Exact template foundation](work/foundation.md): complete legality criterion and ordinary blow-up proof.
* [Reception checker](work/template.py): direct multiset validation and exact rational score.
* [Semantic verification](work/check_template.py): independent reduced constraints, explicit blow-ups and adversarial cases.
* [Three-class equality baseline](output/turan-three-class.json): a legal template of limiting density exactly \(5/9\).
* [Structural reduction](work/structure.md): support-three proof, full weighted-tournament theorem and exact covering reformulation.
* [Four-label theorem](work/four-label-bound.md): exhaustive class reduction and exact polynomial certificates for arbitrary real weights.
* [Uniform enumeration](work/enumeration.md): all templates through six labels, analytic upper bounds and denominator corollary.
* [Baseline neighborhood](work/baseline-neighborhood.md): complete 4930-edge and 870-transfer record with optimal-repair proof.
* [Weighted search](work/search.md): seeds, exact data, limitations and reproduction.
* [Source audit](work/source-audit.md): notebook semantics and versioned primary literature.

## Reproduction

Run from this unit directory. No third-party Python package is needed. The temporary cache variables avoid writing to protected user caches.

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/check_template.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/template.py output/turan-three-class.json --scale 10
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/four-label-certificate.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/search.py --self-check
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/review_check.py
```

For a proposed counterexample, add `--require-counterexample` to the checker command. Equality fails that strict mode. Each linked experiment note includes its full reproduction command; full six-label enumeration takes about a minute on the recorded host.

## Campaign boundary

Computation used standard-library Python through `uv`, one worker per search, with at most two substantial search workers concurrently. Heuristic invocations were limited to 180 seconds, with an initial five-CPU-minute allocation; exact enumeration was bounded to 120 seconds per invocation. The recorded weighted suite used about 68 CPU seconds, and about two CPU minutes including pilot and replay; six-label enumeration used about 68 seconds. No larger enumeration or paid compute was launched. The declared finite experiments and structural certificate checks are complete. These local limits and experiments do not instantiate the nonbinding resource scenario archived in `input/atlas/`.
