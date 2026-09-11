# Tournament variance and a marked vertex

## Result

Consider a finite complete tournament with nonnegative real vertex weights \(w_i\). Write

\[
h=\sum_iw_i,\qquad Q=\sum_iw_i^2,\qquad R=\sum_iw_i^3,
\qquad d_i=\sum_{i\to j}w_j,
\]

and define

\[
E=\sum_iw_id_i^2,\qquad S=R+3E.
\]

When \(h>0\), the weighted mean score and its unnormalized variance are

\[
\mu=\frac{h^2-Q}{2h},\qquad
V=\sum_iw_i(d_i-\mu)^2=E-\frac{(h^2-Q)^2}{4h}.
\]

The following joint inequality holds:

\[
\boxed{
S\ge\frac{4h^3}{9}
+\frac{3(Q-h^2/3)^2}{4h}
+\frac{15}{8}V.
}
\]

For positive total weight, equality holds exactly when the positive support is a directed three-cycle with three equal weights. Arbitrary zero-weight vertices may be present. When \(h=0\), all quantities are zero and the inequality is interpreted directly, without dividing by \(h\).

For a marked vertex, let \(s\) be its weight, \(d\) its outgoing score, and \(u=h-s-d\) the total weight of its incoming neighbors. If \(u\ge s\) and \(\delta=s-d>0\), then

\[
\boxed{
S\ge\frac{4h^3}{9}+\frac{15}{16}\delta^3.
}
\]

The coefficient \(15/8\) in the joint bound and \(15/16\) in this marked branch are sufficient bounds; their optimality is not claimed. Together with the complementary shift argument below, the branch proves the optimal full marked inequality

\[
\boxed{
S\ge\frac{4h^3}{9}+\frac59(s-d)_+^3.
}
\]

This is a theorem about complete tournaments. Its application to a restricted weighted-template family requires that family's separate density reduction. It does not settle the unrestricted counterexample task.

## Joint inequality

Normalize \(h=1\) and write \(q=Q\), \(r=R\). Homogeneity will restore the general case. Since exactly one arc is present on every pair,

\[
\sum_iw_id_i=\frac{1-q}{2}=\mu.
\]

Put

\[
C=r-q+\frac29,\qquad \Delta=q-\frac13.
\]

Direct expansion gives the exact identity

\[
S-\frac49=C+\frac34\Delta^2+3V.
\]

It is enough to prove \(C+9V/8\ge0\). The following cases cover all weight lists.

### Small second moment

If \(q\le1/3\), weighted Cauchy gives \(r\ge q^2\), hence

\[
C\ge q^2-q+\frac29
=\left(q-\frac13\right)\left(q-\frac23\right)\ge0.
\]

Thus this case gives the stronger coefficient \(3\) on \(V\) while retaining the \(3\Delta^2/4\) term.

### At most one heavy weight

Assume \(q>1/3\), and that at most one weight exceeds \(1/3\). Then \(C\ge0\). Here is the elementary moment proof, also used in the earlier [tournament argument](structure.md).

Let \(f(t)=t^2-t^3\). If all weights are at most \(1/3\), then \(f(t)\le2t/9\), so \(q-r\le2/9\). Otherwise let \(a>1/3\) be the unique heavy weight. The remaining weights lie in \([0,1/3]\), where \(f\) is convex. Repeatedly moving mass between two nonendpoint entries shows that their maximum total \(f\)-value is attained by a list with at most one entry strictly between \(0\) and \(1/3\).

For \(1/3<a\le2/3\), the resulting list is \((a,1/3,2/3-a)\), up to zero entries, and

\[
f(a)+f(1/3)+f(2/3-a)=\frac29.
\]

For \(a\ge2/3\), the remaining weight concentrates in one entry, giving

\[
q-r\le f(a)+f(1-a)=a(1-a)\le\frac29.
\]

Again \(C\ge0\), so coefficient \(3\) on \(V\) is available in this case.

### Two heavy weights

Let the two weights greater than \(1/3\) be

\[
a=\frac13+x,\qquad b=\frac13+y,
\qquad z=x+y\in(0,1/3],
\]

where the names are chosen so that \(a\to b\); no numerical ordering of \(a,b\) is required. The remaining total weight is \(c=1/3-z\). Set

\[
\eta_2=c^2-\sum_{\mathrm{tail}}w_i^2,\qquad
\eta_3=c^3-\sum_{\mathrm{tail}}w_i^3.
\]

Both are nonnegative. If \(e_3\) is the sum of products of three distinct tail weights, then

\[
\frac32c\eta_2-\eta_3=3e_3\ge0.
\]

In particular, \(\eta_3\le\eta_2\), since \(c\le1/3\). Merging the tail in the cubic expression gives

\[
C=-3xyz+\eta_2-\eta_3
\ge-3xyz
\ge-\frac34z^3
\ge-\frac14z^2.
\]

For the second moment,

\[
\Delta
\le a^2+b^2+c^2-\frac13
=2(x^2+xy+y^2)
\le2z^2.
\]

The vertex of weight \(b\) loses to \(a\), so \(d_b\le c\). Also

\[
\mu-c=z-\frac\Delta2\ge z-z^2\ge\frac23z>0.
\]

Conditional Jensen, grouping the weight \(b\) against every other vertex, therefore gives

\[
V\ge\frac{b}{1-b}(d_b-\mu)^2
\ge\frac{b}{1-b}(\mu-c)^2
>\frac29z^2.
\]

The last inequality is strict because \(b>1/3\). Thus

\[
C+\frac98V
\ge-\frac14z^2+\frac98V>0.
\]

This establishes the joint inequality, strictly in the two-heavy case. Neither this argument nor its bound on \(\Delta\) requires \(\Delta>0\). Empty tails are included.

### Equality and scaling

In the small-second-moment case, equality in the joint bound forces \(C=V=0\). The displayed factorization then forces \(q=1/3\), and equality in \(r\ge q^2\) forces all positive weights to be equal. There are exactly three such weights. Their scores must all equal \(1/3\), so the three positive vertices form a directed cycle.

In the case \(q>1/3\) with at most one heavy weight, equality would likewise require \(C=V=0\). There must be a heavy weight \(a>1/3\), since otherwise \(q\le1/3\). Here \(\mu<1/3\). No positive-weight vertex can point to \(a\), because its score would then be at least \(a>\mu\), contradicting \(V=0\). Thus \(a\) is a source on positive support and \(1-a=\mu\), giving \(q=2a-1\). Since \(q\ge a^2\), this forces \(a=1\). But a singleton has \(C=2/9\), a contradiction. The two-heavy case was already strict.

Replacing \(w_i\) by \(w_i/h\) scales \(S\) and \(V\) by \(h^{-3}\), and \(q-1/3\) becomes \((Q-h^2/3)/h^2\). This gives the stated homogeneous bound and equality classification.

## Incoming mass at least the marked weight

Return to arbitrary \(h>0\). Suppose \(\delta=s-d>0\) and \(u\ge s\). In particular \(u,s>0\). Every incoming neighbor of the marked vertex has outgoing score at least \(s\). Let \(m_I\) be their weighted mean score; then \(m_I\ge s>d\).

Dropping all other contributions to \(V\), then applying Jensen within the incoming group, gives

\[
V\ge s(d-\mu)^2+u(m_I-\mu)^2
\ge\frac{su}{s+u}(m_I-d)^2
\ge\frac{su}{s+u}\delta^2.
\]

The middle inequality follows by completing a square; it holds for every \(\mu\). In particular, no comparison between \(\mu\) and \(s\) is assumed. Since \(u\ge s\) and \(s\ge\delta\),

\[
V\ge\frac{s}{2}\delta^2\ge\frac12\delta^3.
\]

The joint theorem now yields

\[
S-\frac{4h^3}{9}\ge\frac{15}{8}V
\ge\frac{15}{16}\delta^3
>\frac59\delta^3.
\]

## Complementary shift and full marked bound

The following complementary argument was obtained independently by the missing-pair investigation and checked during this audit. Fix all unmarked weights and their internal arcs. Their incoming and outgoing totals relative to the marked vertex are \(u\) and \(d\). If \(e_i\) denotes a vertex's outgoing score within the unmarked tail, put

\[
B=\sum_{i\to\mathrm{mark}}w_ie_i\ge0,
\qquad C_{\mathrm{tail}}=R_{\mathrm{tail}}+3E_{\mathrm{tail}}.
\]

As the marked weight \(s\) varies while these data stay fixed,

\[
S(s)=s^3+3us^2+3(d^2+2B)s+C_{\mathrm{tail}}.
\]

Assume \(\delta=s-d>0\) and \(s\ge u\). At the reference weight \(s=d\), the ordinary tournament bound, which is also an immediate consequence of the joint theorem above, gives

\[
p_0=S(d)-\frac49(u+2d)^3\ge0.
\]

This includes a zero reference total, interpreted directly. Exact expansion gives

\[
\begin{aligned}
S(s)-\frac49(s+u+d)^3-\frac59\delta^3
={}&p_0+
\left[6B+\frac23(d+2u)(d-u)\right]\delta\\
&+\frac{d+5u}{3}\delta^2.
\end{aligned}
\]

If \(d\ge u\), every term on the right is nonnegative, and the quadratic term is positive unless \(d=u=0\). If \(d<u\), put \(\varepsilon=u-d>0\). The hypothesis \(s\ge u\) says \(\delta\ge\varepsilon\), so, after dropping \(6B\delta\), the last two terms are at least

\[
\frac\delta3
\left[(d+5u)\delta-2(d+2u)\varepsilon\right]
\ge\frac{\delta\varepsilon^2}{3}>0.
\]

Thus this branch proves the marked bound, strictly when \(\delta>0\) except for a marked singleton. Together with the incoming-mass branch it covers every \(\delta>0\). If \(s-d\le0\), the ordinary tournament bound suffices.

For positive total weight, equality in the full marked bound is precisely a balanced positive directed three-cycle, with any marked vertex including a zero-weight mark, or a singleton whose sole positive vertex is marked. In the cycle case a positive mark has \(s=d=h/3\); a zero mark has \((s-d)_+=0\). An unmarked positive singleton does not give equality. The all-zero tournament also gives equality. A marked singleton has \(S=h^3\) and \((s-d)_+=h\), proving that the coefficient \(5/9\) is optimal.

## Exact check and review

The [checker](marked-variance.py) and [result](marked-variance.json) verify eight identities by rational polynomial expansion, including the two-group square completion and the full marked shift. They also check the joint and marked inequalities on 4,395 deterministic finite tournament fixtures, including zero padding. These supply 3,098 tests of the incoming branch and 21,619 marked-vertex tests. The joint equality check finds only the two orientations of a balanced positive three-cycle among these fixtures. The program's `joint_lower(h, q, variance)` evaluates the homogeneous bound with `Fraction` arithmetic; its arguments are summary data, and the caller remains responsible for their tournament feasibility.

These bounded checks are implementation checks, not the proof for arbitrary real weights or arbitrary support. The preceding analytic proof supplies that scope. The variance lemma and incoming-group argument were independently checked by the root investigator and the missing-pair investigator; the analytic review child separately checked the variance argument and equality conditions.

The successful checker used 0.282433 process CPU seconds and 22,691,840 bytes maximum RSS on macOS, with a 20-second CPU limit. An initial launch failed before executing the checker because macOS rejected setting `RLIMIT_AS` to 250 MiB. The successful launch retained the CPU limit and measured memory directly; it remained within the allocated 250 MB. No stochastic optimization or native solver was run.

From the repository root, reproduce the successful check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python -c 'import resource, runpy; resource.setrlimit(resource.RLIMIT_CPU, (20, 20)); runpy.run_path("research/weighted-template-counterexample/work/marked-variance.py", run_name="__main__")'
```
