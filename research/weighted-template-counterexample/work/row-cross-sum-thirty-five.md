# Crossing sum thirty-five

## Result

Every improving old-pair link on the fixed ordered RBRB equality seed satisfies

\[
\sum_{0\le i<j\le3}b_{ij}\le35.
\tag{1}
\]

At equality, the crossing counts belong to only five aggregate patterns, up to assigning their four indices to the fixed physical rows. Three additional patterns allowed by the triangle sums and maximum crossing count seven are copositive by explicit positive definite lower matrices. The five survivors are necessary count patterns, not actual legal links or an executed search.

The scope retains all old edges, equal cell masses within each row, one new label, and omission of every repeated-new-label edge `xxi`. Lacia read the complete [entry](../ENTRY.md), [all-six geometry](row-all-six-geometry.md) and its [full review](row-all-six-geometry-review.md), the prior [saturation assembly](row-saturation-assembly.md), [large-cross reduction](row-large-cross-four.md), and [double-seven center theorem](row-seven-center.md). This is a hand deduction with a separate [independent review](row-cross-sum-thirty-five-review.md). No mathematical program, import, enumeration program, solver, proof checker, or historical arithmetic replay was used.

## Triangle deficit

Let `T_i` denote the crossing-count sum on the three rows other than `i`, and set

\[
B=\sum_{i<j}b_{ij},\qquad \delta_i=18-T_i\ge0.
\]

Each crossing block appears in exactly two triangle sums. Therefore

\[
\sum_i\delta_i=72-2B.
\tag{2}
\]

The prior cover bound gives `B≤36`. If `B=36`, every triangle is saturated. The reviewed saturation assembly would then force an improving link to have every crossing count six, which the new geometry theorem makes impossible even without an improvement assumption. Thus `B≤35` for improvement. This does not assert that every legal link has crossing sum at most thirty-five: the reduction from four saturated triangles to all-six uses improvement.

If `B=35`, the four nonnegative integer deficits sum to two. Up to relabeling the indices for analysis, the only possibilities are

\[
(\delta_0,\delta_1,\delta_2,\delta_3)
=(2,0,0,0)\quad\text{or}\quad(1,1,0,0).
\tag{3}
\]

Index relabeling here classifies matrices; it never asserts that a permutation of physical rows preserves seed legality. The previously proved necessary bounds `a_i≤4`, `b_ij≤7`, and the endpoint bound `a_i≤2` on each count-seven block remain in force for an improving link.

## Three saturated triangles

First suppose the deficits are `(2,0,0,0)`. The three incident counts at row zero have sum

\[
b_{01}+b_{02}+b_{03}=B-T_0=35-16=19.
\]

Write these counts as `x,y,z`. Each is at most seven, so each is at least five, and their unordered triple is either `766` or `577`. The saturated triangles containing row zero give

\[
b_{23}=x-1,\qquad b_{13}=y-1,\qquad b_{12}=z-1.
\tag{4}
\]

Thus there are exactly two aggregate possibilities under these premises. No defective-cover enumeration is needed for this count classification.

The `577` possibility is non-improving. Set `(x,y,z)=(5,7,7)`. Row zero is the common count-seven center of triangle `023`, whose leaf count is four; hence `a_0=0` by the literal center theorem. The two count-seven endpoints give `a_2,a_3≤2`, while `a_1≤4`. For `C=5J-A`, decreasing its diagonal to these allowed maxima gives the lower matrix

\[
C_*=\begin{pmatrix}
5&0&-2&-2\\
0&1&-1&-1\\
-2&-1&3&1\\
-2&-1&1&3
\end{pmatrix}.
\tag{5}
\]

The actual matrix is `C_*` plus a nonnegative diagonal matrix. With coordinates `(x,z,u,v)` and `S=u+v`, `D=u-v`, its lower form is

\[
\begin{aligned}
(x,z,u,v)C_*(x,z,u,v)^{\mathsf T}
&=2(S-x-z/2)^2+D^2\\
&\quad+\tfrac12(z-2x)^2+x^2.
\end{aligned}
\tag{6}
\]

The identity follows by direct expansion: the leaf contribution is `2S²+D²`, the mixed terms are `−4xS−2zS`, and the remaining diagonal terms are `5x²+z²`. Vanishing of all four squares forces every coordinate zero. Therefore `C_*` is positive definite and improvement is impossible. Only the incident pattern `766` remains in this three-saturated branch.

## Two saturated triangles

Now suppose the deficits are `(1,1,0,0)`, so `T_0=T_1=17` and `T_2=T_3=18`. Subtracting triangle equations gives

\[
b_{01}=b_{23}+1,\qquad b_{02}=b_{13},\qquad b_{03}=b_{12}.
\]

Put `b_23=z`, `b_02=b_13=x`, and `b_03=b_12=y`. Then

\[
b_{01}=z+1,\qquad x+y+z=17.
\tag{7}
\]

We may order `x≤y` by interchanging the index names 2 and 3. The crossing maximum gives `z≤6` and `x,y≤7`; equation (7) then gives `z≥3`. The full list is

\[
(z;x,y)=(6;4,7),\ (6;5,6),\ (5;5,7),\
(5;6,6),\ (4;6,7),\ (3;7,7).
\tag{8}
\]

For `z=6,5,4,3`, the ordered pairs with sum `17−z` and entries at most seven are respectively `(4,7),(5,6)`; `(5,7),(6,6)`; `(6,7)`; and `(7,7)`. This proves the list is complete.

The first and last patterns in (8) are non-improving by the center theorem and positive definite lower forms.

For `(z;x,y)=(6;4,7)`, the count-seven blocks are `01,03,12`. Triangles `013` and `012` are `774` triangles with centers 0 and 1, so `a_0=a_1=0`. Rows 2 and 3 are count-seven endpoints and have internal counts at most two. The corresponding lower matrix is

\[
C_*=\begin{pmatrix}
5&-2&1&-2\\
-2&5&-2&1\\
1&-2&3&-1\\
-2&1&-1&3
\end{pmatrix}.
\tag{9}
\]

For an arbitrary real coordinate vector `w`, write `U=w_0+w_1`, `P=w_0-w_1`, `V=w_2+w_3`, and `Q=w_2-w_3`. Then

\[
w^{\mathsf T}C_*w
=(V-U/2)^2+\tfrac54U^2
+2(Q+3P/4)^2+\tfrac{19}{8}P^2.
\tag{10}
\]

Indeed, the first pair contributes `3U²/2+7P²/2`, the second contributes `V²+2Q²`, and the mixed terms are `−UV+3PQ`. Equation (10) expands to exactly this form and is positive definite.

For `(z;x,y)=(3;7,7)`, the four count-seven blocks join the pair of rows `0,1` to the pair `2,3`. Triangles `012` and `013` have leaf count `b_01=4`, forcing `a_2=a_3=0`. The other rows are count-seven endpoints, with `a_0,a_1≤2`. Here the lower matrix is

\[
C_*=\begin{pmatrix}
3&1&-2&-2\\
1&3&-2&-2\\
-2&-2&5&2\\
-2&-2&2&5
\end{pmatrix}.
\tag{11}
\]

In the same sum-and-difference coordinates,

\[
w^{\mathsf T}C_*w
=2(U-V)^2+\tfrac32V^2+P^2+\tfrac32Q^2.
\tag{12}
\]

This is again positive definite. In both cases, adding the actual nonnegative diagonal difference preserves copositivity, closing the two patterns without requiring a separate unit-score calculation.

## Remaining count pattern

The resulting complete necessary list at crossing sum thirty-five is below. Edges are ordered as `(01,02,03,12,13,23)` in the chosen index names.

| Triangle deficits | Crossing-count vector | Description |
| --- | --- | --- |
| `(2,0,0,0)` | `(7,6,6,5,5,6)` | Three saturated triangles |
| `(1,1,0,0)` | `(7,5,6,6,5,6)` | Two saturated triangles, one count-seven block |
| `(1,1,0,0)` | `(6,5,7,7,5,5)` | Two saturated triangles, two opposite count-seven blocks |
| `(1,1,0,0)` | `(6,6,6,6,6,5)` | Two saturated triangles, one count-five block |
| `(1,1,0,0)` | `(5,6,7,7,6,4)` | Two saturated triangles, two opposite count-seven blocks |

Each row may be placed into the actual physical order in every way; this note performs no placement enumeration or legality check of the survivors. Internal counts must still satisfy all retained conditions, including total at most eleven and the exact full-support determinant/cofactor criterion. The retained unit maximum and score-eighty closure additionally give internal sum at most nine when `B=35`, since `W(1)=70+sum a_i≤79` is necessary for improvement.

The first pattern is the crossing pattern of the preceding formal B target and of other possible internal assignments. Its prior verified exact-target exclusion does not exclude the whole pattern. This new necessary list does not decide any surviving pattern, improve the actual verified density beyond `5/9`, or justify inferring actual realizability from an aggregate matrix.
