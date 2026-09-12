# Optimal single-pair variance coefficient

## Result

For a legal template with exactly one missing pair, combine its two endpoints into one part and leave every other label as a singleton part. Let total weight be \(N>0\), part second moment \(Q\), outgoing-score mean \(\mu=(N^2-Q)/(2N)\), and variance \(V=\sum_iw_i(d_i-\mu)^2\). The optimal universal coefficient in

\[
\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2+\beta V
\]

is

\[
\boxed{\displaystyle
\beta_* =3-\frac{b_*-b_*^2-2/9}{b_*^3(3/4-b_*)},\qquad
72b_*^3-135b_*^2+86b_*-18=0,
\quad\frac{11}{24}<b_*<\frac{23}{50}.}
\]

The theorem allows arbitrary finite support and nonnegative real weights. The optimum is attained by an actual three-label template. The proof reduces both heavy-part configurations to small actual templates by retaining selected portions of the heavy weights inside a variance lower bound. This operation is an inequality on weighted squares, not a claim that arbitrary splitting preserves a template's edge relation.

The [coefficient-two theorem](pair-variance-coefficient.md) is thereby strengthened and its previously unspecified optimum determined. This remains a theorem for one missing pair, not for arbitrary missing matchings. The strict counterexample objective remains open.

## Moment reduction

Normalize \(N=1\), and write \(q,r\) for the second and third part moments. The [single-pair saturation identity](pair-variance-extension.md) gives

\[
\frac59-F_{\rm sat}=C+\frac34(q-1/3)^2+3V,
\qquad C=r-q+\frac29.
\]

If at most one part exceeds \(1/3\), the established capped-part lemma gives \(C\ge0\). Since \(\beta_*<3\), that case needs no further argument. Otherwise the two heavy parts have masses

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
x,y>0,\quad\tau=x+y\le\frac13,\quad h=\frac13-\tau.
\]

All remaining parts have total mass \(h\). Merging their moments, without changing any arcs, gives

\[
C\ge-3xy\tau.
\]

Indeed, if \(\eta_2=h^2-Q_{\rm light}\) and \(\eta_3=h^3-R_{\rm light}\), then \(C=-3xy\tau+\eta_2-\eta_3\), while \(\eta_3\le3h\eta_2/2\le\eta_2\).

Set

\[
t=3\tau>0,\qquad
a=h+ta_1,\quad b=h+tb_1,\qquad
a_1+b_1=1,\quad \frac13<a_1,b_1<\frac23.
\]

Then

\[
-3xy\tau=t^3(2/9-a_1b_1).
\]

It suffices to compare the variance with a corresponding unit-total small template, with the same cubic scaling factor \(t^3\).

## Uniform heavy incidence

If the heavy parts have uniform incidence, call the receiving part \(b\). This includes two heavy singleton parts even if the missing pair is elsewhere. Their weighted mean scores satisfy \(m_a\ge b\), \(m_b\le h\). Conditional Jensen and discarding nonnegative square terms allow us to retain masses \(ta_1\) and \(tb_1\). Minimizing over their common center gives

\[
V\ge\frac{(ta_1)(tb_1)}{t}(m_a-m_b)^2
\ge t^3a_1b_1^3.
\]

For \(b_1\in[1/3,2/3]\), put \(v=2b_1-1\). The exact identity

\[
72\left\{\frac23(1-b_1)b_1^3-(b_1-b_1^2-2/9)\right\}
=18(v+1/6)^2+\frac12-6v^3-3v^4
\]

is strictly positive: \(|v|\le1/3\) bounds its right side below by \(13/54\). Hence

\[
C+\frac23V>0
\]

in the two-heavy uniform case. This supplies coefficient \(7/3\), which exceeds the mixed-case optimum below.

## Mixed heavy incidence

The remaining case has a heavy paired part \(a=s+z\), one heavy singleton of mass \(b\), and mixed arcs \(c\to B\to M\), where \(w_M=s,w_c=z\). The actual scores satisfy

\[
d_M\le h,\qquad d_c\ge b,\qquad d_B\in[s,s+h].
\]

Dropping all light-label variance terms and minimizing the remaining weighted squares over the three score intervals and an unrestricted center gives a valid lower bound for \(V\). At a minimum the center lies in \([h,b]\). Below \(h\), moving it upward cannot increase the endpoint contribution and decreases a positive contribution; above \(b\), a stationary point would require

\[
sh>b^2,
\]

which is impossible because

\[
sh\le ah\le\frac{(1-b)^2}{4}<b^2.
\]

Equivalently, the derivative of the minimized square sum at \(h\) is nonpositive and at \(b\) is nonnegative; the only potentially negative term at \(b\) leaves \(b^2-sh>0\). Thus the minimizing scores can be taken as

\[
(d_M,d_c,d_B)=(h,b,d),\qquad d\in[s,s+h],\quad d\ge h.
\]

This minimum also has the explicit interval form

\[
V\ge\frac{sz}{a}(b-h)^2+
\frac{ab}{a+b}\operatorname{dist}\!\left(\frac{sh+zb}{a},[s,s+h]\right)^2.
\]

The same score \(d\) must serve both endpoint comparisons. Keeping this compatibility removes the loss in the preceding separate-gap estimates.

### Retaining a path

Put \(\rho=(d-h)/t\ge0\). First suppose \(\rho\le a_1\). At the three heavy labels retain weights

\[
t\rho,\qquad t(a_1-\rho),\qquad tb_1.
\]

The discarded weights are respectively

\[
\delta=s-d+h,\qquad h-\delta=d-s,\qquad h,
\]

all nonnegative because \(d\in[s,s+h]\). Subtract \(h\) from the three scores and divide them by \(t\). The retained weights and scores become

\[
(\rho,a_1-\rho,b_1),\qquad(0,b_1,\rho).
\]

These are exactly the weights and outgoing scores of the actual three-label path \(c\to B\to M\) with missing pair \(Mc\). If \(V_{\rm path}(a_1,b_1,\rho)\) denotes its variance, discarding the extra square terms and minimizing the retained center proves

\[
V\ge t^3V_{\rm path}(a_1,b_1,\rho).
\]

If \(\rho>a_1\), then \(d>a\) and \(s\ge d-h>ta_1\). Retain only mass \(ta_1\) at \(M\) and \(tb_1\) at \(B\). Their score gap is \(t\rho>ta_1\), so

\[
V>t^3a_1^3b_1
=t^3V_{\rm path}(a_1,b_1,a_1).
\]

Therefore every mixed configuration satisfies

\[
V\ge t^3\min_{0\le\rho\le a_1}V_{\rm path}(a_1,b_1,\rho).
\]

No realizability assumption about light-group summaries is used. Zero endpoint weights follow by continuity, or by the uniform case. The case \(t=0\) has \(C\ge0\) and was handled before division.

## Exact path optimization and sharpness

For a unit-total path with paired mass \(a=1-b\), endpoint weight \(\rho\), and singleton weight \(b\), direct computation gives

\[
C_{\rm path}=\frac29-ab,\qquad
V_{\rm path}=b(\rho-b/2)^2+b^3(3/4-b).
\]

When \(1/3<b<2/3\), the minimizing split \(\rho=b/2\) is feasible and has positive endpoint weights. Consequently the largest needed ratio is

\[
f(b)=\frac{b-b^2-2/9}{b^3(3/4-b)}.
\]

Its derivative has the sign of \(-P(b)\), where

\[
P(b)=72b^3-135b^2+86b-18,\qquad
P'(b)=216(b-5/8)^2+13/8>0.
\]

Since \(P(1/3)=-5/3\), \(P(2/3)=2/3\), there is exactly one critical point \(b_*\), and it is the global maximum of \(f\) on \([1/3,2/3]\). The sharper bracket in the result follows from \(P(11/24)=-1/96\) and \(P(23/50)=137/62500\).

The improvement over two is strict without using the earlier certificate. Write \(n=b-b^2-2/9\), \(d=b^3(3/4-b)\), and \(v=2b-1\in[-1/3,1/3]\). Then

\[
288(d-n)=1+9v+45v^2-45v^3-18v^4
\ge28(v+9/56)^2+31/112>0.
\]

Here \(v^3\le v^2/3\) and \(v^4\le v^2/9\). Thus \(f(b)<1\) throughout the compact interval, and \(\beta_*>2\).

Combining \(C\ge t^3C_{\rm path}\) with the variance reduction gives \(C+f(b_*)V\ge0\) in every mixed case. The uniform result suffices because \(\beta_*<7/3\): already the actual path \((M,c,B)=(1/4,1/4,1/2)\) bounds \(\beta_*\le19/9\). The cases with \(C\ge0\) also satisfy the result. Saturation dominates every legal distinct-edge subset, and homogeneity restores arbitrary \(N\).

Sharpness is attained at

\[
(w_M,w_c,w_B)=(b_*/2,1-3b_*/2,b_*),
\qquad E=\{ccB,BBM,McB\}.
\]

The full repeated-label legality predicate holds for this three-edge relation, and all weights are positive. At these weights the joint inequality is equality. Every larger coefficient therefore fails on an actual template. Continuity also supplies rational counterexamples to any larger proposed coefficient, even though the exact optimizer is algebraic.

Restoring homogeneity, define \(R=\sum_Pw_P^3\) and \(C_N=R-NQ+2N^3/9\). A nearby exact rational witness is \((M,c,B)=(11,15,22)\). It has

\[
N=48,\quad Q=1160,\quad R=28224,\quad C_N=-2880,
\quad V=9317/3,\quad F=52602,
\]

and forces \(\beta\le19311/9317\). This is a sharpness diagnostic, not a counterexample to the density bound.

## Incoming consequence

For a designated missing endpoint with weight \(s>0\), outgoing score \(p<s\), other endpoint weight \(z>0\), and incoming mass \(u>0\), the established incoming estimate gives

\[
\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2+
\frac{\beta_*su}{s+u}(s-p)^2.
\]

Thus

\[
z\le\frac{\beta_*su}{3(s+u)}
\]

suffices for the strict quantitative target. If \(Q\ne N^2/3\), the moment square supplies strictness. If \(Q=N^2/3\), part Cauchy gives \(R\ge N^3/9\), hence \(C_N\ge0\); also the positive incoming estimate gives \(V>0\), and \(3V>\beta_*V\) supplies strictness. The universal coefficient is optimal, but optimality of this sufficient incoming region is not asserted.

## Verification

The [exact checker](pair-variance-optimal.py) and [record](pair-variance-optimal.json) verify eleven polynomial identities, isolate the unique critical root with 64 rational bisections, and check 96 saturated templates on 3,600 four-label multisets. The fixtures use eight prescribed integer weight profiles: all orientations on three and four labels, and eight fixed orientation codes on five labels. They include uniform and mixed heavy incidence, a zero endpoint, and the stated rational sharpness witness. The full receivers also verify the saturation identity and a rational upper enclosure of \(\beta_*\), which is stronger than the exact coefficient on these fixtures. Arbitrary-support coverage follows from the analytic proof, not from these finite checks.

The isolator gives \(207/100<\beta_*<208/100\), so the rational incoming region \(z\le69su/[100(s+u)]\) is a convenient strict improvement over the preceding coefficient-two region. It is only a sufficient region.

The [independent review](pair-variance-optimal-review.md), [verifier](pair-variance-optimal-review.py), and [record](pair-variance-optimal-review.json) check the complete proof and all eleven identities with separate polynomial arithmetic. The verifier imports neither the producer nor its helpers. It reconstructs the root enclosure, the full prescribed fixture coverage, all 3,600 literal multisets, exact scores and saturation identities, and the rational sharpness witness. Its first and only run passed.

The first and only producer invocation used 0.037681 total process CPU seconds and 26,066,944 bytes peak RSS. The independent verifier used 0.044103 total process CPU seconds and 27,033,600 bytes peak RSS. The recorded CPU snapshots total 0.081784 seconds; they include startup and imports, and precede final export and shutdown. Producer and reviewer allocations were five and two CPU seconds respectively, each with 200 MB and one worker. No counterexample search, new dependency, failed invocation, or rerun occurred.

From the repository root, the retained checks can be reproduced with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-optimal.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-optimal-review.py
```

Each command rewrites its own JSON record, including timing metadata; reproduce in a separate checkout to preserve the frozen records.
