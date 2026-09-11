# Private-repair core frontier

## Result

For the adjacent-missing-pair families \(001/101\) and \(010/101\), the only repair cover that can still support a counterexample is the private \(bc\) cover. With the entire weighted tail fixed, its core optimization reduces exactly to a scalar problem:

* For \(010/101\), a completed square leaves a cubic with strictly negative second derivative on the core interval. A violating interior optimum, if one exists, is uniquely determined by a quadratic equation.
* For \(001/101\), optimizing one core weight leaves a rational function whose interior stationary points satisfy an explicit quartic equation.

These are exact reductions over arbitrary nonnegative real core weights and arbitrary finite weighted tails. They do not bound either complete family by \(5/9\).

A legal six-label fixture demonstrates a concrete obstruction to a stronger boundary argument. With fixed tail and fixed core mass, it is the unique global optimum even after reoptimizing the repair, and every core-boundary point has smaller density. Its actual density is below \(5/9\). Reversing the core arc nevertheless improves it, so this obstruction concerns weight transfer with the repeated-edge directions fixed.

The [earlier two-type reduction](adjacent-two-type.md) supplies the legal saturation and repair formula. The [marked theorem](marked-tournament.md) does not enter the proofs below. The completed argument and exact artifacts are independently reviewed in [the review](private-repair-frontier-review.md).

## Convention and exact cover

Use core weights \(x,y,z>0\) on \(a,b,c\), missing pairs \(ab,ac\), and arc \(b\to c\). Delete zero-weight labels before considering a counterexample; a zero core weight leaves at most one missing pair and is already excluded. Let \(s=x+y+z\).

The positive tail types are \(\sigma\) and \(101\), where \(\sigma=001\) or \(010\). Put

\[
u=h_\sigma,\qquad v=h_{101},\qquad t=u+v,
\qquad Q_0=\sum_{i\in\sigma}w_i^2,\qquad
Q_1=\sum_{i\in101}w_i^2,
\qquad W=\sum_{\substack{i\in101,\ j\in\sigma\\i\to j}}w_iw_j.
\]

Fix all these tail weights and arcs. Let \(F_{\rm tail}\) be the exact saturated numerator on the tail alone. A numerator \(F\) has density \(F/(s+t)^3\).

The four legal covers delete either \(abc\), or every type-\(101\) face based on \(ab\), \(ac\), or \(bc\). Their numerators are the common eligible numerator minus respectively

\[
6xyz,\qquad 6xyv,\qquad6xzv,\qquad6yzv.
\]

Their maximum is the optimally repaired numerator. Each cover is legal for every nonnegative core split, even where its deletion cost is not minimal.

The \(ab\) and \(ac\) covers admit safe additions \(a\to b\) and \(a\to c\), respectively, because the deleted faces contain all blockers. They are bounded by the matching theorem. For the shared cover, the \(001/101\) family admits \(b\to a\), while the \(010/101\) family admits the established affine transfer between \(a,c\). Thus a strict improvement in either family exists for a fixed tail if and only if the maximum of the private-\(bc\) numerator exceeds \(5(s+t)^3/9\).

Every such improvement requires the strict private-\(bc\) region

\[
x>\max(y,z),\qquad v<x<2v.
\]

The earlier screens additionally require \(y<2u\) for \(010/101\), and the negative swap bracket and \(y<2z\) for \(001/101\). These are necessary conditions, not assumptions needed for the polynomial identities.

Define the common constant

\[
C=v s^2+Q_0s+2Ws.
\]

## The \(010/101\) frontier

Put

\[
L=2us-Q_0+Q_1+2uv-4W,\qquad
A=L+\frac12(s-t)^2,\qquad N=s+t.
\]

After writing \(x=s-y-z\), the exact private numerator is

\[
\frac{F_{bc}-F_{\rm tail}}3
=C+g(y,z),
\]

where

\[
g(y,z)=Ly-ty^2+yz\{2(s-t)-y-2z\}.
\]

Complete the square in \(z\):

\[
\boxed{\quad
g(y,z)=
Ay-\frac N2y^2+\frac18y^3
-2y\left(z-\frac{2(s-t)-y}{4}\right)^2.
\quad}
\]

For a specified \(y>0\), the exact maximizing \(z\) is

\[
z_{\rm opt}(y)=
\operatorname{clip}_{[0,s-y]}
\left(\frac{2(s-t)-y}{4}\right).
\]

For \(y=0\), every \(z\) gives \(g=0\). This is an exact scalar optimization on \(0\le y\le s\).

The direct comparison with the \(z=0\) boundary is

\[
F_{bc}(x,y,z)-F_{bc}(x+z,y,0)
=3yz(2x+y-2t).
\]

Consequently the whole private branch is excluded at every point with \(2x+y\le2t\), in particular whenever \(s\le t\).

An interior maximizer has

\[
z=\frac{2(s-t)-y}{4},\qquad
x=\frac{s+t}{2}-\frac{3y}{4},
\]

and hence \(s>t\). The reduced cubic has derivative and second derivative

\[
h'(y)=A-Ny+\frac38y^2,\qquad
h''(y)=-N+\frac34y<0
\quad(0\le y\le s).
\]

There is therefore at most one interior candidate:

\[
y=\frac43\left(N-\sqrt{N^2-\frac32A}\right),
\]

when this expression is real and gives positive \(x,y,z\) in the required branch. A violating global core maximum must occur there, because every core boundary has at most one missing pair. The other quadratic root cannot lie in the core interval.

This reduces the core part of a prospective counterexample to explicit arithmetic on the actual fixed tail. It does not assert that arbitrary choices of \(u,v,Q_0,Q_1,W,F_{\rm tail}\) are jointly realizable.

## The \(001/101\) frontier

Put

\[
A_0=2us-Q_0-2W,\qquad B=Q_1-2W.
\]

The exact private numerator is

\[
\frac{F_{bc}-F_{\rm tail}}3
=C+A_0z+By-uz^2-vy^2
+2(s-v)yz-y^2z-2yz^2.
\]

Define

\[
\ell(z)=B+2z(s-v-z).
\]

For fixed \(z\), the terms depending on \(y\) are

\[
\ell(z)y-(v+z)y^2.
\]

Thus the exact optimizer is

\[
y_{\rm opt}(z)=
\operatorname{clip}_{[0,s-z]}
\left(\frac{\ell(z)}{2(v+z)}\right).
\]

In the only region relevant to a counterexample, \(s>v>0\). Since \(B\le Q_1\le v^2<2vs\),

\[
\ell(z)-2(v+z)(s-z)=B-2vs<0.
\]

The upper clip is therefore never active. The complete scalar frontier is

\[
\boxed{\quad
\max_{x+y+z=s}F_{bc}
=
F_{\rm tail}+3C+
3\max_{0\le z\le s}
\left\{A_0z-uz^2+
\frac{\ell(z)_+^2}{4(v+z)}\right\}.
\quad}
\]

If \(B+(s-v)^2/2\le0\), then \(\ell(z)\le0\) everywhere. Every maximizing split has \(y=0\), which excludes this region immediately.

At an interior candidate with \(\ell(z)>0\), the derivative vanishes exactly when

\[
\boxed{\quad
P(z)=4(v+z)^2(A_0-2uz)
+2(v+z)\ell(z)\ell'(z)-\ell(z)^2=0.
\quad}
\]

This is a quartic polynomial; \(y=\ell(z)/(2(v+z))\) and \(x=s-y-z\) then reconstruct the core. To compute the exact scalar maximum, check the interval endpoints, roots of \(\ell\), at most four interior quartic roots in \(\ell>0\), and the quadratic stationary point \(z=A_0/(2u)\) if it lies in an \(\ell\le0\) interval. The latter has \(y=0\) and cannot violate the density bound. Every surviving counterexample candidate must still satisfy all branch and completion conditions and must arise from one actual weighted tail. No universal quartic sign or tail-energy bound is claimed.

## Orientation comparison

There is a useful operation beyond core weight transfer. Reverse \(b\to c\), resaturate, and exchange the names \(b,c\) to restore the canonical core direction.

For an arbitrary set of tail types, let \(m=\min(xy,xz,yz)\). The exact change between the two optimally repaired saturations is

\[
\begin{aligned}
F_*^{\rm reversed}-F_*
={}&3yz(z-y)
+6yz(h_{010}+h_{110}-h_{001}-h_{101})\\
&+6\min(xyz,mh_{101})-6\min(xyz,mh_{110}).
\end{aligned}
\]

Only the repeated core edge and the distinct \(bc\)-tail faces change before repair. Tail bits \(10\) at \(b,c\) gain a face, while bits \(01\) lose one. After relabeling, the new repair-causing type is the old \(110\), which explains the last term. The following two private-cover identities are its specializations.

In the private-\(bc\) branch of \(010/101\), the repeated-edge change is \(3yz(z-y)\). Each type-\(010\) label gains the newly eligible \(bc\)-face, adding \(6yzu\). The type-\(101\) faces were deleted before reversal and are ineligible afterward. Every other face is unchanged. Thus

\[
F_{\rm reversed}-F_{bc}=3yz(z-y+2u).
\]

This is strictly positive in the surviving region \(y<2u\). The new type pair is \(001/110\), with no repair required. Therefore every hypothetical counterexample in \(010/101\) reduces to one in \(001/110\); this comparison does not by itself exclude that target family.

For \(001/101\), the old type-\(001\) \(bc\)-faces instead disappear, so

\[
F_{\rm reversed}-F_{bc}=3yz(z-y-2u).
\]

The new pair is \(010/110\), already excluded by safe completion. Hence \(z\ge y+2u\) excludes this region, and a surviving \(001/101\) counterexample must have \(z<y+2u\).

These identities concern the specified private cover and exact resaturation. They do not assume that reversal is generally density-monotone.

## A strict interior obstruction

Take six labels with weights

\[
(a,b,c;U;V_1,V_2)=(17,4,1;4;7,7).
\]

Let \(U\) have type \(010\), each \(V_i\) have type \(101\), and orient

\[
V_1\to V_2,\qquad V_1\to U,\qquad V_2\to U.
\]

The core arc is \(b\to c\), and only \(ab,ac\) are missing. Saturate and delete \(bcV_1,bcV_2\). This is the unique cheapest repair. Here

\[
s=22,\quad t=18,\quad
u=4,\quad v=14,\quad Q_0=16,\quad Q_1=98,\quad W=56.
\]

All the strict earlier conditions hold:

\[
x>\max(y,z),\qquad v<x<2v,\qquad y<2u.
\]

The exact numerator and density are

\[
F=31893,\qquad N=40,\qquad
\frac F{N^3}=\frac{31893}{64000}<\frac59.
\]

The complete edge list is retained in the exact result. Direct verification checks every four-label multiset.

### All four covers

With this tail fixed and \(x+y+z=22\), write

\[
\frac{F_*}{3}=10327+
\max(g_{bc},g_{abc},g_{ab},g_{ac}),
\]

where

\[
\begin{aligned}
g_{bc}&=146y-18y^2+yz(8-y-2z),\\
g_{abc}&=146y-18y^2+yz(y-8),\\
g_{ab}&=-470y+10y^2+yz(64-y-2z),\\
g_{ac}&=146y-18y^2+
z(64y-y^2-616)+2(14-y)z^2.
\end{aligned}
\]

The domain is \(y,z\ge0\), \(y+z\le22\). These formulas retain the possibility that the cheapest repair changes as weights move.

Every optimally repaired core-boundary value is at most \(10327+5329/18\) after division by three:

* At \(z=0\), the variable part is \(146y-18y^2\le5329/18\), with equality at \(y=73/18\).
* At \(y=0\), it is zero.
* At \(x=0\), it is \(-30y+12y^2-y^3\le256<5329/18\), using \(12y^2-y^3\le256\) for \(y\ge0\).

For \(g_{bc}\) and \(0\le y\le8\), the maximizing \(z\) is \(2-y/4\). The resulting cubic is

\[
154y-20y^2+\frac18y^3,
\]

whose derivative factors as

\[
\frac38(y-4)\left(y-\frac{308}{3}\right).
\]

It has unique maximum \(304\) at \(y=4,z=1\). For \(y\ge8\), \(g_{bc}\) decreases in \(z\), and its boundary maximum is at most \(16\).

The shared-cover polynomial is affine in \(z\), so its maximum occurs on a core boundary. For \(g_{ac}\), convexity in \(z\) gives the same conclusion when \(y\le14\). If \(y\ge14\), its derivative at the upper endpoint is

\[
3y^2-80y+616>0,
\]

because the discriminant is \(-992\); concavity in \(z\) then makes the derivative positive throughout the interval. Its maximum is again on the boundary.

Finally, for \(g_{ab}\) and \(y\le8\), the maximizing \(z\) is \(16-y/4\). The resulting cubic

\[
42y-6y^2+\frac18y^3
\]

has derivative \(\frac38(y-4)(y-28)\) and maximum \(80\). For \(y\ge8\), its unconstrained vertex lies beyond \(z=22-y\), so its constrained maximum is on the \(x=0\) boundary.

It follows that the original split \((17,4,1)\) is the unique global maximum with the fixed tail and core mass, even after reoptimizing every repair. The best core-boundary numerator is exactly

\[
3\left(10327+\frac{5329}{18}\right)
=\frac{191215}{6},
\]

which is smaller than \(31893\) by \(143/6\).

This disproves a blanket assertion that core weights can always be moved to a boundary without decreasing the optimized density while all tail weights and all pair orientations stay fixed. It does not obstruct a change of orientation, a change to the tail, or an argument that compares directly with \(5/9\).

Indeed, the reversal above increases this fixture's numerator by

\[
3\cdot4\cdot1\,(1-4+8)=60
\]

and gives a legal \(001/110\) template of numerator \(31953\), still below \(5/9\).

## Verification and limit

The [exact checker](private-repair-frontier-check.py) verifies the two general core identities, their scalar reductions, the four fixture-cover polynomials, the displayed derivative factors, and complete template legality. The [record](private-repair-frontier-result.json) retains complete integer fixtures, source and dependency hashes, exact counts, and resources. The real-weight optimization and the unique global maximum follow from the analytic comparisons above; finite fixtures check the implementation.

The primary run passed twenty polynomial identities and 224 general reversal identities. It checked 727 complete templates and 68,264 four-label multisets, including all 276 nonnegative integer core splits of total 22 for the smaller fixture, of which 66 lie on a core boundary. The source retains both original and reversed versions of the small and large fixtures. The primary run used 0.064364 CPU seconds and 24.375 MiB peak RSS before JSON export.

An earlier, larger realizable stationary fixture is retained as a secondary verification object, with core weights \((143,76,61)\), one type-\(010\) weight \(40\), and type-\(101\) weights \((20,14,6,11,9,10,10)\). The smaller fixture was selected because its full optimal-repair comparison is short. One preliminary helper failed to import a local module before checking any fixture; the corrected helper passed. During the \(001/101\) derivation, a provisional stationary tuple was discarded before verification because it mixed an optimally changing repair with a fixed cover. No positive claim rests on that tuple.

The successful preliminary helper used 0.004471 CPU seconds and 21,889,024 bytes of peak RSS. Together with the primary run, the recorded successful computations used 0.068835 CPU seconds. No process CPU measurement was retained for the failed import startup, so this total does not include that startup. The final independent replay is recorded separately in the review. No stochastic search, native solver, or new dependency was used; the bounded exact work remains within the 20-second, 250-MiB allocation.

The arbitrary-support \(001/101\) bound remains open here. The \(010/101\) family has an exact dominance reduction to \(001/110\), but no unconditional exclusion of the latter follows from this note. The scalar frontiers keep the actual tail and its score energy intact; independent moment or flow parameters are not promoted to realizable tails.

Reproduce the primary checker from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project research/weighted-template-counterexample/work/private-repair-frontier-check.py
```
