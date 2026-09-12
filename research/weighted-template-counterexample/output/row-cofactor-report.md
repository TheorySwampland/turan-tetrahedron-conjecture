# Complete row cofactor target

## Result

No counterexample has been found. The best actual verified limiting density remains exactly \(5/9\). This continuation implemented and independently reviewed a complete finite encoding of the remaining colored-row weighted-link problem. Its prescribed exact preflight passed. One bounded native pilot stopped at the 20 MB proof-file limit with **UNKNOWN**, so the weighted family remains unexcluded.

The [preceding row mass report](row-mass-report.md) proved that unit-score-80 links cannot improve at any positive old row masses. The present target covers every lower-score link and all four positive real row masses, retaining the fixed twelve-label red/blue/red/blue old edge relation and omitting every outgoing new-label repeated edge \(xxi\). It is not a finite denominator search.

## Exact construction criterion

Let \(A\) be the ordered row-pair score matrix of a legal new-label link and set \(C=5J-A\). The reviewed mechanism gives a strict weighted improvement exactly when one of the four three-row principal supports or the full four-row support satisfies

\[
\det C_I\ne0,
\qquad
C_I^{-1}\mathbf1<0
\]

componentwise. The model retains all 78 old-pair variables and all 184 original legality clauses. A selector chooses one of these five supports, and a single exact symmetric arithmetic circuit evaluates the determinant and adjugate row sums. A triple uses a negative dummy diagonal; all determinant and cofactor nonzero conditions are explicit. Proved row-count cuts preserve completeness. No external ordinary finite-count frontier is imposed by this formula; its unit-score cutoff uses the preceding checked unit maximum and weighted boundary closure.

For any satisfying link, integer cofactors give positive masses on the selected support. The proved triple lift restores a positive omitted row, and multiplying the old weights by twice their row-mass sum gives a strict integer template. The decoder reconstructs the original matrix using a separate unbounded determinant algorithm and sends the complete object to the literal repeated-label receiver. No satisfying link was obtained in this pilot.

The [model and run note](../work/row-cofactor.md), [algebraic preflight](../work/row-cofactor-preflight.md), and [static source review](../work/row-cofactor-model-review.md) give the construction and its precise limits.

## Verification and resource

The preflight passed primitive signed-literal gates, all 256 signed four-bit multiplication cases, modular arithmetic, unsigned comparisons, all 256 unit-score cutoff cases, nine independently specified matrix controls, and forty-five support-mapping controls. One actual legal crossing-link extension passed all 1,820 four-label multiset checks, with \(Q=13\), \(K=1014\), and negative margin \(-1859\). The accepting abstract matrix controls are arithmetic fixtures, not claimed legal templates.

The exported formula has **12,478 variables and 42,117 clauses**. CaDiCaL exited with signal return code \(-25\); the retained trace is exactly 20,000,000 bytes and incomplete. There was no SAT certificate and no complete UNSAT proof. No proof checker or native retry was run.

| Complete command | CPU seconds |
| --- | ---: |
| Prescribed preflight | 0.56 |
| Single native pilot, including generation and monitoring | 12.52 |
| Total | 13.08 |

The total is within the thirty-CPU-second local allocation. The largest recorded combined peak-RSS upper bound was 80,166,912 bytes, within 200,000,000 bytes. The narrower invocation-body measurements total 12.994017 seconds; these overlap the command timings and are not additional cost. The [execution review](../work/row-cofactor-execution-review.md) checks the retained source, artifact, status, and measurement relationships without a mathematical rerun. The [ledger](../work/row-cofactor-ledger.json) preserves hashes and the incomplete trace.

## Open question

The complete cofactor model is now concrete and reproducible, but its feasibility is still unknown. An incomplete search trace cannot supply an exclusion or support a claim of density improvement. This pilot gives no basis for simply increasing its timeout or trace cap. A next computation should first establish a more compact complete representation or new necessary structure that removes substantial arithmetic work.

One concrete alternative has a short correctness argument: keep the legal row-count model in SAT, check each returned matrix's five cofactor conditions externally with exact integers, and remove every entrywise smaller matrix after a certified non-improving result. A shared threshold clause can express each such removal with at most ten literals. This avoids the determinant circuit but may encounter many incomparable matrices; each removal requires its own independently checkable arithmetic evidence. The [handoff derivation](../work/row-cofactor.md) records this unimplemented proposal and its limitations.

Changing old edges, allowing nonuniform weights within a row, or combining this weighted mechanism with outgoing or multiple new labels also changes the model's scope. Those possibilities remain open; they are not claimed constructive successes. The full ordinary tetrahedron-free density counterexample remains the research objective.
