# Complete outgoing closure for the top clone

## Result

The necessary coefficient inequalities from the [outgoing clone note](row-two-label-outgoing.md) already exclude every strict improvement by two sublinks of the same top-red clone, with arbitrary outgoing edges and all positive new masses. The earlier restriction \(D_x,D_y\le S\) is removed. All old RBRB edges and positive homogeneous old row masses remain fixed as the family under consideration.

The proof closes a weaker coefficient relaxation than the full literal model. It uses the three quadratic deletion-cost inequalities and, when a mixed new-only edge is present, the disjoint-support mass inequality. It does not need the stronger additive deletion-cost inequality or the upper bounds \(\delta_x,\delta_y\le5S^2\). In particular, there is no surviving rational coefficient counterexample in this relaxation.

This is a restricted family exclusion, not a construction or a proof of the Turán conjecture. Links based on different clone images, links outside the containing top-clone graph, and the broader counterexample objective remain unresolved. The best actual density remains \(5/9\). Lacia used hand algebra, source reads, and hash metadata only; no mathematical program, import, AST evaluation, enumeration, native solver, checker, or historical replay was allocated or run. The [independent full review](row-two-label-outgoing-relaxation-review.md) records the final check.

## Normalized relaxation

Divide all old and new masses by \(S>0\), so the sum of the four old row masses is one. The old total mass is three. Normalize each deficit by \(S^2\), and each of \(D_x,D_y,T\) by \(S\). Use the same symbols for these normalized quantities.

Set

\[
d_x=(D_x-1)_+,\qquad d_y=(D_y-1)_+,\qquad v=(T-1)_+.
\]

The relaxation is

\[
\begin{gathered}
0\le D_x,D_y,T\le3,\qquad \delta_x,\delta_y\ge0,\\
\delta_x\ge d_x^2,\qquad
\delta_y\ge d_y^2,\qquad
\delta_x+\delta_y\ge v^2,\\
p,q\in\{0,1\},\qquad p+q\le1,\\
p=1\Longrightarrow D_x+T\le3,\qquad
q=1\Longrightarrow D_y+T\le3.
\end{gathered}
\tag{1}
\]

For actual sublinks of the same top clone, the induced-score theorem and four-label multiset clauses prove (1), including loops and repeated new labels. These are necessary conditions; no arbitrary coefficient vector is asserted to be a template.

Let the new masses be \(a=\theta t\), \(b=\beta t\), where

\[
0<\theta<1,\qquad \beta=1-\theta,\qquad t>0,\qquad u=\theta\beta.
\]

The exact margin is

\[
F=9K-5Q^3=t[-27r+Ht-Gt^2],
\tag{2}
\]

where

\[
\begin{aligned}
r&=\theta\delta_x+\beta\delta_y,\\
H&=27(D_x\theta^2+D_y\beta^2+2Tu)-45,\\
G&=5-27(p\theta^2\beta+q\theta\beta^2),
\qquad 1\le G\le5.
\end{aligned}
\]

If \(H\le0\), (2) is strictly negative. We prove that whenever \(H>0\),

\[
H^2<108rG.
\tag{3}
\]

This makes the quadratic in (2) have negative discriminant and negative leading coefficient. Thus every point of (1) gives \(F<0\) for all \(t>0\). All divisions by \(\sqrt r\) below are legitimate when \(H>0\): if \(r=0\), then both deficits vanish, (1) forces \(D_x,D_y,T\le1\), and hence \(H\le-18\).

We will use an elementary bound repeatedly. Suppose \(H>0\), \(z>0\), \(A,B>0\), and

\[
H\le-A+27cz,\qquad H\le B.
\]

Then

\[
\frac Hz\le\frac{27cB}{A+B}.
\tag{4}
\]

Indeed \(z\ge(A+H)/(27c)\), so \(H/z\le27cH/(A+H)\le27cB/(A+B)\). The assumption \(H>0\) forces \(c>0\) here.

## No mixed new-only edge

Assume \(p=q=0\), so \(G=5\). The mass caps imply

\[
27D_x-45\le18d_x,\qquad
27D_y-45\le18d_y,\qquad
27T-45\le18v.
\]

For example, if \(D_x\le1\), its left side is nonpositive. Otherwise it is \(27d_x-18\le18d_x\), since \(d_x\le2\). Therefore

\[
H\le18Y,\qquad
Y=\theta^2d_x+\beta^2d_y+2u v.
\]

Put \(X=\sqrt{\delta_x}\), \(Y_0=\sqrt{\delta_y}\). By (1),

\[
Y\le\theta^2X+\beta^2Y_0+2u\sqrt{X^2+Y_0^2}.
\]

The square of the right side is at most \(3r/2\). To prove this, write the square root as the maximum of \(\alpha X+\gamma Y_0\) over \(\alpha,\gamma\ge0\), \(\alpha^2+\gamma^2=1\). Weighted Cauchy gives the squared coefficient norm

\[
\begin{aligned}
&\frac{(\theta^2+2u\alpha)^2}{\theta}
 +\frac{(\beta^2+2u\gamma)^2}{\beta}\\
&\quad=1-3u+4u\bigl[\theta(\alpha+\gamma^2)
                              +\beta(\gamma+\alpha^2)\bigr]\\
&\quad\le1-3u+5u
 =1+2u\le\frac32.
\end{aligned}
\]

The middle inequality follows from \(s+1-s^2\le5/4\) for \(0\le s\le1\). This establishes

\[
H^2\le486r<540r=108rG
\quad\text{when }H>0.
\tag{5}
\]

Here \(r>0\) follows from the preceding bound and \(H>0\).

## One mixed new-only edge

Assume \(p=1\), \(q=0\). Then

\[
G=5-27\theta^2\beta,\qquad D_x+T\le3.
\]

The case \(q=1\) follows by exchanging the two labels, including their masses and deficits. Define

\[
\rho=\frac{5-\sqrt5}{10}.
\]

We split the proof at \(\rho\) and \(2/3\). The number \(\rho\) is only an algebraic division point; no numerical sampling or weight enumeration is used.

### Upper mass ratio

Let \(\theta\ge2/3\). Substituting \(T\le3-D_x\), whose coefficient is positive, gives

\[
H\le27[\theta(3\theta-2)D_x+\beta^2D_y+6u]-45.
\]

The coefficients of \(D_x,D_y\) are now nonnegative. Using \(D_x\le1+\sqrt{\delta_x}\), \(D_y\le1+\sqrt{\delta_y}\), and weighted Cauchy, we get

\[
H\le-18+54u+27c\sqrt r,
\qquad
c^2=\theta(3\theta-2)^2+\beta^3.
\]

Using the raw mass caps in the same expression instead gives

\[
H\le36-162u.
\]

At \(\theta=2/3\), this upper bound is zero. For \(\theta>2/3\), apply (4) with

\[
A=18-54u>0,\qquad B=36-162u>0.
\]

It yields

\[
\frac H{\sqrt r}
\le18c\frac{2-9u}{2-8u}\le18c.
\]

Finally,

\[
G-3c^2=3\theta^3-3\theta+2>0.
\]

For example, \(\theta^2\ge4/9\) and \(\theta\le1\) bound this last expression below by \(2-5\theta/3\ge1/3\). Consequently \(H^2\le324c^2r<108Gr\), proving (3) throughout this interval.

### Lower mass ratio bound

Now let \(0<\theta<2/3\). Substituting \(D_x\le3-T\) gives

\[
H\le27[3\theta^2+\beta^2D_y+\theta(2-3\theta)T]-45.
\]

Set \(k=\theta(2-3\theta)>0\). From (1),

\[
D_y\le1+\sqrt{\delta_y},\qquad
T\le1+\sqrt{\delta_x+\delta_y}.
\]

Thus

\[
\begin{aligned}
H&\le-A+27\bigl[\beta^2\sqrt{\delta_y}
                         +k\sqrt{\delta_x+\delta_y}\bigr],\\
A&=18-27\theta^2>0.
\end{aligned}
\]

The raw mass caps give

\[
H\le B=36-81\theta^2>0.
\]

If the bracketed expression is at most \(c\sqrt r\), (4) implies

\[
\frac H{\sqrt r}
\le\frac{c(36-81\theta^2)}{2(1-2\theta^2)}.
\tag{6}
\]

We establish suitable bounds on \(c\) in the two remaining intervals.

### Middle interval

Suppose \(\rho\le\theta<2/3\). We may take

\[
c=\frac{1-2\theta^2}{\sqrt\beta}.
\tag{7}
\]

To see this, when \(\delta_x+\delta_y>0\), put \(s=\sqrt{\delta_y/(\delta_x+\delta_y)}\in[0,1]\). The ratio being bounded is

\[
\frac{k+\beta^2s}{\sqrt{\theta+(1-2\theta)s^2}}.
\]

Its derivative has the sign of \(\beta^2\theta-(1-2\theta)ks\). For \(\theta\ge1/2\), this is positive. For \(\rho\le\theta<1/2\), it is nonnegative because

\[
\beta^2\ge(1-2\theta)(2-3\theta),
\]

equivalently \(1-5\theta+5\theta^2\le0\). Hence the maximum occurs at \(s=1\), giving (7). The zero-deficit case cannot have \(H>0\).

Combining (6) and (7), it is enough to show

\[
P(\theta):=16\beta G-3(4-9\theta^2)^2>0.
\]

Direct expansion gives

\[
P(\theta)=32-80\theta-216\theta^2+864\theta^3-675\theta^4.
\]

Put \(h=\theta-1/2\). Then

\[
P=\frac{61}{16}+\frac{29}{2}h+\frac{135}{2}h^2-486h^3-675h^4.
\]

Since \(\rho>1/4\), the part \(\rho\le\theta\le1/2\) has \(-1/4\le h\le0\). On that interval, \(-486h^3\ge0\) and \((135/2)h^2-675h^4\ge0\), so

\[
P\ge\frac{61}{16}-\frac{29}{8}=\frac3{16}>0.
\]

For \(1/2\le\theta\le2/3\), we have \(0\le h\le1/6\). Discarding the nonnegative linear and quadratic terms gives

\[
P\ge\frac{61}{16}-\frac94-\frac{25}{48}
 =\frac{25}{24}>0.
\]

Thus (3) holds throughout the middle interval.

### Small interval

Let \(0<\theta\le\rho<1/2\). Applying Cauchy to the preceding ratio, without restricting its maximizing value of \(s\), permits

\[
\begin{aligned}
c^2&=\frac{k^2}{\theta}+\frac{\beta^4}{1-2\theta}\\
&=\frac{1-14\theta^2+29\theta^3-17\theta^4}{1-2\theta}.
\end{aligned}
\]

We claim \(c^2<9/8\). Indeed,

\[
\frac98-c^2=
\frac{f(\theta)}{8(1-2\theta)},
\qquad
f(\theta)=1-18\theta+112\theta^2-232\theta^3+136\theta^4.
\]

For \(h=\theta-1/8\), the exact expansion is

\[
f=\frac{41}{512}+\frac3{16}h+\frac{151}{4}h^2-164h^3+136h^4.
\]

On \(-1/8\le h\le0\), all terms except the linear one are nonnegative, giving \(f\ge29/512>0\). On \(0\le h\le1/6\),

\[
\frac{151}{4}-164h\ge\frac{125}{12}>0,
\]

so \(f\ge41/512>0\). These ranges cover \(0<\theta\le\rho\), because \(\rho<5/18\) and \(5/18-1/8<1/6\). This proves the claim.

Equation (6) now gives

\[
\frac{H}{\sqrt r}
\le\frac{9c}{2}\frac{4-9\theta^2}{1-2\theta^2}
\le18c,
\qquad
H^2<\frac{729}{2}r.
\]

On this interval, \(\theta^2(1-\theta)\) is increasing. The defining identity \(\rho(1-\rho)=1/5\) and \(\rho<5/18\) give

\[
\theta^2(1-\theta)\le\frac\rho5<\frac1{18},
\qquad G>\frac72.
\]

Therefore \(108G>378>729/2\), proving (3) on the small interval too. The three intervals cover \(p=1\), and exchanging the labels completes the \(q=1\) case.

## Consequence for actual templates

All cases of (1) satisfy (3) whenever \(H>0\), so their exact margins are strictly negative for every positive pair of new masses. Rescaling by \(S\) multiplies the margin by \(S^3>0\), preserving its sign.

For clarity, the individual restrictions also cannot improve within this relaxation. If \(h_j=27D_j-45>0\), the cap argument gives \(h_j\le18d_j\), hence

\[
h_j^2\le324\delta_j<540\delta_j.
\]

If \(h_j\le0\), its one-label margin is immediately strictly negative. These are precisely the global individual tests from the previous exact criterion, rather than only statements about initial derivatives.

Every actual legal extension whose two old-pair links are sublinks of the same top-red clone satisfies (1). Thus allowing arbitrary deletion-enabled outgoing supports does not open a construction in this family. The full literal relation, including the possible \(xxy\) or \(xyy\) edge, is covered. The proof supplies no analogous induced-score estimate for arbitrary different clone images or old-pair links outside this graph; those are outside this conclusion.

## Provenance

The top-clone geometry, induced-score inequality, and literal deletion costs are retained from the preceding hand proof. The exact polynomial is retained from the original two-label note. No finite native exclusion is used. All older files are unchanged.

| Retained file | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Exact paired criterion](row-two-label-low-score.md) | `f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf` |
| [Top-clone outgoing proof](row-two-label-outgoing.md) | `d9fb594270a9c04027b42550002f659e640d6e0845114be75ae35e15c687a198` |
| [Top-clone independent review](row-two-label-outgoing-review.md) | `98c2e840c36f811e93b54c7b99d416db572a3240ea698bb1e7ec9b9ecc23a202` |
