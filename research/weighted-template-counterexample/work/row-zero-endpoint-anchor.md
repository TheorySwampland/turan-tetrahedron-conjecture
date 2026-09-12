# Zero-endpoint count-seven anchor

## Result

Two new formal aggregate targets pass the exact arithmetic and retained necessary count conditions for the fixed ordered RBRB route. Neither is an actual legal link or a counterexample. Both have crossing counts `(7,6,6,5,5,6)` in edge order `(01,02,03,12,13,23)`. Their internal counts are respectively `(2,0,4,1)` and `(2,0,4,2)`. Each has 24 distinct simultaneous row placements, giving 48 distinct formal profiles.

The first deficit matrix has all proper principal matrices positive definite. The second has a singular positive semidefinite proper face of internal type `224`; it must not be removed by demanding strictly positive proper minors. A brief literal argument below restricts the displayed physical placement, but supplies neither a construction nor a complete placement exclusion.

Lacia read the complete [entry](../ENTRY.md), the current [saturation report](../output/row-saturation-report.md), the literal [old-edge predicate](row-link-model.py), and the relevant [pair geometry](row-count-geometry.md), [count-seven proof](row-seven-wedge.md), [crossing-sum reduction](row-cross-sum-thirty-five.md), and [centered equality](row-high-centered-equality.md) sources. This note uses source inspection and hand reasoning only. No mathematical program, import, AST processing, grid, enumeration execution, native solver, proof checker, or historical arithmetic replay was run. Only this new note and its [independent review](row-zero-endpoint-anchor-review.md) are written. No source model, execution, or alteration of older evidence is authorized by this audit.

## Matrix and proper support

For `h=1,2`, write

\[
A^{(h)}=\begin{pmatrix}
2&7&6&6\\
7&0&5&5\\
6&5&4&6\\
6&5&6&h
\end{pmatrix},\qquad
C^{(h)}=5J-A^{(h)}=
\begin{pmatrix}
3&-2&-1&-1\\
-2&5&0&0\\
-1&0&1&-1\\
-1&0&-1&5-h
\end{pmatrix}.
\tag{1}
\]

Put `d=5−h`. Eliminating the coordinate whose diagonal is five gives the determinant identity

\[
\det C^{(h)}
=5\det\begin{pmatrix}11/5&-1&-1\\-1&1&-1\\-1&-1&d\end{pmatrix}
=5\bigl[(11/5)(d-1)-d-3\bigr]
=6d-26.
\tag{2}
\]

Thus the full determinants are minus two and minus eight. The principal minor lists are

| Target | Pair minors in order `01,02,03,12,13,23` | Triple minors in order `012,013,023,123` |
| --- | --- | --- |
| `h=1` | `(11,2,11,5,20,3)` | `(6,39,2,15)` |
| `h=2` | `(11,2,8,5,15,2)` | `(6,28,0,10)` |

For a hand cross-check, the four triple determinants are `6`, `11d−5`, `2d−6`, and `5(d−1)`. All singleton diagonals and pair determinants are positive. Every triple of the first matrix is positive definite, as are the second matrix's triples other than `023`: eliminating their positive leading pivots leaves a positive final pivot because their displayed determinants are positive.

For the exceptional second face, the exact identity is

\[
(x_0,x_2,x_3)\,C^{(2)}_{023}\,(x_0,x_2,x_3)^{\mathsf T}
=(x_2-x_0-x_3)^2+2(x_0-x_3)^2.
\tag{3}
\]

It is positive semidefinite with positive null ray `(1,2,1)`. Consequently every proper principal matrix of both targets is copositive; the second target legitimately lies on a proper-face boundary.

## Exact negative direction and extension

Direct matrix multiplication gives

\[
C^{(1)}(28,11,45,18)^{\mathsf T}=-\mathbf1,
\qquad
C^{(2)}(11,4,18,9)^{\mathsf T}=-2\mathbf1.
\tag{4}
\]

The four coordinates in the first product are `84−22−45−18`, `−56+55`, `−28+45−18`, and `−28−45+72`, all minus one. Those in the second are `33−8−18−9`, `−22+20`, `−11+18−9`, and `−11−18+27`, all minus two.

Use final old row cell masses

\[
w^{(1)}=(56,22,90,36),\qquad w^{(2)}=(11,4,18,9).
\tag{5}
\]

Each listed entry is repeated across its row's three old labels. No further multiplier is applied. Both vectors satisfy `Cw=−2·1`, and therefore give a strictly negative value `wᵀCw=−2S`, where `S=∑w_i`. Their full-support adjugate vectors are positive: `adj(C^(1))1=w^(1)`, while `adj(C^(2))1=4w^(2)`. In particular, the smaller second vector is not the unscaled canonical adjugate vector.

For a legal link realizing either matrix, the retained homogeneous seed and one-new-label identity would give

\[
W=w^{\mathsf T}Aw=5S^2+2S,\qquad
Q=3S+1,\qquad K=15S^3+3W,
\]

\[
9K-5Q^3=27(W-5S^2)-45S-5=9S-5.
\tag{6}
\]

The old edges are retained and every repeated-new-label edge `xxi` is omitted; the new-label mass is one. The exact conditional values are

| Target | S | W | Old K | Final Q | Final K | `9K−5Q³` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `h=1` | 204 | 208488 | 127344960 | 613 | 127970424 | 1831 |
| `h=2` | 42 | 8904 | 1111320 | 127 | 1138032 | 373 |

For example, `204³=8489664` and `42³=74088`; multiplying by fifteen gives the two old numerators, and adding `3W` gives the final numerators. The margins are `9·204−5` and `9·42−5`. These are formal arithmetic controls, not literal receiver output.

## Necessary count audit

Both crossing sums are 35. Their triangle sums in order `012,013,023,123` are `(18,18,18,16)`. The sole count-seven block is `01`, with endpoint counts `(2,0)`. Its two containing triangles are saturated, and each has other counts six and five. Thus its outside crossing sums are eleven, or equivalently its outside deficit sums are minus one. The negative-two graph consists of one edge.

All internal counts are at most four. Their totals are seven and eight, and their unit scores are 77 and 78. They lie below both the total-eleven bound and the sharper total-nine condition at crossing sum 35. Every endpoint sum `a_i+b_ij` is at most ten, and the seven-block endpoint sum is two. There is no double-seven center, no count-three row, no pair of count-four rows, and no all-four-triangle saturation. The new positive-endpoint count-seven implication also leaves them: its seven-block has an empty endpoint. The arithmetic audit does not depend on that newer implication's acceptance or on the crossing-pattern classification being sufficient.

The reviewed four-row all-six theorem has an absent premise: only the triangle `023` has all three crossings six. Its three-row singular second face has internal counts `(2,4,2)`, so neither existing centered equality theorem with count-three rows applies. The separately proposed `043` all-six proper-face obstruction likewise has different internal counts. No equality or singularity condition here is treated as a literal feasibility certificate.

For the first matrix all diagonal entries are distinct, so a simultaneous row permutation preserving it fixes every row. For the second, the zero-count and count-four rows are uniquely fixed. Its two count-two rows cannot be exchanged, because their crossings to the zero-count row are seven and five. Its stabilizer is also trivial. Thus each target has exactly `4!=24` distinct placements. Their diagonal multisets differ, so the two placement families are disjoint. This counts matrices; it does not assert that physical row permutation preserves seed legality.

## Brief literal restriction

Consider only the displayed physical placement: row zero is the highest red row, row one is blue and empty internally, and row two is red. The saturated support `012` already forces the count-two row zero to use two loops, rather than one ordinary pair. The following short argument checks the stronger highest-pair subcase directly; it does not assume that the empty opposite endpoint contains a loop.

Suppose row zero has an ordinary pair. Rotate columns so that it is `01`. In the usual RBR crossing cover write the rows as A,P,T, with cover triples `a+p+t=0` modulo three. Label each cover cell `(a,p)` by X, Y, or Z according to whether its missing pair lies in AP, AT, or PT. Saturation gives exactly one label per cell. Seven selected AP pairs leave two X cells. The literal ordinary-pair rules restrict their complete set to

\[
\{01,02\},\quad\{01,12\},\quad\{02,11\},\quad\{11,12\}.
\tag{7}
\]

The same A ordinary pair toward T requires `(Y02 or Y11)` and `(Y01 or Y10)`. Three further old crossing triples supply

\[
X00\ \text{or}\ Y01\ \text{or}\ Z10,
\]

\[
X22\ \text{or}\ Y20\ \text{or}\ Z02,
\qquad
X10\ \text{or}\ Y11\ \text{or}\ Z20.
\tag{8}
\]

Their physical column triples are `002`, `221`, and `101`, respectively. Each has a highest red repeated-column vertex and its predecessor singleton; its bottom columns differ, so the final deletion exception does not apply.

If X01 occurs, the second ordinary-pair condition forces Y10, while the first clause in (8) forces Z10. Otherwise X11 occurs. If X02 is the other X cell, the second and third clauses in (8) force Y20 and Z20. If X12 is the other X cell, the first ordinary-pair condition forces Y02; the same two clauses again force Y20 and Z20. Every case gives two distinct missing-pair labels in one cover cell, a contradiction.

Thus the displayed row zero has two loops. Its count-four neighbor row two at crossing count six cannot have type P, one ordinary pair and two loops: the four loops in the two endpoints force four distinct crossing zeros, while only three are available. Row two must have type E, two ordinary pairs and no loops. This argument is the same for both targets. It does not classify all E phases, give a literal realization, or prove the result for every other physical placement.

## Scope

The two formal controls survive the audited necessary aggregate conditions. Their exact margins are correct, all proper supports are copositive, and the singular second face is explicitly retained. The bounded literal probe narrows the displayed placement but leaves the 48-placement realization question unresolved. Any later SAT candidate must satisfy the full old-triple link clauses and the retained literal template receiver, including every four-label multiset; an aggregate matrix alone does not establish legality. No mathematical execution or candidate receiver was run for this note.
