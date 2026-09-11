# Matching theorem and six-label extension

## Status

The counterexample objective remains open on 2026-09-11. No fully legal template has passed the strict test \(9K>5Q^3\), and the best verified limiting density remains \(5/9\). This continuation closes the entire arbitrary-support missing-matching class and extends the six-label weighted exclusion to every missing graph with at most three edges.

The complete objective and ordinary blow-up requirement remain those in [ENTRY.md](../ENTRY.md) and [the statement](../input/statement.md). The [previous refinement report](refinement-report.md) is a historical checkpoint; its matching gap is resolved by the new theorem. The unrestricted counterexample problem remains substantially broader than the excluded classes.

## Arbitrary-support matching theorem

**Every admissible finite weighted template whose missing-pair graph is a matching has density at most \(5/9\), with arbitrary real weights and support size.** The [complete theorem](../work/matching-theorem.md) has a self-contained proof. It needs neither a published finite extremal-number bound nor a search over weights.

The previous work gave an exact cycle-repair formula, part-moment exclusions, and a reduction of the remaining two-heavy-part case to a bounded score-energy problem. The new argument closes all its remaining orientations. Upper score bounds force sufficient variance in both noncyclic cases. For a directed four-cycle, sharper moment estimates show that either the exact repair cost or forced variance pays more than the possible density gain.

More precisely, if the two heavy part masses are \(a,b>1/3\), put \(c=1-a-b\), \(\Delta=ab-c^2>0\), and \(J=4/9-(a^3+b^3+c^3+3\mu^2)\), where \(\mu=ab+c(a+b)\). The [cycle proof](../work/matching-cycle-bound.md) establishes

\[
J\le\min\left\{\frac{\Delta^2}{8},\frac{3\Delta^3}{4}\right\},
\qquad
F\le\frac59-\min\left\{\frac{\Delta^2}{40},\frac{3\Delta^3}{8}\right\}
\]

in that orientation type. Its four cases cover clipped scores, zero endpoint weights, and zero tail mass. The [noncyclic proof](../work/matching-cross-case.md) gives separate strict estimates for the other two mixed types. Together with the earlier uniform-direction case, the four orientation orbits cover all sixteen cross matrices.

The theorem also characterizes equality. After zero-weight labels are removed, there must be exactly three singleton or missing-pair parts of mass \(1/3\), every positive label must have outgoing weighted score \(1/3\), and all eligible distinct triples must be retained in a legal saturation. These conditions are also sufficient. Equality within the matching class therefore has at most six positive labels.

Independent review checked both new noncyclic proofs, the complete cycle proof, the elementary prerequisites, the assembly of all cases, and the equality criterion. The [assembly review](../work/matching-cycle-review.md) records the scope. Exact coefficient checkers verify twelve polynomial identities in total; one also checks all sixteen cross matrices and their four orbits. Positivity domains and template completeness are supplied by the analytic proofs, not inferred from these finite checks.

The resulting necessary condition is structural: a counterexample must have two missing pairs sharing a positive-weight label. Larger matching searches are now excluded as a whole, including every previously saved matching incumbent.

## Six-label extension

**Every six-label weighted template with at most three missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights.** The [new complete classification](../work/six-label-three-missing.md) covers the four three-edge missing graphs outside the already proved perfect matching.

| Missing graph | Maximal labeled template | Isomorphism class |
| --- | ---: | ---: |
| Triangle | 36,352 | 1,102 |
| Three-leaf star | 26,224 | 2,196 |
| Four-vertex path | 21,948 | 5,487 |
| Two-edge path plus a disjoint edge | 14,872 | 3,833 |
| Total | 99,396 | 12,618 |

Every nonmissing pair orientation and every maximal compatible distinct-edge set is included. Generic minimal hitting sets handle all overlaps among tetrahedron-deletion clauses. This avoids choosing a weight-dependent cheapest repair before classifying templates.

Every class has a convex-merge or exact ray-subtraction certificate reducing its density deficit to the proved five-label boundary. Twenty-two classes need nonuniform integer directions. Independent review regenerates the classification with a different tetrahedron-deletion algorithm, expands every remainder cubic directly, and checks exact copositivity by a separate principal-face criterion. All 56,367 quadratic remainder occurrences passed, with 47,735 distinct matrices after deduplication within each family. No class is unresolved or unaudited.

The primary campaign used 98.17 CPU seconds and about 312 MB peak memory. The [independent review](../work/six-label-three-missing-review.md) used 54.84 CPU seconds and about 278 MB. No numerical candidate search was needed because all classes received continuous certificates.

## Finite mechanism test

The [new finite encodings](../work/eleven-label-restriction.md) add the full ten-label bound \(W_{10}\le184\) as a vertex-deletion constraint and the ordinary nine-label bound as pair-deletion constraints. A further wrapper requires additional missing triples to be eligible and their number to equal the target defect. Every represented template with more distinct edges can be reduced to the exact target by deleting edges, preserving legality and its repeated-edge degrees.

Six bounded probes tested these refinements on unresolved eleven-label profiles. All six ended UNKNOWN, using 47.54 solver CPU seconds in total. No research instance produced a new SAT candidate or an UNSAT certificate. The campaign stopped after testing the different mechanisms; it did not repeat every unresolved profile with unchanged constraints.

Thus the prior bounds remain \(K_{10}\le552\) and \(K_{11}\le738\), with primitive-denominator exclusion through eleven. The previously recorded sixteen residual exclusions remain valid, and all twenty-four other residual profiles remain unresolved. The new finite constraints retain their explicit ordinary-bound premises; this source dependence is separate from the self-contained matching and six-label weighted theorems.

The encoders, independent calibration, exact result manifests, and censored logs are retained for reproduction. A timeout supplies no new mathematical bound.

## Remaining route

Any rational weighted-template counterexample now needs at least six positive labels, primitive denominator at least twelve, and adjacent missing pairs. With exactly six positive labels, it needs at least four missing pairs. These conditions apply jointly and do not imply that a surviving template exists.

The arbitrary-support case with exactly two adjacent missing pairs remains a concrete analytic target. Its exact shared-face repair formula is already available in [the sparse reduction](../work/missing-pair.md), and it lies outside the matching theorem because the missing pairs overlap. On six labels, a complete classification of the remaining missing graphs or a strict candidate from them would advance the continuous route.

The finite route needs additional structure or a candidate beyond the present deletion constraints. Extending timeouts alone has not yet earned priority over the remaining analytic and continuous-template directions.

All completed results are committed in separate unit-scoped batches, preserving concurrent work. The full counterexample objective remains active; the new exclusions do not prove Turán's tetrahedron conjecture.
