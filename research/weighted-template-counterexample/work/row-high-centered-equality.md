# Count-four centered equality obstruction

## Result

Every actual legal old-pair link on the ordered RBRB seed satisfies

\[
a_A=a_B=3,\qquad a_H=4,\qquad b_{AH}=b_{BH}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\tag{1}
\]

All four physical three-row supports, all positions of the high-count center, and all internal types are covered. Consequently no actual nine-label link realizes the singular count matrix

\[
\begin{pmatrix}3&5&6\\5&3&6\\6&6&4\end{pmatrix}.
\]

Its complementary form is \((z-x-y)^2+(x-y)^2\), with null ray \((1,1,2)\). Copositivity does not rule out that equality profile. The new conclusion follows from literal forced zeros, strengthening the earlier [three-three-four bound](row-three-three-four.md) from five to four under its specified saturation hypotheses.

Lacia read the complete entry, the earlier proof, the [literal pair and star geometry](row-zero-one-four-four.md), and the old-edge predicate as text. The P and E branches were developed and cross-checked by independent hand analysts; the complete primary note receives a separate [independent review](row-high-centered-equality-review.md). No mathematical program, enumeration program, model import, model generation, native solver, or proof checker was run. No older file was changed.

## Type and convention

A count-three leaf is L, with three selected loops, or Q, with one ordinary pair and one selected loop. A count-four center is P, with one ordinary pair and two loops, or E, with two ordinary pairs and no loops. Write \(e_i=\{i,i+1\}\) modulo three. The row order is always its actual order in the seed. Column rotation, or reflection with color exchange, preserves the literal predicate; neither permits a row permutation.

We normalize the center red. Every selected three-row support is nonmonochromatic. A cell \(ij\) uses column i at the first named endpoint and j at the second. A zero is forced by an old triple only after its other two link pairs are checked present. The repeated-label loop rules and the final old-edge deletion rule are retained throughout.

## Center P

A leaf L would contribute three loop-forced zeros, disjoint from the two zeros forced by P's loops. It cannot have cross count six. Both leaves must be Q.

Normalize P with pair \(e_0\) and loops 0,2. The complete saturated Q/P phases, with zero sets oriented P to Q, are

| Q color | Pair and loop | Zeros | Order restriction |
| :--- | :--- | :--- | :--- |
| Red | \(e_1\), loop 1 | \(Z=\{02,01,21\}\) | Either order |
| Blue | \(e_0\), loop 1 | \(N=\{02,11,21\}\) | P above Q |

The earlier three-three-four proof checks all compatible orders and forces the four zeros \(00,02,20,22\) between the leaves, oriented upper to lower. The explicit P-column witnesses are \(0,1,1,2\) when P is highest and its next row is blue; they are \(2,1,1,1\) when P is highest with the remaining order RRB, or when P is middle in RRB. A lowest P would require a monochromatic triple and is impossible.

The upper leaf has selected loop 1. It forces the additional leaf-block zero \(10\) when red, or \(12\) when blue. Both lie outside the four corners. The corresponding old repeated-label triple has a highest repeated-column vertex of the upper leaf's color and its permitted predecessor or successor singleton; its bottom two columns differ, so the final exception does not delete it. Five zeros are therefore forced, proving (1) for center P.

## Center E phase

Normalize E red with ordinary pairs \(e_0,e_1\). A saturated Q-to-E block has precisely the necessary phases already derived from literal two-row clauses:

| Q color and position | Pair and loop | Q-to-E zeros |
| :--- | :--- | :--- |
| Red, above or below E | \(e_0\), loop 0 or 2 | \(N=\{02,11,21\}\) |
| Blue above E | \(e_1\), loop 0 or 2 | \(H=\{20,11,01\}\) |
| Blue below E | \(e_0\), loop 1 | N |

A saturated L-to-E block has zeros

\[
D_- =\{02,10,21\}\quad\text{for red L},
\qquad
D_+ =\{01,12,20\}\quad\text{for blue L above E}.
\tag{2}
\]

Blue L cannot be below red E at saturation. Its three loops would force all three diagonal zeros in the E-to-L block, after which E's pair \(e_0\) requires another zero in \(02\) or \(12\). The red-L phase is valid as a necessary condition in either order, and the blue upper-L phase follows from its three loop clauses. No sufficiency of any phase is assumed.

## Center E with three-loop leaf

If both leaves are L, their six loop-forced zeros are distinct, so their cross count is at most three. It remains to treat one L and one Q.

Let \(I=\{00,11,22\}\). The following table gives all twelve normalized orders. Cells are oriented L to Q. The listed sets contain at least five distinct zeros; their sources are verified immediately below.

| Ordered rows | Forced L-to-Q zero set |
| :--- | :--- |
| \(Q_B,L_R,E_R\) or \(Q_B,E_R,L_R\) | \(I\cup D_-\) |
| \(L_R,Q_B,E_R\) | \(D_-\cup\{00,22\}\) |
| \(L_R,E_R,Q_B\) or \(E_R,L_R,Q_B\) | \(D_-\cup\{11,12\}\) |
| \(E_R,Q_B,L_R\) | \(I\cup\{21,12\}\) |
| \(Q_R,L_B,E_R\) | \(I\cup D_+\) |
| \(L_B,Q_R,E_R\) or \(L_B,E_R,Q_R\) | \(D_+\cup\{00,22\}\) |
| \(L_B,Q_B,E_R\) or \(Q_B,L_B,E_R\) | \(D_+\cup\{10,02\}\) |
| \(L_B,E_R,Q_B\) | \(D_+\cup\{00,22\}\) |

For red L and blue Q above E, all-column triples force \(D_-\): cells \(02,10,21\) use E columns \(1,2,0\), respectively. Their incident pairs are present under \(D_-\) and H. If Q is above L, the three L loops force I, disjoint from \(D_-\). If L is above Q, the only order is \(L_R,Q_B,E_R\). The same-column triples at columns 0 and 2 are old because the highest two colors differ; their E-incident pairs are selected. They add \(00,22\).

For red L and blue Q below E, Q has phase N and loop 1. The all-column triple \(L_2E_0Q_1\) forces \(21\), and

\[
L_1E_2Q_2
\]

forces \(12\) in every position of L. E is above Q, so the highest repeated-column vertex is red E; its singleton L is the red predecessor. Thus no final exception applies. If L is above Q, its loops give \(D_-\) and Q's loop gives \(11\). If Q is above L, the L loops give I. These are exactly the third and fourth rows of the table.

For blue L and red Q, all-column triples force \(D_+\): cells \(01,12,20\) use E columns \(2,0,1\). If Q is above L, L's loops give I. Otherwise the highest two colors in \(L_B,Q_R,E_R\) or \(L_B,E_R,Q_R\) differ, so the same-column triples at 0 and 2 add \(00,22\), with both incident pairs selected under \(D_+\) and N.

If L and Q are both blue above E, L's loops give \(D_+\). The two old triples

\[
L_1Q_0E_0,\qquad L_0Q_2E_2
\]

force \(10,02\), respectively. Each has a blue highest repeated-column vertex and its blue successor singleton, in either leaf order. Both occupied-column highest colors are blue, so the final exception is absent. The incident pairs are selected under \(D_+\) and H.

Finally, for \(L_B,E_R,Q_B\), L's loops give \(D_+\); the highest two colors differ, and the selected E-incident pairs at columns 0 and 2 again force \(00,22\). The table exhausts six cases with red L and six with blue L: blue L must be above E, and Q's phase depends on whether it is above or below E. This proves (1) for every E–L/Q configuration.

## Center E with two Q leaves

Write A,B for the leaves in their actual order. All nine normalized nonmonochromatic cases have the following five forced zeros, oriented A to B:

| Ordered rows | Five forced AB zeros |
| :--- | :--- |
| \(A_R,B_B,E_R\) | \(00,02,10,21,22\) |
| \(A_B,B_R,E_R\) | \(00,01,12,20,22\) |
| \(A_B,B_B,E_R\) | \(01,02,10,11,20\) |
| \(A_R,E_R,B_B\) | \(02,11,12,20,21\) |
| \(A_B,E_R,B_R\) | \(00,01,12,20,22\) |
| \(A_B,E_R,B_B\) | \(00,01,12,20,22\) |
| \(E_R,A_R,B_B\) | \(02,11,12,20,21\) |
| \(E_R,A_B,B_R\) | \(00,02,12,21,22\) |
| \(E_R,A_B,B_B\) | \(00,02,12,21,22\) |

### Mixed N and H phase

With red N leaf X and upper-blue H leaf Y, the old all-column triples

\[
X_0Y_2E_1,\qquad X_1Y_0E_2,\qquad X_2Y_1E_0
\]

force X-to-Y zeros \(02,10,21\). The three normal mixed orders are \(A_R,B_B,E_R\), \(A_B,B_R,E_R\), and \(A_B,E_R,B_R\). In each, the highest two row colors differ. Both leaves have selected E-incident cells at columns 0 and 2, so the two same-column triples force the additional zeros \(00,22\). Transposition gives the stated AB orientation when A is the H leaf.

For \(A_B,E_R,B_B\), A has phase H and B has the inverse phase N. The same all-column argument gives \(20,01,12\) in AB. The highest two colors again differ, and both same-column E incidences at 0 and 2 are selected, giving \(00,22\). No Q loop is needed for these four mixed-phase cases.

### Two upper blue leaves

For \(A_B,B_B,E_R\), both phases are H, whose entire E-column 2 is selected. The old triples

\[
A_2B_0E_2,\quad A_1B_1E_2,\quad A_1B_0E_2,\quad
A_0B_2E_2,\quad A_0B_1E_2
\]

force \(20,11,10,02,01\). The third and fifth use all columns. Every other triple has a blue highest repeated-column vertex and its permitted successor singleton. In \(A_1B_1E_2\), the bottom two columns differ, defeating the potentially exceptional blue-left/red-right colors. The other repeated-column triples have both occupied-column highest colors blue.

### Two N leaves with red upper leaf

For \(A_R,E_R,B_B\) or \(E_R,A_R,B_B\), both Q-to-E blocks are N. All-column witnesses through \(E_0\) force \(12,21\). The triples

\[
E_0A_0B_2,\qquad E_0A_2B_0
\]

force \(02,20\), interpreted in each actual E/A order. Their highest repeated-column vertex is red and the singleton is its predecessor; the potentially exceptional color orientation has different bottom columns. The lower blue leaf B is necessarily the inverse Q phase with loop 1. The old same-column repeated-label triple \(A_1B_1B_1\) then forces \(11\), outside those four cells.

### Two N leaves with blue first below E

For \(E_R,A_B,B_R\) or \(E_R,A_B,B_B\), the all-column zeros are again \(12,21\). The old same-column triples at 0 and 2 force \(00,22\), because E and A have different colors. Finally,

\[
E_0A_0B_2
\]

forces \(02\). The repeated-column highest vertex is red E and its singleton is the predecessor. If that singleton is blue, the bottom two columns still differ, so the final exception does not apply. Both incident pairs to E are selected under N. Five distinct zeros follow in each case.

## Consequence and scope

The exhaustive P-center and E-center L/L, L/Q, Q/Q cases prove (1) by direct legality. Under the two saturated high-centered cross blocks, the complementary form now obeys

\[
F\ge2x^2+2y^2+z^2+2xy-2xz-2yz
=(z-x-y)^2+x^2+y^2.
\]

It is positive for every nonzero nonnegative mass vector. This excludes the former \((1,1,2)\) singular boundary as an actual link; it is not merely another copositivity test on a formal matrix.

The conclusion is restricted to the specified actual RBRB three-row geometry. It does not classify every four-row count matrix, modify the seed, or resolve the ordinary-density counterexample objective. The primary note and its full independent review are frozen after the final audit, with no execution budget opened.
