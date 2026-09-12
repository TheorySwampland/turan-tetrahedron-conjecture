# Three saturated triangle boundary

## Result

Consider an improving actual old-pair link on the fixed ordered RBRB equality seed, with crossing-count sum thirty-five and exactly three crossing-triangle sums eighteen. Its row-count matrix must be one of the following two matrices, after assigning the displayed indices to the four fixed physical rows:

\[
\boxed{
A_h=
\begin{pmatrix}
2&7&6&6\\
7&0&5&5\\
6&5&4&6\\
6&5&6&h
\end{pmatrix},
\qquad h\in\{1,2\}.}
\tag{1}
\]

Each matrix has twenty-four distinct simultaneous placements. Thus this branch has at most forty-eight labeled aggregate possibilities. This is a complete necessary hand reduction under the retained premises, not an executed placement search or a claim that any placement is legal. Call the two formal cases C1 and C2 according as h is one or two.

The scope retains every old seed edge, equal cell masses within each row, one new label, and omission of every outgoing repeated-new-label edge. The proof uses the newly reviewed literal exclusion of a three-row face with internal counts zero, three, and four and all crossing counts six. It does not invoke a separate proposed exclusion of the two-two-four face. In particular, the singular proper face of C2 is deliberately retained.

Lacia read the complete [entry](../ENTRY.md), the retained crossing-boundary and endpoint results, the new face proof and its full review, and the proper-support and full-support results. A separate hand analyst independently checked the Schur reduction and every case; the final artifact receives an [independent full review](row-three-saturated-boundary-review.md). No mathematical program, source import, enumeration program, native solver, proof checker, or historical arithmetic replay was used. Only this new note and its authorized review are written.

## Frozen premise

The following reviewed deductions supply the literal and aggregate input:

* The [crossing-sum classification](row-cross-sum-thirty-five.md) leaves only crossing vector \((7,6,6,5,5,6)\), in edge order \(01,02,03,12,13,23\), when the crossing sum is thirty-five and three triangles are saturated. Its other possible incident pattern is already closed by a positive definite lower matrix.
* The [positive-endpoint theorem](row-seven-wedge.md) gives \(a_0a_1=0\) at the unique count-seven block of an improving link. The older [count-three endpoint theorem](row-seven-triangle.md) gives \(a_0,a_1\le2\).
* The [proper-support closure](row-triple-closure.md) makes every principal deficit matrix of order at most three copositive. For an improving link it also gives \(0\le a_i\le4\); its [full-support consequence](row-four-support.md) gives strictly positive pair minors.
* The new [literal face theorem](row-boundary-face.md) excludes internal-count multiset \((0,3,4)\) with all three crossing counts six on every physical three-row support and every assignment of the counts.

The final source pins of the three new input proofs and their independent reviews are:

| Input | Primary SHA-256 | Review SHA-256 |
| --- | --- | --- |
| [Crossing sum thirty-five](row-cross-sum-thirty-five.md) | 482d5034bb2db1eadc6322bca12d70c785a50ca69b6277e2cdaa84ff66d1f759 | b2f7598a7889da0c87929cb20388834de613ef1b3d4430497b5e2f88cb22b60c |
| [Positive endpoint](row-seven-wedge.md) | 19b2e1902208e6a91759ee53e76c84aed93a7014a3a920a8d7e6bf13c1cca414 | b8bc2d19be2845576425976328d427ed1b8cec16aa8a3579a676aca9df4a7486 |
| [Singular proper face](row-boundary-face.md) | f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c | 0dee71a9848e4e6f3b7ec4bd9053164d49ae3f4bc4767e0d6e93248b653ca062 |

The retained endpoint, proper-support, and full-support primary hashes are respectively 303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa, a679369b2a48d31491eba0410831a56bfcf1f85696d015835973b33a244c982d, and b84a480ce7ccb25998e4d43e2d64f7baf1e6169bc15f40f4dfe93c4edc60022b. Hash inspection is file metadata work, not mathematical replay.

Every literal premise applies to the actual ordered seed in every relevant placement. Relabeling below names matrix coordinates for analysis; it does not assert that a physical row permutation preserves the old predicate.

## Exact quadratic reduction

Write \(d_i=5-a_i\). The retained crossing vector gives

\[
C=5J-A=
\begin{pmatrix}
d_0&-2&-1&-1\\
-2&d_1&0&0\\
-1&0&d_2&-1\\
-1&0&-1&d_3
\end{pmatrix}.
\tag{2}
\]

Every \(d_i\) is an integer between one and five. The two count-seven endpoint deficits satisfy

\[
d_0,d_1\in\{3,4,5\},
\qquad d_0=5\ \text{or}\ d_1=5.
\tag{3}
\]

The leaf block on indices two and three is

\[
L=\begin{pmatrix}d_2&-1\\-1&d_3\end{pmatrix},
\qquad \Delta=d_2d_3-1>0.
\tag{4}
\]

Its positive definiteness follows from the retained strict pair condition under the improvement assumption. There is also a direct check of the only possible singular case: since both deficits are positive integers, \(\Delta=0\) would mean \(d_2=d_3=1\). The proper face on indices zero, two, and three at coordinates \((s,1,1)\) would then have value \(d_0s^2-4s<0\) for sufficiently small positive s. This contradicts proper-support copositivity. Thus no singular leaf block is omitted in using (4).

Set

\[
\eta=d_0-\frac4{d_1},
\qquad
R=\mathbf1^{\mathsf T}L^{-1}\mathbf1
=\frac{d_2+d_3+2}{d_2d_3-1}.
\tag{5}
\]

The endpoint alternatives (3) give \(\eta\ge11/5\). Indeed, \(d_0=5\) gives \(\eta\ge11/3\), while \(d_1=5\) gives \(\eta\ge3-4/5=11/5\).

For an arbitrary real vector x, put \(u=(x_2,x_3)^{\mathsf T}\). Completing squares twice gives

\[
\begin{aligned}
x^{\mathsf T}Cx
&=d_1\left(x_1-\frac{2x_0}{d_1}\right)^2\\
&\quad+\left(u-x_0L^{-1}\mathbf1\right)^{\mathsf T}
L\left(u-x_0L^{-1}\mathbf1\right)\\
&\quad+(\eta-R)x_0^2.
\end{aligned}
\tag{6}
\]

The inverse vector is strictly positive:

\[
L^{-1}\mathbf1
=\frac1\Delta
\begin{pmatrix}d_3+1\\d_2+1\end{pmatrix}>0.
\tag{7}
\]

Consequently (6) is an exact copositivity criterion for this matrix:

\[
C\text{ is noncopositive}
\quad\Longleftrightarrow\quad
\eta<R.
\tag{8}
\]

If \(\eta<R\), choose \(x_0=1\), \(x_1=2/d_1\), and \(u=L^{-1}\mathbf1\). Every coordinate is positive and the value is \(\eta-R<0\). If \(\eta\ge R\), all terms in (6) are nonnegative for every real vector. Equality gives a positive null vector, not a strict improvement; strict inequality in the other direction gives positive definiteness. Thus the reduction does not confuse failure of positive definiteness with failure of copositivity.

The same completion on the proper face \(023\), without eliminating index one, shows that proper-support copositivity requires

\[
d_0\ge R.
\tag{9}
\]

If this inequality failed, the positive vector \((1,L^{-1}\mathbf1)\) would have negative value on that proper face. Equality in (9) is allowed and gives its positive null vector.

## Forced count-four leaf

If both leaf deficits are at least two, write \(d_2=2+s\) and \(d_3=2+t\), with \(s,t\ge0\). Then

\[
2-R
=\frac{2d_2d_3-d_2-d_3-4}{d_2d_3-1}
=\frac{3s+3t+2st}{d_2d_3-1}
\ge0.
\tag{10}
\]

Thus \(R\le2<11/5\le\eta\), contradicting (8). At least one leaf therefore has deficit one, equivalently internal count four.

The crossing vector is invariant under exchanging the two leaf index names. Name the count-four leaf two and put \(d_3=k\). Positive definiteness of L excludes \(k=1\), while the internal bounds give

\[
d_2=1,\qquad k\in\{2,3,4,5\},
\qquad
R=1+\frac4{k-1}.
\tag{11}
\]

The four exact values of R are respectively \(5,3,7/3,2\). This leaf naming is again only an aggregate reindexing, with every resulting assignment to physical rows retained.

## Complete endpoint case

First suppose \(a_0=0\), so \(d_0=5\). This case includes both endpoints empty. The other endpoint has \(d_1\in\{3,4,5\}\), giving \(\eta\ge11/3>3\). Equation (8) can therefore hold only at \(k=2\), where \(R=5\).

This case cannot be removed by making the proper-face inequality strict: equation (9) is exactly an equality. The face \(023\) has internal counts \((0,4,3)\), all crossing counts six, and positive deficit-kernel vector \((1,3,2)\). The new literal face theorem excludes that actual face in every placement. This closes all \(a_0=0\) cases, independently of the other endpoint's allowed internal count.

It remains that \(a_0>0\). The positive-endpoint theorem forces \(a_1=0\), hence \(d_1=5\), and the older endpoint bound leaves only \(a_0=1\) or two.

If \(a_0=1\), then \(d_0=4\) and \(\eta=16/5>3\). Again only \(k=2\) could satisfy (8). But then \(R=5>d_0=4\), violating the proper-face condition (9). This case is already excluded by proper-support copositivity and does not need a literal singular-face theorem.

If \(a_0=2\), then \(d_0=3\) and \(\eta=11/5\). The complete remaining list is:

| Other leaf deficit k | R | Proper face condition | Full form |
| --- | --- | --- | --- |
| 2 | 5 | Fails \(d_0\ge R\) | Excluded by proper support |
| 3 | 3 | Equality | Negative positive direction |
| 4 | \(7/3\) | Strict inequality | Negative positive direction |
| 5 | 2 | Strict inequality | Positive definite |

Only k equal to three or four remains. Since \(a_3=5-k\), these are exactly h equal to two or one in (1). This exhausts both zero-endpoint choices, every allowed nonzero endpoint count, and every leaf deficit. The only literal addition beyond the retained endpoint and proper-support results was the stated \((0,3,4)\) face exclusion.

## Formal survivor and singular face

The surviving matrices are formal noncopositive controls. With k equal to four for C1 and three for C2, the positive vectors supplied by (7) and (8) are

\[
\begin{array}{c|c|c}
&x&q_C(x)\\ \hline
\mathrm{C1}&(1,\ 2/5,\ 5/3,\ 2/3)&-2/15\\
\mathrm{C2}&(1,\ 2/5,\ 2,\ 1)&-4/5
\end{array}
\tag{12}
\]

These are aggregate vectors, not legal-link or template certificates. The exact pair minors, in lexicographic support order, are

\[
11,\quad2,\quad3k-1,\quad5,\quad5k,\quad k-1.
\]

The triple minors in order \(012,013,023,123\) are

\[
6,\quad11k-5,\quad2k-6,\quad5(k-1).
\tag{13}
\]

All pairs are positive definite for both values of k. C1 has every proper principal positive definite. C2 has only the triple \(023\) singular; equation (9) and the positive definite leaf block prove that this face is positive semidefinite, with kernel spanned by \((1,2,1)\). The other proper triples are positive definite. Thus equality in the proper-face condition cannot be silently discarded from this reduction.

For another exact check, the full determinant is

\[
\det C=5(k-1)(\eta-R)
=
\begin{cases}
-2,&\mathrm{C1},\\
-8,&\mathrm{C2}.
\end{cases}
\tag{14}
\]

Their diagonal sums are seven and eight, and their unit scores are seventy-seven and seventy-eight. The retained score upper bounds do not remove either formal matrix.

## Placement and remaining scope

The crossing pattern itself distinguishes index zero from index one: zero meets the count-seven edge and two count-six edges, while one meets the count-seven edge and two count-five edges. Only the two leaf indices could be exchanged by a crossing-pattern automorphism. Their internal counts are four and h, with \(h<4\), so that exchange is not an automorphism of either full matrix. Hence each matrix has trivial simultaneous row-column automorphism group and exactly \(4!=24\) distinct placements. The two diagonal multisets differ, so the families do not overlap.

Every improving actual link with crossing sum thirty-five and three saturated triangles must realize one of these forty-eight labeled aggregates. Conversely, equations (12)–(14) establish only formal matrix negativity and the proper-principal conditions. Actual Boolean pair legality in the fixed physical order remains necessary before any negative vector can yield a strict weighted construction.

The note does not close the two-saturated part of the crossing-sum-thirty-five boundary, any lower crossing sum, or all zero-endpoint count-seven links. It does not exclude every singular proper face. The ordinary counterexample objective remains unresolved, with no improvement of the actual verified density beyond \(5/9\), and no mathematical execution is allocated here.
