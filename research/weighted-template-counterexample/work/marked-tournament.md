# Optimal marked-tournament bound

## Result

Let a finite tournament have nonnegative real weights \(w_i\), total mass \(N\), cubic moment \(R=\sum_iw_i^3\), and outgoing scores

\[
d_i=\sum_{j:i\to j}w_j.
\]

Mark one vertex, write its weight as \(s\) and its outgoing score as \(d\), and put \(S=R+3\sum_iw_id_i^2\). Then

\[
\boxed{\quad
S\ge\frac49N^3+\frac59(s-d)_+^3.
\quad}
\]

The coefficient \(5/9\) is optimal. For \(N>0\), equality holds exactly in the following cases:

* After deleting zero-weight labels, the positive tournament is a balanced directed three-cycle. The marked label may be one of its three vertices or a zero-weight label with arbitrary incident arcs.
* The marked vertex is the unique positive-weight vertex.

If \(N=0\), every term vanishes. A zero-weight marked label on singleton positive support does not give equality.

This proves, and strengthens, the previously open marked target in [adjacent-two-type.md](adjacent-two-type.md#equivalent-marked-tournament-target). The [exact core conversion](marked-template-connection.md) consequently excludes the entire arbitrary-support \(000/111\) tail-type pair for exactly two adjacent missing pairs.

The proof uses the [ordinary weighted-tournament bound](structure.md), \(S\ge4N^3/9\), its equality classification, and the separately proved [global variance bound](marked-variance.md). The final two-case proof and all equality cases passed independent analytic review.

## Normalization and variance

The case \(N=0\) is immediate. Otherwise normalize \(N=1\). If \(s=0\) or \(d\ge s\), the result is the ordinary tournament theorem. Thus assume

\[
\delta=s-d>0.
\]

Remove zero-weight unmarked labels. Let \(u\) be the total mass of labels pointing toward the mark. Since every pair is oriented,

\[
s+u+d=1.
\]

Write

\[
q=\sum_iw_i^2,\qquad
\mu=\sum_iw_id_i=\frac{1-q}{2},\qquad
V=\sum_iw_i(d_i-\mu)^2.
\]

The global variance lemma gives

\[
S-\frac49\ge\frac{15}{8}V.
\]

Its independent proof uses the exact decomposition

\[
S-\frac49=
\left(R-q+\frac29\right)+3V+
\frac34\left(q-\frac13\right)^2.
\]

With at most one weight above \(1/3\), capped convexity gives \(R-q+2/9\ge0\). With two heavy weights and excess sum \(z\), the elementary tail-moment comparison gives \(R-q+2/9\ge-z^2/4\), while conditional variance at the losing heavy vertex gives \(V\ge2z^2/9\). Therefore \(R-q+2/9\ge-9V/8\), proving the displayed lemma. These comparisons include every second moment; no high-moment assumption is imposed.

## Incoming mass at least marked weight

Suppose \(u\ge s\). The incoming group is nonempty, and its weighted mean score \(m_I\) is at least \(s\), because each of its labels points toward the mark. Jensen within that group gives

\[
V\ge s(d-\mu)^2+u(m_I-\mu)^2.
\]

The exact two-group variance identity implies

\[
s(d-\mu)^2+u(m_I-\mu)^2
\ge\frac{su}{s+u}(m_I-d)^2.
\]

Since \(m_I\ge s>d\), \(u\ge s\), and \(s\ge\delta\),

\[
V\ge\frac{su}{s+u}\delta^2
\ge\frac{s}{2}\delta^2
\ge\frac12\delta^3.
\]

Consequently

\[
S-\frac49\ge\frac{15}{16}\delta^3
>\frac59\delta^3.
\]

This branch is strict whenever \(\delta>0\).

## Marked weight at least incoming mass

Suppose \(s\ge u\). Fix the entire weighted tail and vary only the marked weight. For a tail label let \(e_i\) be its outgoing score within the tail, and define

\[
J=\sum_{i\to{\rm mark}}w_i e_i\ge0.
\]

As a polynomial in a variable marked weight \(t\), the full energy is

\[
S(t)=t^3+3ut^2+3(d^2+2J)t+C_{\rm tail},
\]

where \(C_{\rm tail}\) is independent of \(t\).

At the reference weight \(t=d\), the ordinary tournament theorem gives

\[
p_0=S(d)-\frac49(u+2d)^3\ge0.
\]

If \(d=0\), delete the zero-weight reference label. The case of a completely zero reference tournament has both sides zero.

Substitute \(s=d+\delta\). Direct expansion gives the exact identity

\[
\begin{aligned}
&S(s)-\frac49(s+u+d)^3-\frac59\delta^3\\
&\quad=p_0+
\left\{6J+\frac23(d+2u)(d-u)\right\}\delta
+\frac{d+5u}{3}\delta^2.
\end{aligned}
\]

If \(d\ge u\), every displayed coefficient is nonnegative. For \(\delta>0\) the quadratic term is positive unless \(d=u=0\). That exceptional case is the marked singleton and gives equality.

If \(d<u\), put \(\varepsilon=u-d>0\). Then \(\delta=s-d\ge\varepsilon\). After discarding \(p_0\) and \(6J\), the remaining bracket after factoring \(\delta\) is

\[
\frac23(d+2u)(d-u)+\frac{d+5u}{3}\delta.
\]

It increases with \(\delta\), and at \(\delta=\varepsilon\) its value is exactly \(\varepsilon^2/3>0\). This proves the marked inequality strictly in this branch.

The cases \(u\ge s\) and \(s\ge u\) cover every marked vertex.

## Equality and optimality

Every case with \(\delta>0\) is strict except the marked singleton. If \((s-d)_+=0\), equality is precisely equality in the ordinary tournament theorem, hence the balanced positive three-cycle after deleting zero weights. The marked label can be zero in this case.

For a singleton of mass \(N>0\), marked at its positive vertex,

\[
S=N^3,\qquad s=N,\qquad d=0,
\]

so

\[
S-\frac49N^3=\frac59(s-d)^3.
\]

No larger universal coefficient can hold. Rescaling the normalized proof proves the homogeneous theorem.

## Verification and consequence

The full proof, its coefficient upgrade to \(5/9\), and all equality cases passed independent analytic review by two review routes. The [artifact review](marked-tournament-review.md) records the final proof and implementation audit. The [exact checker](marked-tournament-check.py) and [result](marked-tournament-result.json) retain polynomial identities, finite tournament fixtures, source hashes, and measured resources. Finite fixtures exercise the formulas and branch selection; the arbitrary-support theorem follows from the proof above.

The primary exact run passed four polynomial identities and 101,718 marked fixtures on 20,600 weighted tournaments, using every one of the 1,099 orientations through five declared labels with the stated deterministic weight profiles. The 18,657 positive-deficit fixtures split into 11,742 incoming-branch cases and 6,915 shift cases; 354 shift cases have \(d<u\), where the basepoint comparison is needed. Equality classification passed every fixture, including 64 balanced-cycle fixtures with a zero-weight mark. The run used 0.648720 CPU seconds and 21.328125 MiB peak RSS before JSON export, within the 20-second and 250-MiB allocation.

The first analytic derivation split off marked weights at most \(1/3\), then handled the remaining one-heavy and two-heavy cases with a completed-square identity. All of those cases were independently checked. The final global-variance lemma replaces them with the shorter incoming-group argument above. The initial target coefficient \(4/9\) was strengthened to \(5/9\) before any numerical search. No stochastic tournament search, native solver, or failed numerical campaign was used.

For the \(000/111\) template family, exact core optimization has gain at most \(4(s-d)_+^3/9\), while this theorem supplies \(5(s-d)_+^3/9\). The complete conversion and its equality and strictness details are recorded in [marked-template-connection.md](marked-template-connection.md). Other remaining two-type pairs are not excluded merely by this conversion.

Reproduce the primary exact check from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project research/weighted-template-counterexample/work/marked-tournament-check.py
```
