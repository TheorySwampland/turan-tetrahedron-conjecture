# Private-cover extension

## Result

Two exact reductions sharpen the remaining adjacent-pair problem:

* The pair \(100/101\) is excluded whenever \(x\ge z\), by a transformation to the completely excluded pair \(001/101\).
* For \(101/111\), the private-\(bc\) cover satisfies a strict quantitative bound whenever \(x\ge z\). Consequently every optimal private-\(bc\) branch is excluded, and part of the private-\(ab\) branch transfers to it.

Neither complete pair is excluded here. The first calculation proposed for \(101/111\) omitted a cross-flow term and was false; the proof below uses a different actual induced tournament and includes that flow exactly.

## Convention

Delete zero-weight labels first. If any core weight is zero, the positive support has at most one missing pair and the [matching theorem](matching-theorem.md) gives density at most \(5/9\). Except when explicitly discussing a boundary, let the core \(a,b,c\) have positive weights \(x,y,z\), missing pairs \(ab,ac\), and arc \(b\to c\). A type bit is one when the core vertex points to the tail label.

Let \(F\) denote the homogeneous degree-three numerator, so the density is \(F/N^3\), where \(N\) is total weight. For a fixed orientation, the largest legal numerator is

\[
F_*=F_B-6\min\{xyz,xyv,xzv,yzv\},
\qquad v=h_{101}.
\]

The four entries give the shared-\(abc\), private-\(ab\), private-\(ac\), and private-\(bc\) covers. Each cover is legal even when it is not optimal. A general legal template with this repeated-edge orientation has numerator at most \(F_*\); this is the exact [adjacent-pair repair formula](missing-pair.md). The notation \(F_{bc}\) below means the specific private-\(bc\) cover.

For an actual weighted tournament of total mass \(r\), write

\[
S=\sum_i w_i^3+3\sum_i w_i d_i^2,
\qquad F_T=r^3-S.
\]

We use the proved ordinary tournament bound \(F_T\le5r^3/9\), including its zero-mass extension. Tail labels and their orientations are never replaced by independently chosen moments in the positive theorem.

## A transfer from \(100/101\)

Let \(U\) be type \(100\), of mass \(u\), and \(V\) type \(101\), of mass \(v\). Keep the actual tail weights and every tail arc. Change every \(U\)-label to type \(001\), and exchange the core weights \(x,z\). Exact edge counting gives

\[
F^*_{001/101}(z,y,x)-F^*_{100/101}(x,y,z)
=3y^2(x-z).
\]

The repair penalties agree because they are symmetric in \(x,z\). The [full \(001/101\) theorem](private-tail-bound.md) therefore excludes \(100/101\) whenever \(x\ge z\). For positive core weights the target has density strictly below \(5/9\), including the tie \(x=z\).

Here are precise necessary conditions for a counterexample in this pair. The shared cover admits \(b\to a\), and the private-\(ac\) cover admits \(c\to a\), with strictly positive gains. If \(v=0\), the private-\(ac\) cover is optimal and this already applies. For \(v>0\), a private-\(bc\) optimum has \(x\ge z\), already excluded by the transfer. Thus any counterexample must have a uniquely cheapest private-\(ab\) cover:

\[
z>\max(x,y,v).
\]

Adding \(a\to b\) and deleting its remaining blockers gives gain \(3xy(x-2u)\). Adding \(c\to a\) and deleting its remaining blockers gives \(3xz(z-2v)\). Either resulting orientation has one missing pair. Hence a counterexample also requires

\[
x<2u,\qquad z<2v.
\]

There is a second transfer, with the core weights unchanged. Put

\[
Q_U=\sum_{i\in U}w_i^2,\qquad
W=\sum_{\substack{i\in V,\ j\in U\\i\to j}}w_iw_j,
\qquad
J=u(x+z+2y)-Q_U-2W.
\]

Then

\[
F^*_{001/101}(x,y,z)-F^*_{100/101}(x,y,z)
=3(z-x)J.
\]

Since the remaining region has \(z>x\), a counterexample must satisfy \(J<0\). The elementary bounds \(Q_U\le u^2\), \(W\le uv\) imply the weaker necessary condition

\[
x+z+2y<u+2v.
\]

Finally reverse the core arc and exchange the names \(b,c\). The target pair is \(100/110\), covered by the [safe-completion theorem](adjacent-two-type.md). In the private-\(ab\) branch the gain is

\[
3y\bigl[z(z-y-2v)+2xv\bigr].
\]

Thus the bracket must be negative in any counterexample. All these statements concern actual tail data, and include ties by nondecreasing transfer to an excluded family.

## The private-\(bc\) theorem for \(101/111\)

Now let \(U\) be type \(111\), of mass \(u\), and \(V\) type \(101\), of mass \(v\), and put \(t=u+v\). Let \(T_b\) be the actual tournament induced by \(b\) and all tail labels. Its mass is \(y+t\), and the outgoing score of \(b\) is \(u\). Direct counting gives

\[
F_{bc}=F(T_b)+3K,
\qquad
K=y^2z+2xyz+t(x+z)^2+2txy.
\]

In particular, all cycles \(b\to U\to V\to b\) are already inside \(T_b\).

**Proposition.** If \(x\ge z\ge0\), \(y,t\ge0\), and \(s=x+z>0\), then

\[
F_{bc}\le \frac59N^3-\frac{13}{45}s^3<\frac59N^3.
\]

**Proof.** Put \(p=x/s\in[1/2,1]\), \(\beta=y/s\), and \(\alpha=t/s\). The ordinary tournament bound implies

\[
\frac{5N^3-9F_{bc}}{s^3}
\ge15\alpha^2+L\alpha+C,
\]

where

\[
L=6\beta(5-9p)-12,\qquad
C=(27p-12)\beta^2+(15-54p+54p^2)\beta+5.
\]

The exact discriminant remainder is

\[
60C-L^2
=156+108(30p^2-42p+15)\beta
+324(-9p^2+15p-5)\beta^2.
\]

The first factor is \(30(p-7/10)^2+3/10>0\). The second is concave in \(p\), with endpoint values \(1/4\) and \(1\), and so is at least \(1/4\) on the interval. Completing the square gives

\[
15\alpha^2+L\alpha+C
=15\left(\alpha+\frac{L}{30}\right)^2
+\frac{60C-L^2}{60}
\ge\frac{13}{5}.
\]

This proves the assertion. If \(s=0\), the remaining object is \(T_b\), and the ordinary tournament bound applies directly. The argument allows zero tail mass and either tail type to be absent. \(\square\)

If \(v>0\) and the private-\(bc\) cost is no larger than either other private cost, then \(x\ge\max(y,z)\), so the proposition excludes it, including repair ties. If \(v=0\), only type \(111\) remains and the [sole-type theorem](adjacent-one-type.md) applies.

## Residual region for \(101/111\)

The shared cover is also excluded: at fixed \(x+z\), its numerator is affine in \(x\). The \(a,c\) incidence is identical on the tail, and deleting \(abc\) removes the only nonlinear core term not absorbed into \(3t(x+z)^2\). An endpoint has zero core weight and at most one missing pair.

Because \(a,c\) have identical tail incidence, exchanging their weights gives the exact identity

\[
F_*(z,y,x)-F_*(x,y,z)=3y(y-2u)(x-z).
\]

In a uniquely optimal private-\(ab\) branch, \(z>\max(x,y,v)\). If \(y\le2u\), the exchange is nondecreasing and its target has optimal private-\(bc\), already excluded. Also \(x\ge2u\) allows completion \(a\to b\) with gain \(3xy(x-2u)\). Thus any surviving private-\(ab\) counterexample must satisfy

\[
x<2u<y<z,\qquad z>v.
\]

The other remaining possibility is a uniquely optimal private-\(ac\) branch. Completions \(a\to c\) or \(c\to a\), deleting the remaining type-\(111\) blockers, exclude it whenever \(x\ge2u\) or \(z\ge2u\). Necessary conditions in that branch are

\[
y>\max(x,z,v),\qquad \max(x,z)<2u.
\]

For completeness, a tie between private-\(ab\) and private-\(ac\) that is not already covered above has \(y=z>\max(x,v)\). If \(y\le2u\), exchanging \(x,z\) is nondecreasing and produces an optimal private-\(bc\) cover. If \(y\ge2u\), the private-\(ac\) completion \(c\to a\) is nondecreasing. Thus such a tie is excluded, which justifies the uniqueness in the two residual statements.

No bound on these two residual regions is proved here.

For further exact optimization, the already proved \(T_b\) identity gives, at fixed \(s=x+z\),

\[
K=y^2s+ts^2+xy(2s+2t-y)-2yx^2.
\]

For \(y>0\) this is a concave quadratic, with stationary point \(x=s/2+t/2-y/4\), clipped to the permitted interval. This is an identity for the private-\(bc\) cover, not an assertion that its stationary point is compatible with every optimal repair branch.

## An actual-tail limitation of moment stability

For \(100/101\), take core weights \((1,3,11)\), singleton type weights \((u,v)=(1,10)\), and orient \(V\to U\). Its unique optimum is private-\(ab\). It satisfies all necessary conditions displayed above, including \(J=-3\), but its actual density is only

\[
\frac{8784}{26^3}=\frac{1098}{2197}<\frac59.
\]

Let \(T_c\) be the actual tournament on \(c,U,V\). It is the directed cycle \(c\to V\to U\to c\), of mass \(r=22\), tail second moment \(q=101\), and energy \(S_c=6025\). The exact extension is

\[
F_{100/101}=r^3-S_c+3K_{100},
\qquad
K_{100}=y^2z+2xyz+tx^2+2txz+2uxy+2vyz+qy.
\]

For this fixture \(K_{100}=1387\). Substituting only the proved optimal-coefficient [moment stability bound](tournament-moment-frontier.md) gives

\[
S_c\ge\frac49r^3+\frac5{4r}\left(z^2+q-\frac{r^2}{3}\right)^2
=\frac{326143}{66}.
\]

The resulting numerator upper bound is \(651251/66\), and its ninefold deficit is

\[
5\cdot26^3-9\frac{651251}{66}=-\frac{20393}{22}<0.
\]

Thus the pure moment substitution does not close this actual configuration, even with its actual \(q\) retained. This is not a counterexample and does not defeat a stronger combined relaxation.

Indeed conditional score energy already rejects it. Cauchy and weighted Jensen give, for an actual \(T_c\) with \(t>0\),

\[
S_c\ge z^3+\frac{q^2}{t}+3zv^2+
\frac3t\left(zu+\frac{t^2-q}{2}\right)^2.
\]

At this fixture the lower bound is \(62465/11\), yielding numerator upper bound \(100434/11\) and density upper bound \(50217/96668<5/9\). Both original and transformed actual templates passed the full multiset receiver.

## Discarded source formula

The first \(101/111\) attempt used \(T_a\), the actual tournament on \(a\) and the tail, but incorrectly wrote

\[
F_{bc}=F(T_a)+3K_0,\qquad
K_0=y^2z+2xyz+tz^2+uy^2+2tx(y+z)+Q_Vy.
\]

The correct identity has the additional term \(6yA_{111,101}\), where \(A_{111,101}\) is the weighted flow from \(U\) to \(V\). Each such arc produces a retained cycle \(b\to U\to V\to b\), absent from \(T_a\).

The actual fixture \((x,y,z;u,v)=(2,1,1;1,1)\), with \(U\to V\), has legal private-\(bc\) numerator \(108\), total mass \(6\), and density \(1/2\). The incorrect source argument claimed the smaller numerator upper bound \(931/9\). This is an exact refutation of that intermediate bound. The corrected proof above switches to \(T_b\); it does not assume this flow vanishes.

## Verification and resource

The [exact checker](private-extension-check.py) and [result](private-extension-result.json) establish ten polynomial identities, check 2,627 actual template objects against 304,955 four-label multisets, and verify 300 instances of the private-\(bc\) quantitative bound. The fixtures use zero through three tail labels, all assignments to each selected pair, all tail orientations, and seven core profiles. The finite fixtures check implementation; the arbitrary-support conclusions follow from the proofs above.

The primary run used \(0.258867\) process CPU seconds and \(23,216,128\) peak RSS bytes. Three earlier exact helpers used \(0.000276\), \(0.000495\), and \(0.000754\) process CPU seconds; their peak RSS values are retained in the result. There were no failed process runs, stochastic searches, native solvers, or unmeasured numeric attempts. The failed analytic source formula is retained separately above.

The transfer and corrected theorem received independent analytic audits by the cover reviewer and its independent child. Final artifact review and replay are recorded in [the review](private-extension-review.md). The result records exact source and dependency hashes. A final review resource entry is added there after replay, without changing the primary timing.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/private-extension-check.py /private/tmp/private-extension-replay.json
```
