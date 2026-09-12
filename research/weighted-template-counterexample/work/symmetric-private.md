# The full \(101/111\) exclusion

## Result

Every legal weighted template whose missing repeated-edge pairs are exactly \(ab,ac\), whose core arc is \(b\to c\), and whose tail labels all have incidence type \(101\) or \(111\), has density at most \(5/9\). The inequality is strict when the three core weights are positive. The number of tail labels, their weights, and their internal tournament are arbitrary.

This closes the two residual private-cover branches left by [the earlier extension](private-extension.md). It does not exclude all adjacent-pair templates or prove the unrestricted Turán conjecture. The proof uses actual induced tournaments throughout. Its last scalar positivity step has an exact two-box Bernstein certificate, independently reconstructed without importing the producer.

## Convention and source

Density statements assume positive total mass \(N>0\). If all weights vanish, the homogeneous comparison is \(0\le0\); no ratio \(F/N^3\) is defined. Delete zero-weight labels first. If a core label disappears, the [matching theorem](matching-theorem.md) applies. Otherwise write the positive core weights as \(x,y,z\), let \(U\) consist of type \(111\) with mass \(u\), and let \(V\) consist of type \(101\) with mass \(v\). A bit is one when the core label points to the tail label. Put \(t=u+v\) and \(N=x+y+z+t\).

The exact [adjacent-pair repair formula](missing-pair.md) is

\[
F_*=F_B-6\min\{xyz,xyv,xzv,yzv\}.
\]

Here \(F\) is the homogeneous numerator and density is \(F/N^3\). The four choices are respectively the shared-\(abc\) and private-\(ab,ac,bc\) covers. Each cover is legal even when it is not optimal, and every legal template is bounded by \(F_*\).

Let \(T_b\) be the actual tournament induced by \(b\) and all tail labels. It has mass \(r=y+t\), and \(b\) has outscore \(u\). The earlier extension proves

\[
F_{bc}=F(T_b)+3K_{bc},\qquad
K_{bc}=y^2z+2xyz+t(x+z)^2+2txy.
\]

Consequently

\[
\begin{aligned}
K_{ab}&=K_{bc}+2yv(z-x)
=y^2z+2xyz+t(x+z)^2+2uxy+2vyz,\\
K_{ac}&=K_{bc}+2zv(y-x),
\end{aligned}
\]

where \(F_e=F(T_b)+3K_e\). These identities retain every tail cross-flow inside \(T_b\).

We use three established bounds: the ordinary tournament bound \(F(T_b)\le5r^3/9\); the [marked tournament bound](marked-tournament.md), which here improves it to

\[
F(T_b)\le\frac59r^3-\frac59(y-u)_+^3;
\]

and the [coefficient-two one-missing-pair bound](pair-variance-coefficient.md). For a one-missing-pair saturation \(L\), the latter implies

\[
\frac59N^3-F_L\ge2\mathcal V,\qquad
\mathcal V=\sum_i w_i(d_i-\mu)^2.
\]

For any two labels of positive weights \(w_i,w_j\), independently of \(\mu\),

\[
\mathcal V\ge\frac{w_iw_j}{w_i+w_j}(d_i-d_j)^2.
\]

The omitted part-moment term in the coefficient-two theorem is nonnegative.

## Shared and private-\(bc\) cover

Put \(s=x+z\). Directly subtracting the shared cost gives

\[
F_{abc}=F(T_b)+3[y^2z+ts^2+2txy+2vyz].
\]

At fixed \(s\), this is affine in \(x\), with slope \(3y(2u-y)\). If the slope is nonzero, a positive-core point lies strictly below a zero-core endpoint, which is at most \(5N^3/9\). If the slope vanishes, \(y=2u>0\). At the endpoint \(x=0\), the positive support is an ordinary tournament on \(b,c\) and the tail, with \(b\to c\) and \(c\) pointing to every tail label. Equality in the ordinary bound requires a balanced positive directed triangle. Its third positive label must have type \(101\), so \(u=0\), contradicting \(y=2u>0\). Thus the shared cover is always strict for positive core weights.

The earlier private-\(bc\) theorem states that if \(x\ge z\) and \(s>0\), then

\[
F_{bc}\le\frac59N^3-\frac{13}{45}s^3.
\]

In particular it handles this private cover whenever \(x\) is a largest core weight.

## Private-\(ab\) cover

Assume \(z\ge\max(x,y)>0\). We prove \(F_{ab}<5N^3/9\), without a restriction on \(u,v\).

If \(u\le y/3\), add \(a\to b\) and delete the remaining \(abU\) faces. This produces the one-missing-pair saturation \(L\), with

\[
F_{ab}=F_L+3xy(2u-x).
\]

The outgoing core scores are \((y+t,z+u,t)\). Applying the coefficient-two bound to \(a,c\), whose score gap is \(y\), yields

\[
\begin{aligned}
\frac59N^3-F_{ab}
&\ge\frac{2xzy^2}{x+z}-3xy(2u-x)\\
&\ge x^2y\left(3-\frac{2y}{x+z}\right)
\ge x^2y>0.
\end{aligned}
\]

Now suppose \(u\ge y/3\). Normalize by \(z\), writing \(X=x/z\), \(Y=y/z\), \(U=u/z\), \(T=t/z\), and \(W=1+X\). Thus \(0<X,Y\le1\) and \(U\ge Y/3\). The ordinary bound for \(T_b\) gives

\[
\frac{5N^3-9F_{ab}}{z^3}
\ge15WT^2+LT+C+54UY(1-X),
\]

where

\[
L=6Y(5X-4)-12W^2,\qquad
C=5W^3+(15W^2-54X)Y+(15X-12)Y^2.
\]

Completing the square in \(T\) and using \(U\ge Y/3\) leaves

\[
\frac{13}{5}W^3+AY+BY^2,
\qquad
A=\frac{27}{5}(5X^2-4X+1)>0,
\quad
B=\frac{9(-10X^2+15X-2)}{5W}.
\]

If \(B\ge0\), positivity is immediate. If \(B<0\), use \(Y^2\le Y\) and

\[
A+B=\frac{9[15X^3+(1-X)(7X+1)]}{5W}>0.
\]

This proves the entire private-\(ab\) assertion.

## Private-\(ac\) cover with large \(u\)

Assume \(y\ge\max(x,z)>0\) and \(u\ge y/2\). Put

\[
s=x+z,\quad p=x/s,\quad \beta=y/s,\quad
\alpha=t/s,\quad q=v/s,\quad h=p(1-p).
\]

The ordinary tournament bound gives

\[
\frac{5N^3-9F_{ac}}{s^3}
\ge15\alpha^2+L\alpha+C-Mq,
\]

with

\[
\begin{aligned}
L&=6\beta(5-9p)-12,\\
C&=(27p-12)\beta^2+(15-54p+54p^2)\beta+5,\\
M&=54(1-p)(\beta-p)\ge0.
\end{aligned}
\]

Since \(q=\alpha-u/s\le\alpha-\beta/2\), the right side is at least

\[
15\alpha^2+(-24\beta-12+54h)\alpha
+15\beta^2+(15-81h)\beta+5.
\]

Completing the \(\alpha\)-square leaves

\[
D=\frac{27\beta^2+27(1-7h)\beta+13+108h-243h^2}{5}.
\]

Completing its \(\beta\)-square gives

\[
D\ge\frac15\left[\frac{25}{4}+\frac{405}{2}h-\frac{2295}{4}h^2\right]\ge\frac54.
\]

Indeed the bracket is concave on \(0\le h\le1/4\), with endpoint values \(25/4\) and \(1345/64\). Therefore

\[
F_{ac}\le\frac59N^3-\frac5{36}(x+z)^3<\frac59N^3.
\]

## Private-\(ac\) cover with small \(u\)

For an optimal private-\(ac\) cover, comparison with the shared cover gives \(v\le y\). If \(v=y\), the cover equals the already excluded shared cover. Hence assume \(u<y/2\) and \(v<y\).

Adding \(a\to c\) and deleting the remaining \(acU\) faces gives a one-missing-pair saturation with gain \(3xz(x-2u)\). The reverse completion \(c\to a\) gives gain \(3xz(z-2u)\). A positive gain is strict. At equality, the corresponding \(a,c\) score gaps are \(z\) and \(x\), respectively; the coefficient-two variance bound again makes the original inequality strict. Thus only

\[
0<x,z<2u<y
\]

remains.

Fix the actual tail, \(y,u,v\), and \(s=x+z\). The exact core expression is

\[
K_{ac}=y^2s+ts^2+2syv
+x[2s(y-v)+y(2u-y)]-2(y-v)x^2.
\]

It is strictly concave in \(x\). Maximize on the closed interval

\[
\max(0,s-2u)\le x\le\min(s,2u).
\]

A boundary either has a zero core weight, with numerator at most \(5N^3/9\), or has \(x=2u\) or \(z=2u\), already strict. If the maximum occurs only at a boundary, every positive-core interior point is strictly smaller. An interior maximum satisfies

\[
2(y-v)(z-x)=y(y-2u).
\]

It remains to prove strictness at all such stationary points. Normalize \(y=1\), and write

\[
h=1-v,\qquad d=z-x,\qquad u=\frac12-hd.
\]

The closed stationary domain is covered by

\[
0\le h\le1,\qquad d,x\ge0,\qquad x+(1+2h)d\le1.
\]

Using the marked bound on the actual \(T_b\), the ninefold deficit is at least

\[
G(x,d,h)=5(N^3-r^3)-27K_{ac}+5(1-u)^3,
\]

where \(z=x+d\), \(u=1/2-hd\), \(v=1-h\), \(r=1+u+v\), and \(N=r+x+z\). In particular the marked correction has positive part \((1-u)_+=1-u\) on this domain.

Map the domain to the unit cube by

\[
d=\frac{q}{1+2h},\qquad x=(1-q)\rho,
\qquad 0\le h,q,\rho\le1.
\]

The polynomial

\[
P(h,q,\rho)=(1+2h)^3G\left((1-q)\rho,\frac{q}{1+2h},h\right)
\]

has tensor degree \((5,3,3)\). Its tensor Bernstein coefficients are all strictly positive on each of the two boxes obtained by splitting only \(h\) at \(1/2\). There are 96 coefficients on each box; their exact minima are respectively \(5/8\) and \(59/40\). Since the Bernstein basis is nonnegative and sums to one,

\[
P\ge\frac58,\qquad
G\ge\frac{5}{8(1+2h)^3}\ge\frac5{216}>0.
\]

The [primary certificate](symmetric-private-certificate.py) computes the coefficients by exact rational power-to-Bernstein conversion and midpoint subdivision. The [independent reconstruction](symmetric-private-review.py) rebuilds \(G\) directly from \(K_{ac}\), substitutes each half-box before converting, and checks all 192 coefficients without importing the producer. The exact coefficients of \(G\) are retained in [the algebra record](symmetric-private-algebra.json). This finite positivity certificate covers the entire real stationary domain, not a sampled grid.

Strictness at stationary points and at the relevant interval boundaries proves the small-\(u\) private-\(ac\) assertion.

## Assembly and scope

For \(v>0\), an optimal private-\(ab\), private-\(ac\), or private-\(bc\) cover has, respectively, \(z\), \(y\), or \(x\) as a largest core weight. The proved branch inequalities therefore cover every optimal private choice, including all ties; a shared optimum is also strict. When \(v=0\), all private costs agree, and one may choose the cover corresponding to a largest core weight. This covers an absent \(101\) type without inferring a weight ordering from a zero-cost tie. The large/small-\(u\) arguments also allow an absent \(111\) type.

Thus every positive-core template in the full \(101/111\) family has density strictly below \(5/9\); a zero-core boundary is covered by the matching theorem. No finite-support assumption was used beyond the definition of a finite weighted template, and the proof does not assert a uniform deficit independent of the core weights.

## Verification and resource

The first exact helper expanded the stationary marked deficit. A direct monomial-coefficient sign test would not prove positivity because several coefficients are negative; the subsequent exact Bernstein certificate resolves this obstacle. Both runs succeeded, and there was no search, numerical optimization, native solver, or failed process run.

The [fixture checker](symmetric-private-check.py) and [result](symmetric-private-result.json) verify 12 exact polynomial identities, 3,707 template objects against 421,777 four-label multisets, and all four fixed-cover formulas on 872 actual tail fixtures. They include 219 one-missing-pair reference objects, 101 interior-stationary margin checks, and 54 prescribed rational stationary fixtures with actual singleton tail types and both cross orientations. The receiver checks repeated labels as well as distinct labels. These finite fixtures check implementation; the arbitrary-support theorem follows from the analytic reductions and the exact cube certificate.

The expansion used 0.022455 process CPU seconds and 21,987,328 peak RSS bytes. The primary certificate used 0.030602 process CPU seconds and 22,331,392 peak RSS bytes. The fixture run used 0.346483 process CPU seconds and 23,707,648 peak RSS bytes. Thus the three primary runs used 0.399540 process CPU seconds. Independent coefficient reconstruction used 0.042513 process CPU seconds and 22,249,472 peak RSS bytes. The analytic reduction, completion boundaries, shared-cover strictness, marked applicability, and domain coverage received independent review by the cover reviewer and its child. The [final artifact review](symmetric-private-review.md) records its separate replay, resource use, and frozen hashes. No prior timing is replaced by a replay timing.

Reproduce the primary coefficient calculation from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/symmetric-private-algebra.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/symmetric-private-certificate.py
```

These commands regenerate the corresponding primary JSON records, including timing fields. The separate independent coefficient record is [symmetric-private-review.json](symmetric-private-review.json).

Replay the final template and identity checks without overwriting their primary record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/symmetric-private-check.py /private/tmp/symmetric-private-replay.json
```
