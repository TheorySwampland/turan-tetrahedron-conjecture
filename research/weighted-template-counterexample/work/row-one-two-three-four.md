# One-two-three-four row stratum

## Result

Every actual legal old-pair link on the fixed RBRB seed has a copositive principal matrix \(C=5J-A\) on a three-row support with diagonal-count multiset \((1,3,4)\) or \((2,3,4)\). All four supports and every placement of the three different counts are covered. Neither stratum supplies a strict row-mass improvement.

The [preceding \((3,3,4)\) proof](row-three-three-four.md) does not directly imply this result: reducing a diagonal count can remove a loop or ordinary pair used in that proof. The argument here classifies the new saturated pair phases, including two inverse-color phases above a type-P row, and checks their literal old-triple consequences.

Lacia read the complete exploration entry, the [pair geometry](row-count-geometry.md), the [star frontier](row-star-frontier.md), the [first low-diagonal proof](row-low-diagonal.md), the preceding \((3,3,4)\) proof, and the literal \(\texttt{present()}\) predicate in [the frozen row-link source](row-link-model.py). Independent agents checked the aggregate algebra, the new P phases, the L reduction, and the complete E table and witnesses. This is a hand proof: no mathematical program, enumeration program, model import, native solver, or proof checker was executed. No frozen source or campaign is changed.

## Exact aggregate obstruction

Let \(x,y,z\ge0\) be masses on the low-count, count-three, and count-four rows. Put \(d=5-a_{\rm low}\), so \(d=4\) or \(3\), and write

\[
p=5-b_{\rm low,3},\qquad q=5-b_{\rm low,4},\qquad t=5-b_{3,4}.
\]

Their complementary quadratic form is

\[
F_d=d x^2+2y^2+z^2+2pxy+2qxz+2tyz.
\tag{1}
\]

For \((2,3,4)\), the joint pair bound excludes every cross count above six. For \((1,3,4)\), only the low-to-count-three block can reach seven; eight is excluded by its endpoint sum four. Both other blocks have cross count at most six.

First suppose all cross counts are at most six. Then \(p,q,t\) are integers at least minus one. Since \(F_4=F_3+x^2\), it suffices to check \(F_3\). If \(p\ge0\), \(q\ge0\), or \(t\ge0\), respectively,

\[
\begin{aligned}
F_3&\ge(z-x-y)^2+(x-y)^2+x^2,\\
F_3&\ge(x-y)^2+(y-z)^2+2x^2,\\
F_3&\ge(x-z)^2+(x-y)^2+x^2+y^2.
\end{aligned}
\tag{2}
\]

Each right side is nonnegative. Thus the sole possible negative aggregate in this range is \(p=q=t=-1\), meaning all three cross counts equal six.

For the remaining \((1,3,4)\) case, \(p=-2\). The triangle bound \(b_{\rm low,3}+b_{\rm low,4}+b_{3,4}\le18\) gives \(q+t\ge-1\). Integrality then forces \(q\ge0\) or \(t\ge0\). In these two cases,

\[
\begin{aligned}
F_4&\ge(2x-y)^2+(y-z)^2 &&(q\ge0),\\
F_4&\ge2(y-x)^2+(z-x)^2+x^2 &&(t\ge0).
\end{aligned}
\tag{3}
\]

Therefore these cross-count-seven aggregates are also copositive.

Conversely, all three cross counts equal to six give negative forms in both strata:

| Diagonal counts | Integer mass vector | Complementary gap | Formal weighted score |
| --- | --- | --- | --- |
| \((1,3,4)\) | \((1,2,3)\) | \(-1\) | \(181>5\cdot6^2=180\) |
| \((2,3,4)\) | \((1,1,2)\) | \(-1\) | \(81>5\cdot4^2=80\) |

These are formal aggregate witnesses. The rest of this note proves that actual legality forbids the required simultaneous cross-count saturation.

## Internal type and notation

Use cyclic columns modulo three and \(e_i=\{i,i+1\}\). The count-four row is P, one ordinary pair and two loops, or E, two ordinary pairs and no loops. The count-three row is L, three loops, or Q, one ordinary pair and one allowed loop. A count-one row S has one loop. A count-two row has either two loops or one ordinary pair D.

The established pair-zero rules apply throughout. Distinct selected loops in either endpoint, including loops in opposite endpoints, force distinct cross-block zeros. Simultaneous column rotation, and column reflection combined with color exchange, preserve the literal predicate, including its final deletion rule. They do not reorder rows. Every three-row restriction of RBRB is nonmonochromatic.

Two-digit cells always follow the stated endpoint orientation. A transpose changes that orientation only.

## Count-four type P

Normalize P to red with pair \(e_0\) and loops \(0,2\). A count-three L neighbor would force five zeros with P, so the count-three neighbor must be Q. A count-two neighbor with two loops would force four zeros with P, so only S or D remains at the low endpoint.

The saturated Q/P phases are already known: red Q has pair \(e_1\), loop \(1\), and P-oriented zero set \(Z=\{02,01,21\}\), in either order; blue Q has pair \(e_0\), loop \(1\), and zero set \(N=\{02,11,21\}\), with P above Q.

The new S/D phases are as follows, with every zero set oriented P to the low row.

| Low type and color/order | Internal choice | Zero set |
| --- | --- | --- |
| Red S, either order | Loop \(1\) | Z |
| Blue S below P | Loop \(1\) | N |
| Blue S above P | Loop \(2\) | \(T=\{00,22,02\}\) |
| Red D, either order, or blue D below P | Pair \(e_0\) or \(e_1\) | N |
| Red D, either order, or blue D below P | Pair \(e_1\) | Z |
| Blue D above P | Pair \(e_2\) | \(T'=\{00,22,12\}\) |

Here is a direct completeness check. When P is above the low row, its loops force \(02,21\); its ordinary pair requires the third zero to be \(01\) or \(11\), giving Z or N. Z permits only lower ordinary pair \(e_1\), whereas N permits \(e_0,e_1\). A lower red singleton loop can supply only \(01\), and a lower blue singleton loop only \(11\).

When the low red row is above P, orient the block low-to-P. P's loops force \(20,12\), and its ordinary pair requires a third zero \(10\) or \(11\). These give \(Z^{\mathsf T}\) or \(N^{\mathsf T}\), with the same internal choices. When the low blue row is above P, P's loops instead force \(00,22\); its ordinary pair requires the third zero \(20\) or \(21\) in low-to-P coordinates. An upper blue loop is compatible only with \(20\), at loop \(2\), giving T after transposition. An upper blue ordinary pair is compatible only with \(21\), at \(e_2\), giving \(T'\).

### Normal phase

If the low endpoint has zero set N or Z, both incident P blocks have those two familiar phases. The four-corner old-triple table in the [\((3,3,4)\) proof](row-three-three-four.md) applies unchanged: its selected incident pairs depend only on N/Z, not on the number of loops or ordinary pairs in a leaf. A differently colored neighbor cannot be above P in this normal phase, so the same highest/middle P cases are exhaustive. The four low-block zeros \(00,02,20,22\) contradict its cross count six.

### Exceptional singleton above P

Let S be blue above P with phase T. Whether Q is red with Z or blue with N, the three all-column old triples

\[
P_2Q_0S_1,\qquad P_1Q_0S_2,\qquad P_1Q_2S_0
\]

force Q-to-S zeros \(01,02,20\). Q's selected loop at \(1\) supplies a fourth zero:

| Actual relative order and colors | Further Q-to-S zero |
| --- | --- |
| Q red above S blue | \(10\) |
| S blue above Q red | \(11\) |
| S blue above Q blue | \(12\) |

These follow from the old repeated-label triples \(Q_1Q_1S_0\), \(S_1Q_1Q_1\), and \(S_2Q_1Q_1\), respectively. The first has a red repeated-column highest vertex and predecessor singleton, with different bottom columns preventing the final deletion. The second has one column and differently colored highest two rows. The third has a blue repeated-column highest vertex and successor singleton, with both occupied-column highest colors blue. A blue Q cannot be above P, so the displayed relative-order cases exhaust the possibilities.

### Exceptional ordinary pair above P

Let D be blue above P with pair \(e_2\) and phase \(T'\).

If Q is red with Z, the all-column triples

\[
P_2Q_0D_1,\qquad P_1Q_2D_0
\]

force Q-to-D zeros \(01,20\). If Q is above D, its loop adds \(10\); Q's upper red pair \(e_1\) then requires a further zero \(12\) or \(22\). If D is above Q, Q's loop adds \(11\); D's upper blue pair \(e_2\) requires a further Q-to-D zero \(10\) or \(12\). Each case has at least four zeros.

If Q is blue, the order is necessarily \(D_B,P_R,Q_B\). The all-column triples

\[
P_2Q_0D_1,\qquad P_0Q_1D_2,\qquad P_1Q_2D_0
\]

force Q-to-D zeros \(01,12,20\). The lower blue Q pair \(e_0\), under the upper-blue pair rule, also requires \(00\) or \(10\) in this orientation. This is a fourth zero.

Thus every P case is excluded.

## Count-three type L with E

With a count-three L row, a low S or two-loop row immediately gives at least four low-block loop zeros. The only remaining case has low D and high E, so both neighbors of L contain an ordinary pair.

Normalize L to red. A saturated block oriented L-to-neighbor must have exactly the loop-forced zeros

\[
C=\{02,10,21\}.
\]

This holds if L is above the neighbor, or if a red neighbor is above L. A blue ordinary-pair neighbor above L is impossible: the three lower red loops would force the three diagonal zeros, which fail an upper ordinary-pair zero requirement. Consequently L is highest, or is in the middle with a red upper neighbor and a blue lower neighbor.

Write A,B for the ordinary-pair neighbors in their actual order. Their three same-column cells \(jj\) are forced zero as follows. If the highest two rows have different colors, use the same-column old triple \(L_jA_jB_j\). Otherwise use \(L_{j-1}A_jB_j\). Its repeated-column highest vertex is red, the singleton is its predecessor, and both occupied-column highest colors are red. All L-incident pairs in these triples are selected under C.

The three leaf diagonal zeros fail one zero requirement of any selected ordinary pair in the upper leaf: for an upper red \(e_i\), the required zero in column \(i-1\) must lie in rows \(i,i+1\), whereas the diagonal zero in that column lies outside them. Reflection gives the blue case. A fourth zero is therefore required, excluding this last L case.

## Count-four type E with Q

Normalize E to red with pairs \(e_0,e_1\). Orient every phase below E-to-neighbor, and define

\[
\begin{array}{ll}
A=\{12,01,10\},&B=\{12,01,20\},\\
K=\{12,11,10\},&T=\{12,11,20\},\\
\overline A=\{10,12,21\},&\overline B=\{10,02,21\},\\
V=\{10,02,11\}.&
\end{array}
\]

The complete necessary catalogue for a saturated block is:

| Neighbor color/order | Possible E-oriented masks | Selected loops permitted by each mask | Selected ordinary pair |
| --- | --- | --- | --- |
| Red, above or below E | A, B, K, T | A: \(1,2\); B: \(0,1,2\); K: \(2\); T: \(0,2\) | Only \(e_0\), with T |
| Blue below E | A, B, K, T | Only K or T, at \(1\) | Only \(e_0\), with T |
| Blue above E | \(\overline A,\overline B,K,V\) | \(\overline A\): \(0,1\); \(\overline B\): \(0,1,2\); K: \(0\); V: \(0,2\) | Only \(e_1\), with V |

To derive the masks, E's two ordinary pairs require one zero in each relevant column, with zero \(12\), a zero in \(\{01,11\}\), and a zero in \(\{10,20\}\), in the first two rows of the table. There are exactly four choices A/B/K/T. The lower-E pair conditions give the same E-oriented catalogue when the upper neighbor is red. Reflecting columns \(c\mapsto2-c\) and exchanging colors gives the four masks for a blue upper neighbor. Applying the loop and ordinary-pair zero rules to these four cells sets gives the displayed internal choices.

In particular, red Q has phase T and loop \(0\) or \(2\); blue Q below E has phase T and loop \(1\); blue Q above E has phase V and loop \(0\) or \(2\). A positive-count blue low row below E has phase K or T: a loop forces this, while an ordinary pair requires T. Two loops there are impossible.

### E highest

Both Q and the low row are below E. Q has phase T; the low row has one of A/B/K/T. In Q-to-low coordinates, the four triples with column tuples

\[
(E,Q,\mathrm{low})=(0,1,2),\ (2,2,1),\ (0,2,0),\ (0,0,2)
\]

force zeros \(12,21,20,02\). Their incident pairs are selected for every allowed mask. The first triple has three columns. In the other three, the repeated-column highest vertex is E, which is red, and the singleton is its predecessor. The bottom two leaf columns differ, preventing the final deletion irrespective of their colors or order.

### E in the middle

Write the actual order as U,E,D.

If U is blue, the four column tuples

\[
(U,E,D)=(0,0,0),\ (2,2,2),\ (0,2,1),\ (1,0,2)
\]

force UD zeros \(00,22,01,12\), for every allowed mask and either placement of Q. The first two have one column and differently colored highest two rows; the other two have three columns.

Otherwise U is red and D is blue, since the triple is nonmonochromatic. If U is Q, its E-oriented mask is T and D's mask is K or T. The tuples

\[
(U,E,D)=(0,0,2),\ (2,0,0),\ (1,0,2),\ (2,0,1)
\]

force \(02,20,12,21\). The first two have a red highest repeated-column vertex and predecessor singleton; the possible exceptional color orientation in the first cannot delete it because the bottom two columns differ. The second has both occupied-column highest colors red. The last two triples have three columns.

If D is Q, it has loop \(1\) and mask T. For every U mask, the tuples

\[
(U,E,Q)=(0,0,2),\ (2,0,0),\ (2,0,1)
\]

force \(02,20,21\) by the same checks. The same-column repeated-label old triple \(U_1Q_1Q_1\) supplies \(11\), because U and Q have different colors. Thus this final middle case also has four zeros.

### E lowest

Orient the leaf block Q-to-low. If Q is red, the low row is blue. For every one of its four allowed masks, the tuples

\[
(Q,\mathrm{low},E)=(0,0,0),\ (2,2,2),\ (1,0,2),\ (2,1,0)
\]

force \(00,22,10,21\). If Q is blue and the low row red, instead use

\[
(Q,\mathrm{low},E)=(2,2,2),\ (0,0,0),\ (1,2,0),\ (0,1,2)
\]

to force \(22,00,12,01\). The first two triples in either list have one column and differently colored highest two rows; the last two have three columns. Their incident pairs are selected whether Q is the upper or lower leaf.

If both leaves are blue, use

\[
(Q,\mathrm{low},E)=(0,1,0),\ (1,0,0),\ (2,0,2),\ (0,2,2)
\]

to force \(01,10,20,02\), again for all four low masks and either leaf order. Each repeated-column highest vertex is a blue leaf and its singleton is the permitted successor. Both occupied-column highest vertices are blue, so the final deletion does not apply. Two red leaves are impossible here because E is red and the triple is nonmonochromatic.

This exhausts all E positions and colors. Every saturated pair of incident E blocks forces at least four leaf-block zeros.

## Consequence and scope

The P cases, the L reduction, and the E cases exclude every actual all-cross-six triangle in both target strata. The exact aggregate classification then proves the stated copositivity results, including the possible cross-count-seven branch of \((1,3,4)\).

The formal negative aggregate profiles therefore have no legal realization with those diagonal counts. No actual improving link is produced, and no conclusion about an arbitrary four-row matrix follows merely from its three-row restrictions. This note leaves the frozen campaign unchanged and does not claim a counterexample to the ordinary Turán density conjecture.
