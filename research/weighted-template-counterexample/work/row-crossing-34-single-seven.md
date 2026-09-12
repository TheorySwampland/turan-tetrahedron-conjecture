# Single count-seven block at crossing sum thirty-four

## Result and premise

Each of the five single-seven crossing patterns in the [complete sum-thirty-four parameterization](row-crossing-34-seven.md) is excluded from improvement in the fixed RBRB old-pair extension route. Together with that note's seven multiple-seven exclusions, this will imply that an improving link at crossing sum thirty-four has every crossing count at most six. The present proof covers exactly the five patterns below; the complete parameterization and its multiple-seven proof are separate premises.

The old twelve-label ordered RBRB seed and all old edges remain fixed. Old cell masses are equal within each row; a single new label is added through old-pair edges, with every `xxi` omitted. Write `d_i=5−a_i` and `C=5J−A`. The retained [full-support theorem](row-four-support.md) gives `1≤d_i≤5`, strictly positive pair determinants, and positive semidefinite proper principals under an improving assumption. The retained [seven-endpoint theorem](row-seven-triangle.md) bounds both seven-endpoint internal counts by two, and the [positive-endpoint theorem](row-seven-wedge.md) forces one of those counts to vanish. Every seven-block in an improving link has a saturated containing triangle by the [large-cross theorem](row-large-cross-four.md).

After naming the seven endpoints zero and one, therefore,

\[
(d_0,d_1)=(5,m)\quad\hbox{or}\quad(m,5),
\qquad 3\le m\le5.
\tag{1}
\]

The proof compares real quadratic forms, so a positive definite lower form excludes a negative value at positive row masses. Adding a nonnegative diagonal matrix preserves positive definiteness. All coordinate changes below are algebraic reindexings; no symmetry of the physical seed is assumed.

| Name | Original crossing vector in order `01,02,03,12,13,23` | New row order used below |
| --- | --- | --- |
| A2 | `(7,6,6,5,5,5)` | `(0,1,2,3)` |
| A3 | `(6,6,7,6,5,4)` | `(0,3,1,2)` |
| B2 | `(7,5,6,6,5,5)` | `(0,1,2,3)` |
| C1 | `(5,7,6,6,6,4)` | `(0,2,1,3)` |
| C2 | `(6,7,5,5,6,5)` | `(0,2,1,3)` |

Here C1 and C2 are names within the new crossing-pattern table, not the two historical zero-anchor targets. This note does not identify their names across experiments.

Lacia derived the proof by hand after reading the entry and current canonical report. No mathematical program, source import, AST processing, formula generation, enumeration program, native solver, proof checker, or historical replay was used or allocated. The [independent full review](row-crossing-34-single-seven-review.md) checks the final proof separately.

## A2: a weighted star

The deficit matrix is

\[
C=\begin{pmatrix}
d_0&-2&-1&-1\\
-2&d_1&0&0\\
-1&0&d_2&0\\
-1&0&0&d_3
\end{pmatrix}.
\]

Its positive leaf diagonal block has scalar Schur complement

\[
d_0-\frac4{d_1}-\frac1{d_2}-\frac1{d_3}.
\]

If `d_0=5`, it is at least `5−4/3−2=5/3`. If `d_1=5`, it is at least `3−4/5−2=1/5`. It is strictly positive in both cases, proving positive definiteness. No proper-face filter or internal-total bound is needed.

## B2: two independent leaves

Here

\[
C=\begin{pmatrix}
d_0&-2&0&-1\\
-2&d_1&-1&0\\
0&-1&d_2&0\\
-1&0&0&d_3
\end{pmatrix}.
\]

Eliminating the last two independent positive diagonals gives

\[
\begin{pmatrix}
d_0-1/d_3&-2\\
-2&d_1-1/d_2
\end{pmatrix}.
\]

By (1), its diagonal entries are at least four and two, in either order. Its determinant is at least `4·2−4=4`, so both the Schur complement and the full matrix are positive definite.

## C1: an opposite-sign coupling

In the indicated new order the crossings are `(7,5,6,6,4,6)`, giving

\[
C=\begin{pmatrix}
d_0&-2&0&-1\\
-2&d_1&-1&1\\
0&-1&d_2&-1\\
-1&1&-1&d_3
\end{pmatrix}.
\tag{2}
\]

Strict pair positivity at `23` gives `d_2d_3>1`. Integrality means every possible leaf diagonal dominates `(1,2)` or `(2,1)`. It suffices to prove positive definiteness at these two lower pairs, leaving `d_0,d_1` unchanged.

For `(d_2,d_3)=(1,2)`, the leaf inverse is `[[2,1],[1,1]]`; for `(2,1)` it is `[[1,1],[1,2]]`. The endpoint coupling rows are `(0,−1)` and `(−1,1)`. The respective Schur complements are exactly

\[
\begin{pmatrix}d_0-1&-2\\-2&d_1-1\end{pmatrix},
\qquad
\begin{pmatrix}d_0-2&-1\\-1&d_1-1\end{pmatrix}.
\tag{3}
\]

The first has positive diagonals and determinant at least four. In the second, (1) gives diagonal lower pairs `(3,2)` or `(1,4)`, with determinants at least five and three. Both are positive definite, proving (2) positive definite for every permitted actual diagonal assignment.

## C2: a weighted path

In the indicated order the crossing vector is `(7,6,5,5,5,6)` and

\[
C=\begin{pmatrix}
d_0&-2&-1&0\\
-2&d_1&0&0\\
-1&0&d_2&-1\\
0&0&-1&d_3
\end{pmatrix}.
\]

Again `d_2d_3>1`. Eliminating row three leaves the positive coefficient `d_2−1/d_3`, which is at least one half: if `d_2=1`, integrality forces `d_3≥2`; otherwise `d_2≥2,d_3≥1` gives a lower bound one. Eliminating rows two and one then leaves

\[
d_0-\frac4{d_1}-\frac1{d_2-1/d_3}.
\]

It is at least `5−4/3−2=5/3` when `d_0=5`, or `3−4/5−2=1/5` when `d_1=5`. Every pivot is positive, so the full matrix is positive definite.

## A3: two forbidden equality faces

In the indicated order the crossing vector is `(7,6,6,5,4,6)`. Its deficit matrix is

\[
C=\begin{pmatrix}
d&-2&-1&-1\\
-2&e&0&1\\
-1&0&r&-1\\
-1&1&-1&s
\end{pmatrix},
\quad(d,e)=(5,m)\text{ or }(m,5),\quad3\le m\le5.
\tag{4}
\]

The last two rows satisfy `rs>1`. The face on coordinates `0,2,3` has all three crossings six. Both the [043 literal theorem](row-boundary-face.md) and the [224 literal theorem](row-two-two-four-face.md) apply to it in every physical placement. Their forbidden deficit multisets are respectively `{5,1,2}` and `{3,1,3}`. These are restrictions on actual legality, not consequences of a determinant sign.

If `r,s≥2`, it suffices to use `r=s=2`. The Schur complement of that leaf block is

\[
\begin{pmatrix}d-2&-1\\-1&e-2/3\end{pmatrix}.
\tag{5}
\]

For `(d,e)=(5,m)`, its determinant is at least six; for `(d,e)=(m,5)`, it is at least `10/3`. Its diagonals are positive in both cases.

The remaining possibilities have one leaf deficit one and the other `k≥2`. Put `q=1/(k−1)`. Direct leaf inversion gives

\[
\begin{array}{c|c}
(r,s)&\text{Endpoint Schur complement}\\\hline
(1,k)&\begin{pmatrix}d-1-4q&-2+2q\\-2+2q&e-q\end{pmatrix}\\[4pt]
(k,1)&\begin{pmatrix}d-1-4q&-1+2q\\-1+2q&e-1-q\end{pmatrix}.
\end{array}
\tag{6}
\]

When `d=5,e=m`, the case `k=2` is the forbidden 043 face. Thus `k≥3`, so `0<q≤1/2`. The determinants of (6), in its row order, are

\[
4(m-1)(1-q),\qquad 4m-5-4(m-1)q.
\tag{7}
\]

The first is positive; the second is at least `2m−3≥3`. The first diagonal is at least two and the other diagonals are positive, establishing positive definiteness throughout this branch.

Now let `d=m,e=5`. Positive semidefiniteness of the proper all-six face requires

\[
m(k-1)-(k+3)\ge0.
\tag{8}
\]

At `k=2`, this forces `m=5`, already forbidden by 043. At `k=3,m=3`, the deficit face `{3,1,3}` is forbidden by 224. All surviving cases therefore have `k=3,m≥4` or `k≥4,m≥3`.

The determinants of (6) in this branch are

\[
5m-9-(m+11)q,\qquad 4m-5-(m+11)q.
\tag{9}
\]

At `k=3`, their minima over `m≥4` are both `7/2`. At `k≥4`, use `q≤1/3`; both expressions increase with m and decrease with q. Their minima are `4/3` and `7/3` respectively. The first diagonal is positive: at least one in the former case and at least `2/3` in the latter. The second diagonals are also positive. Thus every surviving Schur complement and full matrix (4) is positive definite.

This exhausts all integer leaf deficits: both at least two, or one equal to one. The strict pair premise already excludes `(1,1)`. Both placements of the leaf deficit one and both positions of the zero internal seven-endpoint are retained. The two singular proper faces are excluded by their separate literal theorems, rather than by incorrectly strengthening proper-support semidefiniteness to strict definiteness.

## Consequence and limit

Every one of the five matrices is positive definite under the necessary improving-link premises and applicable literal face exclusions. None can therefore have a negative value at positive row masses. The proof needs no new finite unit-score calculation or internal-total cutoff.

Together with the independently reviewed complete twelve-pattern parameterization and seven multiple-seven comparisons, this closes every improving count-seven case at crossing sum thirty-four. Any remaining improvement at that sum must have every crossing at most six. Its loss from the all-six count vector is two, leaving one count-four block, two adjacent count-five blocks, or two disjoint count-five blocks. This is a necessary aggregate division, not actual realization or a complete lower-crossing exclusion.

The broader fixed-row route and ordinary counterexample objective remain unresolved. No actual strict-density construction is produced. All new deductions in this note are hand proofs; the best actual verified limiting density remains `5/9`.
