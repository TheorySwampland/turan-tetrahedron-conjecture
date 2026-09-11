# Quantitative bound for a missing pair with small part moment

## Result

Let a legal weighted template have exactly one missing pair \(\{M,c\}\). Its total weight is \(N>0\), its endpoint weights are \(s,z>0\), and the weighted outgoing score of \(M\) is \(p<s\). Group the two missing endpoints into one part and leave every other label in a singleton part. Write

\[
Q_{\rm part}=(s+z)^2+\sum_{i\notin\{M,c\}}w_i^2.
\]

**Theorem.** If \(Q_{\rm part}\le N^2/3\), then its ordered density numerator satisfies

\[
\boxed{\quad
\frac59N^3-F>3z(s-p)^2.
\quad}
\]

The result allows arbitrary support and nonnegative real tail weights. It applies to every legal distinct-edge subset. The strict statement concerns the displayed positive endpoint weights and \(0\le p<s\); when \(z=0\) or \(p=s\), the nonstrict conclusion follows from the [matching theorem](matching-theorem.md).

For a complete tournament with a designated arc \(M\to c\), let \(Q_T=\sum_iw_i^2\), \(p=d_M-z\), and \(S_T=\sum_iw_i^3+3\sum_iw_id_i^2\). Deleting the designated arc gives the one-missing-pair template, whose part moment is \(Q_T+2sz\). The [optimized collapse identity](two-mark-collapse-reduction.md) therefore gives the equivalent sufficient condition

\[
Q_T+2sz\le\frac{N^2}{3},\quad s,z>0,\quad 0\le p<s
\quad\Longrightarrow\quad
S_T>\frac49N^3+3zp^2.
\]

This excludes a continuous region of the designated-arc problem. The unrestricted quantitative theorem remains open. In particular, the theorem does not treat \(Q_{\rm part}>N^2/3\).

## Reduction

Normalize \(N=1\). Set \(a=s+z\), and let \(q,r\) be the squared and cubed moments of the part masses. Saturation by every eligible distinct triple is legal when there is only one missing pair: an eligible four-set obstruction requires two disjoint missing pairs. The exact matching identity gives

\[
F_{\rm sat}=1-r-3E,\qquad
E=\sum_iw_id_i^2,\qquad
\sum_iw_id_i=\mu:=\frac{1-q}{2}.
\]

An unsaturated legal template has \(F\le F_{\rm sat}\). It is enough to prove

\[
G:=r+3E-\frac49-3z(s-p)^2>0.
\]

Conditional Jensen at the marked label yields

\[
E\ge sp^2+\frac{(\mu-sp)^2}{1-s}
=\mu^2+A(p-\mu)^2,
\qquad A=\frac{s}{1-s}.
\]

All denominators are positive: \(a^2\le q\le1/3\) forces \(a<1\), and \(0<s<a\).

## Marked weight at most the mean

Suppose \(s\le\mu\). Weighted Cauchy on the part masses gives \(r\ge q^2\), and

\[
r+3\mu^2-\frac49
\ge\frac{(1-3q)(11-21q)}{36}\ge0.
\]

For \(0\le p<s\),

\[
\frac{\mu-p}{s-p}\ge\frac\mu s,
\qquad
A(p-\mu)^2\ge\frac{\mu^2}{s(1-s)}(s-p)^2.
\]

The moment hypothesis gives

\[
\mu^2\ge\frac19,
\qquad
sz(1-s)\le sz\le\frac{a^2}{4}\le\frac1{12}<\frac19.
\]

Consequently \(A(p-\mu)^2>z(s-p)^2\), proving \(G>0\). This includes \(s=\mu\) and \(q=1/3\).

## Marked weight above the mean

Suppose \(s>\mu\ge1/3\). Define

\[
t=s-\frac13>0,\qquad B=s-z+sz.
\]

Since \(a\le1/\sqrt3<2/3\), we have \(z=a-s<1/3\). Thus

\[
B=s-z(1-s)>s-\frac{1-s}{3}=\frac{4s-1}{3}>0.
\]

Retain the paired part in the cubic-moment estimate. Weighted Cauchy on all remaining parts gives

\[
r\ge a^3+\frac{(q-a^2)^2}{1-a}.
\]

Put

\[
f_a(q)=a^3+\frac{(q-a^2)^2}{1-a}+\frac34(1-q)^2-\frac49.
\]

Its second derivative is \(2/(1-a)+3/2>0\), while

\[
f'_a(1/3)=\frac{a-2a^2-1/3}{1-a}<0,
\]

because \(2a^2-a+1/3=2(a-1/4)^2+5/24>0\). Hence \(f'_a(q)<0\) for \(q\le1/3\), and

\[
r+3\mu^2-\frac49\ge f_a(q)\ge f_a(1/3)
=\frac{a(a-1/3)^2}{1-a}
=\frac{a(t+z)^2}{1-a}.
\]

For an explicit coefficient identity, writing \(e=1/3-q\ge0\) gives

\[
(1-a)f_a(q)
=a(a-1/3)^2+e(2a^2-a+1/3)
+e^2\left(1+\frac34(1-a)\right).
\]

Since \(A-z=B/(1-s)>0\), completing the square gives

\[
A(p-\mu)^2-z(s-p)^2
\ge-\frac{Az}{A-z}(s-\mu)^2
=-\frac{sz}{B}(s-\mu)^2
\ge-\frac{sz}{B}t^2.
\]

It follows that

\[
G\ge\frac{a(t+z)^2}{1-a}-\frac{3szt^2}{B}.
\]

Multiply by the positive denominator \((1-a)B\). The resulting numerator obeys

\[
\begin{aligned}
P&=aB(t+z)^2-3sz(1-a)t^2\\
&\ge zt\{4aB-3st(1-a)\}\\
&\ge zt\,s(4B-2t)\\
&\ge zt\,\frac{2s}{3}(5s-1)>0.
\end{aligned}
\]

The first inequality is \((t+z)^2\ge4tz\). The remaining two inequalities have the exact nonnegative remainders

\[
4aB-3st(1-a)-s(4B-2t)
=4zB+st(3a-1),
\]

\[
s(4B-2t)-\frac{2s}{3}(5s-1)
=4s(1-s)(1/3-z).
\]

Here \(a>s>1/3\) and \(0<z<1/3\). This proves strictness in the second branch. Restoring homogeneity and using \(F\le F_{\rm sat}\) completes the theorem.

## Obstruction to extending the scalar relaxation

The preceding proof needs no incidence information beyond the marked score and score mean. The same scalar conditional-Jensen relaxation does not prove the target throughout \(q>1/3\). The following exact points describe failures of that relaxation, not legal counterexamples to the target.

### Missing atom constraint

Take endpoint and tail weights \((s,z,w_T)=(1/2,1/6,1/3)\), and assign the marked score \(p=1/6\). The part moments are \(q=5/9\), \(r=1/3\), and \(\mu=2/9\). Assigning both nonmarked labels the relaxed score \(5/18\) gives

\[
E=\frac{17}{324},\qquad
r+3E-\frac49=\frac5{108},\qquad
3z(s-p)^2=\frac6{108}.
\]

The strengthened gap is \(-1/108\). These scores cannot arise from the displayed weights: a single tail atom of mass \(1/3\) cannot give \(M\) outgoing mass \(1/6\).

More generally, tail atoms split between the marked outgoing row of mass \(p\) and incoming row of mass \(u=1-s-z-p\). Therefore every actual orientation satisfies

\[
Q_{\rm tail}\le p^2+u^2.
\]

Here the left side is \(1/9\), while the right side is \(1/18\). This atom constraint rejects the relaxed point immediately.

Completing the designated arc in the relaxed summary gives full cube moment \(R_T=1/6\), energy \(E_T=61/648\), and \(S_T=97/216\), below the target \(99/216\). These are still infeasible score data. They satisfy the scalar [optimal stability](tournament-moment-frontier.md) and [joint variance](marked-variance.md) inequalities with respective positive slacks \(1/1296\) and \(1/1152\). Those inequalities alone do not restore missing incidence feasibility.

### Missing incoming score constraint

An additional exact point survives the row-atom constraint. Take labels \((M,c,P,I)\) with weights

\[
(s,z,w_P,w_I)=\frac1{100}(40,5,32,23),
\]

leave \(Mc\) missing, and fix \(M\to P\), \(I\to M\). Then \(p=8/25\), \(u=23/100\), and

\[
q=\frac{1789}{5000},\qquad
r=\frac{6803}{50000},\qquad
\mu=\frac{3211}{10000},\qquad
Q_{\rm tail}=p^2+u^2.
\]

Conditional Jensen assigns every nonmarked label the common score

\[
\lambda=\frac{\mu-sp}{1-s}=\frac{1931}{6000}.
\]

Its exact strengthened gap is

\[
r+3\left(sp^2+(1-s)\lambda^2\right)-\frac49-3z(s-p)^2
=-\frac{4751}{180000000}.
\]

The weights, part moments, and marked score are jointly realizable. For example, complete the other arcs as \(c\to P\), \(c\to I\), \(P\to I\). The actual scores are \((32,55,23,40)/100\), and the actual strengthened gap is \(180851/9000000>0\). Its saturation has integer ordered numerator \(534501\) at total weight \(100\); the direct multiset receiver confirms legality.

The relaxed scores are not jointly realizable. In particular, \(I\to M\) forces \(d_I\ge s=2/5>\lambda\). Thus even exact part moments and the marked row's atom bound leave an essential incoming score constraint. This example has exactly one part heavier than \(1/3\), so the unresolved difficulty is already present before the two-heavy-part branch.

## Check and review

The [exact checker](quantitative-pair-check.py) compares eight rational polynomial identities by their coefficients. It verifies both obstruction calculations and independently constructs the second example's saturated edge set, checks all 35 four-label multisets, and recovers its ordered numerator directly. The [result](quantitative-pair-check.json) stores exact fractions, the complete four-label fixture, and the source hash. These checks support the algebra and the retained example; the preceding proof supplies the continuous and arbitrary-support scope.

An independent analyst checked both proof branches, the moment estimate, the square completion, every positivity hypothesis, and the boundary cases. The analyst also supplied the second relaxation obstruction, which the checker then evaluated exactly. The independent review was analytic and used no execution. The separate two-endpoint investigation confirmed that its incidence constraints reject both obstructions; no conclusion about that stronger relaxation follows from these examples.

There was one successful checker execution, using 0.023413 total process CPU seconds and 22,642,688 bytes maximum RSS on macOS. No failed or discarded checker execution, optimization search, or native solver run occurred in this batch. The only exploratory calculations retained here are the two explicit relaxation obstructions and the proof's two moment branches.

From the repository root, reproduce the check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/quantitative-pair-check.py",run_name="__main__")'
```

The command overwrites only the checker's result JSON. It does not run a search or modify any prior theorem record.
