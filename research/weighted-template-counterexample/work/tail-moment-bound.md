# Sharp moment and tournament-energy bound

## Result

The third moment of finitely many nonnegative label weights has an explicit sharp minimum when their total and second moment are fixed. Its rational supporting inequalities strengthen the earlier type-moment bound. A separate quantitative version of the weighted-tournament theorem gives a strict energy penalty whenever the normalized second moment differs from \(1/3\).

Write

\[
h=\sum_iw_i,\qquad Q=\sum_iw_i^2,\qquad R=\sum_iw_i^3.
\]

For every positive integer \(k\),

\[
\boxed{\quad R\ge L_k(h,Q)
=\frac{(2k+1)hQ-h^3}{k(k+1)}.\quad}
\]

When \(h>0\), \(Q>0\), the largest of these rational bounds is obtained at \(k=\lfloor h^2/Q\rfloor\). Define this maximum as \(M_*(h,Q)\). It dominates both previous bounds \(Q^2/h\) and \((3hQ-h^3)/2\).

If \(h>0\), the labels carry a complete tournament, and \(d_i=\sum_{j:i\to j}w_j\), then

\[
\boxed{\quad R+3\sum_iw_id_i^2
\ge\frac49h^3+\frac{3}{4h}\left(Q-\frac{h^2}{3}\right)^2.\quad}
\]

For positive total mass, equality in this energy inequality occurs only on a directed three-cycle with three weights \(h/3\), after deleting zero weights. The coefficient \(3/4\) is not asserted optimal. These statements apply to arbitrary finite support sizes and arbitrary nonnegative real weights. They have [independent analytic and arithmetic review](tail-moment-review.md).

## Sharp third moment

Assume \(h>0\), put \(\rho=Q/h^2\), and choose an integer \(k\ge1\) with

\[
\frac1{k+1}\le\rho\le\frac1k.
\]

The minimum is attained by \(k\) copies of

\[
a=\frac{h}{k+1}
\left(1+\sqrt{\frac{(k+1)\rho-1}{k}}\right)
\]

and one copy of

\[
b=\frac{h}{k+1}
\left(1-\sqrt{k((k+1)\rho-1)}\right).
\]

The smaller atom \(b\) may be zero at an endpoint. Thus the sharp value is \(R_{\min}=ka^3+b^3\). Equivalently,

\[
R_{\min}
=\frac{h^3}{(k+1)^2}
\left(3(k+1)\rho-2
-(k-1)((k+1)\rho-1)
\sqrt{\frac{(k+1)\rho-1}{k}}\right).
\]

At a shared reciprocal endpoint, either adjacent interval gives the same uniform positive support. The endpoint \(Q=h^2\) has only the \(k=1\) interval. The number of positive atoms at the minimum is \(\lceil h^2/Q\rceil\). No support-size bound is assumed in the inequality.

### Attainment and support

Fix any finite number of available labels for which the moment constraints are feasible. The constraint set is compact, so a minimum exists. Delete its zero coordinates. If its positive weights are not all equal, the two constraint gradients are independent. The Lagrange equations are

\[
3w_i^2=\lambda+2\mu w_i,
\]

so there are at most two distinct positive values \(a>b\).

The smaller value cannot occur twice. If the weights include \((b,b,a)\), replace them by

\[
(b+s+t,\ b+s-t,\ a-2s),
\qquad t^2=2(a-b)s-3s^2,
\]

with sufficiently small \(s>0\). The replacement remains positive and preserves both total mass and second moment. Its exact third-moment change is

\[
-6s(a-b-2s)^2<0,
\]

contradicting minimality. For example, \(s<\min\{(a-b)/4,b^2/[8(a-b)]\}\) guarantees the required positivity.

Every minimum therefore has \(k\) equal larger atoms and at most one smaller atom. Solving its two moment equations gives the displayed values and forces the reciprocal interval for \(\rho\). The all-equal case gives its endpoints. This argument applies to each feasible finite number of labels separately and gives the same minimum; it does not pass to a compact space of infinite sequences or assume an unproved infinite-support optimizer.

### Rational support

On the \(k\)-th reciprocal interval, the exact difference between the sharp minimum and its rational support is

\[
ka^3+b^3-L_k(h,Q)
=\frac{k-1}{k+1}\,b(a-b)^2\ge0.
\]

Outside this interval, Cauchy's inequality \(R\ge Q^2/h\) and the factorization

\[
\frac{Q^2}{h}-L_k(h,Q)
=\frac{(kQ-h^2)((k+1)Q-h^2)}{hk(k+1)}\ge0
\]

prove the same global inequality. Consequently every \(L_k\) is valid for every feasible moment pair. Adjacent supports satisfy

\[
L_{k+1}-L_k
=\frac{2h\{h^2-(k+1)Q\}}{k(k+1)(k+2)},
\]

which proves that \(k=\lfloor h^2/Q\rfloor\) gives the maximum, with a tie at shared reciprocal endpoints. On its active interval, \(L_k\ge Q^2/h\). Also \(L_1=(3hQ-h^3)/2\), so \(M_*\) dominates the old maximum of those two bounds.

For \(k\ge2\), equality in \(R\ge L_k\) requires uniform support of size \(k\) or \(k+1\). The \(k=1\) line is exact for every distribution supported on at most two positive atoms. These rational supports suffice for the implementation; it never uses floating square roots to certify an inequality.

## Quantitative tournament bound

Normalize \(h=1\), put \(q=Q\), and write \(S=R+3\sum_iw_id_i^2\). The weighted mean score is

\[
\mu=\sum_iw_id_i=\frac{1-q}{2}.
\]

If \(q\le1/3\), Jensen and \(R\ge q^2\) give

\[
S\ge q^2+\frac34(1-q)^2.
\]

Subtracting the asserted stability bound leaves \((q-1/3)(q-2/3)\ge0\).

Suppose \(q>1/3\) and at most one weight exceeds \(1/3\). Then \(q-R\le2/9\). To see this directly, \(f(t)=t^2-t^3\) is convex on \([0,1/3]\), so the remaining mass can be concentrated up to that cap. For a heavy weight \(a\le2/3\), the extremal comparison weights are \((a,1/3,2/3-a)\), whose total \(f\)-value is \(2/9\). For \(a\ge2/3\), the comparison is \((a,1-a)\), with \(f\)-sum \(a(1-a)\le2/9\). The case without a heavy weight is also bounded by three weights of size \(1/3\). Hence

\[
S\ge R+\frac34(1-q)^2
=\frac49+\left(R-q+\frac29\right)
+\frac34\left(q-\frac13\right)^2,
\]

as required.

It remains to consider two weights above \(1/3\). Relabel them so that \(a\to b\), and set

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
c=1-a-b=\frac13-x-y.
\]

Here \(x,y>0\) and \(c\ge0\). The conditional-Jensen argument from the [weighted-tournament proof](structure.md) gives

\[
S\ge H:=a^3+b^3+c^3+3ab^2
+\frac{3c^2(a+b)^2}{1-a}.
\]

For completeness, let \(\delta=c^2-Q_{\rm tail}\ge0\) and \(\varepsilon=c^3-R_{\rm tail}\). Newton's identity gives \(\varepsilon\le3c\delta/2\). Since \(d_a\ge b>\mu\), conditional Jensen gives \(S\ge R+3ab^2+3(\mu-ab)^2/(1-a)\), where \(\mu-ab=c(a+b)+\delta/2\). Subtracting \(H\) leaves at least

\[
3c\delta\left(\frac{a+b}{1-a}-\frac12\right)
+\frac{3\delta^2}{4(1-a)}\ge0.
\]

The exact polynomial identity

\[
(1-a)\left(H-\frac49\right)
=3(x+y)^4+3x^3y+y^2(1+3x+2y)
\]

therefore implies \(S-4/9\ge3(x+y)^4/(1-a)\). Since

\[
0<q-\frac13
\le a^2+b^2+c^2-\frac13
=2(x^2+xy+y^2)\le2(x+y)^2,
\qquad 1-a\le\frac23,
\]

this case has the stronger bound

\[
S-\frac49\ge\frac98\left(q-\frac13\right)^2.
\]

All cases prove the stated coefficient \(3/4\). The argument includes an empty tail. Scaling the weights by \(h\) gives the homogeneous formula.

### Equality

For \(q<1/3\), the first comparison is strict. For \(q>1/3\), the two-heavy comparison is strict relative to the final coefficient. In the remaining case, equality would require all positive scores to equal \(\mu\). A heaviest weight \(a\ge q>\mu\) could then receive no arc, since its predecessor would have score at least \(a\). Thus \(1-a=\mu\), or \(q=2a-1\). But \(q\ge a^2\) forces \(a=1\), where \(R-q+2/9>0\), again contradicting equality. Finally, at \(q=1/3\), equality in the moment and score inequalities forces three equal positive weights and their directed cycle.

## Stronger type and partition bound

The old internal-energy term can now be replaced by

\[
I_*(h,Q)=\max\left\{
M_*(h,Q)+\frac{3(h^2-Q)^2}{4h},\quad
\frac49h^3+\frac{3(Q-h^2/3)^2}{4h}
\right\}.
\]

It dominates the earlier \(I\). With \(\rho=Q/h^2\), it has the useful piecewise form

\[
\frac{I_*}{h^3}=
\begin{cases}
\dfrac{M_*}{h^3}+\dfrac34(1-\rho)^2,&0<\rho\le1/3,\\
\dfrac34\rho^2-\dfrac12\rho+\dfrac{19}{36},&1/3\le\rho\le5/9,\\
\dfrac34\rho^2+\dfrac14,&5/9\le\rho\le1.
\end{cases}
\]

The [exact implementation](tail-moment-bound.py) replaces \(M\) and \(I\) in both branches of the existing type bound. Its score means, directed-flow bounds, and mixed corrections are retained exactly. The [partition refinement](adjacent-flow-obstacle.md) still applies: preserve the original core offset, then use the new zero-offset type bound on each block of each partition. Each resulting partition bound dominates its earlier counterpart.

No simultaneous attainment of the moment minimum, score Jensen bound, stability bound, or directed-flow inequalities is assumed. Taking their maximum gives a necessary energy bound even when their individual equality conditions conflict. The implementation omits zero-mass types. For \(h>0,Q=0\), which is not attained by a finite positive-mass distribution, it supplies the valid limiting moment value zero and internal-energy value \(3h^3/4\); \(h=Q=0\) has energy zero.

In the exact fixtures, 380 of the 863 partition bounds become strictly stronger. The preserved two-type obstruction from the previous continuation now has upper density

\[
\frac{201244825018301}{367534080000000},
\]

lower than its previous strongest bound by

\[
\frac{692278913089}{122511360000000}.
\]

This improves that already excluded point. It does not establish a universal adjacent-pair bound or produce a counterexample.

## Verification and resource

The [primary exact record](tail-moment-bound-result.json) checks 324 rational optimizer fixtures against the radical formula, 1,715 integer-weight moment fixtures, and 41,160 global rational supports. It also checks the energy inequality on 4,907 weighted tournaments: every orientation through five labels with the stated weight fixtures, and a fixed sample on six labels.

The enhanced bound is checked on all 476 earlier adjacent-pair fixtures, including every type's moment, internal energy, external energy, mixed energy, and total contribution. These cover 784 positive types, 353 pair-atom constraints, and 35,955 complete four-label-multiset checks. Every one of their 863 partitions is compared both with the previous bound and with actual energy. The earlier ten-label obstruction is additionally checked with its exact realizing template.

The first complete primary run used 0.585425 CPU seconds and 27,066,368 bytes of peak resident memory. The independent checker imports no primary routines and verifies the algebraic identities and separate moment/tournament fixtures. Its proof, resource record, and replay command are in [the review](tail-moment-review.md). These are exact arithmetic and analytic results; no numerical optimization, native solver, or new dependency was needed.

From the repository root:

```sh
uv run --no-project research/weighted-template-counterexample/work/tail-moment-bound.py --output <fresh-result-json>
uv run --no-project research/weighted-template-counterexample/work/tail-moment-review.py
```

The source and direct dependencies are hashed in the primary result. Earlier energy and partition files are unchanged, preserving the distinction between the successive relaxations.
