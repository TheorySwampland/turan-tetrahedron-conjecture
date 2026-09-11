# Weighted-template counterexample exploration

## Status

The counterexample goal remains unresolved. The best verified limiting density is exactly \(5/9\). Read the [latest continuation report](output/continuation-report.md); the [first campaign report](output/report.md) is preserved as a historical record. The [entry](ENTRY.md) defines the task and the [statement](input/statement.md) gives the exact certificate criterion.

## Established scope

* Arbitrary real weights on at most five positive-weight labels cannot exceed \(5/9\). All 254 maximal classes and their exact certificates have independent review.
* Templates with at most one missing pair among positive-weight labels cannot exceed \(5/9\), at any support size. The complete-orientation case has a self-contained proof; the one-pair extension invokes Razborov's theorem.
* Uniform templates through nine labels, and rational templates with primitive integer denominator at most nine, cannot exceed \(5/9\), using locally checked certificates and counting arguments.
* The published ordinary ten-vertex bound extends the primitive-denominator exclusion through ten, by a separate elementary degree-counting argument.
* Exact deletion formulas and part-moment bounds exclude further subclasses with a missing matching and describe the case of two adjacent missing pairs.
* Every single-edge insertion at the balanced 30-label split construction loses density under an optimal deletion repair that retains the inserted edge.
* Every individual source-pair change at a balanced outregular tripartite Fon-der-Flaass seed strictly lowers the density at fixed positive weights.
* The original 612 weighted restarts, 108 oriented-graph runs, and 11,486,442 matching-remainder evaluations found no strict improvement. These heuristic results are not exclusion theorems.

A counterexample therefore needs at least six positive-weight labels, at least two pairs carrying neither repeated-edge orientation, and primitive denominator at least eleven. The complete objective remains the strict integer test \(9K>5Q^3\) on a fully legal template.

## Artifact

* [Exact template foundation](work/foundation.md): complete legality criterion and ordinary blow-up proof.
* [Reception checker](work/template.py): direct multiset validation and exact rational score.
* [Semantic verification](work/check_template.py): independent reduced constraints, explicit blow-ups and adversarial cases.
* [Three-class equality baseline](output/turan-three-class.json): a legal template of limiting density exactly \(5/9\).
* [Structural reduction](work/structure.md): support-three proof, full weighted-tournament theorem and exact covering reformulation.
* [Four-label theorem](work/four-label-bound.md): exhaustive class reduction and exact polynomial certificates for arbitrary real weights.
* [Five-label classification](work/five-label-classification.md): exhaustive maximal classes and the complete positive-weight grid through denominator 30.
* [Five-label theorem](work/five-label-bound.md), with [independent review](work/five-label-review.md): exact quadratic certificates for arbitrary real weights.
* [Uniform enumeration](work/enumeration.md): all templates through six labels, analytic upper bounds and denominator corollary.
* [Exact solver](work/exact-solver.md), with [independent review](work/exact-solver-review.md): certified uniform optima through nine, five selected nonuniform optima, retained proofs and explicit timeout records.
* [Finite-bound transfer](work/finite-bound-transfer.md): literature-dependent exclusion at denominator ten and the remaining integer relaxation through twenty.
* [Missing-pair reduction](work/missing-pair.md): one-pair exclusion, two exact covering formulas and part-moment bounds.
* [Matching remainder](work/matching_survivor.md): screened positive-weight searches and exact score-variance decomposition.
* [Oriented-graph route](work/fdf-search.md): Fon-der-Flaass translation, local obstruction and search record.
* [Baseline neighborhood](work/baseline-neighborhood.md): complete 4930-edge and 870-transfer record with optimal-repair proof.
* [Weighted search](work/search.md): seeds, exact data, limitations and reproduction.
* [Source audit](work/source-audit.md): notebook semantics and versioned primary literature.

## Reproduction

Run from this unit directory. The Python programs need no third-party Python package. SAT generation and proof replay additionally require the versioned native tools recorded in the exact-solver note. The temporary cache variables avoid writing to protected user caches.

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/check_template.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/template.py output/turan-three-class.json --scale 10
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/four-label-certificate.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/five_label_review.py
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/search.py --self-check
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/review_check.py
```

For a proposed counterexample, add `--require-counterexample` to the checker command. Equality fails that strict mode. Each linked experiment note includes its full reproduction command; full six-label enumeration takes about a minute on the recorded host.

## Campaign boundary

The [first report](output/report.md) records its campaign's limits. The continuation kept native SAT solves at 120 wall seconds or less; solver work and its own proof checks used 533.88 CPU seconds, excluding independent audit and Python overhead. The full five-label grid used 16.32 CPU seconds, the 108 oriented-graph runs used 57.54, and the three sequential matching-remainder runs used 138.64. All current searches are terminal. The linked notes record additional classification, pilot and review costs. These local limits do not instantiate the nonbinding resource scenario archived in `input/atlas/`.
