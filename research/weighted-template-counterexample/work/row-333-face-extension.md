# All-six count-three face

## Result and scope

No actual legal old-pair link on the fixed ordered RBRB seed has a three-row face with

\[
a_A=a_B=a_C=3,
\qquad b_{AB}=b_{AC}=b_{BC}=6.
\tag{1}
\]

The conclusion covers every physical three-row support. It is stronger than the proposed bound on the sum of crossings from such a face to the fourth row: the face itself is impossible, so there is no legal extension with external crossing sum sixteen. The proof does not classify equality links as clones and does not require an improvement assumption, row weights, a determinant condition, or a fourth-row internal count.

The six singular formal types in the [crossing-sum-thirty-four classification](row-crossing-34-low.md) contain exactly this face. Thus all six, representing 72 physical matrix placements in that list, are excluded by (1). Three have outside crossing column `(6,6,4)` and three have `(6,5,5)`, in their respective role orders. This conclusion concerns those six types; it does not settle the other formal matrices or the ordinary strict-density counterexample objective.

Lacia read the complete entry, the current formal classification, the [proper-support closure](row-triple-closure.md), and the literal [old-edge predicate](row-link-model.py) as text. The local rules below agree with the retained [two-row rules](row-two-two-four-face.md) and [triangle-cover geometry](row-seven-center.md). Two independent hand analyses developed and checked the usual and exceptional support cases; a separately written [full review](row-333-face-extension-review.md) checks the complete proof. No mathematical program, import, AST processing, enumeration program, model generation, native call, or historical replay occurred. No older source is changed and no execution is allocated.

## Literal rule

Rows retain their actual highest-to-lowest physical order. Columns lie in `Z/3Z`; write `e_i={i,i+1}` for an ordinary within-row pair. A selected loop contributes one to a row's internal count, and an ordinary pair contributes two. In an oriented block UV, a zero cell `ij` denotes the missing pair `U_iV_j`.

For every old triple `(u,v,w)`, legality requires at least one of its three link pairs to be missing. Repeated labels remain present in this rule. In particular an old triple `(u,u,v)` together with a selected loop at u forces the cross pair uv missing.

The predicate gives the following necessary two-row rules. The ordinary-pair rule depends on the upper row's color, including when the selected ordinary pair lies in the lower row.

| Upper-row color | Selected upper pair `e_i` | Selected lower pair `e_i` |
| --- | --- | --- |
| Red | A zero in each column `i+1,i−1`, within rows `i,i+1` | A zero in each row `i+1,i−1`, within columns `i,i+1` |
| Blue | A zero in each column `i,i−1`, within rows `i,i+1` | A zero in each row `i,i−1`, within columns `i,i+1` |

For each ordinary pair, one requirement uses the all-column old triple and the other uses the allowed predecessor or successor singleton. When the pair lies below the singleton, the bottom two columns differ. When the pair lies above it, the occupied-column highest colors agree. These observations prevent the predicate's final deletion from removing the triples used in the table.

The loop rules, with each displayed cell oriented upper to lower, are:

| Selected loop | Forced zero |
| --- | --- |
| Upper red at i | `(i,i−1)` |
| Upper blue at i | `(i,i+1)` |
| Lower red at j, upper red | `(j−1,j)` |
| Lower blue at j, upper blue | `(j+1,j)` |
| Lower at j, upper of the opposite color | `(j,j)` |

The first four use the permitted predecessor or successor repeated-label triple; the last uses a same-column triple whose highest two colors differ. The same final-deletion checks apply. Upper-loop and lower-loop zeros always belong to different cyclic-offset permutations of the block, so they are distinct even if their loop columns coincide.

A red row containing `e_i` cannot select loop `i+1`; a blue row cannot select loop i. These forbidden combinations are old repeated-label triples within that row. Therefore a count-three row is either L, with all three loops and no ordinary pair, or Q, with one ordinary pair and one of its two allowed loops. If its loop column is ℓ, the Q ordinary-pair possibilities are

\[
\begin{array}{c|c}
\text{row color}&\text{ordinary pair}\\ \hline
R&e_\ell\text{ or }e_{\ell+1}\\
B&e_{\ell-1}\text{ or }e_{\ell+1}.
\end{array}
\tag{2}
\]

No L row can occur under (1): its three loops force three distinct zeros in any incident block, while the other count-three row has a loop forcing a fourth, disjoint zero. This contradicts that block's crossing count six. Hence all three rows are Q.

## Cover equality and loop column

Cyclic column rotation and simultaneous column reflection with color exchange preserve the literal predicate without changing row order. The physical supports `012`, `013`, and `123` therefore have normalized ordered colors RBR, RBB, and RBR respectively. Call them the usual supports. The remaining support `023` has ordered colors RRB and is treated directly.

On a usual support, the nine triples

\[
(A_a,B_b,C_c),\qquad a+b+c=0\pmod3,
\tag{3}
\]

are old: they comprise six all-column triples and three same-column triples with different highest two colors. On the exceptional RRB support the nine old covering triples instead satisfy

\[
a+b+c=2\pmod3.
\tag{4}
\]

These are the predecessor triples with two equal columns; their highest repeated-column row is red, and the final deletion is absent. In either cover every cross pair occurs exactly once, because its two columns determine the third. Under (1) the three crossing blocks contain exactly nine zeros in total. Every old cover triple must contain a zero, so **each of the nine cover triples contains exactly one zero**. In particular two distinct missing pairs cannot belong to the same cover triple.

Write a,b,c for the loop columns of A,B,C. On either usual support their six forced loop zeros occupy these cover triples:

| Loop row | Two covered triples, in ABC column order |
| --- | --- |
| A | `(a,a−1,a+1)`, `(a,a+1,a−1)` |
| B | `(b,b,b)`, `(b−1,b,b+1)` |
| C | `(c,c,c)`, `(c−1,c+1,c)` |

The C-loop zeros lie in different blocks for bottom red and bottom blue, but their cover triples are exactly the same displayed pair. Cover equality gives `b≠c`, because otherwise the same-column triple receives two zeros. It also gives `b≠a+1` and `c≠a+1`, because either equality makes the indicated all-column triple coincide with one of the A-loop triples. Thus

\[
\{b,c\}=\{a,a-1\}.
\tag{5}
\]

On RRB, the corresponding table is

| Loop row | Two covered triples |
| --- | --- |
| A | `(a,a−1,a)`, `(a,a,a−1)` |
| B | `(b−1,b,b)`, `(b,b,b−1)` |
| C | `(c,c−1,c)`, `(c−1,c,c)` |

Equality of a and b duplicates the singleton-C triple; equality of a and c duplicates the singleton-B triple; equality of b and c duplicates the singleton-A triple. Therefore a,b,c are pairwise distinct. Rotate columns to normalize `a=0`. The only necessary loop phases are consequently

\[
\begin{array}{c|c}
\text{usual support}&(0,0,2),\ (0,2,0)\\
\text{RRB support}&(0,1,2),\ (0,2,1).
\end{array}
\tag{6}
\]

This reduction uses actual missing pairs and exact cover equality, rather than a classification of aggregate equality matrices.

## Usual support

First consider an upper red Q and lower blue Q with equal loop column zero. Their loop zeros are `02,00`. The upper ordinary pair is `e_0` or `e_1` by (2). Pair `e_1` would need two more zeros, in columns two and zero but outside the existing row-zero cells, and is impossible with only three zeros total. Pair `e_0` instead requires the third zero to be `01` or `11`.

The lower blue pair is `e_2` or `e_1`. Under the upper-red row rule, `e_2` requires its third zero in `10,12`; `e_1` requires it in `21,22`. Neither choice meets `01,11`. Thus an opposite-color block in this order with equal Q-loop columns cannot have crossing count six.

For RBB, (5) makes one lower blue loop equal the upper red loop. Its incident block is impossible by the preceding paragraph. For RBR, phase `(0,0,2)` has the same contradiction in AB. Only RBR phase `(0,2,0)` remains.

In that phase the initial loop zeros are

\[
Z_{AB}\supseteq\{02,22\},\qquad
Z_{AC}\supseteq\{02,20\},\qquad
Z_{BC}\supseteq\{20,00\}.
\tag{7}
\]

The possible ordinary pairs are A:`e_0,e_1`, B:`e_1,e_0`, and C:`e_0,e_1`. In AB, lower pair B:`e_0` would need zeros in two further rows, since `02,22` meet neither required column condition. Hence B has `e_1`.

For AC the upper-red and lower-red pair requirements give exactly these possibilities:

| A pair | C pair | Third AC zero |
| --- | --- | --- |
| `e_0` | `e_0` | `11` |
| `e_1` | `e_1` | `22` |

To check the whole table, A:`e_0` requires `01` or `11`, while A:`e_1` requires `12` or `22`. C:`e_0` requires `10` or `11`, while C:`e_1` requires `21` or `22`. The only nonempty intersections are the two displayed entries.

In BC the upper row is blue. C:`e_1` would require zeros in rows one and zero, within columns one and two; neither initial cell `20,00` supplies either requirement. This needs two further zeros and is impossible. Thus C has `e_0`, A has `e_0`, and AC has its third zero `11`.

The A pair in AB now requires zero `01` or `11`. Cell `AB_01` belongs to old cover triple `012`, already missing `AC_02`. Cell `AB_11` belongs to cover triple `111`, already missing `AC_11`. Either choice violates the exactly-one-zero rule. This excludes the last RBR phase. Reflection and color exchange also exclude physical BRB support `123`.

## Exceptional RRB support

Here both upper colors in all three blocks are red, so the red ordinary-pair row rules apply throughout. The two loop phases in (6) give:

| Loop phase | Initial AB zeros | Initial AC zeros | Initial BC zeros |
| --- | --- | --- | --- |
| `(0,1,2)` | `02,01` | `02,22` | `10,22` |
| `(0,2,1)` | `02,12` | `02,11` | `21,11` |

Each block has exactly one further zero.

### Loop phase `(0,1,2)`

The ordinary possibilities from (2) are A:`e_0,e_1`, B:`e_1,e_2`, and C:`e_1,e_0`. The initial AB zeros both lie in row zero; A:`e_1` would require two additional zeros and is impossible. The initial AC zeros both lie in column two; C:`e_0` would require two additional zeros and is impossible. The initial BC zeros supply neither required column condition for B:`e_2`, again requiring two additional zeros. Therefore the pairs are forced to be

\[
(e_A,e_B,e_C)=(e_0,e_1,e_1).
\tag{8}
\]

The still-unmet ordinary-pair conditions are exactly

\[
z_{AB}\in\{21,22\},\qquad
z_{AC}\in\{01,11\},\qquad
z_{BC}\in\{01,02\},
\tag{9}
\]

where z denotes the third zero in that block. The following cover conflicts force the first two choices:

* `AB_21` lies in cover triple `212`, already missing `AC_22`. Hence `z_AB=22`.
* `AC_01` lies in cover triple `011`, already missing `AB_01`. Hence `z_AC=11`.

But `BC_01` lies in cover triple `101`, already missing the now-forced `AC_11`, while `BC_02` lies in cover triple `002`, already missing the initial `AC_02`. Both remaining choices in (9) violate cover equality. This phase is impossible.

### Loop phase `(0,2,1)`

Now (2) gives A:`e_0,e_1`, B:`e_2,e_0`, and C:`e_0,e_2`. In AB, B:`e_0` would need two additional zeros. In AC, A:`e_1` would need two additional zeros. In BC, C:`e_2` would need two additional zeros. Thus the forced ordinary pairs and their remaining requirements are

\[
(e_A,e_B,e_C)=(e_0,e_2,e_0),
\tag{10}
\]

\[
z_{AB}\in\{01,11\},\qquad
z_{AC}\in\{20,21\},\qquad
z_{BC}\in\{20,00\}.
\tag{11}
\]

Here `AB_01` belongs to cover triple `011`, already missing initial `BC_11`, so `z_AB=11`. Also `AC_21` belongs to cover triple `221`, already missing initial `BC_21`, so `z_AC=20`.

Finally, `BC_20` lies in cover triple `020`, already missing initial `AB_02`; `BC_00` lies in cover triple `200`, already missing the now-forced `AC_20`. Neither choice in (11) is possible. This closes the second exceptional phase and completes the proof of (1).

## Consequence for the formal boundary

All possible internal types, both necessary loop phases on each normalized support, and every physical support have been covered. The argument uses only necessary ordinary-pair and repeated-label clauses together with one actual nine-triple cover per support. Extra old triples can only add restrictions. No cross-only cover assignment is promoted to a legal face without checking its internal pairs, and no physical row permutation is used.

The three one-block-four types with deficits `(2,2;2,s)`, `s=3,4,5`, contain the forbidden `333` face. So do the three adjacent-five types `(2,q,2,2)`, `q=3,4,5`. Each has twelve distinct physical placements in the retained formal list, giving `6·12=72` exclusions. Their negative coupling to a positive null vector was a valid formal mechanism, but its required face has no literal realization. Proper-support copositivity alone did not give this exclusion.

The remaining formal types, all with positive definite proper faces in that classification, need separate analysis. No native search, candidate receiver, certificate replay, or enlarged allocation follows from this hand theorem.
