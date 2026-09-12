# Disjoint seven-block boundary

## Result

Two of the four remaining crossing-sum-thirty-five patterns cannot improve in the fixed ordered RBRB route. In edge order `(01,02,03,12,13,23)`, the excluded vectors are

\[
(6,5,7,7,5,5),\qquad (5,6,7,7,6,4).
\tag{1}
\]

Their count-seven blocks are disjoint and cover all four rows. The retained endpoint bound then permits a positive definite lower matrix in each case. The exclusion applies to every assignment of the displayed indices to the four physical rows, without treating a physical row permutation as a symmetry of seed legality.

Together with the [previous boundary report](../output/row-zero-boundary-report.md), any improving actual link with crossing sum thirty-five must have one of just two remaining crossing vectors, up to such assignments:

\[
(7,5,6,6,5,6),\qquad (6,6,6,6,6,5).
\tag{2}
\]

These are necessary patterns, not legal constructions or a statement that an improvement exists. No case at a smaller crossing sum is excluded by this note.

## Premise and method

The route retains the old twelve-label RBRB equality seed and its edges, uses equal cell masses within each row, adds one new label through an old-pair link, and omits every repeated-new-label edge `xxi`. If A is the symmetric row-count matrix, write `C=5J−A`. Improvement requires a negative value of its quadratic form on positive row masses.

The retained [count-three endpoint theorem](row-seven-triangle.md), together with [necessary seven-block saturation](row-large-cross-four.md) and proper-support closure, gives

\[
b_{rs}=7\quad\Longrightarrow\quad a_r,a_s\le2
\tag{3}
\]

under the improvement assumption. This is enough here; the newer zero-endpoint theorem is not needed. Both seven-edges in (1) are `03` and `12`, so every diagonal satisfies `5−a_i≥3`.

The [crossing-sum classification](row-cross-sum-thirty-five.md) gives five necessary vectors at thirty-five. The [complete three-saturated reduction](row-three-saturated-boundary.md) and independently reviewed [verified exact-union exclusion](row-zero-anchor-execution-review.md) close the first of those five for improvement. Applying (1) to two of the remaining four leaves exactly (2). These retained results are used at their stated scopes and are not replayed.

Lacia read the complete exploration entry and current canonical report. This note uses source reading and hand algebra, with a separate [full independent review](row-disjoint-seven-boundary-review.md). No mathematical program, model import, enumeration execution, native solver, proof checker, or historical arithmetic replay was used. No older proof or execution record is changed.

## First lower matrix

For the first crossing vector in (1), let

\[
C_1=\begin{pmatrix}
3&-1&0&-2\\
-1&3&-2&0\\
0&-2&3&0\\
-2&0&0&3
\end{pmatrix}.
\tag{4}
\]

For all real x,

\[
x^{\mathsf T}C_1x
=2(x_0-x_3)^2+2(x_1-x_2)^2+(x_0-x_1)^2+x_2^2+x_3^2.
\tag{5}
\]

The first three terms are the weighted path differences along `3,0,1,2`. Expansion gives diagonal three at every coordinate and precisely the off-diagonal entries in (4). If the sum vanishes, its last two terms give `x_2=x_3=0`; the first two then give `x_0=x_1=0`. Thus `C_1` is positive definite.

The actual matrix is

\[
C=C_1+\operatorname{diag}(2-a_0,2-a_1,2-a_2,2-a_3).
\tag{6}
\]

Every added diagonal is nonnegative by (3). Consequently the actual form is positive definite and cannot have the negative value required for improvement.

## Second lower matrix

For the second crossing vector in (1), use

\[
C_2=\begin{pmatrix}
3&0&-1&-2\\
0&3&-2&-1\\
-1&-2&3&1\\
-2&-1&1&3
\end{pmatrix}.
\tag{7}
\]

Write

\[
U=x_0+x_1,\quad P=x_0-x_1,\quad
V=x_2+x_3,\quad Q=x_2-x_3.
\]

Its exact form is

\[
\begin{aligned}
x^{\mathsf T}C_2x
&=\frac32U^2+\frac32P^2+2V^2+Q^2-3UV+PQ\\
&=\frac32(U-V)^2+\frac12V^2
+\frac32\left(P+\frac Q3\right)^2+\frac56Q^2.
\end{aligned}
\tag{8}
\]

All coefficients in the second line are positive. A zero forces `V=Q=0`, followed by `U=P=0`; the sum-and-difference change of coordinates is invertible. Hence `C_2` is positive definite on all real vectors. As a separate check on nonnegative masses, the same form equals

\[
(x_0-x_2)^2+2(x_0-x_3)^2
+2(x_1-x_2)^2+(x_1-x_3)^2+2x_2x_3.
\tag{9}
\]

The actual C is again this lower matrix plus the nonnegative diagonal in (6), so it is positive definite. This excludes the second pattern for improvement.

## Scope

The proofs need only the endpoint-at-most-two consequence for improving seven-blocks. They use neither the internal-total-nine cutoff, a new unit-score calculation, the zero-endpoint strengthening, nor any assumption that every formal crossing vector is legal. The positive definite comparisons apply uniformly to all internal profiles allowed by (3).

The ordinary counterexample objective remains unresolved, with best actual verified limiting density `5/9`. Both remaining patterns in (2), smaller crossing sums, and construction routes outside the fixed homogeneous-row one-label extension require further analysis. No new mathematical execution is allocated here.
