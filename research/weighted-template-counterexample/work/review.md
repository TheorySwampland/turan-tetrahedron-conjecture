# Independent review

## Scope and outcome

This review read [the entry](../ENTRY.md) and [the statement](../input/statement.md) in full, then audited [the acceptance checker](template.py), [its semantic check](check_template.py), [the foundation](foundation.md), [the equality certificate](../output/turan-three-class.json), [the structural argument](structure.md), [the four-label theorem](four-label-bound.md), and the baseline neighborhood. No counterexample to their assertions was found. This is an independent mathematical and implementation review, not a machine-checked formal proof.

The certificate remains an equality example: its exact data are \(Q=3\), \(K=15\), \(L=3\), and \(9K-5Q^3=0\). It therefore cannot meet the requested strict counterexample criterion. The command with `--require-counterexample` correctly returns exit status 1 while reporting the legal density \(5/9\).

## Certificate semantics

The checker explicitly tests all \(\binom{m+3}{4}\) four-label multisets. Deleting each of the four positions gives the intended four ordinary-vertex triples even when several label triples coincide. Thus its handling of `aabb` and `aabc` is correct; it does not confuse distinct ordinary vertices with distinct labels. The `aaaa` and `aaab` cases are automatically harmless because `aaa` is forbidden. The reduced directed-graph description exhausts the remaining multiplicity partitions.

The two branches of `score` assign multiplicity 6 to distinct labels and 3 to either sorted form of a repeated label, `aab` or `abb`. All score and threshold calculations use Python integers and exact fractions. The subtraction term is precisely \(3Lt^2\), where \(L=\sum_{aab\in E}z_az_b\). The ordinary edge count equals

\[
\frac{Kt^3-3Lt^2}{6}.
\]

Dividing by \(\binom{tQ}{3}\) gives the claimed limiting density. Padding by fewer than \(Q\) isolated vertices supplies every sufficiently large order with the same limit. This establishes the finite-to-asymptotic bridge mathematically; the computational checks below test its implementation.

The converse completeness observation is also correct when template size is unrestricted. If an ordinary tetrahedron-free family has asymptotic density strictly above \(5/9\), then some sufficiently large member \(H\), of order \(n\), satisfies \(6|E(H)|/n^3>5/9\): the ratio between this expression and its ordinary finite density is \((1-1/n)(1-2/n)\), which tends to one. Use one unit-weight label for each vertex and exactly the distinct-label edges of \(H\). Every repeated-label quadruple then contains a missing repeated-label triple, and the distinct-label quadruples inherit legality from \(H\). The resulting certificate has \(Q=n\) and \(K=6|E(H)|\). Thus unbounded finite templates are sufficient to capture any strict refutation; fixed support or denominator restrictions can still lose possible counterexamples.

Input validation rejects Boolean and floating-point weights, negative or all-zero weights, forbidden constant triples, unsorted triples, duplicates, noninteger labels and labels outside the declared range. A zero-weight label does not exempt its edges from the requested full-template legality predicate. Positive integer scales are required; the finite density is reported as null when fewer than three ordinary vertices exist. Additional JSON metadata has no mathematical role. No material input-handling issue was identified.

## Independent computation

The supplied `check_template.py` passed: it covers all 128 edge sets on three labels, five explicit invalidity fixtures, eight malformed-certificate fixtures, and the equality baseline at several scales. This review additionally checked every one of the 65,536 edge sets on four labels using a separately constructed ordinary-vertex model.

* Eight ordinary vertices, two of each label, yield 19 distinct obstruction masks by inspecting their actual four-vertex sets. Comparing these masks with the acceptance checker gives exactly 5,689 legal templates and no disagreement.
* At the unequal weights \((1,2,3,4)\), enumerating the \(10^3\) ordered ordinary-vertex draws reproduces \(K\) for every edge set. Enumerating the \(\binom{10}{3}=120\) ordinary triples reproduces the exact finite edge count.
* For every edge set, the binomial-count implementation agrees with \(6|E(H_t)|=Kt^3-3Lt^2\) at scales 1, 2, and 7. This includes illegal edge sets, so arithmetic correctness is tested independently of acceptance.

The independent sweep is preserved in [review_check.py](review_check.py), together with the additional audits described below. It uses only the Python standard library.

## Structural argument

The proof for support size at most three is valid for arbitrary nonnegative real weights, not merely grid weights. The classification into an extendible directed cycle or a two-arc in-star is exhaustive when the distinct triple is present. The homogeneous cycle-deficit identity was independently expanded with exact integer coefficient arithmetic, and its nonnegative decomposition proves both the bound and its equality condition. When the distinct triple is absent, tournament completion is legal, and the transitive cubic and its two critical values are correct. The transitive maximum is strictly less than \(1/2\), so it introduces no hidden equality case.

The saturated tournament identity \(F=1-r-3\sum_iw_id_i^2\) was checked algebraically from ordered distinct triples and independently evaluated with exact fractions on all 1,024 tournaments on five labels at weights proportional to \((1,2,3,4,5)\). Every resulting template passed the full multiset checker. The elementary moment inequalities, the upper bound \(4/7\), and the factorization giving the two initially excluded \(q\)-ranges are correct.

The subsequent proof excluding every weighted tournament also passed independent review. Its split into small second moment, at most one weight above \(1/3\), and two weights above \(1/3\) exhausts every normalized weight list. The convex packing argument for \(f(t)=t^2-t^3\) is valid on \([0,1/3]\), and the constant \(2/9\) in the one-large-weight case is correct. In the two-large-weight case, the standing condition \(q>1/3\) ensures \(\mu<1/3<b\), so conditional Jensen's expression is increasing throughout the relevant interval \(d_a\geq b\). Its substitution at \(b\) therefore has the required direction. The denominator \(1-a\) is positive because \(b>0\).

The tail moment identity \((3/2)c\delta-\varepsilon=3e_3\) and the resulting nonnegative correction to \(H\) are correct. Independent exact coefficient expansion gives

\[
(1-a)(H-4/9)
=y^2+2y^3+3y^4+3xy^2+12xy^3+18x^2y^2+15x^3y+3x^4,
\]

which agrees with the displayed quartic decomposition and is strictly positive when \(x,y>0\). Both \(q>1/3\) cases are consequently strict. Equality in the \(q=1/3\) case forces exactly three equal positive weights and equal weighted scores, hence a directed three-cycle; omitting its distinct triple strictly lowers the density. Arbitrary zero-weight labels do not affect this conclusion. This is a full mathematical exclusion of the weighted tournament class, beyond finite verification. A prospective counterexample must have at least four positive-weight labels and at least one pair of positive-weight labels with neither repeated edge present.

## Weighted four-label theorem

The [four-label bound](four-label-bound.md), [its complete certificate checker](four-label-certificate.py), and the companion [hard-class derivation](four-label-hard-bound.md) and [identity checker](four-label-hard-check.py) passed independent review. The conclusion is a bound over arbitrary nonnegative real weights, so a counterexample requires at least five positive-weight labels. This strengthens the support-three conclusion above.

The classification was reproduced independently of `direct_edge_subset_audit`. Starting from the 19 clauses derived from actual ordinary-vertex quadruples, direct mask enumeration gives 5,689 legal templates. Testing every single missing-edge addition identifies exactly 224 inclusion-maximal templates. Partitioning those templates into permutation orbits gives the following canonical mask and orbit-size pairs:

\[
\begin{gathered}
(504,4),\ (1992,12),\ (2033,12),\ (5089,24),\ (5096,24),\\
(7578,24),\ (7624,24),\ (7649,24),\ (14785,12),\\
(17927,24),\ (18005,8),\ (18289,24),\ (18314,8).
\end{gathered}
\]

These agree with all 13 classes covered by the certificate. Downward closure of legality justifies the single-addition maximality test, and monotonicity of the density under edge addition transfers every maximal-class bound to its subtemplates.

The four merging arguments correctly forbid both repeated edges between the chosen pair before redistributing their total weight. This removes cubic terms in the redistribution parameter. The remaining quadratic coefficient is exactly the displayed linear combination of the other weights, and its nonnegative integer factors prove convexity. An endpoint therefore reaches support at most three without lowering the density. The four complete-pair classes satisfy the already reviewed weighted tournament theorem.

The three coefficient certificates were separately recomputed using factorial multinomial coefficients of \(F(w)(\sum_iw_i)^{n-3}\), divided by those of \((\sum_iw_i)^n\). This avoids the certificate's falling-factorial routine and independently checks its normalization. Across all 560, 455, and 455 coefficient indices, the respective exact maxima are \(79/143\), \(6/11\), and \(6/11\). Because the normalized Bernstein basis is nonnegative and sums to one, these are global bounds, not finite weight-grid observations.

For class 7578, both cases in the strengthened three-cycle inequality have valid nonnegative decompositions. The merge identity and the factorization \(4(t+d)^3-27d^2t=(2t-d)^2(t+4d)\) are correct. For class 7649, a separate sparse polynomial implementation independently expanded the deficit after subtraction of each possible minimum weight, using the remaining labels in increasing order. All four remainders match the stated \(R_0,R_1,R_2,R_3\). Direct inspection and expansion confirm the two displayed sums of squares and nonnegative monomials; the third remainder is coefficientwise nonnegative. The restricted three-label deficit remains nonnegative by homogeneity, even though its weight sum need not be one. No normalization or minimum-label case is omitted.

The primary four-label certificate ran successfully in this review. The explicit four-label equality example of mask 2033 at integer weights \((2,2,1,1)\) also passed acceptance, with \(Q=6\), \(K=120\), and density \(5/9\). The explanation of why finite direct Bernstein elevation cannot certify the sharp bound for an equality template is correct: a positive pure-index basis term has coefficient zero, so coefficients all at most \(5/9\) would force a strict bound at an equality point.

The independent acceptance, orbit, coefficient, minimum-subtraction, and baseline repair routines are preserved in [review_check.py](review_check.py). Reproduce them from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv uv run --no-project python research/weighted-template-counterexample/work/review_check.py
```

## Uniform enumeration

The pair-state enumeration and subset dynamic program in [enumerate_uniform.py](enumerate_uniform.py) were also reviewed. Opposite repeated arcs are omitted exactly as legality requires; eligible distinct triples are filtered by the correct out-star obstruction. The subset transform considers disjoint partial families at each stage, so both the total number of legal subsets and the tied-optimum counts are computed without duplication. Every template has a unique pair state and distinct-edge subset. The uniform objective \(3|D|+6|H|\) is exact.

This review independently reproduced the total of 5,689 legal four-label templates. It did not repeat the full five- or six-label enumeration. The stored result identifies the current enumerator source by the matching SHA-256 `5ef562c64b0d7ee9aa8528820c394ef047af5bce31af232c9ca51e4cbe9d539b`. Consequently the larger finite results should be cited as reproducible exhaustive computational results with reviewed logic, rather than as a separate second full run. Their scope is equal weights only; they do not exclude unequal weights on those support sizes or larger templates.

## Baseline neighborhood

The [baseline neighborhood proof](baseline-neighborhood.md) and [its program](baseline_neighborhood.py) passed review. The four missing-edge types exhaust the allowed positions outside the cyclic baseline. For each type, the listed new violations exhaust the opposite-pair, outgoing-fan, and ordinary-quadruple possibilities. Their sets of old edges are pairwise disjoint. Consequently a repair retaining the inserted edge must pay at least the sum of their minimum old-edge costs, and choosing one minimum-cost deletion from each set attains that bound. Deletion cannot introduce a new violation. The formulas \(3-3r\), \(-3r\), \(6-6r\), and \(3-6r\) are therefore exact optimal numerator changes, and each is negative on its stated range of existence.

An additional independent check at \(r=2\) constructed all obstruction clauses from the actual quadruples of 12 ordinary vertices, with two vertices per label. For each of the 24 missing-edge insertions, it then enumerated subsets of the old edges that occur in newly created obstructions and checked the repaired template with the full acceptance predicate. The minimum deletion cost agreed with the program in every case. Restricting this enumeration to edges appearing in those obstructions preserves the optimum: deleting any other old edge cannot remove a created violation and incurs strictly positive cost.

The weight-only claim is also valid, because summing the contributions over split labels gives exactly the three-class polynomial in the class totals. The conclusion concerns the stated equal-label center and deletion-only repairs after a single insertion. It does not constrain multiple insertions, paths through lower-density states, or edge modifications followed by weight reoptimization. The proof makes those limitations explicit.
