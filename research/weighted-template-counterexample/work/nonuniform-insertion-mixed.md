# Mixed repair at balanced denominator twelve

The exact maximum numerator change is **zero** for every repeated-only insertion pattern around a cyclic baseline with positive integer weights and macroclass totals \((4,4,4)\), after choosing the exact best old-edge repair. This finite test closes the mixed common/spoke case at balanced denominator twelve; the [continuous nonuniform insertion theorem](nonuniform-insertion.md) already excludes the all-common subfamily. No claim about arbitrary real-weight mixed repairs follows from the finite result.

## Exact reduction

For a positive-weight center of weight \(x\) with total outgoing target mass \(t\), a strictly cheaper spoke branch requires \(2t<x\). At macroclass total four, \(x\le4\) and \(t\) is a positive integer. Thus every such center has weight three or four and inserts toward exactly one unit-weight label. Its target lies in its own macroclass or the predecessor macroclass. There is at most one eligible heavy center per class.

Any optimal repair may choose the common branch when \(x=2t\), or when every old successor arc has already been forced absent and the remaining star cost is zero. Consequently, a pattern with no genuinely cheaper spoke center is bounded by the continuous common-branch theorem. Every other optimum occurs in the following finite parametrization:

* A nonempty set \(P\) of weight-three or weight-four spoke centers, each with one fixed unit target.
* A disjoint set \(C\) of designated common-deletion centers. Designation permits an empty outgoing insertion set, but still deletes and charges the entire old successor fan.
* Optimized common-center internal arcs and independent predecessor target subsets.

For each fixed spoke map, permutations are allowed only within cells having identical macroclass, weight, and full signature of incoming fixed spoke arcs. Membership of \(C\) is enumerated by a count in each cell. These permutations preserve the entire baseline and fixed spoke map, including the protected opposite-arc restriction. Common sets having the same cell counts are therefore equivalent for the maximum-score objective. The raw spoke-target maps are not quotiented.

### Internal choice

Every possible internal insertion with common source and noncommon target is profitable and is included, except for \(a\to p\) when the fixed spoke insertion is \(p\to a\). Such opposite protected insertions would violate the repeated-label tetrahedron condition. Between two common centers, choose the heavier-to-lighter direction; equal weights may use a fixed label order. The only possible new opposite pairs are internal: a spoke target has weight one, so it cannot be another spoke center, and reverse macroclass directions form a directed three-cycle.

The common designation removes the fixed-true-active-set obstacle recorded in the earlier test. An unused designation is still charged. Dropping it and restoring any unforced successor arcs cannot decrease the final score. Thus maximizing over designated sets has the same global upper envelope as maximizing over actual insertion patterns, although it need not be exact for a fixed true-active set.

### Reverse choice

Put

\[
\alpha_b=\begin{cases}
w_b^2,&b\in C,\\
2w_b,&b\in P,\\
0,&b\notin C\cup P.
\end{cases}
\]

The \(2w_b\) term uses the spoke-center target mass \(t_b=1\). After redistributing incoming reverse discounts, a source \(a\) with weight \(x\) and reverse target set \(T\) has reward

\[
\mathcal R_a(T)=x\left[xz+\sum_{b\in T}\alpha_b-z^2\right],
\qquad z=\sum_{b\in T}w_b.
\]

For common centers, maximize this reward over every predecessor subset, including the empty subset. For a spoke center, the reverse subset is either its fixed singleton or empty according to the fixed target's macroclass. These choices are independent once \(P\), its targets, and \(C\) are fixed. The full exact numerator change of the prescribed repair is

\[
\frac{\Delta K}{3}
=\sum_{a\to b\text{ internal}}w_a^2w_b
-4\left(\sum_{a\in C}w_a^2+2\sum_{a\in P}w_a\right)
+\sum_{a\in C\cup P}\mathcal R_a(T_a).
\]

Common choices are allowed even if a spoke choice would have been cheaper. This only adds legal candidates; it cannot omit an optimum. Every actual mixed optimum has a representative with all its strict spoke centers fixed as above and all other centers common. Equal-weight active-center profiles may be skipped using the continuous target-order theorem; unused designations only add deletions and do not invalidate that upper bound.

## Reception and scope

The constructor first deletes forced reciprocal old arcs and all old successor arcs at designated common centers, then deletes each old distinct triple that still contains an outgoing fan. This implements the prescribed common/spoke repair while retaining every protected insertion. No distinct triple is inserted. All profile scores are compared with the resulting literal edge set. Retained best states are checked by the independent full four-label-multiset receiver.

Each macroclass has one of the five positive integer partitions of four. The 125 ordered triples have 45 cyclic-rotation representatives. This covers all positive integer weightings at balanced \(Q=12\), with support at most twelve; a genuinely cheaper spoke limits support to at most ten. Label splitting is included through the partitions, while zero-weight labels can be removed before selecting this positive support.

The exact branch characterization, eligibility and tie convention, protected opposites, activity bookkeeping, and cell symmetry were independently reviewed before execution. The [durable independent review](nonuniform-insertion-mixed-review.md) also reconciles the stored counts and checks the quantitative bound. Three predetermined small fixtures compare the optimized formula and constructor with the earlier exact star-repair implementation.

## Result

The sole invocation completed all 45 shapes. Sixteen shapes admit no strict spoke; the other 29 contributed 160 nonempty raw spoke maps. Their 12,556 raw common subsets reduced to 5,072 cell-count profiles. The equal-center theorem bounded 194 profiles, and the remaining 4,878 profiles were optimized exactly, evaluating 100,290 reverse subsets. All 4,878 optimized values were strictly negative. Including the analytically excluded all-common cases and the empty modification, the exact global maximum is zero.

Every optimized value matched its literal repaired edge-set score. All 29 retained best case templates passed the full receiver. The best computed mixed value was \(\Delta K=-45\), giving \(K=915\) and density \(305/576\), below the baseline \(K=960\). Full insertion sets, branch designations, actual active sets, unused designations, all profile and stop counters, and the 29 complete certificates are retained in [nonuniform-insertion-mixed-result.json](nonuniform-insertion-mixed-result.json).

The exact maximum for the nonempty-spoke family is also \(-45\), because the 194 analytically skipped profiles satisfy the same upper bound. In any such profile every designated center has one weight \(h\in\{3,4\}\), so its unit spoke targets are passive. Common-center reassigned contributions are nonpositive. Each spoke center contributes

\[
3h[h-8-z^2]\le3h(h-8)\le-45.
\]

An unused common designation adds only nonpositive loss. Thus no skipped profile exceeds the computed maximum. Attainment occurs for weights \((3,1)\) in each class, with labels in class order, spoke insertion \(4\to3\), and common centers \(\{1,3,5\}\). The common centers use full internal fans and reverse cycle \(1\to5\to3\to1\). Each common contribution is zero; the spoke contribution is \(-45\). This branch is genuinely cheaper at the spoke center. The exact quantitative bound and its attainer received independent analytic review.

## Resource and reproduction

The scan used 0.348531 process CPU seconds; total process CPU was 0.384007 seconds, with peak RSS 33,603,584 bytes. There was one successful invocation, no failed or censored execution, and no expansion beyond the authorized denominator. The earlier common-branch invocation used 0.462581 process CPU seconds; the recorded cumulative route total is approximately 0.846589 seconds. Both runs used one worker and stayed within the ten-second/200-MB route allocation. The interpreter was CPython 3.14.6; source, dependency hashes, and pre-run load averages are in the output record.

Reproduce from the repository root using a temporary output path:

```sh
UV_CACHE_DIR=/private/tmp/turan-nonuniform-insertion-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-nonuniform-insertion-pycache uv run --no-project python research/weighted-template-counterexample/work/nonuniform-insertion-mixed.py --output /private/tmp/nonuniform-insertion-mixed-recheck.json
```

Current SHA-256 hashes:

* [nonuniform-insertion-mixed.py](nonuniform-insertion-mixed.py): `e7a349456537024cd143c804c2f712092874f8c7fd2212e577dd8fcf2dba38e6`.
* [nonuniform-insertion-mixed-result.json](nonuniform-insertion-mixed-result.json): `68e450703f4a3940397efc465a1453b16816d67956e0136c67ca77a611afd938`.
