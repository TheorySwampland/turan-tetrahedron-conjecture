# Count-four triangle extension review

## Verdict and source

**PASS.** Lacia independently reviewed the complete final [primary proof](row-four-two-three-extension.md), with SHA-256 `41fa87d43f3a1d156df6b2e3704b4c526129ba6cd6cbfbc88a0f3fe435d917e0`. Its exact implication is valid:

\[
a_H=4,\quad a_Q=3,\quad a_O=2,\quad
b_{HQ}=b_{HO}=b_{HX}=b_{OX}=6
\quad\Longrightarrow\quad b_{QO}\le4.
\]

All four labels here name distinct actual physical rows of the fixed RBRB seed. X's interior and QX are unrestricted. No improvement, mass, unit-score, or physical row-permutation hypothesis enters the proof.

The reviewer read the complete exploration entry and structural extension report, the complete primary before and after its typesetting correction, and the retained star and one-two-three-four arguments. The literal `present()` function was inspected as source. Relevant retained identities are:

| Source | SHA-256 |
| --- | --- |
| `row-star-six-boundary.md` | `61b718e27a6c889d7bca91150d20f72e8af03feed9b415f8fc7ef1fcac553597` |
| `row-one-two-three-four.md` | `3263958986d03364c413a8e4d412dbe8966cab25d92666fcc8df031bc16854f3` |
| `row-link-model.py` | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

The initial primary, SHA-256 `94bc4a8b8927f5d27e40bc62bf95202950aa864e86eb3c199cbab075610bba1a`, omitted the backslash before `qquad` in equation (11). The author corrected that typesetting defect before acceptance. It did not change a mathematical statement or witness. No mathematical correction was required in the complete written proof.

This review used hand reasoning, source reading, and metadata checks only. No mathematical program, enumeration, import, AST processing, compilation, formula generation, native solver, proof checker, or historical replay was executed. Only this review was written; no older file, allocation, or commit was changed. The Markdown style skill was applied.

## Literal rule and scope

The count-four P/E, count-three L/Q, and count-two loop/pair alternatives are complete under the stated count convention. The ordinary-pair rules correctly use the upper color even when the selected pair is lower. The loop rules give disjoint cyclic-offset sets for loops in opposite endpoints. Those disjointness statements justify every addition of loop-forced zero counts.

Cyclic column rotation and simultaneous reflection with color exchange preserve the literal predicate without reordering rows. The four normalized full orders in the primary exhaust the possible physical positions of red H. Every three-row restriction is nonmonochromatic. A transpose changes the orientation of a mask only.

The reviewer personally checked both selected hub incidences and old-edge membership for the additional witness tables. All-column witnesses avoid the final deletion automatically. Same-column witnesses use different highest two colors. Each stated two-column witness has its permitted predecessor or successor and defeats the final deletion through equal highest occupied-column colors or different bottom two columns.

The proof assumes QO at least five, so five missing pairs contradict that assumption. In each branch requiring X, four missing OX pairs already contradict OX equal to six. Neither branch silently substitutes the earlier star theorem's stronger assumptions on all leaf crossings.

## Center P

The complete P incident masks follow from H's pair `e_0` and loops `0,2`. The normal masks are Z and N; a blue upper neighbor has only `J_0` or `J_1`. These necessary masks require no interior assumption on that neighbor. Three-loop Q is incompatible with HQ equal to six. The remaining Q has precisely the normal red Z or lower-blue N phase, with loop 1 and the stated ordinary pair.

A normal O mask gives the four QO corner zeros from the retained table. Q's loop adds a row-1 cell outside those corners. Otherwise O is blue above H. Its count two forces ordinary pair `e_2` and mask `J_1`; neither two loops nor a count-two `J_0` interior is possible.

All three rows of the exceptional table were independently checked:

* With blue Q below H, the tuples `012,120,201,100,121` in H,Q,O order force `12,20,01,00,21`. In the last two witnesses, the bottom columns differ or both highest occupied-column colors are blue.
* With red Q above O, tuples `201,120,111,002,221` force `01,20,11,02,21`. The last two have red highest repeated-column vertex Q and a predecessor singleton, with unequal bottom columns. The same-column triple has red Q above blue O.
* With red Q below O, tuples `201,120,111,121` force `01,20,11,21`. The last witness is valid in either O,Q,H or O,H,Q order: O is the blue highest repeated-column vertex, Q supplies its successor, and the bottom columns differ.

In the final case, O's selected pair `e_2` and the all-column old triple `O_2O_0Q_1` require Q-to-O zero `12` or `10`, outside the four cells. Thus every case has at least five QO zeros. These cases cover every permitted physical order of Q and O relative to P. The P branch genuinely has the stated stronger three-row conclusion, with no X data used.

## Center E with ordinary-pair Q

The complete normal and inverse mask catalogues were checked against the two E pair requirements. The normal choices are mandatory `12`, one of `01/11`, and one of `10/20`; the blue-upper choices are mandatory `10`, one of `02/12`, and one of `11/21`. Intersecting a neighbor's ordinary-pair requirements gives exactly T with `e_0` or inverse V with `e_1`.

The normal red loop permissions `{1,2}`, `{0,1,2}`, `{2}`, `{0,2}` for A,B,K,T are correct in either red-neighbor order. Blue below H can have only loop 1 and therefore cannot obtain count two from loops. Its count-two option must be the ordinary pair in T. Q's stated loop positions also agree with these masks and its internal pair.

The usual local-position table uses only the two displayed H incidences. The highest-H, blue-upper middle-H, and lowest-H mixed-color rows reproduce the retained four-zero sets and the correct upper- or lower-Q fifth demand. No third saturated neighbor is needed for those local claims.

For lowest H with two blue leaves, the four new tuples in equation (5) have selected incidences for every inverse O mask. Their two highest occupied-column colors are blue in either leaf order. They force Q-to-O zeros `01,10,20,02`; Q's `e_1` demands `11` or `21` whether Q is upper or lower. This is a fifth distinct zero.

For red upper Q, middle H, and blue lower O, both necessary ordinary-pair masks are T. Equation (6) forces `02,20,12,21`, and the upper-red Q pair requires `01` or `11`. This closes that order.

### The retained two-loop phase

The primary correctly keeps a separate case when the actual order is `O_R,H_R,Q_B`. Its three hub witnesses and Q's loop give only

\[
F=\{02,20,21,11\}
\]

in O-to-Q orientation. No fifth zero follows from the displayed ordinary-Q demand alone. The O mask analysis is complete:

* T permits the additional all-column witness `O_1H_0Q_2`, adding `12`.
* A can attain count two only with loops 1,2, so its loop 1 adds `10`.
* A two-loop choice in B containing loop 1 likewise adds `10`.
* K cannot attain count two.

The only retained local possibility has HO mask B and O loops `0,2`. B omits `H_0O_1`, so the T-mask witness is unavailable. The review does **not** assert the stronger three-row E/Q bound or claim a local realization from this necessary phase.

The actual fourth-row order must be `O_R,X_B,H_R,Q_B`. O's two loops give OX zeros `02,21`. All inverse H-to-X masks select `00,22`, and HO mask B selects those diagonal incidences as well. The same-column old triples `O_0X_0H_0` and `O_2X_2H_2` therefore add `00,22`. The highest two colors O,X differ. Four distinct OX zeros contradict OX equal to six, without using X's interior or QX. This is the required closure of the retained exception.

## Center E with three-loop Q

With Q renamed L, a two-loop O gives five distinct loop-forced LO zeros immediately. Otherwise O is ordinary and has normal T or inverse V. L has the stated red B or blue-upper `\overline B` phase. The complete accepted twelve-order E/L table was checked with its exact scope: it uses no O loop and gives at least five LO zeros except in `L_R,H_R,O_B` and `H_R,L_R,O_B`. In those two orders it gives exactly the asserted four-cell lower set `D_-∪{12}`. The new proof neither adds the absent O loop nor imports the star theorem's LX-crossing assumption.

The two full alternating arrangements are necessarily `H_R,X_B,L_R,O_B` and `L_R,X_B,H_R,O_B`. In both, O is blue below H with ordinary pair `e_0` and mask T.

In the first arrangement, equation (12) has selected H incidences for every normal HX mask and forces O-to-X zeros `12,21,20,02`. The three repeated-column witnesses have red H as their highest repeated-column vertex and different bottom two columns. In the second arrangement, equation (13) has selected H incidences for every inverse HX mask and forces X-to-O zeros `00,22,01,12`; its same-column witnesses have blue X above red H, and its other witnesses have all columns. Both give four distinct zeros, already contradicting OX equal to six.

The optional fifth demands are also correct: O is below blue X in both arrangements, so its lower-pair rule requires `00/10` in the first O-to-X orientation, or `20/21` in the second X-to-O orientation. These alternatives are outside the corresponding four-cell sets. The theorem does not need this strengthening. X's internal count and LX are unused throughout the closures.

## Exact formal target

The count-to-deficit conversion in H,X,O,Q order is correct. The six proper pair determinants in lexicographic order are

\[
3,\ 2,\ 1,\ 11,\ 7,\ 6,
\]

and the four proper triple determinants are

\[
2,\ 3,\ 1,\ 19.
\]

In particular, the HXO triple determinant is two. Every proper principal matrix is positive definite. Eliminating the positive H pivot leaves

\[
\begin{pmatrix}
3&-2&0\\
-2&2&-1\\
0&-1&1
\end{pmatrix},
\]

whose determinant is `3−4=−1`, confirming the full determinant. Direct hand multiplication gives `C(8,2,3,3)ᵀ=(0,0,−1,0)ᵀ`, and hence quadratic value minus three. The matrix is a valid formal noncopositive target with no actual link implied.

Its internal counts are `(4,1,2,3)` and its crossing sum is `6+6+6+6+4+5=33`. The theorem excludes every physical placement because QO is five while all four required crossings are six. X's count one and QX equal to four are not used in the literal exclusion.

The accepted result is the universal four-row implication and this target's exclusion. It is not a complete classification of triangle attachments, cyclic negative graphs, or lower crossing sums, and it supplies no ordinary strict-density counterexample or new execution evidence.
