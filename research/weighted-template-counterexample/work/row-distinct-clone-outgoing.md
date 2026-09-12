# Two distinct top-clone images with outgoing edges

## Result

Retain the literal twelve-label ordered RBRB seed and every old edge, with arbitrary positive homogeneous row masses. Let the two new old-pair links be arbitrary sublinks of the clone links of the two different top-red cells

\[
v=(0,0),\qquad u=(0,1).
\]

Every actual legal extension in this family has density strictly below `5/9` for every positive pair of new masses. The outgoing, mixed, and new-only edges are arbitrary subject to full four-label-multiset legality. In particular, no bound of one column mass is imposed on either outgoing support.

The containing links differ. Their intersection is the complete bipartite graph between columns zero and two, with column one isolated and no loops. This permits mixed mass `2S` without deletion, compared with `S` for two copies of the same specified clone. Nevertheless, the following necessary costs suffice for a complete coefficient obstruction:

\[
\delta_x\ge(D_x-S)_+^2,\qquad
\delta_y\ge(D_y-S)_+^2,\qquad
\delta_x+\delta_y\ge2S(T-2S)_+.
\tag{1}
\]

Here `S` is the sum of the four old row masses, `D_x,D_y` are outgoing support masses, and `T` is the mixed support mass. A stronger joint cost is retained below but is unnecessary for the closure.

This extends the [same top-clone theorem](row-two-label-outgoing-relaxation.md) to this specified pair of different images. It does not classify every different clone pair or links outside the two containing graphs. The ordinary strict-density counterexample objective remains unresolved, with best actual verified density `5/9`.

Lacia read the complete [entry](../ENTRY.md), the [exact two-label criterion](row-two-label-low-score.md), [top-clone geometry](row-two-label-outgoing.md), [same-clone coefficient proof](row-two-label-outgoing-relaxation.md), and the literal definitions in [row-link-model.py](row-link-model.py) and [paired-link-model.py](paired-link-model.py) as source text. Separate hand analysts checked the intersection and multiset geometry, the coefficient estimates, and their arithmetic. A [full independent review](row-distinct-clone-outgoing-review.md) checks this final note.

No mathematical program, source import, AST evaluation, enumeration program, compilation, native solver, proof checker, or historical replay was run. No mathematical execution resource allocation is made. A preliminary new-only-edge argument covered only total new mass at most `S`; that scope limitation was caught before acceptance. It is replaced here by an argument for every positive total new mass. Only this new note and its authorized review are written, without older edits or commits.

## Literal containing graphs

Let `z_r>0` be the common mass of the three cells in physical row r, and put `S=Σz_r`. The old mass and numerator are `Q_0=3S`, `K_0=15S^3`. Write

\[
G^0_{ij}=\mathbf1_{vij\text{ old}},\qquad
G^1_{ij}=\mathbf1_{uij\text{ old}}.
\]

Both relations include loops. The retained top-clone table and its simultaneous cyclic column rotation give:

| Pair location | `G^0` | `G^1` |
| --- | --- | --- |
| Columns 0 and 1 | Absent | Present |
| Columns 0 and 2 | Present | Present |
| Columns 1 and 2 | Present | Absent |
| Both in column 0 | Upper old row blue | Absent |
| Both in column 1 | Upper old row red | Upper old row blue |
| Both in column 2 | Absent | Upper old row red |

For a loop, the upper old row is its own row. The physical row order is unchanged; no row permutation symmetry is assumed. The cyclic column rotation is a symmetry of the literal predicate, and each displayed loop and directional case also follows directly from that predicate.

Consequently the intersection `I=G^0∩G^1` consists precisely of all 0/2 pairs. For an old subset U with selected masses `c_0,c_1,c_2` in the three columns, define ordered induced scores

\[
g_j(U)=\sum_{i,k\in U}w_iw_kG^j_{ik},\qquad
\kappa(U)=\sum_{i,k\in U}w_iw_kI_{ik}=2c_0c_2.
\]

The retained top-clone induced-score proof, rotated for `G^1`, gives

\[
g_j(U)\ge(w(U)-S)_+^2.
\tag{2}
\]

The new intersection estimate is

\[
\kappa(U)\ge2S(w(U)-2S)_+.
\tag{3}
\]

Indeed `0≤c_i≤S`. If `w(U)>2S`, then `c_0+c_2≥w(U)-S`, while `(S-c_0)(S-c_2)≥0` implies `c_0c_2≥S(c_0+c_2-S)`. The other case is immediate. This is an inequality for actual subsets, not an assertion that arbitrary column masses are realizable at fixed row masses.

## Deletion costs and all multiset types

Choose actual old-pair sublinks `L_x⊆G^0`, `L_y⊆G^1`. Each complete clone has ordered score `5S^2` at homogeneous old row masses. Put

\[
W_j=\sum_{i,k}w_iw_k(L_j)_{ik},\qquad
\delta_j=5S^2-W_j\ge0.
\]

An ordinary unordered pair contributes twice and a loop once. Define actual supports

\[
R_x=\{i:xxi\in E\},\quad R_y=\{i:yyi\in E\},\quad
C=\{i:xyi\in E\},
\]

with masses `D_x,D_y,T`, respectively. Let `p=1_{xxy∈E}`, `q=1_{xyy∈E}`. Literal legality gives `xxx=yyy=0`, `p+q≤1`, and

\[
p=1\Longrightarrow R_x\cap C=\varnothing,
\qquad
q=1\Longrightarrow R_y\cap C=\varnothing.
\tag{4}
\]

Thus the respective mass sums are at most `3S`.

The multisets `xxii` and `xxik` force `L_x` to vanish on `R_x×R_x`, including its loops; hence `δ_x≥g_0(R_x)`, and similarly `δ_y≥g_1(R_y)`. On `C×C`, the `xyik` clauses forbid simultaneously retaining a pair in both links, including the repeated-old-label case `i=k`. Every intersection pair in that square is deleted at least once, so `δ_x+δ_y≥κ(C)`. Equations (2) and (3) prove (1).

For completeness, all-one-new-label clauses already hold because each chosen link is a sublink of a legal clone link. The two-equal-new-label clauses are the outgoing-square conditions just used; the two-distinct-new-label clauses are the intersection conditions. The three-new-label clauses give (4) or have an absent pure-new face. The four-new-label clauses give `p+q≤1` or have such an absent face. These observations derive necessary conditions from full legality; the coefficient inequalities alone are not asserted sufficient.

There is also an exact useful packing bound. For `0<θ<1`, let `m=min(θ,1−θ)` and `δ_θ=θδ_x+(1−θ)δ_y`. Then

\[
\begin{aligned}
\delta_\theta\ge{}&\theta g_0(R_x)+(1-\theta)g_1(R_y)\\
&+m\bigl[\kappa(C)-\kappa(C\cap R_x)-\kappa(C\cap R_y)
                  +\kappa(C\cap R_x\cap R_y)\bigr].
\end{aligned}
\tag{5}
\]

The bracket is the nonnegative intersection score on `C×C` outside both outgoing squares. Its pairs need a deletion not already counted in the two preceding terms, costing at least m times their ordered weight. Inclusion-exclusion proves the displayed expression and prevents double-counting. The unweighted sum version follows with both leading coefficients one and bracket coefficient one. We do not need (5) below.

## Normalized exact criterion

Divide all masses by `S`, each support mass by `S`, and each deficit by `S^2`; retain the same symbols. The necessary relaxation is

\[
\begin{gathered}
0\le D_x,D_y,T\le3,\qquad
\delta_x\ge(D_x-1)_+^2,\quad
\delta_y\ge(D_y-1)_+^2,\\
\delta_x+\delta_y\ge2(T-2)_+,\qquad
p,q\in\{0,1\},\quad p+q\le1,\\
p=1\Rightarrow D_x+T\le3,
\qquad q=1\Rightarrow D_y+T\le3.
\end{gathered}
\tag{6}
\]

Write the positive new masses as `at,bt`, where `a+b=1`, `a,b>0`, and the total t is any positive real number. Set

\[
\begin{aligned}
r&=a\delta_x+b\delta_y,\qquad k=ab,\\
H&=27(D_xa^2+D_yb^2+2Tk)-45,\\
G&=5-27(pa^2b+qab^2),\qquad 1\le G\le5.
\end{aligned}
\]

The exact margin is

\[
F=9K-5Q^3=t[-27r+Ht-Gt^2].
\tag{7}
\]

This retains every repeated-label coefficient. If `H≤0`, it is strictly negative. If `r=0`, (6) forces `D_x,D_y≤1`, `T≤2`, and hence `H≤−18+54k≤−9/2`; this is already covered. Otherwise it suffices to prove

\[
H^2<108rG\quad\text{whenever }H>0.
\tag{8}
\]

We may clip each deficit to four before proving the upper bound. The individual lower squares in (6) are at most four, and the mixed lower bound is at most two. If a clipped coordinate changes, its new value four alone satisfies that mixed bound. Thus clipping preserves (6), reduces r, and increases the bracket in (7). We henceforth have `r≤4`; returning to the original deficits only reduces the margin.

## No new-only edge

Let `p=q=0`, so `G=5`. Exchange the two new labels if necessary to assume `a≥b`; this does not permute old rows. Weighted Cauchy and (6) give

\[
a^2\sqrt{\delta_x}+b^2\sqrt{\delta_y}
\le\sqrt{(1-3k)r},\qquad
T\le2+\min\left(1,\frac r{2b}\right).
\]

Consequently

\[
H\le-18+54k+27\sqrt{(1-3k)r}
       +54k\min\left(1,\frac r{2b}\right).
\tag{9}
\]

For `r≤2b`, division by `√r` gives an expression increasing in `√r`, since `−18+54k<0`. For `r≥2b`, that expression is

\[
27\sqrt{1-3k}+\frac{108k-18}{\sqrt r}.
\]

If `k≤1/6`, its maximum occurs at `r=4`, giving

\[
\frac H{\sqrt r}\le27\sqrt{1-3k}+54k-9
=\frac{153}{8}-18\left(\sqrt{1-3k}-\frac34\right)^2
\le\frac{153}{8}.
\]

If `k≥1/6`, the maximum occurs at `r=2b`. Set `x=√(2b)≤1`. A square-root tangent at `27/50` bounds the resulting expression by

\[
f(x)=\frac{3229}{100}-\frac{75}{2}x^2+\frac{75}{4}x^4
       +54x-27x^3-\frac{18}{x}.
\]

For `0<x≤1`,

\[
f''(x)=225x^2-162x-75-36/x^3\le-48.
\]

Here the convex quadratic `225x²−162x` is at most 63 on `[0,1]`, and `x^{-3}≥1`. Concavity at `7/8` therefore gives

\[
f(x)\le f(7/8)+f'(7/8)(x-7/8).
\]

The exact values are

\[
f(7/8)=\frac{66406213}{2867200}<\frac{139}{6},\qquad
f'(7/8)=\frac{2853}{25088}\in(0,1/8).
\]

Since `x−7/8≤1/8`, we obtain `f(x)<139/6+1/64=4451/192<116/5`. This also dominates `153/8`. Thus `H≤(116/5)√r`, and completing the square yields the uniform bound

\[
-27r+Ht-5t^2
\le-27\left(\sqrt r-\frac{58t}{135}\right)^2
     -\frac{11}{675}t^2<0
\tag{10}
\]

for every positive t.

## One new-only edge: larger mass fraction

Assume `p=1,q=0`. The other case follows by exchanging the two new labels and their masses. Here `D_x+T≤3` and `G=5−27a²b`.

First let `a≥2/3`. Substitute `T≤3−D_x`; both remaining outgoing coefficients are nonnegative. With

\[
A=18-54ab>0,\qquad c^2=a(3a-2)^2+b^3,
\]

the individual deletion bounds and weighted Cauchy imply

\[
H\le-A+27c\sqrt r,
\qquad \frac H{\sqrt r}\le27c-9+27ab,
\tag{11}
\]

using `√r≤2` in the second step. Since `c²` is the weighted average of `(3a−2)²` and `b²`, we have `c≤max(3a−2,b)`.

On `2/3≤a≤3/4`, this gives `H/√r≤18−27a²≤6`, which is strictly below `√(108G)` since `G≥1`. On `a≥3/4`, put `N=18−54b>0`. Equation (11) gives

\[
\frac H{\sqrt r}\le18-54b-27b^2\le N,
\qquad
G-\frac{N^2}{108}=1+(1-3b)^3\ge1.
\]

This proves (8) for all these mass fractions, without restricting t.

## One new-only edge: smaller mass fraction

Now let `0<a<2/3`. Put

\[
A=18-54ab>0,\qquad K=a(2-3a)>0,\qquad
C=27K-A=108a-135a^2-18.
\]

Let `Y=√δ_y∈[0,2]` after clipping, and `v=(T−2)_+∈[0,1]`. Substitution of `D_x≤3−T`, followed by `D_y≤1+Y`, gives

\[
H\le-A+27b^2Y+27Kv,
\qquad
r\ge a(2v-Y^2)_++bY^2.
\tag{12}
\]

The second inequality uses `δ_x+δ_y≥2v`. We only consider `H>0`, so the upper numerator in (12) is positive when it is used to bound `H/√r`.

### Reduction to two scalar values

If `Y²≤2v`, hold `Y/√v` fixed. Dividing the upper numerator by the square root of the lower denominator in (12), the only scale-dependent term is a positive multiple of

\[
27K\sqrt v-A/\sqrt v,
\]

which increases with v. Thus its maximum is at `v=1`, still with `Y≤√2`. If `Y²≥2v`, the lower denominator is `bY²`; increasing v to `min(1,Y²/2)` raises the numerator. When `Y≤√2` this reaches the preceding region and can then be scaled to `v=1`; when `Y≥√2` it reaches `v=1` directly. This also handles `v=0,Y>0` by continuity or the initial increase of v. The case `v=Y=0` has `H≤0`.

It therefore suffices to maximize, at `v=1`,

\[
\frac{27b^2Y+C}{\sqrt{2a+(1-2a)Y^2}}\quad(0\le Y\le\sqrt2),
\qquad
27b^{3/2}+\frac C{\sqrt b\,Y}\quad(\sqrt2\le Y\le2).
\]

The first expression is nondecreasing. Its derivative has numerator

\[
54ab^2-(1-2a)CY.
\]

If `(1−2a)C≤0` it is positive. Otherwise use `Y≤√2≤2` and the exact identity

\[
27ab^2-(1-2a)C
=9(2-3a)(9a^2-5a+1)\ge0.
\]

The final quadratic is positive because its discriminant is `−11`. Thus the first expression is maximized at `Y=√2`. The second is maximized there when `C≥0`, or at `Y=2` when `C<0`. We conclude

\[
\frac H{\sqrt r}\le
\begin{cases}
R_1=27b^{3/2}+C/\sqrt{2b},&C\ge0,\\
R_2=27b^{3/2}+C/(2\sqrt b),&C<0.
\end{cases}
\tag{13}
\]

### The second scalar value

In terms of a, `R_2=9(4−9a²)/(2√b)`. Direct expansion gives

\[
108G-R_2^2=\frac{27}{4b}P(a),\qquad
P(a)=32-80a-216a^2+864a^3-675a^4.
\]

In fact `P>0` on the whole interval `[0,2/3]`. Set `u=a−1/3`; then

\[
P=5-36u+198u^2-36u^3-675u^4.
\]

For `−1/3≤u≤0`, this is at least `5+123u²`. For `0≤u≤1/3`, it is at least

\[
5-36u+111u^2
=111(u-6/37)^2+77/37>0.
\]

This proves (8) whenever the second scalar value applies.

### The first scalar value

Suppose `C≥0`. In terms of b,

\[
R_1=\frac9{\sqrt{2b}}
     \left[-5+18b+(3\sqrt2-15)b^2\right].
\]

Its bracket is positive. Using `√2<10/7`, it suffices to show positivity of

\[
\begin{aligned}
P_1(b)&=49\left[8bG-3\left(-5+18b-\frac{75}{7}b^2\right)^2\right]\\
&=-3675+28420b-73962b^2+77868b^3-27459b^4.
\end{aligned}
\]

The identity `C=18/5−135(a−2/5)²` implies, for `h=b−3/5`,

\[
|h|\le\sqrt{2/75}<1/6.
\]

Exact expansion gives

\[
P_1=\frac{7176}{625}+\frac{4808}{125}h
    +\frac{172224}{25}h^2+\frac{59832}{5}h^3-27459h^4.
\]

The coefficient multiplying `h²` after the last two terms are included is at least

\[
\frac{172224}{25}-\frac{59832}{30}-\frac{27459}{36}
=\frac{413181}{100}>4000.
\]

The constant is greater than eleven, and the linear coefficient has absolute value less than thirty-nine. Therefore

\[
P_1>11-39|h|+4000h^2
\ge11-\frac{1521}{16000}>0.
\]

This proves `R_1²<108G`, completing (8) in the smaller-fraction interval. Together with (10), (11), and exchanging x,y for `q=1`, every point of the necessary relaxation has strictly negative exact margin for every positive total new mass.

## Actual control and scope

A nonempty legal control is the full pullback of the old seed under the map sending x to v and y to u while fixing every old label. Its supports are

\[
R_x=\text{column }2,\quad R_y=\text{column }0,\quad
C=\text{columns }1\cup2,\quad p=0,\quad q=1.
\]

The outgoing columns are independent in their respective containing graphs, including loops. The intersection is absent on `C×C`. Also `R_y∩C=∅`, so the new-only edge `xyy` is legal. More generally every four-label multiset maps to an old multiset with an absent face, proving pullback legality for all shapes.

At original old masses, `D_x=D_y=S`, `T=2S`, and both deficits vanish. For arbitrary original new masses `α,β>0`, its exact margin is

\[
F=-18S(\alpha^2-\alpha\beta+\beta^2)
  -5(\alpha+\beta)^3+27\alpha\beta^2<0.
\]

The cubic term is at most `−(α+β)^3`. This control shows the more favorable free mixed mass is actual, while the full theorem allows arbitrary deleted sublinks and every subsequent legal interaction, not just pullbacks or natural outgoing supports.

Restoring the old scale multiplies the normalized margin by `S^3>0`. Thus all positive homogeneous old row masses and all positive new masses are covered. The proof relies only on literal geometry, the homogeneous clone-score identity, and exact coefficient inequalities. No finite solver exclusion or unexecuted numerical result is a premise. Other distinct image pairs, three or more new labels, and changes outside the containing clone links remain separate tasks. No counterexample above `5/9` has been produced.
