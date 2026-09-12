# Seven-five-six crossing boundary

## Result and scope

Fix the crossing vector

\[
(b_{01},b_{02},b_{03},b_{12},b_{13},b_{23})=(7,5,6,6,5,6).
\tag{1}
\]

Every improving actual old-pair link on the ordered RBRB seed with this crossing pattern, in any placement, must realize one of the following three formal internal-count assignments after naming its rows as in (1):

| Label | Internal counts `(a_0,a_1,a_2,a_3)` | Full deficit determinant |
| --- | --- | ---: |
| T1 | `(0,2,4,3)` | −5 |
| T2 | `(0,1,4,3)` | −1 |
| T3 | `(0,2,3,4)` | −3 |

Each full matrix has 24 distinct simultaneous placements, and the three placement families are disjoint. Thus this crossing branch reduces to exactly 72 formal matrices. Each has positive definite proper principal matrices and a positive vector with strictly negative full quadratic value. These facts do not establish a legal Boolean pair realization or an actual template.

The crossing sum in (1) is 35. Its triangle sums, in order `012,013,023,123`, are `(18,18,17,17)`. This note classifies only this two-saturated crossing pattern; it does not classify the other remaining patterns at crossing sum 35 or any smaller crossing sum. The ordinary counterexample objective remains open.

Lacia read the complete [entry](../ENTRY.md), the current [zero-boundary report](../output/row-zero-boundary-report.md), the [positive-endpoint theorem](row-seven-wedge.md), the [count-three endpoint theorem](row-seven-triangle.md), and the [full-support criterion](row-four-support.md). The derivation and exact arithmetic are by hand, with an independent analyst checking them in parallel and supplying a [complete review](row-seven-five-six-boundary-review.md). No mathematical program, source import, AST evaluation, compilation, enumeration program, native solver, proof checker, or historical arithmetic replay was executed. Only this new proof and its review are written.

## Necessary reduction

Write `d_i=5−a_i`. The deficit matrix for (1) is

\[
C=\begin{pmatrix}
d_0&-2&0&-1\\
-2&d_1&-1&0\\
0&-1&d_2&-1\\
-1&0&-1&d_3
\end{pmatrix}.
\tag{2}
\]

The completed [proper-support closure](row-triple-closure.md) and its full-support consequence imply that an improving candidate has `1≤d_i≤5`, all proper principal matrices positive semidefinite, and every pair principal determinant strictly positive. These are necessary conditions under assumed improvement, not unconditional matrix conditions for every legal link.

The count-seven edge has a saturated containing triangle. The positive-endpoint theorem therefore gives `a_0a_1=0`, and the endpoint theorem gives `a_0,a_1≤2`. The crossing pattern is preserved by simultaneously exchanging indices zero and one and indices two and three. This permits the algebraic naming

\[
a_0=0,\qquad d_0=5,\qquad m=d_1\in\{3,4,5\}.
\tag{3}
\]

This is a change of names in an aggregate matrix, not an assertion that an arbitrary physical row permutation preserves the RBRB predicate. All physical placements remain separate realization questions.

The pair on the two leaf indices 2,3 has determinant `d_2d_3−1>0`. In particular the two leaf deficits cannot both equal one. We consider first the case where both are at least two, then the two possible positions of a leaf deficit one. This exhausts all candidate deficits.

## Both leaf deficits at least two

For `m≥3` and `d_2,d_3≥2`, the matrix (2) differs from the matrix with diagonal `(5,3,2,2)` by a nonnegative diagonal matrix. It suffices to show that this smallest matrix is positive definite.

Its leaf block is

\[
L=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}>0.
\]

Eliminating that block by completing squares leaves the endpoint Schur complement

\[
S=\begin{pmatrix}13/3&-7/3\\-7/3&7/3\end{pmatrix},
\qquad \det S=14/3>0.
\tag{4}
\]

Its first diagonal is positive, so S is positive definite. The same holds for the full matrix and every nonnegative diagonal increment of it. Consequently this case contains no improving direction, even on unrestricted real masses.

## Exact leaf elimination

Let `x=(x_0,x_1)` denote the endpoint coordinates and `z=(x_2,x_3)` the leaf coordinates. Write

\[
C=\begin{pmatrix}E&B\\B^{\mathsf T}&L\end{pmatrix},
\qquad
B=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}.
\]

The leaf block L is positive definite, and the exact decomposition is

\[
\begin{pmatrix}x\\z\end{pmatrix}^{\mathsf T}C
\begin{pmatrix}x\\z\end{pmatrix}
=(z+L^{-1}B^{\mathsf T}x)^{\mathsf T}L(z+L^{-1}B^{\mathsf T}x)
+x^{\mathsf T}(E-BL^{-1}B^{\mathsf T})x.
\tag{5}
\]

In both remaining cases, `L^{-1}` has strictly positive entries. Hence for positive x, its minimizing leaf vector is

\[
z=-L^{-1}B^{\mathsf T}x=L^{-1}(x_1,x_0)^{\mathsf T}>0.
\tag{6}
\]

Each endpoint Schur complement below has positive diagonal entries and a strictly negative off-diagonal entry. Write such a matrix as `[[α,−β],[−β,γ]]`, where `α,β,γ>0`. If its determinant is nonnegative it is positive semidefinite, and (5) proves full positive semidefiniteness. If its determinant is negative, its quadratic value at `(β/α,1)>0` is `γ−β²/α<0`; equation (6) gives a positive full vector with the same negative value. Thus the determinant sign is an exact noncopositivity criterion in these cases, rather than an unsupported test of full determinant alone. Equality gives a non-improving positive semidefinite matrix.

## Count-four row at index two

Put `d_2=1`, `d_3=k∈{2,3,4,5}`, and `q=1/(k−1)`. The Schur complement in (5) becomes

\[
S_2=\begin{pmatrix}
5-q&-2-q\\
-2-q&m-1-q
\end{pmatrix}.
\tag{7}
\]

Its diagonals are at least four and one. Multiplying its determinant by `det L=k−1` gives

\[
\det C=(k-1)(5m-9)-m-8.
\tag{8}
\]

For `k=2`, this is `4m−17`, whose values at `m=3,4,5` are `−5,−1,3`. For `k≥3`, expression (8) increases strictly in both k and m over the permitted range and has minimum one at `(k,m)=(3,3)`. Therefore precisely `(k,m)=(2,3)` and `(2,4)` have a negative direction. These give T1 and T2.

## Count-four row at index three

Put `d_3=1`, `d_2=k∈{2,3,4,5}`, with the same q. Now

\[
S_3=\begin{pmatrix}
4-q&-2-q\\
-2-q&m-q
\end{pmatrix},
\tag{9}
\]

whose diagonals are at least three and two, and

\[
\det C=(k-1)(4m-4)-m-8.
\tag{10}
\]

For `k=2`, this is `3m−12`, with values `−3,0,3` at `m=3,4,5`. For `k≥3`, expression (10) again increases strictly in both parameters and has minimum five at `(3,3)`. Hence only `(k,m)=(2,3)` is noncopositive, giving T3.

The equality case `(k,m)=(2,4)` is retained and classified correctly: its Schur complement is `[[3,−3],[−3,3]]`, so the full matrix is positive semidefinite. Its positive null vector is `(1,1,2,3)`. It supplies no strict improvement and must not be mistaken for a fourth negative case.

## Proper principal check

The three surviving deficit diagonals are respectively `(5,3,1,2)`, `(5,4,1,2)`, and `(5,3,2,1)`. Direct determinant expansion gives:

| Label | Pair minors in order `01,02,03,12,13,23` | Triple minors in order `012,013,023,123` |
| --- | --- | --- |
| T1 | `(11,5,9,2,6,1)` | `(6,19,4,1)` |
| T2 | `(16,5,9,3,8,1)` | `(11,28,4,2)` |
| T3 | `(11,10,4,5,3,1)` | `(17,8,3,2)` |

Every diagonal and every displayed determinant is positive. The elementary principal square decomposition in the full-support criterion therefore proves positive definiteness of every proper principal. Thus none of the three formal negative cases is removed by the proper-support condition used in the reduction.

Their internal totals are nine, eight, and nine, giving unit scores 79, 78, and 79. All retained ordered pair inequalities `a_i+b_ij≤10` hold, and the seven-edge endpoint types are `(0,2)`, `(0,1)`, and `(0,2)`. These checks concern necessary aggregate conditions. In particular, the literal `043` and `224` all-six face exclusions do not directly remove these matrices: neither has one of those exact all-six faces. No sufficiency for literal pair legality is inferred.

## Exact formal construction data

The positive canonical cofactor vectors are

\[
\begin{array}{c|c|c}
&v=\operatorname{adj}(C)\mathbf1&Cv\\ \hline
\mathrm{T1}&(15,25,50,30)&-5\mathbf1\\
\mathrm{T2}&(18,25,65,41)&-\mathbf1\\
\mathrm{T3}&(17,21,32,46)&-3\mathbf1
\end{array}
\tag{11}
\]

Each identity follows by direct multiplication; invertibility and the already computed determinant identify the canonical adjugate vector. Smaller or appropriately scaled final integer cell masses are:

| Label | Final old row cell masses w | λ in `Cw=−λ·1` | `S=∑w_i` | `W(w)=5S²+λS` |
| --- | --- | ---: | ---: | ---: |
| T1 | `(6,10,20,12)` | 2 | 48 | 11616 |
| T2 | `(36,50,130,82)` | 2 | 298 | 444616 |
| T3 | `(17,21,32,46)` | 3 | 116 | 67628 |

The first two final vectors satisfy `Cw=−2·1`. A common right-hand side cannot be imposed on all three while keeping integer masses: the unique solution of `Cw=−2·1` for T3 is `(34/3,14,64/3,92/3)`. Its canonical integer vector in (11) already yields a strict formal extension and is therefore retained without an unnecessary extra scaling.

If an actual legal link realizing a target is supplied, give each of the three old cells in row i its listed final mass `w_i`, retain the fixed equality seed, and add the new label with mass one through that actual pair link, omitting all `xxi` edges. The retained exact identities give

\[
Q=3S+1,\qquad K=15S^3+3W(w),
\qquad 9K-5Q^3=(27\lambda-45)S-5.
\tag{12}
\]

Consequently the conditional exact totals are:

| Label | Q | K | `9K−5Q³` |
| --- | ---: | ---: | ---: |
| T1 | 145 | 1693728 | 427 |
| T2 | 895 | 398287728 | 2677 |
| T3 | 349 | 23616324 | 4171 |

All three margins are strictly positive. These are formal conditional construction data, not received certificates: no 78-bit legal link, thirteen-label template, or all-four-multiset verification is supplied here.

## Placement and remaining interface

The unique crossing-seven edge fixes its endpoint set `{0,1}` under every crossing-pattern automorphism. Fixing those endpoints individually also fixes their respective unique crossing-five neighbors 2 and 3. Exchanging the endpoints forces the simultaneous exchange of those neighbors. Thus the crossing-pattern automorphism group is exactly `{id,(01)(23)}`.

Each target has its unique internal-zero row at index zero and a positive count at index one, so the nonidentity crossing automorphism does not fix it. Each full target therefore has 24 distinct simultaneous placements. T2 has a different diagonal multiset from the other two. T1 and T3 have the same diagonal multiset, but neither crossing automorphism maps one to the other: the identity preserves their different leaf counts, while `(01)(23)` moves the unique zero to index one. Their 24-placement orbits are disjoint, proving the total 72.

The reduction is complete for (1) under the stated improving-link premises. A future exact realization question for these matrices must retain all 72 physical placements and their associated mass vectors, including T3's different exact normalization. Actual legality remains the missing interface. No new model, preflight, arithmetic execution, or native allocation is authorized by this note, and no global route closure or ordinary strict-density construction is claimed.
