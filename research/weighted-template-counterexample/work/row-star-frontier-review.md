# Saturated row star frontier review

## Status

Lacia independently reviewed the complete [saturated row star frontier](row-star-frontier.md), the preceding [geometry argument](row-count-geometry.md), and the literal `present()` predicate in [the frozen row-link model](row-link-model.py), after reading the full exploration entry. The reviewed main-note SHA256, supplied by the lead, is `ebb11ecbe4fa910f973ee1cfe4f44fb1f77e74e7dd988f3dfa7958a5d8e982bb`. The mathematical review is PASS, with no outstanding blocker.

The review covers every three-row support and every center position, the explicit positive-semidefinite plus entrywise-nonnegative decomposition, and the necessary diagonal-loss bounds. One bounded independent analytic subagent checked every lowest-center case and both new RRB five-triple lists. This review used source reading and hand reasoning only: no mathematical program, enumeration, model import, native solver, proof checker, or determinant evaluation was run. Only this new review was written; prior notes and frozen implementations were not edited.

## Pair phase

A row of diagonal count four has type P, with one ordinary pair and two loops, or type E, with two ordinary pairs and no loops. At cross count six, the three available zero cells exclude equal endpoint types. The main note's PP contradiction uses four distinct loop-forced cells. Its EE contradiction correctly forces the zero set `20,01,12`, which permits no ordinary lower pair. An upper red E row allows at most one diagonal zero, whereas a lower blue P row requires two; thus an opposite-color saturated pair must have P above E.

For an upper red P row with ordinary pair `e_0`, the internal repeated-label constraints leave loops 0 and 2. They force zeros `02,21`. The remaining ordinary-pair condition and the lower E row's need for a zero in each matrix row force the third zero `11`. The lower ordinary pairs are then exactly `e_0,e_1`.

For upper red E with ordinary pairs `e_0,e_1`, the lower P endpoint must be red. The three cyclic lower-pair positions in the main note are exhaustive. Position zero gives zero set `20,11,12`; positions one and two leave one required zero row unsatisfied. Therefore the displayed transpose relation and both phase transfers are correct:

\[
T_R(i)=\{e_i,e_{i+1}\},\qquad
T_B(i)=\{e_i,e_{i-1}\}.
\]

Column reflection together with color exchange preserves the literal predicate, including its final exception. These phase formulas apply as necessary conditions in either endpoint order. No sufficiency assertion for a whole legal link is needed.

## Star

After the stated reflection normalization, the four actual three-row supports have ordered color types RBR, RBB, or RRB. None is monochromatic. This exhausts the color cases without asserting a row-order symmetry of the full seed.

An E center cannot be highest. Its highest P leaf can therefore be normalized to red with ordinary pair `e_0` and loops 0 and 2. The other P leaf has the same ordinary pair if red, or ordinary pair `e_1` if blue; either way its loops are again 0 and 2. The leaf cross block has four distinct loop-forced zeros, namely `02,21` together with `20,12` or `00,22`. The highest leaf's ordinary pair requires a fifth zero in `01` or `11`. This verifies every E-center case, including the possible middle and lowest centers.

For a highest P center and a blue middle row, the four listed old triples force leaf zeros `00,02,20,22`. The additional triple `B_1 B_2 C_1` is present because its highest repeated-column vertex is blue, its singleton is the permitted successor, and both occupied columns have highest color blue. Its selected ordinary pair forces an additional zero in `11` or `21`. This covers RBR and RBB.

For the remaining RRB cases, the following table independently checks both incident selected pairs for every claimed forced zero. Pair coordinates follow the displayed block orders.

| Center | Old triple | Incident selected pairs | Forced leaf zero |
| --- | --- | --- | --- |
| Highest A | `A_2 B_0 C_0` | `AB=20`, `AC=20` | `BC=00` |
| Highest A | `A_1 B_0 C_2` | `AB=10`, `AC=12` | `BC=02` |
| Highest A | `A_0 B_1 C_1` | `AB=01`, `AC=01` | `BC=11` |
| Highest A | `A_1 B_2 C_0` | `AB=12`, `AC=10` | `BC=20` |
| Highest A | `A_1 B_2 C_2` | `AB=12`, `AC=12` | `BC=22` |
| Middle B | `A_0 B_2 C_0` | `AB=02`, `BC=20` | `AC=00` |
| Middle B | `A_0 B_1 C_2` | `AB=01`, `BC=12` | `AC=02` |
| Middle B | `A_1 B_0 C_1` | `AB=10`, `BC=01` | `AC=11` |
| Middle B | `A_2 B_1 C_0` | `AB=21`, `BC=10` | `AC=20` |
| Middle B | `A_2 B_1 C_2` | `AB=21`, `BC=12` | `AC=22` |

In each five-row block of this table, the second and fourth old triples use all three columns. In each other triple, the highest repeated-column vertex is red and the singleton lies in its predecessor column. Both occupied-column highest vertices are red, so the final exception does not remove these triples. Every displayed incident pair avoids the prescribed cross-zero set. Each case therefore forces the five distinct leaf zeros `00,02,11,20,22`.

A middle P center can occur only in normalized RRB order, and a lowest P center would require a monochromatic triple. These observations exhaust the remaining center positions. Consequently the universal implication is established:

\[
\boxed{a_r=a_s=a_t=4,\quad b_{rs}=b_{rt}=6
\quad\Longrightarrow\quad b_{st}\le4.}
\]

## Copositivity

On a subset I of diagonal-four rows, the ordered pair bound gives `b_rs≤6`, so every off-diagonal entry of `C_I=5J-A_I` is at least minus one. Its negative graph has an edge exactly at `b_rs=6`, and the pair-type argument makes this graph bipartite, with P and E as its parts.

For each connected component H, let `s_H` equal plus one on its P vertices, minus one on its E vertices, and zero elsewhere. The main note's matrix

\[
B=\sum_Hs_Hs_H^{\mathsf T}
\]

is positive semidefinite and has the same unit diagonal as `C_I`. Across components its entries are zero, and `C_I` has nonnegative entries there. Within a component, an opposite-type entry of B is minus one, which is at most the corresponding entry of `C_I`.

For two distinct same-type vertices in a component, bipartiteness makes their shortest-path length positive and even. Since the whole support has at most four vertices, that simple path has length at most three, hence exactly two. Their common neighbor supplies the universal star premise, so their cross count is at most four and their `C_I` entry is at least one, the corresponding B entry. This proves every entry of `N=C_I-B` is nonnegative, including disconnected graphs and isolated vertices.

Therefore

\[
z^{\mathsf T}C_Iz
=\sum_H(s_H^{\mathsf T}z)^2+z^{\mathsf T}Nz\ge0
\qquad(z\ge0).
\]

This closes every diagonal-four support on the four-row seed. The conclusion is copositivity; the nonnegative remainder need not be positive semidefinite. The proof specifically uses the four-vertex limit and does not establish the same decomposition for arbitrary larger seeds.

## Diagonal loss

If `a_r=5`, the ordered pair inequality gives `b_rs≤5` for every other row. Hence `C_rr=0` and every incident cross term contributes nonnegatively on a nonnegative mass vector. Deleting all such coordinates cannot increase the quadratic form, so a negative direction remains negative after their deletion.

The retained pair copositivity lemma excludes a negative vector supported on one or two rows. A retained negative support must therefore use at least three rows with counts at most four. The diagonal-four result proves that at least one of them has count at most three. All other rows have count at most five. Thus every strictly improving legal link satisfies

\[
\boxed{\sum_{r=0}^3a_r\le3+4+4+5=16.}
\]

A negative three-row support has selected diagonal sum at most 11. A minimal negative support using all four rows cannot contain a diagonal-five row, because removing it would preserve negativity on a smaller support; its diagonal sum is therefore at most 15. These are correctly stated as necessary conditions for improvement, not bounds on arbitrary legal-link diagonal sums.

The review confirms the absence of a uniform-score assumption in this structural argument. It does not settle supports containing smaller diagonal counts, alter a solver cutoff, certify an improving link, or resolve the original Turán problem.
