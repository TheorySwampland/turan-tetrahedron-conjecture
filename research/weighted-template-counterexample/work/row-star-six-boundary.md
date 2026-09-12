# Count-six star boundary

## Result and scope

Let H,Q,O,X be the four actual physical rows of the fixed RBRB seed. Every legal old-pair link satisfies

\[
\begin{gathered}
a_H=4,\qquad a_Q=3,\qquad a_O=2,\\
b_{HQ}=b_{HO}=b_{HX}=6
\quad\Longrightarrow\quad
\min(b_{QO},b_{QX},b_{OX})\le4.
\end{gathered}
\tag{1}
\]

There is no hypothesis on X's internal choices. In particular, the three formal stars with hub count four, leaf counts `(3,2,2)`, `(3,2,1)`, or `(3,2,0)`, all hub crossings six and all leaf crossings five, have no actual legal realization. The proof covers both internal types of H and every physical center position. It assumes neither a permutation symmetry of the physical rows nor an improvement or unit-score condition.

The route retains the twelve-label ordered RBRB seed and all its old edges, gives equal cell masses within a row when forming a count matrix, and adds one new label by its old-pair link while omitting repeated-new-label edges `xxi`. This theorem is a literal restriction on that link. It does not settle all crossing sums at most thirty-three or provide an ordinary strict-density counterexample.

Lacia read the complete entry, the [current crossing-sum-thirty-four report](../output/row-crossing-34-report.md), and the literal [old-edge predicate](row-link-model.py) as text. The saturated pair catalogues and earlier witness tables in [one-two-three-four](row-one-two-three-four.md), [three-three-four](row-three-three-four.md), and [high-centered equality](row-high-centered-equality.md) are used with their actual row-order restrictions. The P and E cases were developed and checked by separate hand analysts. The complete proof has a separately authored [full review](row-star-six-boundary-review.md). No mathematical program, import, AST processing, compilation, enumeration program, native call, or historical replay was used; no older file is changed and no execution is allocated.

## Literal preparation

Write `e_i={i,i+1}` for an ordinary within-row pair, with columns in `Z/3Z`. A loop contributes one to an internal count and an ordinary pair contributes two. A count-four row is P, with one ordinary pair and two loops, or E, with two ordinary pairs and no loops. A count-three row is L, with three loops, or Q, with one ordinary pair and one allowed loop. A count-two row has two loops or one ordinary pair.

All matrices below retain their stated endpoint orientation. A zero cell `ij` of UV means that `U_iV_j` is omitted. For every old triple `(u,v,w)`, including repeated labels, at least one of its three link pairs must be missing. Thus a selected internal pair or loop gives necessary crossing zeros through literal old triples.

For upper red, a selected upper `e_i` requires a zero in each column `i+1,i−1`, within rows `i,i+1`; a selected lower `e_i` requires a zero in each row `i+1,i−1`, within columns `i,i+1`. For upper blue replace the required column or row set by `i,i−1`. These rules depend on the upper color even when the ordinary pair is lower.

An upper red loop at i forces `(i,i−1)`, and an upper blue loop forces `(i,i+1)`. A lower same-color loop at j forces `(j−1,j)` beneath red or `(j+1,j)` beneath blue; a lower opposite-color loop forces `(j,j)`. Upper- and lower-loop zeros occupy disjoint cyclic-offset permutations. Within a red row containing `e_i`, loop `i+1` is forbidden; within a blue row, loop i is forbidden.

These rules follow from the retained predicate, including its final deletion. Three occupied columns always give an old edge; a single column gives an old edge when the highest two colors differ. With two columns, the red highest repeated-column vertex permits the predecessor singleton, and blue permits the successor. The final deletion requires a blue highest left-column vertex, a red highest right-column vertex, and equal bottom two columns. In the ordinary-pair rules, either those bottom columns differ or the two occupied-column highest colors agree. The loop rules use the corresponding permitted repeated-label triples. The specific additional witnesses below are checked under these same conditions.

Cyclic column rotation and simultaneous column reflection with color exchange preserve the predicate. They do not reorder rows. Normalize H red. The four possible full color orders, with H in its actual position, are

\[
(H_R,B,R,B),\quad(B,H_R,B,R),\quad
(R,B,H_R,B),\quad(B,R,B,H_R).
\tag{2}
\]

It suffices to contradict the assumption that all three leaf crossings are at least five. Each would then have at most four zero cells. The proof always forces five distinct zeros in one such block.

## Center P

Normalize H with pair `e_0` and loops `0,2`. The count-three neighbor cannot have three loops, because its three loop zeros and H's two loop zeros would be distinct in their crossing block. Thus Q has an ordinary pair and a loop.

H's own pair and loop rules give this complete catalogue for any neighbor Y with crossing count six, without an internal-count assumption on Y. Every mask is H-to-Y:

| Y position and color | Possible masks |
| --- | --- |
| Red, either order, or blue below H | `Z={02,01,21}`, `N={02,11,21}` |
| Blue above H | `J_0={00,22,02}`, `J_1={00,22,12}` |

For H above Y, its loops force `02,21` and its pair needs a third zero `01` or `11`. For a red Y above H, the transposed rules give the same H-oriented masks. For blue Y above H, its opposite-color relation to H's loops forces `00,22`, and H's lower-pair requirement supplies `02` or `12` in H orientation. Hence the list is exhaustive even when Y is X with no selected internal pair.

Applying the Q pair and loop requirements to the list gives red Q with pair `e_1`, loop 1, and mask Z, or blue Q below H with pair `e_0`, loop 1, and mask N. A blue Q above H is impossible: `J_0` permits only loop 2 and no ordinary pair, while `J_1` permits ordinary pair `e_2` and no loop. Likewise, a count-two O in an exceptional blue-above position must have pair `e_2` and mask `J_1`; two loops are impossible there.

### A normal second leaf

If either O or X has a normal mask N or Z, the retained four-corner witness gives zeros `00,02,20,22` in its block with Q. This uses only the two H-incident masks. For completeness, name the two leaves A,B in their actual order; the H-column witnesses for AB cells `00,02,20,22` are:

| Actual order | H columns |
| --- | --- |
| H highest, A blue | `0,1,1,2` |
| `H_R,A_R,B_B` | `2,1,1,1` |
| `A_R,H_R,B_B` | `2,1,1,1` |

Every incident cell used is selected under N or Z. In the first line the diagonal witnesses are same-column triples with different highest two colors and the other two have all columns. In the other lines the off-diagonal witnesses have all columns; the remaining witnesses have a red highest repeated-column position and its predecessor singleton, with no final deletion. H lowest with two normal neighbors would make all three rows red, unavailable in a physical RBRB support. Thus the table covers every possible normal case.

Q's selected loop at column one forces an additional cell `10`, `11`, or `12` in Q-to-other orientation, according to color and order. Every possibility lies outside the four corners. Hence a normal second leaf gives crossing at most four, a contradiction.

### Two exceptional leaves

Both O and X must therefore be blue above H. The only full order in (2) with two blue rows above red H has H lowest and Q as the other red row. O has H-oriented mask `J_1`; X has `J_0` or `J_1`.

Orient their mutual block O-to-X. The all-column triples

\[
(H,O,X)=(2,0,1),\ (2,1,0),\ (0,2,1)
\tag{3}
\]

force zeros `01,10,21` under either X mask. If X has `J_0`, tuple `(1,0,2)` forces `02`; if X has `J_1`, tuple `(0,1,2)` forces `12`. These are again all-column triples with selected H incidences.

Finally `O_0X_0H_1` forces `00`. Its repeated-column highest vertex is blue, and its singleton is the permitted successor in H. Since H is lowest, the bottom two columns are zero and one, so the final deletion cannot apply in either O/X order. Both H incidences are selected under both masks. Thus OX has five distinct zeros, contradicting crossing at least five. This completes center P.

## Center E with an ordinary count-three leaf

Normalize H red with pairs `e_0,e_1`. Define these H-oriented masks:

\[
\begin{aligned}
A&=\{12,01,10\},&B&=\{12,01,20\},\\
K&=\{12,11,10\},&T&=\{12,11,20\},\\
\overline A&=\{10,12,21\},&\overline B&=\{10,02,21\},\\
V&=\{10,02,11\}.&&
\end{aligned}
\tag{4}
\]

A red neighbor in either order, or a blue neighbor below H, has one of A,B,K,T. A blue neighbor above H has one of `\overline A,\overline B,K,V`. H's two pair requirements force one zero in each of the relevant rows or columns: in the normal H orientation they give `12`, one of `01,11`, and one of `10,20`; the inverse case follows by the order-correct reflected rules. These are complete catalogues without a neighbor-interior assumption.

If Q has one ordinary pair, its selected pair forces mask T and pair `e_0` in a normal position, or mask V and pair `e_1` when blue above H. This follows by intersecting that pair's two requirements with the four candidate masks. The Q loop is not needed in this section.

### Four forced zeros and a fifth

The following table records old-triple witnesses and four forced zeros. Y is any other leaf; its incident mask may be any of its four allowed masks. In the middle-center line the actual leaf names are U above H and D below H, with U blue; Q may be either one.

| Position | Tuple orientation and old triples | Four forced leaf zeros |
| --- | --- | --- |
| H highest | `(H,Q,Y): 012,221,020,002` | Q-to-Y: `12,21,20,02` |
| `U_B,H_R,D` | `(U,H,D): 000,222,021,102` | U-to-D: `00,22,01,12` |
| H lowest, Q red, Y blue | `(Q,Y,H): 000,222,102,210` | Q-to-Y: `00,22,10,21` |
| H lowest, Q blue, Y red | `(Q,Y,H): 222,000,120,012` | Q-to-Y: `22,00,12,01` |

All named H incidences are selected under the stated Q mask and every allowed Y mask. In the highest-center line the first witness has all columns; the other three have H as the red highest repeated-column vertex and its predecessor singleton, with different bottom two columns. In the middle and lowest lines the witnesses are same-column triples with differently colored highest two rows, or all-column triples. Thus the final deletion removes none of them. The lowest-center witnesses are valid in either physical order of Q and Y.

Q's selected ordinary pair requires a further zero outside each four-cell set:

| Four-zero line and Q position | Required extra alternatives, in that line's leaf orientation |
| --- | --- |
| H highest, Q above Y and red | `01` or `11` |
| H highest, Q above Y and blue | `00` or `10` |
| H highest, Q below red Y | `01` or `11` |
| H highest, Q below blue Y | `00` or `10` |
| Middle center, Q=U | `11` or `21` |
| Middle center, Q=D | `20` or `21` |
| Lowest center, Q red above Y | `01` or `11` |
| Lowest center, Q red below Y | `02` or `12` |
| Lowest center, Q blue above Y | `11` or `21` |
| Lowest center, Q blue below Y | `10` or `20` |

These are direct instances of the ordinary-pair rules, with the lower-Q cases transposed into Q-to-Y orientation. For example, in the middle line upper Q is blue with pair `e_1` and needs a zero in column one within rows one and two. Lower Q has pair `e_0` beneath blue and needs a zero in row two within columns zero and one. The four existing zeros supply neither demand. Each line therefore forces five distinct zeros and a crossing at most four.

### Physical coverage

For H in the highest position of (2), use the highest-center line with any other leaf. For H second, the row above H is blue; use it with Q if Q is below, or with any lower leaf if it is Q. For H third in order `(R,B,H_R,B)`, a blue Q above or below H is covered by the middle line on the two blue leaves. If Q is the highest red row, use the lowest-center mixed-color line on Q, the blue row immediately above H, and H. Finally, if H is lowest, choose Y of the color opposite Q, which is always present in `(B,R,B,H_R)`, and use the appropriate lowest-center line.

This covers every possible Q position without using the internal choices of Y, O, or X. Center E with an ordinary count-three leaf is therefore excluded.

## Center E with a three-loop leaf

Call the count-three leaf L in this section. If O has two loops, its two loop zeros and L's three loop zeros are distinct in LO, immediately giving crossing at most four. Hence O has one ordinary pair. Its H-oriented mask is T and pair `e_0` in a normal position, or V and pair `e_1` when blue above H.

The three L loops force H-oriented mask B for red L in either order, or `\overline B` for blue L above H. Blue L below H is impossible: its loops would force all three diagonal zeros, missing an additional H ordinary-pair requirement. Define

\[
D_-=\{02,10,21\},\qquad D_+=\{01,12,20\},\qquad
I=\{00,11,22\}.
\tag{5}
\]

The complete nonmonochromatic L/O order table is below. All zero sets are L-to-O. No O loop is used.

| Actual ordered rows | Forced LO zeros |
| --- | --- |
| `O_B,L_R,H_R` or `O_B,H_R,L_R` | `I∪D_-` |
| `L_R,O_B,H_R` | `D_-∪{00,22}` |
| `L_R,H_R,O_B` or `H_R,L_R,O_B` | `D_-∪{12}` |
| `H_R,O_B,L_R` | `I∪{21,12}` |
| `O_R,L_B,H_R` | `I∪D_+` |
| `L_B,O_R,H_R` or `L_B,H_R,O_R` | `D_+∪{00,22}` |
| `L_B,O_B,H_R` or `O_B,L_B,H_R` | `D_+∪{10,02}` |
| `L_B,H_R,O_B` | `D_+∪{00,22}` |

Here are the full witness sources, retaining the one four-zero row of the table.

* For red L and blue O above H, the all-column triples `L_0O_2H_1`, `L_1O_0H_2`, `L_2O_1H_0` force `D_-`. If O is above L, L's loops force I. Otherwise the order is `L_R,O_B,H_R`; same-column triples at zero and two add `00,22`, with different highest two colors and selected H incidences.
* For red L and blue O below H, the all-column triple `L_2H_0O_1` forces `21`, and `L_1H_2O_2` forces `12` in every position of L. The latter has a red highest repeated-column vertex H and predecessor singleton L; both occupied-column highest colors are red, so the final deletion is absent. L's loops give `D_-` when it is above O and I when it is below O. This gives only four zeros when L is above O; no missing O loop is silently added.
* For blue L and red O, the all-column triples `L_0O_1H_2`, `L_1O_2H_0`, `L_2O_0H_1` force `D_+`. If O is above L, L's loops give I. Otherwise the highest two colors differ, so same-column triples at zero and two add `00,22` with selected H incidences.
* For both L and O blue above H, L's loops give `D_+`. The old triples `L_1O_0H_0` and `L_0O_2H_2` force `10,02`. The highest repeated-column vertex is blue O and the singleton is its blue successor L, independently of leaf order. Both occupied-column highest colors are blue, so the final deletion is absent.
* For `L_B,H_R,O_B`, L's loops give `D_+`, and same-column triples at zero and two add `00,22` with different highest two colors and selected H incidences.

The table has six orders with red L, three with blue L and red O, and three with both leaves blue. Three red rows are unavailable. It therefore exhausts all twelve normalized orders. Every row except the displayed four-zero case contradicts crossing at least five.

### The fourth row in the two remaining orders

Only `L_R,H_R,O_B` and `H_R,L_R,O_B` remain. In a full normalized alternating seed, O lies below both red rows, so the complete physical order must be one of

\[
H_R,X_B,L_R,O_B,
\qquad L_R,X_B,H_R,O_B.
\tag{6}
\]

In the first order L's loops force LX zeros I. Every H-to-X normal mask A/B/K/T selects `00,22`; H-to-L mask B selects `H_0L_2` and `H_2L_1`. Consequently the old triples

\[
H_0X_0L_2,\qquad H_2X_2L_1
\tag{7}
\]

force L-to-X zeros `20,12`. Each has a red highest repeated-column vertex H and its red predecessor singleton L. Both occupied-column highest colors are red, so neither is deleted. Together with I these are five distinct zeros.

In the second order L's loops force LX zeros `D_-`. Every inverse H-to-X mask `\overline A,\overline B,K,V` selects `00,22`, as does H-to-L mask B. The same-column old triples

\[
L_0X_0H_0,\qquad L_2X_2H_2
\tag{8}
\]

therefore add zeros `00,22`, because the highest two colors differ. This again gives five LX zeros. Neither argument uses X's interior or the OX crossing. The last E/L cases are excluded, completing (1).

## Formal star consequence

The three candidate deficit matrices in hub-first order are

\[
C_t=\begin{pmatrix}
1&-1&-1&-1\\
-1&2&0&0\\
-1&0&3&0\\
-1&0&0&t
\end{pmatrix},\qquad t=3,4,5.
\tag{9}
\]

Their exact positive directions `(6,3,2,2)`, `(12,6,4,3)`, and `(30,15,10,6)` satisfy `C_tw=−e_H`. Thus they were valid noncopositive formal targets, with no literal construction implied. Their count interpretation is precisely the three stars excluded by (1), so no placement of any target can be an actual legal link on the fixed seed.

This proof supplies the literal step needed for a separate classification of matrices whose negative entries form a forest. It does not by itself assert that all other negative-entry graphs are copositive or that the lower-sum route is closed. No candidate, native experiment, certificate replay, or expanded allocation is supplied here.
