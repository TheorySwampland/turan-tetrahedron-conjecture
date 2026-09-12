# Count-four triangle extension

## Result and scope

Let H,Q,O,X be the four actual physical rows of the fixed ordered RBRB seed. Every legal old-pair link satisfies

\[
\begin{gathered}
a_H=4,\qquad a_Q=3,\qquad a_O=2,\\
b_{HQ}=b_{HO}=b_{HX}=b_{OX}=6
\quad\Longrightarrow\quad b_{QO}\le4.
\end{gathered}
\tag{1}
\]

X's internal choices and the crossing QX are unrestricted. Thus the formal crossing-sum-thirty-three target with internal counts `(4,1,2,3)` in order `(H,X,O,Q)`, an all-six HXO triangle, HQ six, XQ four, and OQ five has no actual legal realization in any physical placement.

The proof is a literal four-row restriction. In particular, it does not assume a stronger three-row bound: one configuration with a two-loop O and ordinary-pair Q has only four initially forced QO zeros and must be closed using X. The conclusion uses no improvement hypothesis, row weights, unit score, or permutation symmetry of the physical seed.

Lacia read the complete entry, the [structural extension report](../output/row-structural-extension-report.md), and the literal [old-edge predicate](row-link-model.py) as text. The proof uses the accepted mask catalogues and witness tables in the [count-six star theorem](row-star-six-boundary.md), [one-two-three-four proof](row-one-two-three-four.md), and their independent reviews. The P, E/ordinary, and E/three-loop cases were developed and checked by independent hand analysts. A separate [full review](row-four-two-three-extension-review.md) audits the final primary. No mathematical program, source import, AST processing, compilation, enumeration program, native call, or historical replay was executed. No older file is changed and no execution is allocated.

## Literal preparation

The route keeps the old twelve-label RBRB seed and all its old edges, and adds one label through an old-pair link while omitting every repeated-new-label edge `xxi`. For each old triple, including repeated labels, at least one of its three link pairs must be missing. A selected loop or ordinary pair therefore supplies necessary zero cells in crossing blocks.

Columns are in `Z/3Z`; write `e_i={i,i+1}`. A loop has count one, an ordinary pair count two. A count-four row has type P, one ordinary pair and two loops, or E, two ordinary pairs without loops. A count-three row has type L, three loops, or type Q, one ordinary pair and one allowed loop. A count-two row has two loops or one ordinary pair.

All crossing masks below list missing pairs and retain their stated orientation. For an upper red row, an upper `e_i` requires zeros in columns `i+1,i−1` within rows `i,i+1`; a lower `e_i` requires zeros in rows `i+1,i−1` within columns `i,i+1`. With an upper blue row the required column or row set is `i,i−1`. The color in the lower-pair rule is still the upper row's color.

An upper red loop i forces `(i,i−1)` and upper blue forces `(i,i+1)`. A lower same-color loop j forces `(j−1,j)` beneath red or `(j+1,j)` beneath blue. A lower opposite-color loop forces `(j,j)`. Upper and lower loop zeros occupy disjoint cyclic-offset permutations. A red row with `e_i` cannot select loop `i+1`; a blue row cannot select loop i.

These are the repeated-label and ordinary-pair rules derived from the exact predicate in the retained proofs. For the additional witnesses here, all-column triples are old directly, and same-column triples are old when their highest two colors differ. A two-column old triple has a predecessor singleton for red highest repeated-column color, or a successor for blue. The final deletion additionally needs highest left-column color blue, highest right-column color red, and equal bottom two columns. Every such witness below retains the color and bottom-column check.

Cyclic column rotation and simultaneous reflection with color exchange preserve the predicate without reordering physical rows. Normalize H red. The possible full color orders are

\[
(H_R,B,R,B),\quad(B,H_R,B,R),\quad
(R,B,H_R,B),\quad(B,R,B,H_R).
\tag{2}
\]

We assume `b_QO≥5` and derive a contradiction. The QO block then has at most four zeros; the OX block, with count six, has exactly three.

## Center P

Normalize H with pair `e_0` and loops `0,2`. The complete H-oriented masks at crossing six are

\[
\begin{array}{c|c}
\text{red neighbor in either order, or blue below H}
&Z=\{02,01,21\},\quad N=\{02,11,21\}\\
\text{blue neighbor above H}
&J_0=\{00,22,02\},\quad J_1=\{00,22,12\}.
\end{array}
\tag{3}
\]

H's loops force two listed cells, and its pair forces the third, so this catalogue has no neighbor-interior premise. A three-loop Q would force five loop zeros together with H. The remaining Q phase is red with pair `e_1`, loop 1, and mask Z, or blue below H with pair `e_0`, loop 1, and mask N. Blue Q above H is impossible: `J_0` permits only loop 2 and no ordinary pair, whereas `J_1` permits only ordinary pair `e_2` and no loop.

If HO is normal, the accepted four-corner table in the star proof forces QO zeros `00,02,20,22`. Q's loop 1 forces `10`, `11`, or `12` in Q-to-O orientation, outside those corners. This already contradicts `b_QO≥5`.

Thus O is blue above H. Since O has count two, (3) forces its ordinary pair `e_2` and mask `J_1`; two loops are unavailable. The following table gives complete exceptional witnesses. Tuples are `(H,Q,O)`, and all forced cells are Q-to-O:

| Q position and color | Old triples through H | Forced QO zeros |
| --- | --- | --- |
| Blue below H | `012,120,201,100,121` | `12,20,01,00,21` |
| Red above O | `201,120,111,002,221` | `01,20,11,02,21` |
| Red below O | `201,120,111,121` | `01,20,11,21` |

Every H incidence is selected under the stated masks. All-column entries are immediate old edges. In the first line, `O_0H_1Q_0` is an allowed blue-successor triple whose bottom columns differ, and `O_1H_1Q_2` has both highest occupied-column colors blue. In the second line, the two extra predecessor witnesses have Q as their red highest repeated-column vertex, singleton O in its predecessor column, and different bottom columns. The same-column `111` witnesses have differently colored highest two rows. In the third line, `O_1Q_2H_1` or `O_1H_1Q_2` is a blue-successor triple with different bottom columns, covering either order of H and Q below O.

The first two lines give five zeros. In the third, O's selected `e_2` supplies a fifth through the all-column old triple `O_2O_0Q_1`: zero `12` or `10` is required in Q-to-O orientation, and neither is among the four listed cells. These cases exhaust all actual Q positions. Thus center P already gives the stronger three-row implication `HQ=HO=6 ⇒ QO≤4` under the present counts, independently of X.

## Center E and ordinary-pair Q

Normalize H red with pairs `e_0,e_1`. Its complete H-oriented masks are

\[
\begin{aligned}
A&=\{12,01,10\},&B&=\{12,01,20\},\\
K&=\{12,11,10\},&T&=\{12,11,20\},\\
\overline A&=\{10,12,21\},&\overline B&=\{10,02,21\},\\
V&=\{10,02,11\}.&&
\end{aligned}
\tag{4}
\]

A red neighbor in either order, or blue below H, has one of A,B,K,T; blue above H has one of `\overline A,\overline B,K,V`. These come directly from H's two ordinary-pair demands. A selected neighbor ordinary pair forces T with `e_0` in a normal position, or V with `e_1` when blue above H.

For later use, the permitted loops of a red normal neighbor in masks A,B,K,T are respectively `{1,2}`, `{0,1,2}`, `{2}`, and `{0,2}`. Only T permits an ordinary pair. A blue neighbor below H can select a loop only at 1, in K or T, and an ordinary pair only in T. Therefore a count-two blue neighbor below H must have the ordinary pair. Ordinary Q has loop 0 or 2 when red, loop 1 when blue below H, and loop 0 or 2 when blue above H.

### The usual local positions

The following positions are closed by the accepted star proof's literal four-zero tables and one further Q ordinary-pair requirement. The other neighbor's mask is unrestricted within (4).

| Position | Four forced zeros and orientation | Q ordinary-pair demand outside them |
| --- | --- | --- |
| H highest | Q-to-O `12,21,20,02` | `01/11` or `00/10`, according to upper color |
| Upper leaf blue, H middle | Upper-to-lower `00,22,01,12` | Upper Q: `11/21`; lower Q: `20/21` |
| H lowest, Q red and O blue | Q-to-O `00,22,10,21` | Q above: `01/11`; Q below: `02/12` |
| H lowest, Q blue and O red | Q-to-O `22,00,12,01` | Q above: `11/21`; Q below: `10/20` |

Here a slash denotes alternatives for one necessary additional zero. The retained proof checks the selected incidences, ordinary-pair transposes, and final deletion for every row in this table; its local claims do not require a third saturated H-neighbor. Thus each listed position forces at least five QO zeros.

If H is lowest and both leaves are blue, Q has inverse mask V and pair `e_1`. The old tuples

\[
(Q,O,H)=010,\ 100,\ 202,\ 022
\tag{5}
\]

force Q-to-O zeros `01,10,20,02` for every inverse O mask. Each witness has blue highest repeated-column color, a blue successor singleton, and blue highest colors in both occupied columns, so no final deletion occurs in either leaf order. Q's `e_1` requires `11` or `21` in this orientation, whether Q is upper or lower. This is a fifth zero.

### Red upper leaf, H middle, blue lower leaf

Only actual orders with red upper leaf and blue lower leaf remain. If Q is upper, then O is blue below H and has pair `e_0`, mask T. Q also has normal T and pair `e_0`. The old tuples

\[
(Q,H,O)=002,\ 200,\ 102,\ 201
\tag{6}
\]

force QO zeros `02,20,12,21`. The first two use a red highest repeated-column position and predecessor singleton, with different bottom columns or two red highest occupied-column colors; the last two have all columns. Q's upper-red pair demands `01` or `11`, giving five zeros.

Suppose instead the actual order is `O_R,H_R,Q_B`. Q has pair `e_0`, loop 1, and mask T. Tuples `(O,H,Q)=002,200,201` force O-to-Q zeros `02,20,21`, by the same literal checks. The old repeated-label triple `O_1Q_1Q_1` supplies `11`. Thus

\[
Z_{OQ}\supseteq F=\{02,20,21,11\}.
\tag{7}
\]

If HO is T, the all-column triple `O_1H_0Q_2` adds `12`, outside F. This covers an ordinary O as well as a two-loop O with that mask. A count-two O in A has loops 1,2; any two-loop choice in B containing loop 1 also forces `OQ_10` through its upper-red loop rule, outside F. K cannot supply count two. The **only remaining local phase** is therefore

\[
O_R,H_R,Q_B,\qquad
Z_{HO}=B,\quad O\text{ has loops }0,2,\quad Z_{HQ}=T.
\tag{8}
\]

No fifth QO zero is asserted from this three-row phase. The mask B omits `H_0O_1`, so the additional all-column witness used for T is unavailable. This is why the fourth row must be retained.

### Closing the retained phase

The full alternating order in (2) extending (8) is necessarily

\[
O_R,X_B,H_R,Q_B.
\tag{9}
\]

O's loops 0,2 force O-to-X zeros `02,21`. Every inverse H-to-X mask in (4) selects `00,22`, and H-to-O mask B also selects its diagonal cells. Therefore the old same-column triples

\[
O_0X_0H_0,\qquad O_2X_2H_2
\tag{10}
\]

force OX zeros `00,22`, since the highest two colors O,X differ. These four distinct zeros imply `b_OX≤5`, contradicting its assumed count six. This argument uses neither X's interior nor QX. It closes the retained exception and completes center E with an ordinary-pair Q.

## Center E and a three-loop Q

Call the three-loop leaf L. If O has two loops, their five loop-forced zeros are distinct and already give `b_LO≤4`. Hence O has an ordinary pair, with normal mask T or inverse mask V. Red L has H-oriented mask B in either order; blue L is possible only above H, with mask `\overline B`.

The accepted E/L section of the star theorem gives the complete twelve-order local table without using an O loop. Its literal witnesses exclude `b_LO≥5` except in the two orders

\[
L_R,H_R,O_B,\qquad H_R,L_R,O_B.
\tag{11}
\]

In each retained order only four LO zeros `D_-∪{12}`, where `D_-={02,10,21}`, are asserted. The proof here does not strengthen that local table or borrow an absent O loop.

The full alternating orders extending (11) are `H_R,X_B,L_R,O_B` and `L_R,X_B,H_R,O_B`. In both, O is blue below H with mask T and ordinary pair `e_0`.

For the first order, the old tuples

\[
(H,O,X)=012,\ 221,\ 020,\ 002
\tag{12}
\]

force O-to-X zeros `12,21,20,02` for every normal H-to-X mask. The first triple has all columns; the others have red H as highest repeated-column vertex and its predecessor singleton, with different bottom two columns. No final deletion occurs.

For the second order, the old tuples

\[
(X,H,O)=000,\ 222,\ 021,\ 102
\tag{13}
\]

force X-to-O zeros `00,22,01,12` for every inverse H-to-X mask. The first two have differently colored highest two rows; the others have all columns. In both tables every H incidence is selected. Four zeros already contradict `b_OX=6`.

Indeed, O's lower ordinary pair beneath blue X additionally requires `00` or `10` in the first O-to-X orientation, or `20` or `21` in the second X-to-O orientation, giving five zeros. This stronger observation is unnecessary for (1); the four-zero contradiction suffices. X's internal count and LX remain unused. All center and leaf internal types and actual physical positions have now been covered, proving (1).

## Formal target interface

In role order `(H,X,O,Q)`, the target has

\[
C=\begin{pmatrix}
1&-1&-1&-1\\
-1&4&-1&1\\
-1&-1&3&0\\
-1&1&0&2
\end{pmatrix},\qquad
C(8,2,3,3)^{\mathsf T}=(0,0,-1,0)^{\mathsf T}.
\tag{14}
\]

Its full determinant is minus one, its proper triple determinants in lexicographic order are `2,3,1,19`, and all proper pair determinants are positive. Its displayed positive direction gives quadratic value minus three. It is consequently a valid noncopositive formal matrix with positive definite proper principals; it cannot be discarded merely by a determinant or proper-support shortcut.

The count matrix has internal counts `(4,1,2,3)`, crossing sum thirty-three, HXO and HQ crossings as in (1), QO five, and QX four. Equation (1) therefore excludes every actual physical placement. The X count one and QX count four are not needed for the literal obstruction.

This note supplies the realization obstruction for that target and the universal implication (1). Completeness of a larger triangle-attachment classification is a separate matrix argument and is not asserted here. No candidate, native computation, or complete ordinary-density resolution is supplied.
