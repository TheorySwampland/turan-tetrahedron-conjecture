# Row saturation report

## Result

The ordinary counterexample objective remains unresolved, and the actual best density remains `5/9`. New reviewed hand proofs lower the necessary total internal count of an improving fixed-RBRB link to eleven and strengthen the restrictions around every count-seven crossing block:

\[
0\le a_r\le4,\qquad \sum_r a_r\le11,\qquad b_{rs}\le7,
\]

\[
b_{rs}=7\quad\Longrightarrow\quad
a_r,a_s\le2,\qquad a_r+a_s\le3.
\tag{1}
\]

These are improvement-only conditions. They do not exclude legal non-improving links outside the displayed bounds.

The route still fixes the twelve-label ordered RBRB equality seed, gives equal cell masses within each row, and adds one new label through an arbitrary old-pair link while omitting repeated-new-label edges `xxi`. The prior [proper-support closure](../work/row-triple-closure.md) and [full-support criterion](../work/row-four-support.md) remain in force: improvement requires all four row masses positive and is equivalent, for an actual legal link, to

\[
D=\det(5J-A)<0,
\qquad \operatorname{adj}(5J-A)\mathbf1>0.
\tag{2}
\]

The new finite attempt returned **UNSAT_VERIFIED** for all 48 exact placements of three formal matrices, with independent execution review PASS. The independently reviewed saturation assembly also reduces the all-four-saturated branch to seven formal all-six types, totaling 88 placements. Those 88 placements were not executed. No full four-row closure or ordinary strict-density construction follows yet.

## Fourth diagonal loss

The [fourth-loss proof](../work/row-fourth-loss-four.md), with [independent review](../work/row-fourth-loss-four-review.md), closes the entire internal-count-sum-twelve boundary. Under the retained improving-candidate restriction `a_r≤4`, its five multisets are `0444`, `1344`, `2244`, `2334`, and `3333`.

For cross counts at most six, every negative deficit coefficient is minus one. Strict principal pair minors make the count-four block an identity matrix. The two centered literal theorems, proper-support copositivity, and explicit square decompositions then close the five cases. At cross count seven, the endpoint bounds force its endpoints to have counts `(1,3)` or `(2,2)` and both remaining counts to be four. A separate argument closes those cases; the existing contraction already handles counts eight and nine.

The common even-score inequality needs both retained finite premises: [unit maximum eighty](../work/row-link.md) and [copositivity of score-eighty links](row-mass-report.md). An improving sum-twelve link must therefore have unit score at most 78. The maximum alone would permit 80 and would not supply this step. These premises were retained, not rerun. Some displayed lower forms use a nonnegative product on nonnegative masses; the proof does not assert positive semidefiniteness on all real vectors in those branches.

## Literal count-seven restriction

Three separately reviewed results use the actual old-edge clauses, including repeated labels and the final deletion exception, across every physical RBRB row placement.

| Result | Actual-link statement | Consequence for improvement |
| --- | --- | --- |
| [Endpoint-pair theorem](../work/row-seven-pair.md), [review](../work/row-seven-pair-review.md) | A count-seven block whose endpoint counts sum to four makes every containing crossing triangle sum at most seventeen | Every count-seven endpoint sum is at most three |
| [Count-three endpoint theorem](../work/row-seven-triangle.md), [review](../work/row-seven-triangle-review.md) | A count-three endpoint on a count-seven edge in a triangle of crossing sum eighteen forces another cross count at least eight | Both internal endpoint counts of an improving count-seven edge are at most two |
| [Double-seven center theorem](../work/row-seven-center.md), [review](../work/row-seven-center-review.md) | Crossing counts `(7,7,4)` force internal count zero at the common count-seven center | Supplies a stronger restriction when count-seven edges meet |

The first two consequences use the established endpoint contraction and proper-support closure. Every count-seven edge in an improving candidate must lie in a saturated crossing triangle with other counts `{5,6}` or `{4,7}`. The proofs classify its two missing crossing cells and propagate the exact-one-missing-pair rule through the nine old cover triples.

The crossing patterns themselves are not forbidden. The new notes give actual legal cross-only `(7,6,5)` fixtures, and `(7,7,4)` fixtures in every center position, with all internal pairs absent. Thus the new information concerns internal structure and simultaneous constraints, not impossibility of an isolated crossing-count pattern.

## Four saturated triangles

The [four-triangle proof](../work/row-four-triangle-saturation.md), with [full independent review](../work/row-four-triangle-saturation-review.md), assumes that all four crossing triangle sums equal eighteen. Their nine-triple covers give 36 exact-one equations on the 54 missing-cross-pair indicators.

A row-dependent column shift turns their constraint graph into three disjoint twelve-vertex components. Each component consists of four triangles joined by six exchange edges. Its perfect matching is determined by a graph on four row indices whose every degree is odd: three ordinary perfect matchings, four stars, or the complete graph. There are therefore exactly `8³=512` assignments satisfying the cover equations. This is an exact hand count of a relaxation, not an executed enumeration or a count of legal links.

The crossing counts are equal on opposite pairs. Their three unordered values are exactly

\[
(6,6,6),\ (4,7,7),\ (2,8,8),\
(5,5,8),\ (0,9,9),\ (3,6,9)
\tag{3}
\]

at the cover-equation level. All six counts are congruent modulo three. Additional old-edge and internal-pair constraints may exclude members of this list, so its exactness does not assert actual realization of every pattern.

The previous formal `3031` target had opposite counts `(5,6,7)` and all four triangle sums eighteen. Equation (3) now gives a general hand explanation for its prior [verified 24-placement exclusion](row-large-cross-report.md). That historical proof check and its resource record remain unchanged and were not repeated.

The new [saturation assembly](../work/row-saturation-assembly.md), with [full independent review](../work/row-saturation-assembly-review.md), combines (3) with the maximum-cross-seven condition and the center theorem. Only `(6,6,6)` or `(4,7,7)` can remain for an improving link. In the latter pattern, the count-seven edges form a four-cycle, so every row is a double-seven center and has internal count zero. Name the cycle vertices `0,1,2,3` cyclically. Its deficit form is positive definite by

\[
2\sum_{ij\text{ on the cycle}}(x_i-x_j)^2
+(x_0+x_2)^2+(x_1+x_3)^2.
\tag{4}
\]

Thus the assembled consequence is that an improving link with all four triangles saturated must have every crossing count equal to six. This argument is confined to simultaneous saturation; it does not close links with fewer saturated triangles.

## All-six hand classification

The reviewed all-six branch has

\[
C=\operatorname{diag}(6-a_i)-J,
\qquad R=\sum_i\frac1{6-a_i}.
\]

Weighted Cauchy gives copositivity exactly when `R≤1`. The unit-score premises force internal sum at most seven for an improving all-six link. Combining the resulting integral possibilities with proper-support copositivity leaves seven formal types:

| Internal-count multiset | Distinct physical placements |
| --- | ---: |
| `4300` | 12 |
| `4210` | 24 |
| `4200` | 12 |
| `4111` | 4 |
| `4110` | 12 |
| `4100` | 12 |
| `3310` | 12 |
| Total | 88 |

This is a hand classification of formal aggregate candidates, not a search result or a proof of their legal realizability. The `4300` type has two singular proper triples, each containing the count-four row, the count-three row, and one zero-count row. Requiring strictly positive triple determinants would discard those formal cases incorrectly. The 88 placements are separate from the 48-profile attempt below; no 88-profile mathematical run is claimed or allocated here.

## New formal targets

The [fourth-loss countercontrols](../work/row-fourth-loss-four.md) and [count-seven contraction obstruction](../work/row-seven-contraction.md), with its [review](../work/row-seven-contraction-review.md), supply

\[
A_r=\begin{pmatrix}
r&5&6&6\\5&2&6&6\\6&6&4&5\\6&6&5&4
\end{pmatrix}\quad(r=0,1),
\qquad
B=\begin{pmatrix}
1&7&6&6\\7&2&5&5\\6&5&4&6\\6&5&6&2
\end{pmatrix}.
\tag{5}
\]

Their internal sums are ten, eleven, and nine, and unit scores are 78, 79, and 79. Every proper principal deficit matrix is positive definite; the full determinants are minus one, minus two, and minus two. A0 and A1 have all four triangle cross sums seventeen. B has sums `(18,18,18,16)`, and its only count-seven block has endpoint counts `(1,2)`. No target has a count-three row. They therefore pass the general restrictions above and do not satisfy the all-four-saturation premise.

The table records the conditional construction data that motivated the exact realization question. The new verified exclusion proves that none of these 48 exact matrix placements has an actual legal realization in this route. The listed old cell masses are final: each is repeated across its row's three columns, and the new-label mass is one. They must not be multiplied again.

| Target | Final old row cell masses w | Placements | Q | K | `9K−5Q³` |
| --- | --- | ---: | ---: | ---: | ---: |
| A0 | `(18,30,46,46)` | 12 | 421 | 41454840 | 1255 |
| A1 | `(9,12,19,19)` | 12 | 178 | 3133254 | 526 |
| B | `(28,18,52,26)` | 24 | 373 | 28830744 | 1111 |

Each vector satisfies `Cw=−2·1`. If `S=∑w_i`, the retained exact extension identity gives `Q=3S+1`, `K=15S³+3(5S²+2S)`, and margin `9S−5`. These are formal controls, not accepted templates or ordinary counterexamples. Physical row permutations distinguish exact placements without being assumed symmetries of seed legality.

## Exact 48-profile attempt

The [separate allocation](../work/row-partial-anchor-experiment.md) authorizes one union realization question for the 12 A0, 12 A1, and 24 B profiles. It does not reuse the unused budget from the prior terminal target. Full [static source review](../work/row-partial-anchor-source-review.md) is PASS for the model, preflight, runner, 142 manifest pins, complete candidate receiver, and resource contract.

The model preserves the actually preflighted 1188-variable, 4121-clause frontier base. Forty-eight new selectors add 949 clauses, giving the observed dimensions **1236 variables and 5070 clauses**. A0's zero diagonal omits only its tautological lower threshold. The new hand theorems are not silently encoded in the base; each exact target already satisfies them.

The focused preflight passed 48 positive suffix controls, 48 all-false controls, 2256 wrong selectors, 948 one-count shifts, and 48 formal arithmetic controls. Twenty-four shifts move between A0 and A1: they reject the original selector, but can belong to the other family. These synthetic assignments are not legal-primary fixtures, and no old arithmetic suite or historical preflight was replayed.

The allocation was **16 aggregate CPU seconds**, **200000000 bytes** of memory, and **20000000 bytes per output file**, for one preflight, one solver call, and at most one conditional DRAT check, sequentially. SAT would have required the complete native assignment, exact profile recounting, and the literal template receiver, followed by independent candidate review. Those candidate paths were not invoked.

## Verified execution

The root executed the prescribed preflight once and inspected its complete PASS before the one pilot. CaDiCaL exited 20 without censor; the conditional DRAT-trim check exited zero with exact `s VERIFIED`. The proof was complete at 453049 bytes, the retained inputs were unchanged, and both final resource guards passed. The final status is **UNSAT_VERIFIED** for precisely the 12 A0, 12 A1, and 24 B placements. It does not exclude arbitrary links with their diagonal multisets or their partial-saturation patterns.

| Prescribed command | External user CPU | External system CPU | Complete CPU | External wall |
| --- | ---: | ---: | ---: | ---: |
| Preflight | 0.72 | 0.04 | 0.76 | 0.92 |
| Pilot, solver, and proof check | 0.23 | 0.04 | 0.27 | 0.28 |
| Total at displayed precision | 0.95 | 0.08 | **1.03** | 1.20 |

The narrower body CPU samples were 0.71172 and 0.227953 seconds, totaling 0.939673. They overlap the complete-command measurements and are not added. The conservative mathematical-process memory bound was `31227904+2·52510720=136249344` bytes, covering controller, one native child, and one synchronous monitor by a sum of peaks. It is below 200000000 bytes and is not a simultaneous whole-launcher RSS measurement. All retained files remained below the output cap.

There were exactly two formula generations, one in each stage, one solver call, and one proof check. There was no setup, failed mathematical invocation, retry, historical replay, candidate decoder, or literal receiver. This allocation is terminal; its unused balance does not authorize another run or expand the union to the 88 all-six placements.

The retained [preflight result](../work/row-partial-anchor-preflight-result.json), [preflight run](../work/row-partial-anchor-preflight-run.json), [pilot run](../work/row-partial-anchor-pilot-run.json), and [allocation outcome](../work/row-partial-anchor-experiment.md) record the controls, status, and resource intervals. The exact CNF SHA-256 is `1ee7033e680ff5d161ce96e83e75d203da299aa4d4808f0e6a3708bf35bac8f9`; the complete proof SHA-256 is `104a5fd715b3c233f1edfd1598d6d0ab201c8d22c48cf790c2ed7bf661ad87d0`.

The independent [execution review](../work/row-partial-anchor-execution-review.md) is **PASS**. It checked all 142 dependency pins, eight matching archives, nineteen runtime artifacts, exact saved CNF prefix and suffix, native terminal records, and resource scope without rerunning mathematics. The companion [ledger](../work/row-saturation-ledger.json) pins the final proofs, sources, execution evidence, reviews, and report.

## Proof record and remaining question

| Commit | Frozen proof batch |
| --- | --- |
| `98fabae` | Complete internal-count-twelve exclusion and A0/A1 formal controls |
| `f62c2dd` | Four-cover classification and the three count-seven literal restrictions |
| `2d7b337` | Formal B obstruction beyond the new endpoint conditions |
| `a8bf093` | Frozen 48-profile sources, manifest, allocation, and independent static PASS |
| `a1f5b13` | Reviewed all-saturated assembly and seven-type hand classification |
| `59d8c86` | Nineteen runtime artifacts, terminal allocation outcome, and independent execution PASS |

The remaining structural question concerns interactions among partly saturated triangles and the surviving all-six formal types. The current results do not prove every remaining four-row matrix copositive or supply an actual strict-density construction. Lacia assembled this report by reading proofs, reviews, and retained execution evidence, with no mathematical execution, import, solver, proof checker, or historical replay for the writing task. The broader counterexample objective above `5/9` remains open.
