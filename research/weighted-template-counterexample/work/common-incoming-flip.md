# Common incoming flip

The general designated-arc target holds whenever \(p\le12s/25\) or \(z\ge s/2\). These are arbitrary-support statements for actual weighted tournaments, with every tail orientation allowed. They follow by combining a legal transformation into the complete \(\{001,110,111\}\) family with an incoming variance bound. The unrestricted target remains open.

## Setting

Use the [optimized inverse split](two-mark-collapse-reduction.md). The complete tournament has arc \(M\to c\), endpoint masses \(s,z\), and outgoing tail mass \(p\). The substantive regime is

\[
s>p>0,\qquad z>0,\qquad \delta=s-p.
\]

The maximizing adjacent-pair template has core weights \((a,b,c)=(p,\delta,z)\). Its tail types lie in \(\{000,001,110,111\}\). Let \(D\) be type \(000\), with mass \(v\); let \(C\) be type \(001\), with mass \(q\); and let \(P\) consist of types \(110,111\), with total mass \(p\). Write \(r_P\) for the mass of type \(111\). Thus the incoming mass at \(M\) is \(u=q+v\), and \(d_c=q+r_P\).

For \(i\in D\), let \(e_i\) be its score inside \(C\cup D\cup P\), excluding both designated endpoints. Define the actual quantities

\[
Q_D=\sum_{i\in D}w_i^2,\qquad
A_D=\sum_{\substack{i\in D,\ j\in C\cup P\\i\to j}}w_iw_j,\qquad
J_D=\sum_{i\in D}w_i e_i
 =\frac{v^2-Q_D}{2}+A_D\ge0.
\]

These expressions use the given finite tournament. No separately selected moment or flow is assumed realizable.

## Flip at the first endpoint

Reverse every arc \(D\to M\), retaining all other arcs. In the inverse split, this changes type \(000\) to type \(110\). The new template is a legal saturation in the [complete three-type family](triple-endpoint.md). Retain the original core weights \((p,\delta,z)\), even though its outgoing tail mass is now \(p+v\).

Only the scores at \(M,D\) change. The complete tournament energy satisfies

\[
S_{\rm new}-S
=3s\{v(2p+v-s)-2J_D\}.
\]

For a fixed split with \(a\)-weight \(x\), the inverse correction is \(3xz(2p-x)\). Here \(x=p\) is unchanged, so the correction increases by \(6pzv\). The exact numerator gain is therefore

\[
\begin{aligned}
F_{\rm new}-F
&=3\{v[s^2-sv-2p(s-z)]+2sJ_D\}\\
&=3\{v[s^2-2p(s-z)]-sQ_D+2sA_D\}.
\end{aligned}
\tag{1}
\]

Consequently, a nonnegative right side proves \(F\le5N^3/9\). In particular,

\[
v\le s-2p+\frac{2pz}{s}
\tag{2}
\]

is sufficient. For positive \(v\), a strict inequality in (2) gives a strictly positive gain. At equality the gain can vanish; the non-strict target theorem suffices. If \(v=0\), the original template already belongs to the complete three-type family, regardless of the sign of the right side of (2).

This comparison remains valid when \(p+v\ge s\). It applies the full family theorem to the unchanged split; it does not substitute the unconstrained bonus \(3z(p+v)^2\) outside its permitted regime.

## Flip at the second endpoint

Alternatively reverse every arc \(D\to c\). This changes type \(000\) to type \(001\), again giving the same complete three-type target family at the same weights. The outgoing mass of \(M\), and hence the inverse correction, is unchanged. Direct score expansion gives

\[
\begin{aligned}
F_{\rm new,c}-F
&=3z\{v[2s+z-2(q+r_P)-v]+2J_D\}\\
&=3z\{v[2s+z-2(q+r_P)]-Q_D+2A_D\}.
\end{aligned}
\tag{3}
\]

This supplies a second exact nonnegative-gain screen, with the simpler sufficient condition

\[
2q+v+2r_P\le2s+z.
\tag{4}
\]

For \(r_P=p\), (4) is the endpoint condition from the earlier [incoming subset analysis](incoming-subset.md). The full three-type target now permits every split of \(P\) between types \(110,111\).

## Union with variance

Let \(b\) denote a coefficient satisfying \(2\le b\le\beta_*\), where \(\beta_*\) is the [optimal single-pair coefficient](pair-variance-optimal.md). The [two-level incoming estimate](incoming-profile.md) includes the simpler floor

\[
V_D=\frac{sv}{s+v}(\delta+z)^2.
\]

Whenever \(bV_D\ge3z\delta^2\), that result proves the strict designated-arc target. Introduce dimensionless masses

\[
d=\frac{\delta}{s}\in(0,1),\qquad
r=\frac zs>0,\qquad t=\frac vs.
\]

The variance condition is exactly

\[
t\ge L_b(d,r)
:=\frac{3rd^2}{b(d+r)^2-3rd^2}.
\tag{5}
\]

The denominator is positive: \((d+r)^2\ge4dr\) makes it at least \(rd(4b-3d)>0\). The first flip applies for

\[
t\le f(d,r):=2d-1+2(1-d)r.
\]

These two sufficient intervals cover every \(t\ge0\) if and only if

\[
b[2d-1+2(1-d)r](d+r)^2
\ge6rd^2[d+(1-d)r].
\tag{6}
\]

Here “if and only if” describes coverage by these two mass-only screens, not an exact criterion for the tournament target. Formula (1), the second flip, the full two-level variance, and other earlier bounds can exclude points outside (6). At interval equality the variance screen covers the common endpoint strictly.

One simpler sufficient overlap condition follows from the weaker, \(z\)-independent threshold

\[
v\ge\frac{3s\delta}{4bs-3\delta}.
\]

It is

\[
r\ge
\frac{3d^2-4bd+2b}{(1-d)(4b-3d)}.
\tag{7}
\]

For \(b=2\), (7) covers every \(z\) when \(p\le s/3\), and covers every \(p<s\) when \(z\ge s/2\). The first conclusion is sharpened next. Neither (6) nor (7) is claimed to be an optimal mass region.

## Uniform mass ratio

It suffices to use \(b=2\). Half the left-minus-right difference in (6) is

\[
\begin{aligned}
P(d,r)
={}&2(1-d)r^3+C(d)r^2-d(5d^2-6d+2)r+d^2(2d-1),\\
C(d)={}&3d^3-7d^2+6d-1.
\end{aligned}
\]

For \(1/2\le d\le1\), \(C(d)>0\): its value at \(1/2\) is \(5/8\), and \(C'(d)=9d^2-14d+6>0\), since the derivative quadratic has negative discriminant. The discriminant of the displayed quadratic in \(r\) is

\[
-d^3K(d),\qquad K(d)=-d^3-8d^2+20d-8.
\]

On this interval \(K'(d)=20-16d-3d^2\ge1\), while

\[
K(13/25)=\frac{1503}{15625}>0.
\]

Thus, for \(d\ge13/25\), the quadratic has positive leading coefficient and negative discriminant. It is positive for every real \(r\). Adding the nonnegative cubic term proves (6) for every \(r\ge0\).

**Corollary.** Every designated-arc inverse split satisfies the target if

\[
p\le\frac{12}{25}s
\qquad\text{or}\qquad z\ge\frac s2.
\]

The second conclusion follows directly by \(f(d,r)\ge d\) for \(r\ge1/2\), whereas \(3d/(8-3d)<d\). Zero \(v\) uses the complete three-type theorem. The cases \(p=0\), \(z=0\), or \(p\ge s\) were already covered by the original reduction. The rational constant \(12/25\) is a convenient sufficient value, not a claimed best constant.

A strict counterexample in the substantive designated-arc regime must therefore have

\[
\frac{12}{25}s<p<s,\qquad 0<z<\frac s2,
\]

positive \(D\)-mass, failure of both exact gains (1), (3), and failure of all earlier applicable screens. This still leaves a continuous region and does not assert that it is feasible for an actual counterexample.

## Verification

The proof and both transformations received independent analytic review before computation. The [exact checker](common-incoming-flip.py) verifies the gain and overlap identities and a fixed list of actual tournaments and their two transformed inverse splits. The [result](common-incoming-flip-result.json) records every legal template, exact numerator, mass screen, and resource snapshot. The [independent review](common-incoming-flip-review.md) distinguishes algebra, actual-template checks, and the dependence on the complete three-type theorem.

The predeclared mathematical allowance was five process CPU seconds, 200 MB measured resident memory, one worker, with no template search, parameter scan, solver, or package installation. A hard five-second CPU limit is installed before nonstandard local imports. Source review caught and corrected a mismatch with the shared polynomial helper's six-variable capacity before any execution; the frozen helper was not changed.

The first and only mathematical invocation passed eight polynomial identities and ten prescribed actual tournament fixtures, each with the original inverse split and both transformed splits. All thirty receiver objects passed all 7,563 four-label-multiset checks. The examples include a flipped outgoing mass above \(s\), the zero-gain overlap boundary, a positive actual flow rescuing the first flip beyond its mass-only condition, a second-flip-only example, and an example failing both flips and the simple variance screen. All actual numerators remain at or below \(5N^3/9\); these examples do not test or assert failure of every earlier exclusion.

The recorded process CPU is 0.044352 seconds through the pre-export snapshot, including startup and imports, and peak RSS is 27,230,208 bytes. Final serialization and teardown are outside that CPU reading. There were no failed mathematical invocations, retries, or independent mathematical replays. Independent review checked the proof, source, stored record, dependency hashes, and all named fixture signs.

The exact invocation from the repository root was:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/common-incoming-flip.py
```

The source accepts an optional output path so a later reproduction can preserve the retained result.
