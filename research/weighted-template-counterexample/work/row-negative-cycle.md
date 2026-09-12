# Negative crossing four-cycle

## Result and scope

Every matrix in the fixed one-label RBRB route whose negative-entry graph is a chordless four-cycle is copositive under the retained improving-candidate conditions and crossing sum at most 33. This includes every placement of crossing-six and crossing-seven edges. There is no remaining formal negative cycle target under these premises.

The all-six case is closed by one positive chord, supplied by the crossing-sum bound. The seven-containing cases are closed by explicit positive semidefinite lower forms. The proof retains singular equality cases and uses no assumption that an entrywise smaller matrix inherits proper-principal positivity.

This is a theorem about the chordless-cycle part of the fixed homogeneous-row route. The accepted [forest result](row-negative-forest.md) and its [literal star completion](row-star-six-boundary.md) concern other graph types; graphs containing a negative triangle require a separate argument. No full-route closure or conclusion about the broader conjecture is asserted here.

Lacia read the complete [entry](../ENTRY.md), the current [structural report](../output/row-structural-extension-report.md), and the retained premises below. Separate hand analysts checked the all-six and seven-containing branches, followed by an independently authored [full-note review](row-negative-cycle-review.md). No mathematical program, enumeration program, source import, compilation, certificate replay, native solver, or proof checker was used. Only this new note and its independent review are produced.

## Premise and comparison rule

Write `C=5J-A`, with diagonal deficits `d_i=5-a_i` and crossing sum `B=∑_{i<j}b_ij`. The retained improving conditions include

\[
d_i\in\{1,2,3,4,5\},\qquad \sum_i d_i\ge9,\qquad B\le33,
\tag{1}
\]

positive semidefiniteness of every proper principal matrix, and strict positivity of every pair determinant. The [proper-support theorem](row-triple-closure.md), [full-support consequence](row-four-support.md), and structural report supply these conditions. The diagonal-sum bound will not be needed in the cycle proof.

The [large-cross theorem](row-large-cross-four.md) gives `b_ij≤7`. By the [seven-endpoint theorem](row-seven-wedge.md), incorporating the retained [count-three endpoint restriction](row-seven-triangle.md), a crossing-seven edge has deficits five and at least three at its endpoints, in either order. Every three-row crossing sum is at most eighteen by the [crossing cover](row-count-geometry.md).

The negative-entry graph joins pairs with crossing greater than five. Its four cycle edges therefore have C-coefficients `−ω`, where `ω∈{1,2}`. Its two chords have nonnegative integral C-coefficients. If `k` cycle edges are seven and the chord coefficients are u,v, then

\[
B=4\cdot6+k+(5-u)+(5-v)=34+k-u-v.
\tag{2}
\]

Consequently `u+v≥k+1`. For a length-two cycle path with seven indicators e,f, the triangle bound gives

\[
(6+e)+(6+f)+(5-u)\le18
\quad\Longrightarrow\quad u\ge e+f-1,
\tag{3}
\]

where u is the coefficient between that path's endpoints. In particular, two adjacent seven edges force that chord coefficient to be at least one.

One actual centered implication is used in the all-six branch: a deficit-two center with two deficit-one neighbors joined to it by crossing-six edges forces the mutual coefficient between those neighbors to be at least one. This is the [count-three centered theorem](row-low-centered-equality.md), with internal counts `(3;4,4)`. Its statement holds on every physical three-row support and position. No unproved extension of a centered implication is used.

All matrix comparisons below are entrywise comparisons of quadratic forms on nonnegative masses. Lowering a diagonal, deleting a nonnegative off-diagonal coefficient, or making a negative coefficient more negative gives a lower form on that orthant. Once the displayed lower form is a sum of squares, this proves copositivity of the original matrix. It does not assert positive semidefiniteness of the original matrix. Relabeling a matrix for the case analysis does not assert any permutation symmetry of literal RBRB legality.

## All cycle edges six

For this section only, use bipartition order `(x,y;z,w)`, so the two chords lie within the displayed parts:

\[
C=
\begin{pmatrix}
p&u&-1&-1\\
u&q&-1&-1\\
-1&-1&r&v\\
-1&-1&v&s
\end{pmatrix},\qquad u,v\ge0.
\tag{4}
\]

Equation (2) gives `u+v≥1` because `k=0`. If all four diagonals are at least two, the form dominates the cycle Laplacian

\[
(x-z)^2+(x-w)^2+(y-z)^2+(y-w)^2\ge0.
\tag{5}
\]

Otherwise rename the coordinates within and between the two parts so that `p=1`. Strictness of the two crossing-pair determinants through x gives `r,s≥2`.

If `u≥1`, let F denote the original form in (4). The exact identity

\[
F(x,y,z,w)-F(x+y,0,z,w)
=(q-1)y^2+2(u-1)xy\ge0
\tag{6}
\]

reduces the claim to its proper principal form on x,z,w. That form is nonnegative by the retained proper-principal premise. Only the original matrix's proper form is used in this step.

Thus it remains that `u=0`, which forces `v≥1` by integrality and the crossing sum. If `q≥2`, lower the diagonal to `(1,2,2,2)` and v to one. The resulting exact form is

\[
(x-z-w)^2+(y-z)^2+(y-w)^2\ge0.
\tag{7}
\]

If instead `q=1`, a value two at r or s would be a deficit-two center with deficit-one neighbors x,y joined to it by six edges. The centered implication would force `u≥1`, contradicting `u=0`. Hence `r,s≥3`. The corresponding lower form with diagonal `(1,1,3,3)` and chords `(0,1)` is

\[
(x-z-w)^2+(y-z-w)^2+(z-w)^2\ge0.
\tag{8}
\]

These cases exhaust the all-six cycle. The proof needs neither the diagonal-sum bound nor strict proper-triple determinants. In particular, the null directions of the lower forms are not discarded.

### Exact two-part criterion

A compact criterion also records the equality boundary of (4). For positive a,b and nonnegative c, define

\[
m(a,b,c)=
\min_{0\le t\le1}\bigl(at^2+2ct(1-t)+b(1-t)^2\bigr)
=
\begin{cases}
\dfrac{ab-c^2}{a+b-2c},&c<\min(a,b),\\[6pt]
\min(a,b),&c\ge\min(a,b).
\end{cases}
\tag{9}
\]

For the first branch the quadratic has its minimizer inside the interval; its denominator is positive. For the second branch, lowering c to `min(a,b)` already makes the smaller endpoint value a lower bound, and that endpoint still attains it. This proves the formula even when an unconstrained stationary point would be outside the interval.

At fixed part sums `X=x+y`, `Y=z+w`, the minimum of (4) is

\[
m(p,q,u)X^2+m(r,s,v)Y^2-2XY.
\tag{10}
\]

Both m-values are positive. Therefore the exact criterion is

\[
C\text{ is copositive}
\quad\Longleftrightarrow\quad
m(p,q,u)m(r,s,v)\ge1.
\tag{11}
\]

Indeed, sufficiency follows by completing the square in (10), and if the product is below one, taking `Y=m(p,q,u)X>0` makes (10) negative. Equality is retained, including when a part minimizer is an endpoint and the associated zero uses a proper support. No assumption on the signs of inverse-matrix entries is needed.

The earlier zero-chord cycle types have `B=34`, by (2). They are outside the present `B≤33` region. Their historical classification or native exclusion is not a premise of the positive-chord proof.

## Cycle containing seven

From this point use cyclic order `(x,y,z,w)`, whose negative edges are xy,yz,zw,wx and whose chord coefficients are `u=C_xz`, `v=C_yw`. The cases below cover `k=1,2,3,4`, with the two possible incidence patterns distinguished when `k=2`.

### Three or four seven edges

Every vertex is incident with a seven edge, so every diagonal is at least three. There is a pair of adjacent seven edges across each chord, so (3) gives `u,v≥1`. Lowering all cycle coefficients to minus two, both chords to one, and the diagonal to `(3,3,3,3)` gives

\[
F\ge2(x-y+z-w)^2+(x-z)^2+(y-w)^2\ge0.
\tag{12}
\]

For `k=3`, the coefficient of the remaining six edge is deliberately lowered from minus one to minus two; its difference from the lower form is nonnegative on the orthant.

### Two disjoint seven edges

Place them at xy and zw. Every diagonal is at least three. Deleting both nonnegative chord coefficients gives the weighted cycle Laplacian lower form

\[
F\ge2(x-y)^2+(y-z)^2+2(z-w)^2+(w-x)^2\ge0.
\tag{13}
\]

### Two adjacent seven edges

Place them at xy and yz. The chord bound gives `u≥1`. The endpoint condition for each seven says either `d_y=5`, or `d_x=d_z=5`; this disjunction is exhaustive, including when all three equal five.

In the first case, lower the diagonal to `(3,5,3,1)` and chords to `(1,0)`. The exact lower form is

\[
F\ge(w-x-z)^2+2(x-y)^2+2(z-y)^2+y^2\ge0.
\tag{14}
\]

In the second case, use diagonal `(5,3,5,1)` with the same chords:

\[
F\ge(w-x-z)^2
+4\left(x-\frac y2\right)^2
+4\left(z-\frac y2\right)^2+y^2\ge0.
\tag{15}
\]

The square terms in each expression vanish simultaneously only at zero. Only their nonnegativity is needed: the comparison proves copositivity of the original form.

### One seven edge

Orient the sole seven edge as xy with `d_x=5` and `d_y≥3`. Put `r=d_z`, `s=d_w`. The strict pair determinant of the six edge zw gives `rs>1`.

If `r,s≥2`, deleting both nonnegative chords yields

\[
F\ge2(x-y)^2+(y-z)^2+(z-w)^2+(w-x)^2+2x^2\ge0.
\tag{16}
\]

Otherwise exactly one of r,s is one and the other is at least two. Equation (2) gives `u+v≥2`, so at least one integral chord coefficient is at least one. For the four minimal possibilities, define

\[
Q_{r,s}^{u,v}
=5x^2+3y^2+rz^2+sw^2
-4xy-2yz-2zw-2wx+2uxz+2vyw.
\tag{17}
\]

Direct expansion gives the following four identities:

\[
\begin{aligned}
Q_{1,2}^{1,0}
&=(z-y-w+x)^2+(w-y)^2+(y-x)^2+3x^2,\\
Q_{1,2}^{0,1}
&=(z-y-w)^2+(w-x)^2+2(y-x)^2+2x^2,\\
Q_{2,1}^{1,0}
&=(w-x-z)^2+(z-y)^2+2(y-x)^2+2x^2,\\
Q_{2,1}^{0,1}
&=(w-x-z+y)^2+(x-y)^2+(x-z)^2+2x^2+y^2.
\end{aligned}
\tag{18}
\]

Each is positive definite: its displayed pure x-square forces x to vanish at a common zero, after which the remaining squares force y,z,w to vanish. The original form dominates the applicable Q by lowering the other nonunit diagonal to two, lowering `d_y` to three, and retaining one positive chord at one while deleting the other. This argument does not require that the lower matrix satisfy any inherited proper-principal test. In fact, this branch needs only one positive integral chord; the retained crossing-sum bound supplies more than that.

Equations (12)–(18) exhaust the cycle-edge incidence patterns and all positive integral diagonal cases for a cycle containing seven. The proof uses the seven-endpoint condition, the crossing cover, and strictness of one six pair in the single-seven branch. It does not require proper-triple positivity or the total-deficit bound.

## Conclusion

For an all-six chordless cycle, `B≤33` supplies the positive chord needed in (6)–(8). For a cycle containing seven, (12)–(18) supply a nonnegative lower form in every case. Hence every chordless negative four-cycle in the retained improving region is copositive, with semidefinite boundaries preserved. Its contribution to a strict full-support improvement is therefore impossible. This complete structural reduction is independent of a finite target list and uses no new execution.
