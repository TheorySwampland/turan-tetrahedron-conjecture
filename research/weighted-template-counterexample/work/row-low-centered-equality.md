# Count-three centered equality obstruction

## Result

Every actual legal old-pair link on the ordered RBRB seed satisfies

\[
a_U=3,\qquad a_A=a_B=4,\qquad b_{UA}=b_{UB}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\tag{1}
\]

This covers all four three-row supports, every position of U, and every possible internal type of the three rows. In particular, the formal singular profile

\[
\begin{pmatrix}3&6&6\\6&4&5\\6&5&4\end{pmatrix}
\]

has no actual legal realization. Its copositivity alone would not establish that conclusion: its complementary quadratic form is \((y-x)^2+(z-x)^2\), with nonnegative null ray \((1,1,1)\). The proof below uses literal old-edge clauses to force five missing pairs between the high rows.

Lacia read the [three-three-four proof](row-three-three-four.md), the [zero-or-one proof](row-zero-one-four-four.md), the saturated pair phases, and the literal [old-edge predicate](row-link-model.py). The cases were developed and checked by hand with independent analytic agents. No mathematical program, enumeration, model import, native solver, or proof checker was run. The final full-note [independent review](row-low-centered-equality-review.md) records its precise scope and frozen source identity.

## Internal type and convention

A count-three row is L, with three loops, or Q, with one ordinary pair and one loop. A count-four row is P, with one ordinary pair and two loops, or E, with two ordinary pairs and no loops. Write \(e_i=\{i,i+1\}\) modulo three. For red Q containing \(e_i\), its loop is at \(i\) or \(i-1\); the blue rule follows by reflection and color exchange.

All triples of actual rows are nonmonochromatic. Simultaneous column rotation and reflection with color exchange preserve the literal predicate, including its final exception, but do not permute row order. Normalize the low row to red, and its pair to \(e_0\) in the Q case. A two-digit zero cell is oriented from the first named row to the second. A witness column q for a high-high zero \(ij\) means the old triple \(A_iU_qB_j\), in its actual row order; its two U-incident pairs must be selected.

## Three-loop center

Suppose U has type L. A high P neighbor would contribute two further distinct loop-forced zeros, giving at least five zeros in that incident block. It cannot have cross count six. Both high rows therefore have type E.

Normalize L red. A saturated L-to-E block has exactly the cyclic zero set

\[
D=\{02,10,21\}.
\]

If E is above L and blue, L's three loops instead force all three diagonal zeros in the E-to-L block. An upper E ordinary pair requires an additional off-diagonal zero, so this opposite-color order is impossible at cross count six. Hence L cannot be lowest, since that would require both high rows red and make the triple monochromatic.

Let A,B denote the high rows in their actual order. If L is highest and A is blue, the old same-column triples \(L_jA_jB_j\) force all three AB diagonal zeros. If L is highest and A is red, use \(L_{j-1}A_jB_j\) instead. If L is middle, necessarily \(A_R,L_R,B_B\), and use \(A_jL_{j-1}B_j\). In the latter two cases the highest repeated-column vertex is red and the singleton is its red predecessor, so the final exception is absent. All incident pairs avoid D.

With all three diagonal cells absent, each selected ordinary pair of the upper E row requires an additional off-diagonal zero. For upper red \(e_i\), its requirement in column \(i-1\), within rows \(i,i+1\), is not met by a diagonal zero. The two selected pairs use different such columns, hence force two distinct additional zeros. Reflection gives the upper-blue case. There are at least five AB zeros, proving (1) for L.

## Saturated Q phase

Now U has type Q, normalized red with pair \(e_0\) and loop 0 or 2. The complete previously derived Q/P and Q/E pair phases become the following table. Every zero set is oriented Q to its high neighbor.

| High neighbor | Internal selection | Zero set | Restriction |
| :--- | :--- | :--- | :--- |
| Red P | \(e_2\), loops 1,2 | \(S=\{01,02,12\}\) | Q loop 0; either order |
| Blue P | \(e_0\), loops 1,2 | \(V=\{00,02,21\}\) | Q loop 0; P above Q |
| Normal E | \(e_0,e_1\) | \(N=\{02,11,21\}\) | Red E above Q, or either color below Q |
| Inverse E | \(e_0,e_2\) | \(J=\{00,12,20\}\) | Blue E above Q; Q loop 0 |

The normal E phase permits either Q loop. A Q with loop 2 cannot have a saturated P neighbor. These are necessary phase conditions derived from repeated-label and two-row ordinary-edge clauses. No converse feasibility is assumed.

## Two P neighbors

Both P neighbors have loops 1,2. The four loop-forced zeros between them, oriented upper to lower, are

| Ordered high colors | Four loop zeros | Additional upper-pair requirement |
| :--- | :--- | :--- |
| BB | \(12,20,21,02\) | \(00\) or \(10\) |
| BR | \(12,20,11,22\) | \(00\) or \(10\) |
| RB | \(10,21,11,22\) | \(20\) or \(00\) |

Each additional requirement is outside the four existing zeros. RR is impossible because Q is red and the three-row support is nonmonochromatic. This gives five zeros without any three-row witness or high-high saturation premise.

## One P and one E neighbor

All-column old triples first force these P-to-E zeros:

| Q-to-P phase, Q-to-E phase | All-column forced zeros |
| :--- | :--- |
| S,N | \(02,10\) |
| S,J | \(01\) |
| V,N | \(02,20\) |
| V,J | \(01,12,20\) |

For example, a forced \(P_iE_j\) with \(i\ne j\) uses the third column at Q. Direct substitution into S,V,N,J checks both incident pairs. The following table supplies five zeros in every remaining ordered case. Cells are oriented P to E; an “or” is one further zero outside the other four.

| Ordered rows | Five forced zeros | Additional literal witness beyond loops and the preceding table |
| :--- | :--- | :--- |
| \(Q_RP_RE_B\), \(P_RQ_RE_B\) | \(02,10,21,00,12\) | \(Q_2P_0E_0\) forces \(00\); \(Q_2P_1E_2\) forces \(12\). |
| \(Q_RE_BP_R\) | \(11,22,02,10\), and \(01\) or \(21\) | \(E_1P_0P_2\) and selected P pair \(e_2\). |
| \(P_RE_BQ_R\) | \(10,21,01,11,22\) | Same-column triples at 1 and 2. |
| \(E_BP_RQ_R\), \(E_BQ_RP_R\) | \(11,22,01,00,02\) | \(Q_1P_0E_0\) forces \(00\); \(Q_2P_0E_2\) forces \(02\). |
| \(P_BQ_RE_R\), \(P_BQ_RE_B\), \(P_BE_RQ_R\) | \(12,20,02,22\), and \(00\) or \(10\) | Same-column triple at 2; \(P_0P_1E_0\) and selected P pair \(e_0\). |
| \(E_RP_BQ_R\) | \(11,22,02,20,00\) | \(E_0P_0Q_2\) forces \(00\). |
| \(P_BE_BQ_R\), \(E_BP_BQ_R\) | \(01,12,20,00,02\) | \(P_0E_0Q_1\) forces \(00\); \(P_0E_2Q_2\) forces \(02\). |

The row counts in this table are \(2+1+1+2+3+1+2=12\), exhausting the phase-compatible nonmonochromatic orders. In particular, a blue P must remain above Q, and blue E uses N or J according to its position; neither condition is discarded by renaming rows.

All required Q-incident pairs are selected. The displayed ordinary-pair witness \(E_1P_0P_2\) has three columns. The other repeated-column witnesses have the permitted predecessor singleton for a red highest repeated-column vertex, or successor singleton for a blue one. In the potentially exceptional blue-left/red-right orientation, the bottom two columns differ. For \(P_0E_2Q_2\), both occupied-column highest colors are blue. Thus every displayed triple survives the literal final exception.

During hand drafting, the last row's proposed witness \(P_2E_2Q_0\) was rejected because \(Q_0P_2\) is absent in V. The retained witness is \(P_0E_2Q_2\), whose two incident pairs are present. The corrected complete table passed independent hand review before this note was finalized.

## Two E neighbors

Let A,B be the high rows in their actual order. The following cases exhaust Q highest, middle, and lowest.

### Q highest

Both Q-to-E phases are N. If A is blue, witnesses Q columns \(0,1,1,2\) force AB zeros \(00,02,20,22\). The selected upper E pair \(A_1A_2\) and old triple \(A_1A_2B_1\) force \(11\) or \(21\), a fifth zero. Its highest repeated-column vertex is blue and its singleton is the permitted successor; both occupied-column highest colors are blue.

If A is red, B is blue. Q-column witnesses \(2,1,0,1,1\) force respectively

\[
00,02,11,20,22.
\]

The two off-diagonal corner witnesses have three columns. The other three have red highest repeated-column vertex and a red predecessor singleton. All incident pairs avoid N, and the final exception is absent.

### Q middle

For \(A_R,Q_R,B_B\), both phases are N. The same five cells \(00,02,11,20,22\) follow through Q columns \(2,1,0,1,1\), with the same literal predicate checks in the actual middle-Q order.

For \(A_B,Q_R,B_R\) or \(A_B,Q_R,B_B\), Q-to-A is J and Q-to-B is N. The old triples

\[
A_0Q_1B_2,\quad A_1Q_2B_0,\quad
A_2Q_0B_1,\quad A_2Q_2B_2
\]

force AB zeros \(02,10,21,22\). The first three have all columns; the last is same-column with differently colored highest two rows. The selected lower E pair \(B_0B_1\) and old triple \(A_0B_0B_1\) force \(00\) or \(01\), a fifth zero. Here the highest repeated-column vertex is blue and its singleton is the successor. Even when B is red, the bottom two columns differ and the final exception does not apply.

### Q lowest

The phase table leaves precisely these three nonmonochromatic color orders. The Q columns correspond in order to the listed AB zeros.

| Colors A,B,Q | Five forced AB zeros | Q-column witnesses |
| :--- | :--- | :--- |
| RBR | \(01,12,20,22,02\) | \(2,0,1,2,0\) |
| BRR | \(02,10,21,22,12\) | \(1,2,0,2,1\) |
| BBR | \(00,11,22,12,21\) | \(1,2,0,0,0\) |

For RBR and BRR, the first three triples have all columns, and the fourth is same-column with differently colored highest two rows. The last RBR triple is \(A_0B_2Q_0\), with red highest repeated-column vertex and predecessor singleton. The last BRR triple is \(A_1B_2Q_1\), with blue highest repeated-column vertex and successor singleton. In both potentially exceptional cases the bottom two columns differ.

For BBR, the first three triples use a blue repeated-column pair and its successor singleton in Q. Their bottom two columns differ. The last two triples have all columns. Substitution into J for both Q-to-E blocks verifies every incident pair. These five-zero tables also received an additional independent hand check.

## Conclusion and scope

The L reduction and the exhaustive Q–PP, Q–PE, Q–EE cases prove (1). The result is stronger than the previously established copositivity of the \((3,4,4)\) stratum: under the specified two saturated low-centered cross blocks, the formal high-high count-five equality case is impossible too. In that situation the complementary form obeys

\[
z^{\mathsf T}Cz
\ge2x^2+y^2+z^2-2xy-2xz+2yz
=(y+z-x)^2+x^2\ge0.
\]

The theorem concerns actual legal links on the fixed ordered seed. It does not infer a star bound from copositivity, does not require the high-high block to have count six, and does not use a solver result for the proposed boundary. It excludes the specified low-count-three anchor before any new native pilot. Other four-row mechanisms and the strict ordinary-density objective remain open. The primary note is frozen after its complete independent review.
