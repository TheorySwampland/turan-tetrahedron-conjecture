# Noncyclic heavy cross-orientation

Together with the complete directed-cycle bound, this result is assembled into [the arbitrary-support matching theorem](matching-theorem.md).

## Result

**Theorem.** In the arbitrary-support matching reduction of [matching-bound.md](matching-bound.md), suppose the two heavy parts have cross-orientation consisting of one exceptional arc or two arcs in one row. Then

\[
a^3+b^3+c^3+3E_0>\frac49.
\]

Consequently these types cannot produce density greater than \(5/9\), irrespective of directed four-cycles elsewhere in the template. Together with the earlier uniform-direction bound, a possible matching counterexample must have a directed four-cycle between the two heavy parts themselves.

The proof uses only the upper score intervals and exact scalar inequalities. It applies when an endpoint has zero weight and when \(c=0\). Both cases and the resulting reduction passed two independent analytic audits. No numerical search was used.

## Setup

The heavy part masses satisfy \(a,b>1/3\), with \(c=1-a-b\ge0\). The score problem has total weight one and mean

\[
\mu=ab+c(a+b).
\]

Its optimum energy is \(E_0\). Put

\[
r_0=a^3+b^3+c^3,\qquad
V=E_0-\mu^2,\qquad
J=\frac49-(r_0+3\mu^2),\qquad
\Delta=\mu-c=ab-c^2.
\]

For every feasible score vector \(d\), its variance is \(\sum_iw_i(d_i-\mu)^2\). Therefore a label of weight \(w\) whose score is bounded above by \(c+t\) contributes at least

\[
w(\Delta-t)_+^2,\qquad x_+=\max(x,0),
\]

to the variance. Contributions from different labels can be added. These inequalities hold in particular at the minimizer defining \(E_0\), without determining its clipping parameter.

Write

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
s=x+y\in(0,1/3],\qquad p=xy\le s^2/4.
\]

Then

\[
\Delta=s+p-s^2\ge s(1-s)\ge\frac{2s}{3}>0,
\qquad
\frac J3=ps-(s^2-p)^2.
\]

## Scalar comparison

The following two strict inequalities will close both orientation cases:

\[
\boxed{\qquad
\frac{\Delta^3}{2}>\frac J3,
\qquad
\frac{a\Delta^2}{4}>\frac J3.
\qquad}
\]

For fixed \(s\), the expression \(ps-(s^2-p)^2\) increases with \(p\in[0,s^2/4]\). Thus

\[
\frac J3\le\frac{s^3}{4}-\frac{9s^4}{16}.
\]

Using \(\Delta\ge s(1-s)\), the first difference is bounded below by

\[
\frac{\Delta^3}{2}-\frac J3
\ge s^3 f(s),
\qquad
f(s)=\frac12(1-s)^3-\frac14+\frac9{16}s.
\]

Here \(c=1/3-s\), and the exact positive decomposition

\[
f(s)=\frac{37}{432}+\frac5{48}c+c^2+\frac12c^3
\]

proves strict positivity because \(s>0\).

For the second comparison, \(a>1/3\) and \(\Delta\ge2s/3\) give

\[
\frac{a\Delta^2}{4}>\frac{s^2}{27}.
\]

On the other hand,

\[
\frac J3
\le s^2\left(\frac{s}{4}-\frac{9s^2}{16}\right)
=s^2\left(\frac1{36}-\frac9{16}(s-2/9)^2\right)
\le\frac{s^2}{36}<\frac{s^2}{27}.
\]

This proves both comparisons without any assumption on the sign of \(J\).

## Two arcs in one row

Let the first heavy part have source endpoint weight \(a-u\) and sink endpoint weight \(u\), where \(0\le u\le a\). Its source sends both cross arcs to the second heavy part, and both endpoints of that part send their cross arcs to the sink. Thus the sink's score is at most \(c\), while each endpoint of the second part has score at most \(u+c\).

Summing these three variance contributions gives

\[
V\ge u\Delta^2+b(\Delta-u)_+^2.
\]

If \(u\ge\Delta\), the first term alone gives \(V\ge\Delta^3\). If \(0\le u\le\Delta\), complete the square:

\[
u\Delta^2+b(\Delta-u)^2
=b\left(u-\Delta+\frac{\Delta^2}{2b}\right)^2
+\Delta^3-\frac{\Delta^4}{4b}.
\]

Because \(0<\Delta=ab-c^2\le ab<b\), the last two terms exceed \(3\Delta^3/4\). Hence in every case

\[
V>\frac{\Delta^3}{2}>\frac J3.
\]

It follows that \(r_0+3E_0-4/9=3V-J>0\).

## One exceptional arc

Write the endpoint weights of the first part as \(a-u,u\), and those of the second as \(v,b-v\). The cross matrix is

\[
\begin{pmatrix}
1&0\\
0&0
\end{pmatrix},
\]

where an entry one means that the first part sends the corresponding arc to the second. The endpoints of weights \(u,v,a-u\) then have upper score bounds \(c,u+c,v+c\), respectively. Therefore

\[
V\ge
u\Delta^2+v(\Delta-u)_+^2+(a-u)(\Delta-v)_+^2.
\]

There are three exhaustive cases.

* If \(u\ge\Delta/2\), then \(V\ge\Delta^3/2\).
* If \(u<\Delta/2\) and \(v\ge\Delta/2\), then

    \[
    V\ge u\Delta^2+\frac{\Delta}{2}(\Delta-u)^2
    =\frac{\Delta^3}{2}+\frac{\Delta u^2}{2}.
    \]

* If \(u<\Delta/2\) and \(v<\Delta/2\), then

    \[
    V\ge u\Delta^2+\frac{a-u}{4}\Delta^2
    =\frac{a\Delta^2}{4}+\frac{3u\Delta^2}{4}.
    \]

Thus \(V\ge\min(\Delta^3/2,a\Delta^2/4)>J/3\), proving the theorem for this type as well.

## Boundary and orientation coverage

The inequalities never divide by endpoint weights or by \(c\). Zero endpoint weights are allowed; their variance contributions simply vanish. When \(c=0\), omit the zero-weight tail coordinate. The heavy score vector still has total weight one and mean \(ab\), so the same variance argument applies unchanged. Strictness comes from \(a,b>1/3\), which ensures \(s>0\).

Permuting endpoints within parts and exchanging the two parts gives four orbits among the sixteen cross matrices. Their sizes are two for uniform direction, eight for one exceptional arc, four for a source row or column, and two for a directed four-cycle. Exchanging the parts sends the matrix to its complemented transpose; it does not reverse the oriented graph. Consequently the two representative proofs above cover every nonuniform cross-orientation except a directed four-cycle.

Combining this theorem with the previous arbitrary-support tail reduction and uniform-direction theorem excludes all matching templates whose two heavy parts do not form a directed four-cycle. The directed-cycle type is treated independently in [matching-cycle-bound.md](matching-cycle-bound.md); it is outside the scope of the two proofs here.

## Exact check and review

[matching-cross-case-check.py](matching-cross-case-check.py) expands the moment identities, the two positive scalar decompositions, and the variance square completions using exact rational polynomial coefficients. It also exhausts the sixteen cross matrices and verifies the four orbits. [matching-cross-case-result.json](matching-cross-case-result.json) records these checks and the checker source hash.

Two independent analytic audits checked the upper score bounds, the three-case split, strictness, the row square completion, and the zero-weight and zero-tail boundary cases. The algebraic checker supports these proofs; the proof of the universal inequalities is the analytic argument above, not a finite parameter sample.

Reproduce the exact checks from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/matching-cross-case-check.py --output research/weighted-template-counterexample/work/matching-cross-case-result.json
```
