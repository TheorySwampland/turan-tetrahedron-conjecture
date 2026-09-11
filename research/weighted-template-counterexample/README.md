# Weighted-template counterexample exploration

## Status

The counterexample goal remains unresolved. The best verified limiting density is exactly \(5/9\). Read the [latest designated-arc report](output/arc-report.md); the [marked-tournament](output/marked-report.md), [flow and optimal-stability](output/flow-report.md), [seven-label and tail-moment](output/three-missing-report.md), [recursive-base](output/recursive-report.md), [six-label](output/six-label-report.md), [overlap](output/overlap-report.md), [extension](output/extension-report.md), [refinement](output/refinement-report.md), [previous continuation](output/continuation-report.md), and [first campaign](output/report.md) are preserved as historical records. The [entry](ENTRY.md) defines the task and the [statement](input/statement.md) gives the exact certificate criterion.

## Established scope

* Arbitrary real weights on at most six positive-weight labels cannot exceed \(5/9\). The proof combines the independently reviewed five-label boundary, all missing-pair layers on six labels, and a complete maximality reduction for the sparsest orientations.
* Every seven-label template with at most three missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights. The new nonmatching three-pair classification covers 436,648 classes, all independently checked with complete continuous certificates or explicit legal additions to the earlier two-pair layer.
* Every template whose missing pairs form a matching has density at most \(5/9\), for arbitrary real weights and support size. The proof is self-contained and characterizes equality, which has at most six positive labels.
* Uniform templates through nine labels, and rational templates with primitive integer denominator at most nine, cannot exceed \(5/9\), using locally checked certificates and counting arguments.
* The published ordinary ten-vertex bound extends the primitive-denominator exclusion through ten, by a separate elementary degree-counting argument. A further independently replayed SAT certificate tightens the uniform ten-label bound to \(K\le552\), with cyclic lower bound \(549\).
* A new independently replayed orientation SAT certificate, combined with the published ordinary eleven-vertex bound, extends the primitive-denominator exclusion through eleven.
* For exactly two adjacent missing pairs at arbitrary support, the density bound holds whenever all positive tail labels have the same incidence pattern toward the three core labels. The proof covers all eight patterns and bounds the original assembled relaxation itself.
* With exactly two positive tail types in that adjacent-pair class, fourteen of the twenty-eight type pairs are excluded at arbitrary support. The latest exclusion closes \(110/111\) by collapsing two core labels to a source in a complete tournament. The preceding marked theorem closes \(000/111\). Conditional repair and weight-transfer screens restrict several remaining pairs.
* Any counterexample in \(010/101\) would yield one of strictly higher density in \(001/110\) by reversing the core arc after the remaining private repair. This reduces an independent search branch without proving either entire pair empty. A realized fixed-tail example shows why changing only the core weights cannot always move the maximum to a core boundary.
* The designated-arc inverse split cannot exceed \(5/9\) whenever its normalized tournament weights are within \(\ell_1\) distance \(1/30\) of equal weights on a directed three-cycle. This local theorem allows arbitrary finite support and every orientation outside the cycle. Five of the six concentrated best points from the designated-arc search lie in this proven region.
* Every complete weighted tournament with energy \(S=\sum_iw_i^3+3\sum_iw_id_i^2\), total mass \(N\), and a marked vertex of weight \(s\) and outgoing score \(d\) satisfies \(S\ge4N^3/9+5(s-d)_+^3/9\). The coefficient \(5/9\) is optimal. A separate joint moment-and-score-variance inequality supplies the key estimate and an additional valid internal term for all tail-type partitions.
* Two groups have a complete finite-real criterion for their masses, second moments, and one directed cross flow. A rational three-group example shows that checking the criterion separately on every pair does not guarantee a common realization.
* For multiple tail types, an exact deletion formula and score inequalities give partial exclusions. The energy bound applies to every partition of tail types and is strengthened by a sharp third-moment theorem, the optimal tournament stability coefficient \(5/4\), and an exact tournament-energy frontier for normalized second moment at least \(3/5\). The universal adjacent-pair density bound remains open.
* Every base with at most six labels and designated sinks obeys \(F+(5/9)\sum_{i\in I}w_i^3\le5/9\). This excludes arbitrary finite hierarchies built from such bases by filling only sink classes with terminal constructions of density at most \(5/9\).
* Every single-edge insertion at the balanced 30-label split construction loses density under an optimal deletion repair that retains the inserted edge.
* Every individual source-pair change at a balanced outregular tripartite Fon-der-Flaass seed strictly lowers the density at fixed positive weights.
* The original 612 weighted restarts, 108 oriented-graph runs, and 11,486,442 matching-remainder evaluations found no strict improvement. These heuristic results are not exclusion theorems.
* A further 72 adjacent-pair restarts on seven through twelve positive labels found no strict improvement; all saved templates passed independent exact-score and full multiset checks.
* A variable missing-graph search completed 48 restarts on seven through ten positive labels. All 96 saved candidates passed independent checks; none improved on \(5/9\).
* A recursive search completed 72 restarts with six through nine base labels and one through three designated sinks. All saved bases and their finite expansions passed independent checks; none gave a positive augmented gap.
* Partition-bound searches visited all 247 incidence supports with two through eight positive tail types. All 90 retained rational points have negative exact upper-bound margins; four have independently verified finite realizations. These probes do not exhaust the continuous masses, moments, or flows.
* A designated-arc tournament search completed 384 restarts on seven through twelve positive labels at integer total 720. All twelve retained inverse-split templates passed exact density and full multiset checks; none exceeded \(5/9\). These are bounded heuristic probes of the four-type collapse family.

A counterexample template therefore needs at least seven positive-weight labels and two missing pairs sharing a label. On exactly seven positive labels, it needs at least four missing pairs. If it has exactly two adjacent missing pairs, its positive tail must use at least two incidence types; with exactly two types, fourteen type pairs remain unexcluded, and a counterexample in \(010/101\) would transfer to \(001/110\). If its weights are rational, its primitive denominator must be at least twelve. The complete objective remains the strict integer test \(9K>5Q^3\) on a fully legal rational template, or another complete counterexample meeting the entry's objective.

## Artifact

* [Exact template foundation](work/foundation.md): complete legality criterion and ordinary blow-up proof.
* [Reception checker](work/template.py): direct multiset validation and exact rational score.
* [Semantic verification](work/check_template.py): independent reduced constraints, explicit blow-ups and adversarial cases.
* [Three-class equality baseline](output/turan-three-class.json): a legal template of limiting density exactly \(5/9\).
* [Structural reduction](work/structure.md): support-three proof, full weighted-tournament theorem and exact covering reformulation.
* [Weighted matching theorem](work/matching-theorem.md), with [independent review](work/matching-cycle-review.md): the full arbitrary-support exclusion and equality criterion.
* [Four-label theorem](work/four-label-bound.md): exhaustive class reduction and exact polynomial certificates for arbitrary real weights.
* [Five-label classification](work/five-label-classification.md): exhaustive maximal classes and the complete positive-weight grid through denominator 30.
* [Five-label theorem](work/five-label-bound.md), with [independent review](work/five-label-review.md): exact quadratic certificates for arbitrary real weights.
* [Six-label sparse theorem](work/six-label-sparse.md), with [independent review](work/six-label-sparse-review.md): complete exclusions for two adjacent missing pairs, two disjoint missing pairs, and a perfect matching.
* [Six-label three-missing theorem](work/six-label-three-missing.md), with [independent review](work/six-label-three-missing-review.md): all four remaining three-edge missing graphs, covering 12,618 classes.
* [Six-label four-missing theorem](work/six-label-four-missing.md), with [independent review](work/six-label-four-missing-review.md): all nine four-edge missing graphs, covering 51,757 classes.
* [Six-label five-missing theorem](work/six-label-five-missing.md), with [independent review](work/six-label-five-missing-review.md): 145,978 classes, including 132,749 reductions by legal repeated-edge addition.
* [Complete six-label theorem](work/six-label-complete.md), with [independent review](work/six-label-complete-review.md): all remaining missing-pair counts, closing arbitrary real weights on at most six positive labels.
* [Seven-label adjacent-pair theorem](work/seven-label-adjacent.md), with [independent review](work/seven-label-adjacent-review.md): 31,340 classes, extending the at-most-two-missing-pair exclusion through seven labels.
* [Seven-label three-missing-pair theorem](work/seven-label-three-missing.md), with [independent review](work/seven-label-three-missing-review.md): 436,648 classes and 1,154,954 reconstructed quadratic remainders, extending the exclusion through three missing pairs.
* [Seven-label four-missing-pair feasibility](work/seven-label-four-missing-feasibility.md), with [independent review](work/seven-label-four-missing-review.md): complete ten-shape catalog, two producer class families, and 256 audited certificate samples; the full layer remains open and the initial export failure is preserved.
* [Sink-substitution theorem](work/sink-template.md), with [independent review](work/sink-template-review.md): all 658 marked classes on at most five base labels and their arbitrary finite sink hierarchies.
* [Six-label sink theorem](work/sink-six.md), with [independent review](work/sink-six-review.md): all 90,078 marked classes on six base labels, extending the recursive hierarchy exclusion.
* [Uniform enumeration](work/enumeration.md): all templates through six labels, analytic upper bounds and denominator corollary.
* [Exact solver](work/exact-solver.md), with [independent review](work/exact-solver-review.md): certified uniform optima through nine, five selected nonuniform optima, retained proofs and explicit timeout records.
* [Finite-bound transfer](work/finite-bound-transfer.md): literature-dependent exclusion at denominator ten and the remaining integer relaxation through twenty.
* [Ten-label refinement](work/ten-label-near-threshold.md), with [independent review](work/ten-label-near-threshold/review.md): the uniform bound improves to \(K\le552\).
* [Eleven-label certificate](work/eleven-label-sat.md), with [independent review](work/eleven-label-review.md): the complete strict-counterexample branch is UNSAT.
* [Eleven-label missing graph](work/eleven-label-structure.md): an independently reviewed classification into twelve shapes and 64 exceptional-label orbits.
* [Next finite branch](work/next-finite-branch.md): exact degree and additional-deletion profiles for further finite bounds.
* [Eleven-label residual search](work/eleven-label-defect.md), with [independent review](work/eleven-label-vertex-review.md): sixteen checked profile exclusions and twenty-four unresolved cases.
* [Further finite restriction](work/eleven-label-restriction.md): stronger full vertex and ordinary pair constraints, exact additional deletions, and six censored mechanism probes.
* [Missing-pair reduction](work/missing-pair.md): one-pair exclusion, two exact covering formulas and part-moment bounds.
* [Adjacent-pair score bound](work/adjacent-score-bound.md): the sharp overlap defect, sufficient exclusions, and an exact false positive in a score relaxation.
* [Joint tail-type criterion](work/adjacent-type-bound.md), with [independent review](work/adjacent-type-review.md): exact incidence and second-moment feasibility, with its density limitation.
* [Tail-type energy](work/adjacent-type-energy.md): coupled moments, directed atom-flow constraints, and a stronger necessary density bound.
* [Partition refinement](work/adjacent-flow-obstacle.md): a jointly realizable rational obstruction to the previous bound, a stronger inequality across all type partitions, and analytic one-type exclusions.
* [Complete sole-type theorem](work/adjacent-one-type.md), with [independent review](work/adjacent-one-type-review.md): all eight incidence types, with unrestricted positive support inside the sole type.
* [Sharp tail moment and tournament stability](work/tail-moment-bound.md), with [independent review](work/tail-moment-review.md): exact cubic-moment minimizers, rational supporting bounds, and a quantitative energy penalty away from the equality moment.
* [Optimal tournament stability and high-moment frontier](work/tournament-moment-frontier.md), with [independent review](work/tournament-moment-frontier-review.md): optimal coefficient \(5/4\), exact energy minimum for normalized moment at least \(3/5\), and exact rational bounds for use in the type analysis.
* [Exact two-group flow realization](work/two-type-flow.md), with [independent review](work/two-type-flow-review.md): complete moment-and-flow feasibility and a rational quartic decision; the [three-group obstruction](work/two-type-flow-joint.md) shows why separate pairwise checks are insufficient.
* [Two-type structural reduction](work/adjacent-two-type.md), with [independent review](work/adjacent-two-type-review.md): twelve arbitrary-support exclusions, further conditional screens, exact core optimization, and a realized obstruction to a weaker collapsed estimate.
* [Joint tournament variance](work/marked-variance.md): a simultaneous second-moment and score-variance bound, including complete equality and an independent derivation of the full marked inequality.
* [Optimal marked-tournament theorem](work/marked-tournament.md), with [independent review](work/marked-tournament-review.md): the optimal coefficient \(5/9\), closing the previously open marked target. The [template connection](work/marked-template-connection.md) supplies the thirteenth two-type exclusion and independently checked repeated-label legality.
* [Marked transfer frontier](work/marked-transfer-frontier.md): an additional conditional exclusion for three remaining type pairs, with an explicit limit on the direct collapse argument.
* [Optimized designated-arc collapse](work/two-mark-collapse-reduction.md), with [independent review](work/two-mark-review.md): the fourteenth entire type-pair exclusion, a quantitative one-missing-pair reformulation, and source, reversal, and moment screens for the general target.
* [Local designated-arc exclusion](work/two-mark-local.md), with [independent review](work/two-mark-local-review.md): a support-independent \(1/30\) neighborhood around every balanced directed three-cycle, proved by outside-weight transfer and calibrated by exact rational checks.
* [Private repair frontier](work/private-repair-frontier.md), with [independent review](work/private-repair-frontier-review.md): a strict \(010/101\)-to-\(001/110\) reduction, exact one-variable core frontiers, and an actual obstruction to elimination by core weights alone.
* [Designated-arc search](work/two-mark-search.md), with [independent review](work/two-mark-search-review.md): 384 bounded restarts, exact cubic coordinate moves, and twelve fully checked positive-weight inverse splits.
* [Tail partition variance](work/tail-variance-bound.md), with [independent review](work/tail-variance-review.md): a valid additional internal-energy term; individual partition bounds improve on existing fixtures, while their maximum remains unchanged on those fixtures.
* [Partition probe on two through four types](work/adjacent-partition-probe.md): all 154 discrete supports visited and 86 saved rational incumbents checked independently.
* [Partition probe on five through eight types](work/adjacent-partition-large.md), with [independent review](work/adjacent-partition-large-review.md): all 93 remaining supports visited, complete partition replay of four rational winners, and exact finite realizations on eight through eleven labels.
* [Adjacent-pair search](work/adjacent-search.md): 72 positive-support restarts, exact integer coordinate optimization, and complete checked incumbents.
* [Overlapping missing-graph search](work/overlap-search.md): 48 restarts with exact joint protected-edge repair and checked positive-weight incumbents.
* [Recursive sink search](work/sink-search.md): 72 restarts with exact augmented coordinates and independently checked finite expansions.
* [Heavy-part score bound](work/matching-bound.md): an exact pointwise upper bound for arbitrary-support missing matchings, with tail-concentration proof.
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

For a proposed counterexample, add `--require-counterexample` to the checker command. Equality fails that strict mode. Each linked experiment note includes its full reproduction command and actual resource record; the six-label proof spans several independently checked batches.

## Campaign boundary

The [first report](output/report.md) records its campaign's limits. The [previous continuation](output/continuation-report.md) kept native SAT solves at 120 wall seconds or less; solver work and its own proof checks used 533.88 CPU seconds, excluding independent audit and Python overhead. Its full five-label grid used 16.32 CPU seconds; the 108 oriented-graph runs used 57.54, and the three sequential matching-remainder runs used 138.64. Those recorded searches are terminal. The [refinement](output/refinement-report.md), [extension](output/extension-report.md), [overlap](output/overlap-report.md), [six-label report](output/six-label-report.md), [recursive report](output/recursive-report.md), [seven-label report](output/three-missing-report.md), [flow report](output/flow-report.md), [marked report](output/marked-report.md), and [latest designated-arc report](output/arc-report.md) record subsequent work, with detailed costs in their linked notes. The overlap report records a memory-cap overrun and its exporter correction; the sink audit records capped replays. The complete seven-label three-pair producer and audit stayed within their separate 600- and 350-CPU-second allocations, and the larger partition campaign and audit used 24.055636 recorded CPU seconds within 45. The four-pair feasibility exporter exceeded its 300 MB cap before a progress-reporting failure; its source, partial state, missing total timer, conservative CPU charge, and bounded streaming replacement are explicitly retained. That layer was not expanded into a bulk certificate run. The preceding marked result was analytic; its planned search was canceled before any search source or run. The subsequent designated-arc campaign completed 384 actual-tournament restarts within its allocation; its source theorem and separate private-repair analysis are proved analytically. These local limits do not instantiate the nonbinding resource scenario archived in `input/atlas/`.
