# Eleven-label defect review

Independent review of the extension allowing a bounded number of additional absent distinct triples, following the full [entry](../ENTRY.md) and [statement](../input/statement.md). The completed saturated-family certificate remains in [eleven-label-review.md](eleven-label-review.md). This note concerns the separate residual-score search and does not alter that certificate.

The [defect encoder](eleven_label_defect.py) passed the independent clause, small-instance, and decoder audit below. Its reviewed SHA-256 is `f195564ea911a714a1774366f082e9679703b9fd8e6a8f0873bab1ed6d76ed57`. The audit program is [eleven_label_defect_review.py](eleven_label_defect_review.py), and its retained result is [eleven-label-defect-review-result.json](eleven-label-defect-review-result.json). These checks validate the encoding; they do not establish an eleven-label score bound without the required branch certificates.

## Equivalence

Fix a partial orientation with row degrees \(d_a\), and write \(S=\sum_a\binom{d_a}{2}\). Anti-reciprocity ensures that a distinct triple has at most one outgoing-star center, so exactly \(S\) distinct triples are forced absent by repeated-label legality.

For each distinct triple \(t\), let \(e_t\) request an extra deletion, and let \(z_t\) mark absence. The intended relation is

\[
z_t\ \longleftrightarrow\ \bigl(y_{t,1}\lor y_{t,2}\lor y_{t,3}\lor e_t\bigr),
\qquad \sum_t e_t\le L.
\]

Here the three \(y\)'s are the existing exact star variables, one for each potential center. Requiring the disjunction of the four \(z\)-variables in each four-set gives exactly the remaining distinct-label legality condition. The original pair and degree clauses retain repeated-label legality.

The resulting template has at most \(L\) absent eligible triples, so

\[
T\ge\binom m3-S-L,
\qquad K\ge3\sum_a d_a+6\left(\binom m3-S-L\right).
\]

An extra-deletion variable may be true on an already forced absent triple. Such a choice consumes budget and gives no additional deletion, so it cannot create a false score guarantee. Conversely, any legal template satisfying the displayed bound is represented by setting \(e_t\) true exactly on its absent eligible triples. Thus allowing these redundant choices preserves both soundness and completeness.

## Symmetry

The equal-degree permutations used in the saturated encoder also act on triples, absence variables, and deletion variables. They preserve the budget and all legality conditions. Every feasible orbit has a lexicographically least arc projection, and applying the same permutation to its deletion witness produces a feasible extension of that arc vector. Hence comparing only the arc vector remains sound even when deletion variables are existential. This argument would require reconsideration for any additional label-specific pins; none is assumed here.

## Clause audit

The implementation calls the unchanged saturated encoder, then locates its quartet block after the sum of its anti-reciprocity, degree, and star-equivalence clause counts. It removes exactly the recorded number of quartet clauses, retaining every row, pair, star, and symmetry clause. The imported source orders those blocks precisely this way. The original 12-star quartet clause must be removed: retaining it would erroneously exclude legitimate cases repaired by extra deletions.

The extension reconstructs star-variable identifiers from the same arc count and the center/leaf-pair order of the original allocator. A direct check of both sources confirms agreement, including the sorted order of the two leaves. New variables start after the original total variable count, so they cannot collide with the existing symmetry auxiliaries.

Each absent variable receives four implications from its three stars and its deletion variable, followed by the reverse implication from absence to their disjunction. These five clauses implement the displayed equivalence in both directions. Each distinct four-set then receives the disjunction of its four absent-triple variables.

For the extra-deletion bound, the prefix-counter variable at position \((i,j)\) represents that at least \(j\) of the first \(i\) deletion variables are true. Only thresholds through \(L+1\) are allocated. The clauses force threshold one when the current deletion is true, carry each preceding threshold forward, and force threshold \(j\) when the current deletion and the preceding threshold \(j-1\) are true. Induction on the prefix length shows that every threshold at or below the actual count is forced. The negative unit clause on the final \(L+1\) threshold therefore rejects any assignment with more than \(L\) deletions.

Conversely, assigning each counter variable its actual prefix-threshold truth value satisfies every forward clause and satisfies the final negative unit clause whenever the count is at most \(L\). Reverse implications are unnecessary for this upper bound. When \(L\) equals the number of triples, no overflow threshold exists and the bound is automatic. The zero-triple, zero-budget case also works without allocating a counter variable. The input validator rejects negative, noninteger, or larger-than-triple-count budgets.

## Calibration

These direct examples test the need for extra deletions:

* On four labels with no arcs, every distinct triple is initially eligible. Exactly one deletion is needed and sufficient to cover the sole four-set.
* On five labels with only arcs \(1\to2\) and \(1\to3\), the only forced absent triple is \(123\). The remaining uncovered four-sets are \(1245,1345,2345\). Their common intersection has only two labels, so no single triple covers all three. Extra deletions \(145\) and \(245\) suffice; the exact minimum is two.
* On five labels with only arcs \(1\to2,1\to3,1\to4\), the forced absent triples \(123,124,134\) leave only \(2345\) uncovered. Deleting \(234\) suffices; the exact minimum is one.

For a further five-label calibration with no arcs, each absent triple covers exactly two four-sets, so at least three deletions are needed to cover all five four-sets. The three deletions \(123,145,245\) suffice. This exact threshold tests the counter above two.

## Independent computation

The review constructs the full repeated-edge set and saturated distinct-edge set from the arcs independently, then deletes the chosen extra triples. It directly checks every four-label multiset. The exhaustive orientation and deletion assignment counts are:

| Label count | Orientation and extra assignment | Realizable sorted degree profile |
| --- | ---: | ---: |
| 1 | 1 | 1 |
| 2 | 3 | 2 |
| 3 | 54 | 6 |
| 4 | 11,664 | 19 |

For each assignment the review fixes all arc and deletion variables, propagates the remaining clauses, and explicitly checks that all residual auxiliary variables can be completed as false whenever an extension is reported. The result is compared with direct four-multiset legality, the exact deletion count, and an independent full-arc lexicographic comparison. Each assignment is tested at its deletion count and one below it when distinct, with symmetry both disabled and enabled. The test includes redundant deletions of already forced absent triples.

An additional five-label empty-arc case exhausts all 1024 assignments to its ten deletion variables. Budgets immediately at and below the actual count, capped at six, test the longer prefix counter and violations beyond its truncation. In total, 49,110 fixed-assignment comparisons passed.

Native CaDiCaL independently checks all sorted degree profiles through four labels at every budget from zero through the smaller of six and the triple count, with symmetry both off and on. The expected answers come from the exhaustive enumeration. The three five-label single-row profiles described above are checked at all budgets zero through six. All 440 native answers agree. In particular, the four-label profile \((1,1,1,1)\) changes from UNSAT at zero extra deletions to SAT at one; the corresponding score is \(K=30\). This case detects accidental retention of the old saturated quartet constraint.

A separate decoder audit examines every legal assignment through four labels: 11,559 cases, counting redundant deletion choices separately. It passes independently constructed arc and absence literals to the production decoder, compares the complete decoded edge set, computes \(K\) independently by summing over all ordered triples, and compares the precise list of extra absent eligible triples. Every case passed.

The main audit used 3.334680 Python CPU seconds and 0.885967 native CPU seconds. The separate decoder audit used 0.727645 Python CPU seconds, for 4.948292 CPU seconds in total. No large eleven-label solve or retained-proof replay is included in these review totals, and no review process remains live.

## Reproduction

Run the following two commands from the repository root, in order. The second appends its decoder result to the first command's manifest after checking that the encoder source hash is unchanged.

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_defect_review.py

UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache \
uv run --no-project research/weighted-template-counterexample/work/eleven_label_defect_review.py --decoder-only
```

The helper uses the independently written direct legality and auxiliary-extension routines in [eleven_label_review.py](eleven_label_review.py), the Python standard library, and native `cadical`. Reusing those reviewed independent routines does not change the producer encoder or its retained certificate. Any later eleven-label UNSAT claim still requires a complete, verified proof for the intended degree and deletion branch; UNKNOWN gives no exclusion.
