# Joint row geometry and diagonal loss

## Result

The ordinary tetrahedron-free counterexample objective remains unresolved. The best actual verified limiting density is exactly \(5/9\). A new structural theorem closes the entire diagonal-four stratum of the fixed four-row link problem and forces a stricter necessary diagonal loss in every improving link.

## Structural theorem

Let \(a_r=A_{rr}\) be the diagonal row count and \(b_{rs}=A_{rs}\) the cross count of an actual legal old-pair link on the twelve-label RBRB seed. The [universal star proof](../work/row-star-frontier.md), with [independent review](../work/row-star-frontier-review.md), establishes

\[
a_r=a_s=a_t=4,\qquad b_{rs}=b_{rt}=6
\quad\Longrightarrow\quad b_{st}\le4
\]

on every three-row support and for every center. The proof classifies the internal pairs of a diagonal-four row and uses explicit old triples to force missing cross pairs. It covers all row orders without assuming a row-permutation symmetry.

For any set \(I\) of diagonal-four rows, form the graph of negative entries of \(C_I=5J-A_I\). Its edges join the two internal row types, so it is bipartite. In a connected component on at most four vertices, any two vertices of the same type share a neighbor. The star theorem then gives an explicit decomposition

\[
C_I=\sum_Hs_Hs_H^{\mathsf T}+N,\qquad N\ge0\text{ entrywise},
\]

where \(s_H\) has values plus and minus one on the component's two types. This proves copositivity. A diagonal-five row has only nonnegative incident deficit entries and cannot create a negative direction. The existing pair theorem excludes negative supports of size at most two. Therefore every improving link must have at least three rows of diagonal count at most four, including one at most three, and hence

\[
\boxed{\sum_{r=0}^3a_r\le16.}
\]

A negative three-row support has selected diagonal sum at most 11; a minimal negative four-row support has sum at most 15. These are necessary conditions for improvement, not universal legality bounds. Smaller-diagonal supports remain open. The proof used hand reasoning and independent review, with no mathematical program execution.

## Constructive representation

The [new implementation](../work/row-geometry.md) exposes the previously proved joint-pair tradeoffs and one fixed 012 star implication as 67 additional clauses. It retains all 4,008 preceding base clauses and all 1,188 variables, giving 4,075 structural clauses. It also reuses the [preceding pilot's](row-completion-report.md) 128 independently verified cone theorems through pinned evidence and unchanged threshold meanings. The initial search formula has 4,203 clauses.

The complete constructive scope remains fixed old RBRB edges, arbitrary positive masses equal within each old row, one old-pair link, and omitted outgoing repeated edges \(xxi\). The previously closed score-80 boundary leaves the unchanged unit-score cutoff \(W\le79\). Every new final anchor still needs the independent exact five-support certificate before its downward cone is removed. Historical arithmetic is reused as certified premises, while every new certificate is checked by both worker and controller.

The stronger diagonal bound 16 and the other eleven star implications from the new structural theorem are not encoded in this campaign. Changing the diagonal bound would require updating the frozen greedy completion guards as well. The implementation and structural proof are separate, reviewed batches.

## Execution

The [static source review](../work/row-geometry-source-review.md) passed before source commit `9fa80af`. One prescribed delta preflight passed 198 pair and seven star boundary controls and seven actual completion compatibility controls. The cached support arithmetic and old maximality suite were not rerun.

One pilot then returned 128 new SAT profiles. Every completed anchor was independently certified non-improving, and the controller rechecked its certificate and monotone provenance. Completion added 390 pairs and increased 123 scores; raw scores ranged from 50 to 68 and final scores from 57 to 74, with total gain 694. The 128 new cone clauses and 128 cached clauses are all retained.

The worker stopped normally at its assigned profile limit after adding the last cut. There was no subsequent solve, so the final 4,331-clause formula has no terminal SAT or UNSAT answer. No positive support, candidate, final proof, or proof-checker call was produced. The [execution review](../work/row-geometry-execution-review.md), [ledger](../work/row-geometry-ledger.json), and [report review](../work/row-geometry-report-review.md) retain the evidence and scope checks.

| Complete mathematical command | CPU second |
| --- | ---: |
| Delta preflight | 0.23 |
| Seeded pilot, including controller audit | 3.88 |
| Total | **4.11** |

The total fits the forty-second allocation. The conservative complete-command peak-RSS upper bound was 77,709,312 bytes, within 200,000,000 bytes. The overlapping body measurements were 4.009866 CPU seconds and 77,561,856 bytes; they are not additional cost. There was one MiniSat instance, 128 solve calls, one external worker, and no setup or retry. Independent reviews added no mathematical execution.

The preceding completion pilot cost 3.67 CPU seconds, compared with 3.88 here. Both the structural clauses and historical starting cuts changed, so this comparison does not isolate a propagation benefit or establish a faster complete search. The retained cones are exact reusable results, but their number does not measure an irredundant frontier.

## Remaining question

The new theorem identifies an actual diagonal loss that every improving link must contain. A concrete next representation change is to encode that loss, update completion consistently, and expose the remaining universal star implications. Such a change should carry its own focused source and delta checks. The present analytic exclusion does not close smaller-diagonal strata or the full ordinary counterexample problem.
