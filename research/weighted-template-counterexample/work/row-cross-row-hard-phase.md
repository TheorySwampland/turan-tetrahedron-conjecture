# Hard cross-row clone phase

## Scope and result

This note continues the unresolved hard pair in the accepted [cross-row clone note](row-cross-row-clone.md): the containing links are the full clones of the actual old labels `(0,0)` and `(1,2)` in the fixed ordered RBRB seed. Old cell weights remain homogeneous within each physical row, with positive row masses. Old edges are unchanged. Each new label may retain any deleted sublink of its specified containing link, with arbitrary legal outgoing, mixed, and new-only edges.

The new result is a coupled deletion-cost inequality valid for every actual mixed support, together with a complete obstruction when the mixed support is all twelve old labels. The latter allows arbitrary positive and unequal new masses, arbitrary outgoing supports, and either legal new-only edge. Partial mixed supports remain open here. No actual improving template is claimed.

This is a hand proof from the literal graph tables and the accepted exact support-completion rule. No mathematical program, import, enumeration, solver, proof replay, compilation, or native mathematical execution was used. The current [route report](../output/row-route-closure-report.md) and the complete [entry](../ENTRY.md) were read. The global counterexample objective remains unresolved, with verified density still `5/9`.

## Notation and exact cost

Write

\[
A=z_0,\qquad B=z_1+z_3,\qquad R=z_2,\qquad H=B+R,\qquad S=A+H.
\]

Let `G` be the containing link of `(0,0)`, `J` that of `(1,2)`, and `I=G\cap J`. For an old subset `U`, let `g(U)`, `j(U)`, and `\kappa(U)` be their ordered induced scores, counting an ordinary pair twice and a loop once. Let

\[
P=G\setminus I,\qquad Q=J\setminus I
\]

be the private graphs, with scores `\pi(U)` and `\theta(U)` respectively. Thus `g=\pi+\kappa` and `j=\theta+\kappa`.

The accepted literal intersection has two complete bipartite components: lower column zero against lower column two, of side masses `H,H`; and full column one against the top column-two cell, of side masses `S,A`. The top column-zero cell is isolated. Consequently

\[
\kappa(V)=2H^2+2AS=2S^2-2AH\ge\frac32S^2. \tag{1}
\]

Let the new masses be `\alpha,\beta>0`, their outgoing supports `U,V'`, and their mixed support `C`. Put `D_x=w(U)`, `D_y=w(V')`, `T=w(C)`, and `m=\min(\alpha,\beta)`. The letter `V` without a prime denotes the full old set. The new-only indicators are `p=1_{xxy}` and `q=1_{xyy}`. Legality requires

\[
p+q\le1,\qquad p=1\Longrightarrow U\cap C=\varnothing,
\qquad q=1\Longrightarrow V'\cap C=\varnothing. \tag{2}
\]

For fixed actual supports, the accepted completion rule deletes outgoing squares first, then deletes every still-unrepaired common pair in `C^2` from the cheaper link. Its minimum weighted deficit is

\[
\begin{aligned}
E={}&\alpha g(U)+\beta j(V')\\
&+m\{\kappa(C)-\kappa(C\cap U)-\kappa(C\cap V')
+\kappa(C\cap U\cap V')\}. \tag{3}
\end{aligned}
\]

Every arbitrary legal deleted-sublink completion has weighted deficit at least (3). With ordered edge numerator `K` and total mass `Q_0`, define the density margin as `F=9K-5Q_0^3`. The corresponding maximum exact margin is

\[
\begin{aligned}
F={}&-27E+27\alpha^2D_x+27\beta^2D_y+54\alpha\beta T
-45S(\alpha+\beta)^2-5(\alpha+\beta)^3\\
&+27(p\alpha^2\beta+q\alpha\beta^2). \tag{4}
\end{aligned}
\]

These formulas retain all repeated-label cases; this note does not replace them with ordinary-graph legality.

Rearranging (3) gives the useful exact decomposition

\[
\begin{aligned}
E={}&m\kappa(C)+m\{\pi(U)+\theta(V')\}
+(\alpha-m)g(U)+(\beta-m)j(V')+m\mathcal B_C,\\
\mathcal B_C={}&\kappa(U)-\kappa(C\cap U)
+\kappa(V')-\kappa(C\cap V')+\kappa(C\cap U\cap V'). \tag{5}
\end{aligned}
\]

Each displayed difference and the final score in `\mathcal B_C` is nonnegative. For full mixed support, it reduces to `\kappa(U\cap V')`. Thus an outgoing deletion from a private graph cannot pay the compulsory mixed cost.

## Paired private loss

For all actual old subsets `U,V'`,

\[
\pi(U)+\theta(V')\ge
\frac23\bigl(D_x+D_y-3S\bigr)_+^2. \tag{6}
\]

Here and below `t_+=\max(t,0)`. The proof respects physical row order. Within each row, in column order `0,1,2`, the private graphs are exactly as follows.

| Physical row | `P` | `Q` |
| --- | --- | --- |
| Top red, row 0 | Edge `02`, loop `1` | Edge `01`, loop `0` |
| Blue, rows 1 and 3 | Edge `12`, loop `0` | Edge `01`, loop `1` |
| Lower red, row 2 | Edge `12`, loop `1` | Edge `01`, loop `2` |

Exactly one graph in each row is an edge disjoint from a loop; every two-cell subset of that graph has ordered score at least one. The other is an edge with a loop at one endpoint and an isolated vertex.

Let `n_r=|U\cap\mathrm{row}_r|+|V'\cap\mathrm{row}_r|` and `e_r=(n_r-3)_+`. For `n_r=4,5,6`, the sum of the two within-row ordered scores is at least `1,3,6`, respectively. For four selected cells, a `2+2` split uses the first graph's positive two-cell score, while a `3+1` split costs at least three. Five selected cells include one complete three-cell graph, which costs three. Both complete graphs cost six. Each lower bound is at least `(2/3)e_r^2`.

For two distinct physical rows, the private cross matrices, with the higher row indexing rows and the lower row indexing columns, are

\[
\begin{array}{c|cc}
&P&Q\\ \hline
r=0<s&
\begin{pmatrix}0&0&1\\0&1&1\\1&0&0\end{pmatrix}&
\begin{pmatrix}1&1&0\\1&0&0\\0&0&1\end{pmatrix}\\[4pt]
r=1<s&
\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}&
\begin{pmatrix}0&1&0\\1&1&0\\0&0&0\end{pmatrix}\\[4pt]
(r,s)=(2,3)&
\begin{pmatrix}0&0&0\\0&1&1\\0&1&0\end{pmatrix}&
\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}.
\end{array} \tag{7}
\]

Both top/lower matrices have a perfect matching. For a lower/lower pair, one matrix is a permutation matrix and the other has a matching of size two. Across the two private layers, deleting an unselected vertex destroys at most one edge of the chosen disjoint matchings. Thus the number `N_{rs}` of retained private cross pairs satisfies

\[
N_{rs}\ge n_r+n_s-6\quad(r=0),
\qquad N_{rs}\ge n_r+n_s-7\quad(r\ge1).
\]

For heavy row counts `(4,4),(4,5),(4,6),(5,5),(5,6)`, the latter bound is respectively `1,2,3,3,4`, each at least `(2/3)e_re_s`. In the remaining `(6,6)` case, all entries are selected and the private pair total is six for a lower/lower pair and eight for a top/lower pair. The same estimate follows.

Discarding rows with `n_r\le3` and adding the doubled cross contributions now gives

\[
\pi(U)+\theta(V')\ge\frac23\left(\sum_r e_rz_r\right)^2
\ge\frac23(D_x+D_y-3S)_+^2,
\]

as claimed. The coefficient `2/3` cannot be raised uniformly over positive row masses: for `U=V'=V`, the score is `6S^2+4AH`, while the excess is `3S`; let `A/S` tend to zero.

The accepted individual induced-square estimates are

\[
g(U)\ge(D_x-S)_+^2,\qquad j(V')\ge(D_y-S)_+^2.
\]

Combining them with (5) and (6) proves the new bound for every actual mixed support:

\[
\boxed{
E\ge m\left\{\kappa(C)+\frac23(D_x+D_y-3S)_+^2\right\}
+(\alpha-m)(D_x-S)_+^2+(\beta-m)(D_y-S)_+^2.
} \tag{8}
\]

This is a necessary coupled loss bound, not a relaxation certificate of actual support feasibility.

## Individual private estimate

We also need the following weaker individual bounds:

\[
\begin{aligned}
\pi(U)&\ge\frac12\bigl(w(U)-[S+|A-R|]\bigr)_+^2,\\
\theta(U)&\ge\frac12\bigl(w(U)-[S+|A-B|]\bigr)_+^2. \tag{9}
\end{aligned}
\]

A basic complete-join inequality proves both. If two graph pieces have scores at least `(x-M)_+^2` and `(y-M)_+^2`, and all pairs between them are edges, their union has score at least

\[
2xy+(x-M)_+^2+(y-M)_+^2\ge(x+y-M)_+^2.
\]

If `x,y\le M` and `x+y\le M`, the claim is immediate. If `x,y\le M` but `x+y>M`, put `u=M-x` and `v=M-y`; then `u+v<M`, and the difference is `M^2-u^2-v^2\ge0`. If one mass exceeds `M`, the difference is `2My-y^2\ge0` for the smaller mass `y\le M`. If both exceed `M`, the difference is `M^2`.

For `P`, partition the old labels into

* `W_1`: top column zero, full column one, and lower column two;
* `W_2`: lower column zero and top column two.

In `W_1`, the first two portions are completely joined to lower column two. The red cells in column one form a looped clique, so the first side has squared excess above `A+B`; the second side is independent with total mass `H`. The join inequality gives a square above `\max(A+B,H)`. In `W_2`, the blue cells in lower column zero form a looped clique; its square threshold is `R`. This portion is completely joined to the independent top column-two cell of mass `A`, giving a square above `\max(R,A)`. Dropping edges between the two pieces and applying the two-square inequality gives the first part of (9), since the thresholds sum to `B+2\max(A,R)=S+|A-R|`.

For `Q`, take the first piece to be columns zero and one. They are completely joined. The top column-zero loop gives a square above `H` on that side; the blue column-one looped clique gives a square above `A+R` on the other. The threshold is `R+\max(A,B)`. In the remaining column two, the top cell is completely joined to the lower cells, and the red row-two loop gives a lower-side square above `B`. The join threshold is `\max(A,B)`. The sum of these two thresholds is `R+2\max(A,B)=S+|A-B|`, proving the second part.

Normalize `S=1`, which is permissible by homogeneity, and write `v=|A-1/2|`. Both absolute differences in (9) are at most `\max(A,1-A)=1/2+v`, whereas `\kappa(V)=3/2+2v^2`. Hence for either private score `\psi` and `y=(w(U)-1)_+`,

\[
\boxed{
\kappa(V)+\psi(U)\ge
\frac32+\frac25(y-1/2)_+^2.
} \tag{10}
\]

Indeed `2v^2+\tfrac12(y-1/2-v)_+^2\ge\tfrac25(y-1/2)_+^2`, by minimizing the two-square expression. This bound couples the intersection cost to the private loss rather than minimizing them independently.

## Full mixed support without a new-only edge

Continue with `S=1` and suppose `C=V`, `p=q=0`. Let `t=\alpha+\beta`, and let `a\le b` be the two mass fractions, so `a+b=1` and `0<a\le1/2`. Name their corresponding outgoing masses `D_\ell,D_h` in increasing new-mass order; this renaming does not permute physical rows. Put

\[
d=b-a=1-2a,\quad u=(D_\ell+D_h-3)_+,\quad y=(D_h-1)_+,
\quad r=E/t.
\]

The support caps give `0\le u\le3`, `0\le y\le2`. Formula (8) and (1) imply

\[
r\ge\frac32a+\frac23au^2+dy^2. \tag{11}
\]

The margin has the form

\[
F=t[-27r+\mathcal Ht-5t^2],
\qquad \mathcal H=27(a^2D_\ell+b^2D_h+6ab)-45.
\]

Since `b^2-a^2=d`,

\[
\mathcal H\le H_0+27a^2u+27dy,
\qquad H_0=-18+108a-81a^2. \tag{12}
\]

It suffices to show `\mathcal H^2<540r` whenever `\mathcal H>0`.

For `0<a\le1/6`, (12) and `u\le3` give

\[
\mathcal H\le c+27dy,\qquad c=-18+108a\le0.
\]

Because `y\le2`, `c\le cy/2`, and the last upper bound is `18y`. Positive `\mathcal H` implies `y>0`. Since `d\ge2/3`, (11) yields `\mathcal H^2\le486r<540r`.

For `1/6\le a\le1/2`, Cauchy applied to (11) and (12) yields

\[
\mathcal H^2\le r\left\{\frac{H_0^2}{3a/2}+729\left(1-2a+\frac32a^3\right)\right\}.
\]

The zero coordinate at `a=1/2` is simply omitted. The expression in braces minus `540` equals `27P(a)/(2a)`, where

\[
P(a)=405a^4-864a^3+612a^2-178a+16.
\]

With `e=a-1/3\in[-1/6,1/6]`,

\[
P=-\frac73+2e+18e^2-324e^3+405e^4.
\]

For `e\ge0`, direct endpoint bounds after dropping the negative cubic give `P\le-19/16`. For `e=-f\le0`, use `324f^3\le54f^2` and `405f^4\le(45/4)f^2`. Then

\[
P\le-\frac73-2f+\frac{333}{4}f^2\le-\frac{17}{48}<0,
\]

where the convex quadratic is bounded by its endpoint values on `[0,1/6]`. This proves strict nonimprovement for every positive `t` in the full-support, no-new-only branch.

## Full mixed support with a new-only edge

Full mixed support does not by itself force `p=q=0`: equation (2) allows `p=1` when the outgoing support of `x` is empty. Consider that case; the case `q=1` follows by exchanging the new labels and using the other half of (9), without any row symmetry assumption.

Let `a=\alpha/t`, `b=\beta/t`, `a+b=1`, let `D` be the outgoing mass of `y`, and set `y=(D-1)_+\in[0,2]`. Write `m_0=\min(a,b)` and `r=E/t`. Formula (3), (10), and the individual containing-link square give

\[
\begin{aligned}
r&\ge\frac32m_0+\frac25m_0(y-1/2)_+^2+(b-m_0)y^2,\\
r&\ge by^2. \tag{13}
\end{aligned}
\]

The exact cubic coefficient is `\mathcal G=5-27a^2b\ge1`. The quadratic coefficient satisfies

\[
\mathcal H=27(b^2D+6ab)-45\le c+Ly,
\quad c=-18+108a-135a^2,\quad L=27b^2. \tag{14}
\]

The margin is `t[-27r+\mathcal Ht-\mathcal Gt^2]`. We prove `\mathcal H^2<108r\mathcal G` whenever `\mathcal H>0`.

### The repeated label has at least half the new mass

Suppose `a\ge1/2`. The support cap gives `\mathcal H\le36-81a^2`, so `a\ge2/3` is immediate. Otherwise `1/2\le a<2/3`, and (13) gives `r\ge3b/2` as well as `r\ge by^2`.

If `D\le2`, then

\[
\mathcal H\le H_2=9+54a-108a^2\le18b.
\]

The last inequality is equivalent to `-9(6a-1)(2a-1)\le0`. Since `\mathcal G\ge1\ge2b`, this implies `\mathcal H^2\le324b^2\le162b\mathcal G\le108r\mathcal G`; the inequalities cannot all be equalities in this interval.

If `D\ge2`, then `y\ge1`. When `c\le0`, (14) gives `\mathcal H/y\le L`, and `\mathcal H^2/r\le729b^3\le729/8<108\mathcal G`. When `c>0`, it gives `\mathcal H/y\le H_2`. Direct expansion yields

\[
108b\mathcal G-H_2^2=27Q(a),
\quad Q=17-56a-144a^2+648a^3-540a^4.
\]

For `q_0=a-1/2\in[0,1/6]`,

\[
Q=\frac14+16q_0+18q_0^2-432q_0^3-540q_0^4
\ge\frac14+16q_0-69q_0^2
\ge\frac14+\frac92q_0>0.
\]

This completes the heavy repeated-label case.

### The repeated label has less than half the new mass

Suppose `0<a<1/2`, and put `d=1-2a`. The two lower bounds in (13) imply `r\ge R_a(y)`, where the following continuous piecewise expression suffices:

\[
R_a(y)=
\begin{cases}
\frac32a+dy^2,&0\le y\le1/2,\\[2pt]
(1-\frac85a)y^2-\frac25ay+\frac85a,&1/2\le y\le4/3,\\[2pt]
by^2,&4/3\le y\le2.
\end{cases} \tag{15}
\]

The middle lower bound crosses `by^2` at exactly `y=4/3`: `by^2` minus the middle bound is `(a/5)(3y-4)(y+2)`.

The function `(c+Ly)/\sqrt{R_a(y)}` increases up to `y=4/3`. On the first interval, the derivative numerator is `\tfrac32aL-dcy`; its endpoint signs are positive because

\[
3aL-dc=9(2-7a+21a^2-21a^3)>0.
\]

Here `2-7a+21a^2-21a^3\ge2-7a+(21/2)a^2>0`. On the middle interval the derivative numerator is linear in `y`. Its signs at `1/2` and `4/3` reduce respectively to the preceding quantity and

\[
\frac13[4aL+(7a-4)c],
\qquad 4aL+(7a-4)c=9(8-50a+120a^2-93a^3)>0.
\]

For the last positivity, put `q_0=a-1/3\le1/6`; the polynomial is `11/9-q_0+27q_0^2-93q_0^3\ge11/9-1/6>0`.

On the last interval, the ratio is `(L+c/y)/\sqrt b`. Thus its overall maximum is attained at `y=4/3` if `c\ge0`, and at `y=2` if `c<0`.

At `y=4/3`, the needed strict difference is

\[
\begin{aligned}
f(a)&=108\mathcal G\frac{16b}{9}-(c+4L/3)^2\\
&=636-2256a-2916a^2+17496a^3-14985a^4>0.
\end{aligned}
\]

To verify it throughout `[0,1/2]`, set `q_0=a-2/5\in[-2/5,1/10]`. Exact expansion gives

\[
f=\frac{396}{125}-\frac{672}{25}q_0+\frac{18468}{5}q_0^2
-6480q_0^3-14985q_0^4.
\]

The cubic is at least `-648q_0^2` and the quartic is at least `-(11988/5)q_0^2`. Therefore `f\ge396/125-(672/25)q_0+648q_0^2\ge12/25>0`.

If `c<0`, then `a<1/4`, because the concave polynomial `c` is positive at both `1/4` and `1/2`. At `y=2` the strict difference is

\[
\begin{aligned}
108\mathcal G(4b)-(c+2L)^2
={}&864-2160a-5832a^2+23328a^3-18225a^4\\
\ge{}&864-540-54-\frac{18225}{256}
=\frac{50895}{256}>0.
\end{aligned}
\]

We used `a^2(1-4a)\le1/108` on `[0,1/4]`; its maximum occurs at `a=1/6`. This proves the light repeated-label case and hence completes all full-support new-only possibilities.

## Retained limitation and diagnostic

Equations (8) and (10) are additional necessary cost bounds for the exact support model. The full mixed support is now nonimproving, including all empty-outgoing and new-only boundary cases. This proof does not exclude every proper mixed support, does not change old cell homogeneity, and does not cover different clone-image pairs. A later actual construction attempt within this hard pair must use `C\ne V` and still pay the coupled private loss in (8).

The exploratory temptation to replace the factor `1/2` in (9) by `1` is false. Two actual hand controls retain that failed strengthening:

| Private graph | Row masses | Outgoing subset | Ordered private score | Rejected full-square bound |
| --- | --- | --- | --- | --- |
| `P` | `(1,20,1,1)` | All three row-1 cells | `1200` | `(60-23)^2=1369` |
| `Q` | `(1,1,16,1)` | All three row-2 cells | `768` | `(48-20)^2=784` |

These are failures of proposed inequalities, not improving templates. The successful paired bound (6) and the half-square bounds (9) do not use those rejected claims. All work in this note was analytic; no computational allocation or execution cost was incurred.
