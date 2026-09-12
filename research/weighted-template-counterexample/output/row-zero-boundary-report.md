# Zero-endpoint boundary report

## Result

Accepted hand proofs and the new **UNSAT_VERIFIED** result, with independent execution review PASS, close the entire improving branch with crossing-count sum 35 and exactly three saturated crossing triangles. They also close the fully saturated improving branch. The ordinary counterexample objective remains unresolved, and the best actual verified limiting density remains `5/9`; four two-saturated patterns at crossing sum 35 and lower crossing sums remain open.

The route fixes the twelve-label ordered RBRB equality seed, retains its old edges, gives equal masses to the three cells within each row, and adds one new label through an arbitrary old-pair link while omitting every repeated-new-label edge `xxi`. Every construction claim still requires literal legality on all four-label multisets and exact strict-density arithmetic. The [previous canonical report](row-saturation-report.md) and its [ledger](../work/row-saturation-ledger.json) remain retained historical evidence.

## All-six crossing obstruction

The reviewed [all-six geometry theorem](../work/row-all-six-geometry.md), with [full independent review](../work/row-all-six-geometry-review.md), excludes every actual link with all six crossing counts equal to six. Its contradiction already uses old triples on three distinct rows and has no internal-count, mass, or score premise.

The four-cover representation leaves two symbolic regimes: 125 star-or-complete-graph patterns and six patterns using distinct matching types. These are hand counts of cover assignments. The matching regime violates an all-column triple on rows `023`; the other regime is reduced by those six all-column triples to one common star center, and each remaining center violates an explicit old two-column triple. No program enumerated those patterns.

This excludes all seven former formal all-six diagonal types and their 88 placements by hand. Combining it with the retained fully saturated assembly excludes improvement whenever all four triangle crossing sums are eighteen. An intended compressed all-six classifier was retired before its source or mathematical allocation was written; no preflight, native execution, or classifier result exists.

The separate reviewed [internal-row factorization](../work/row-internal-factorization.md), with its [review](../work/row-internal-factorization-review.md), remains useful for other exact crossing assignments. Once every crossing indicator is fixed and satisfies the full three-row old-edge clauses, the four sets of admissible six-bit internal masks form a Cartesian product. Independent row maxima therefore combine into one legal completion and dominate every other completion's score for every row-mass vector. The representation requires at most `4·64=256` local mask examinations in place of `64⁴` products; this is a hand evaluation contract, not an executed classification. Its conditional all-six reciprocal test is now vacuous because no such crossing assignment is legal.

The reviewed [five-row restriction](../work/row-five-low-count.md), with [independent review](../work/row-five-low-count-review.md), also closes the proposed RBRBR target with all internal counts two and all crossings six. Its formal values `Q=31`, `K=16560`, and margin 85 are correct, but its first four rows would violate the crossing theorem. More generally, any ordered homogeneous seed containing an RBRB subsequence is forbidden from having all six crossing counts among those four selected rows equal to six. The argument preserves row order, colors, columns, and repeated labels; it assumes no arbitrary physical row-permutation symmetry.

## Count-seven and crossing-sum boundary

The reviewed [positive-endpoint theorem](../work/row-seven-wedge.md), with [full review](../work/row-seven-wedge-review.md), proves the unconditional literal implication

\[
b_{rs}=7,\qquad a_r>0,\qquad a_s>0
\quad\Longrightarrow\quad
b_{rs}+b_{rt}+b_{st}\le17
\]

for every third row. The retained improving-candidate contraction requires every seven-block to lie in a saturated triangle. Thus an improving seven-block has an empty internal endpoint. Together with the earlier endpoint-at-most-two theorem, its unordered endpoint types are only `(0,0)`, `(0,1)`, and `(0,2)`.

The proof record retains a correction: an intermediate lower-edge argument transposed three cover coordinates and suggested surviving phases and a third-count refinement. Independent hand review caught the error before acceptance; the fixtures and refinement were withdrawn. The accepted note derives the corrected table from its six physical old-edge witnesses. No program or mathematical execution used the withdrawn argument. The corrected theorem gives a hand explanation of the historical B target's exclusion without replaying its certificate.

The reviewed [crossing-sum theorem](../work/row-cross-sum-thirty-five.md), with [independent review](../work/row-cross-sum-thirty-five-review.md), gives the improvement-only bound

\[
B=\sum_{i<j}b_{ij}\le35.
\]

Indeed, the four nonnegative triangle deficits sum to `72−2B`; equality at 36 would force the now excluded fully saturated improving branch. This is not a universal bound of 35 on all legal non-improving links.

At `B=35`, the retained crossing theorem gives the following complete necessary list, in analysis edge order `(01,02,03,12,13,23)`. The first row is now closed by the additional reduction and verified finite result described below; the four other rows remain unresolved.

| Crossing vector | Saturated triangles |
| --- | ---: |
| `(7,6,6,5,5,6)` | Three |
| `(7,5,6,6,5,6)` | Two |
| `(6,5,7,7,5,5)` | Two |
| `(6,6,6,6,6,5)` | Two |
| `(5,6,7,7,6,4)` | Two |

Three other aggregate possibilities are excluded by explicit positive definite lower forms using the double-seven center theorem. The list is a necessary count classification, with every physical placement still subject to literal legality. At this boundary, the separately retained unit maximum 80 and score-80 copositivity imply internal total at most nine. Those historical finite premises were not rerun.

## Singular proper face and formal anchor

The reviewed [boundary-face theorem](../work/row-boundary-face.md), with [full review](../work/row-boundary-face-review.md), forbids any actual three-row face with internal counts `(0,3,4)` and all three crossings six. It covers every physical support and placement through literal pair and triple clauses. Its formal four-row control had all proper principal matrices positive semidefinite, final `Q=169`, `K=2681616`, and margin 499; all 24 of its placements are excluded by hand, without a native realization attempt.

The same note proves an exact matrix criterion for dimension at least two: when every proper support is copositive and a codimension-one face has a strictly positive null vector, full copositivity is equivalent to nonnegative coupling of the remaining coordinate to that vector. Proper-support copositivity alone does not force the coupling's sign. The literal proof excludes this particular `043` face; it does not license deleting every singular proper face.

The independently reviewed [zero-endpoint anchors](../work/row-zero-endpoint-anchor.md), with [review](../work/row-zero-endpoint-anchor-review.md), have

\[
A_h=\begin{pmatrix}
2&7&6&6\\7&0&5&5\\6&5&4&6\\6&5&6&h
\end{pmatrix},\qquad h=1,2.
\]

Each has 24 distinct simultaneous placements; the two families are disjoint. Their crossing sum is 35 and their triangle sums are `(18,18,18,16)`. The seven-block endpoint counts are `(2,0)`. Their formal construction controls are

| Target | Final old row cell masses | Q | K | Margin |
| --- | --- | ---: | ---: | ---: |
| C1 | `(56,22,90,36)` | 613 | 127970424 | 1831 |
| C2 | `(11,4,18,9)` | 127 | 1138032 | 373 |

These masses are final, repeated across each row's three old labels; the new mass is one. Both satisfy `(5J−A)w=−2·1`. C1 has positive definite proper principal matrices. C2 has one singular positive semidefinite proper triple, of type `224`, with null vector `(1,2,1)`. Its supplied masses are one quarter of the canonical adjugate vector and already give the stated exact margin. A zero proper minor remains permitted in the exact model.

The anchor audit proves only a displayed-placement restriction: the highest count-two row must use two loops, and its count-four red neighbor must use two ordinary pairs. It establishes neither an actual link nor a complete exclusion of the placements.

## Three-saturated boundary closure

The accepted [three-saturated boundary proof](../work/row-three-saturated-boundary.md), with [full independent review](../work/row-three-saturated-boundary-review.md), reduces every improving link with `B=35` and exactly three saturated triangles to C1 or C2 in one of their 48 physical placements. This is a complete necessary reduction, rather than an inference from testing two examples.

For the unique surviving crossing pattern, write `d_i=5−a_i` and let the positive definite leaf block be `L=[[d_2,−1],[−1,d_3]]`. Completing squares gives the exact noncopositivity test

\[
\eta=d_0-\frac4{d_1}
<R=\frac{d_2+d_3+2}{d_2d_3-1},
\qquad d_0\ge R
\]

where the second inequality is required by the proper face. The minimizing full vector is positive, so this is a copositivity argument, not merely a test of positive definiteness. The endpoint restrictions force `η≥11/5`, whereas two leaf deficits at least two give `R≤2`; hence a leaf has internal count four. The complete remaining endpoint and leaf cases either violate proper-support copositivity, contain the forbidden `043` face, are non-improving, or give precisely C1 and C2. Singular proper triples remain permitted throughout the derivation.

Every actual improving link in the branch would therefore realize a member of the exact union excluded by the new verified UNSAT result. This closes the whole improving three-saturated `B=35` branch. The implication uses both the complete hand reduction and the exact native exclusion; the solver result alone has only its 48-profile scope. The conclusion excludes improvement, not every legal non-improving link with those crossing counts. It does not close cases at smaller crossing sum or the four remaining two-saturated patterns.

The separately accepted [two-two-four face theorem](../work/row-two-two-four-face.md), with [full review](../work/row-two-two-four-face-review.md), proves the unconditional literal implication

\[
a_H=4,\quad a_X=a_Y=2,\quad b_{HX}=b_{HY}=6
\quad\Longrightarrow\quad b_{XY}\le5.
\]

This excludes C2 by its exact `224` all-six proper face in every placement. The proof covers P/E count-four types and both count-two types with literal witnesses, including loop-free replacements for arguments that had needed count-three leaf loops. It was accepted after the native run and supplies a separate hand explanation of C2. C2 remained in the unchanged executed union, and this new face theorem is not needed for the broader deduction from the union exclusion. It does not exclude every singular proper face or arbitrary `224` links with other incident crossing counts.

## New exact realization attempt

The [separate allocation and outcome](../work/row-zero-anchor-experiment.md) concern precisely the 48 C1/C2 placements. Its 16 aggregate CPU seconds, 200000000-byte memory limit, and 20000000-byte per-file limit are new; no unused balance from a previous attempt was carried forward. It permitted one focused preflight, one CaDiCaL call, and at most one conditional DRAT check. Full [static source review](../work/row-zero-anchor-source-review.md) passed before the source freeze in commit `329141f`, including all 170 manifest dependencies and the complete receiver/resource paths.

The model retains the preflighted 1188-variable, 4121-clause frontier base. Forty-eight new selectors add nineteen nonconstant exact-count threshold bounds each, plus one disjunction: observed dimensions are **1236 variables and 5034 clauses**. Each target's zero diagonal omits only its tautological lower bound. New hand theorems are separate premises and were not silently added as clauses.

The focused preflight passed 48 positive suffix controls, 48 all-false controls, 2256 wrong selectors, 912 one-count shifts, and 48 formal arithmetic controls. Forty-eight shifts connect the two families at the differing diagonal under the same placement. These synthetic count controls do not assert a legal primary fixture. SAT would have required full native-CNF validation, canonical base agreement, direct exact profile and weight checks, and the literal receiver's 1820 four-label multisets before independent candidate review. Those candidate paths were not invoked.

The root read the complete preflight record and all recorded controls before the pilot. CaDiCaL exited 20 without censor, and the conditional DRAT-trim check exited zero with exact `s VERIFIED`. The proof is complete at 545980 bytes, both final resource guards passed, and the retained inputs stayed unchanged. The exact-union status is **UNSAT_VERIFIED**. The full [independent execution review](../work/row-zero-anchor-execution-review.md) is **PASS**, covering all 170 source pins, eight matching archives, nineteen runtime artifacts, saved CNF prefix and suffix, control metadata, native terminals, and resource scope without rerunning mathematics.

| Prescribed command | External user CPU | External system CPU | Complete CPU | External wall |
| --- | ---: | ---: | ---: | ---: |
| Preflight | 0.66 | 0.02 | 0.68 | 0.72 |
| Pilot, solver, and proof check | 0.25 | 0.04 | 0.29 | 0.31 |
| Total at displayed precision | 0.91 | 0.06 | **0.97** | 1.03 |

The narrower body samples are 0.635347 and 0.255225 CPU seconds, totaling 0.890572. They overlap the complete-command timers and are not added. The conservative mathematical-process memory bound is `31309824+2·52609024=136527872` bytes, covering controller, one native child, and one synchronous monitor as a sum of individual peaks. It is not a simultaneous whole-launcher RSS measurement and excludes outer shell/time/uv processes. Body samples omit interpreter/import startup and final export/teardown; complete-command timers include those intervals. All output files remained below the cap.

There were two controller commands and two formula generations, one solver, and one proof checker. There was no setup, failed mathematical invocation, retry, historical replay, candidate decoder, or literal receiver. The fixed union included C2 throughout: its separate face proof had not been accepted before execution, and C2 was not retired or replaced. This allocation is terminal; its unused balance authorizes no expanded or repeated attempt.

The retained [preflight result](../work/row-zero-anchor-preflight-result.json), [preflight run](../work/row-zero-anchor-preflight-run.json), [pilot run](../work/row-zero-anchor-pilot-run.json), command timers, and native logs record the result and its resource scope. The CNF SHA-256 is `09692848a36b5aabd0023628dbc8421d7b9505ea696bb4e60dea36ea310b47a5`; the proof SHA-256 is `f1e51f6e1dd7c4fe5a6efb5abe305cfee272436fa540e346c4b22d03c8bcb85e`. No native status alone is used to infer a broader boundary exclusion.

## Historical separation and provenance

The preceding A0/A1/B union also had 48 profiles, but it is a different, terminal experiment. Its retained verified UNSAT result and 1.03 complete-command CPU seconds at displayed precision remain in the previous report. Those certificates and mathematical controls were not replayed, and their timing must not be combined with the new attempt's measurements as though one command interval covered both.

Current accepted hand commits are `412cc69` for all-six geometry, `661fc6e` for internal factorization, `483ba06` for five-row restriction, positive-endpoint geometry, and crossing sum 35, `84c4451` for the `043` boundary face and zero-endpoint formal controls, and `c0ab8d8` for the complete three-saturated reduction and `224` face exclusion. Source commit `329141f` separately froze the new exact union; evidence commit `4785af5` retained its nineteen runtime artifacts, final allocation, and execution review. The final [ledger](../work/row-zero-boundary-ledger.json) pins frozen proof, review, source, and runtime artifacts together with prior canonical report identities. Mutable README and strategy files are outside that pin set.

Lacia assembled this report by source reading and metadata inspection. No mathematical execution, source import, solver, proof checker, or historical arithmetic replay was performed for this writing task. The full four-row route and the ordinary counterexample objective remain open. The branch exclusions above apply only at their stated scopes. No actual strict-density construction has been found in the remaining patterns.
