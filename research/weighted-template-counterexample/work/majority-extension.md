# Actual block replacement for the majority-tail family

## Result

A tournament block of total mass \(h\), with every block-to-outside pair oriented, identical orientation toward each outside label, and outgoing outside mass \(\lambda\ge h/3\), can be replaced by at most two positive atoms without decreasing its contribution to the saturated template numerator. In particular, no missing pair is incident to the block. The replacement preserves its mass and every outside incidence. This improves the outgoing-mass threshold needed for a bounded-support replacement beyond the earlier singleton compression threshold \(\lambda\ge h/2\).

For the adjacent-missing-pair family \(100/111\), write \(U=111,V=100\), with masses \(u,v\), and core weights \((x,y,z)\). Put \(s=y+z\). Under the additional hypothesis that **every cross arc points \(U\to V\)**, arbitrary finite support and nonnegative real weights satisfy \(F\le5N^3/9\) in either region

\[
\boxed{u\le3v,\quad v\le3s}
\qquad\text{or}\qquad
\boxed{u\ge2v,\quad v\ge2s.}
\]

The second region is strict when \(s>0\). These regions do not settle the full \(100/111\) family, or even every uniform-cross example. With both groups and the two core leaves positive, the uncovered uniform-cross regions are

\[
u>3v,\quad v<2s,
\qquad\text{or}\qquad
v>3s,\quad u<2v.
\]

Mixed cross orientations are not covered by this reduction. The [independent review](majority-extension-review.md) audits the analytic argument and retained fixed checks. This is a partial exclusion and an actual replacement mechanism, not a counterexample or a new whole-pair exclusion.

## Convention and exact dependence

Delete zero-weight labels when discussing support. The original core has missing pairs \(ab,ac\), arc \(b\to c\), and weights \((x,y,z)\). A bit one means that core label points toward the tail label. Thus every core label points to \(U\), whereas \(a\to V\to\{b,c\}\). Neither type is \(101\), so the eligible saturation is legal and requires no repair. Any legal distinct-edge subset is dominated by that saturation.

For an internal weighted tournament \(T\) of mass \(h\), define

\[
Q_T=\sum_iw_i^2,\quad R_T=\sum_iw_i^3,
\quad E_T=\sum_iw_i(d_i^T)^2,
\quad F_T=h^3-R_T-3E_T,
\quad \Phi_T(\lambda)=F_T+3\lambda Q_T.
\]

Assume that every pair between the block and an outside label is oriented, and that all block labels have the same orientation toward each fixed outside label. All contributions involving exactly one block label then depend only on \(h\). A distinct triple with two block labels and an outside label is ineligible because one of its vertices is a source. Repeated edges with their repeated label inside the block contribute \(3\lambda Q_T\); those with their repeated label outside depend only on \(h\). Consequently the full numerator is \(\Phi_T(\lambda)\) plus a constant while the outside data and block mass are fixed. This is the block form of the [fixed-outside interpolation identity](alternating-extension.md). Uniformly absent outside pairs would not satisfy this premise; they are not included in this block statement.

In the present uniform-cross family, put \(t=u+v\). Direct edge counting gives

\[
\begin{aligned}
F={}&\Phi_U(v)+\Phi_V(s)
+3tx^2+3u(y^2+z^2)+6uvs\\
&+3y^2z+6xts+6xyz.
\end{aligned}
\tag{1}
\]

Thus \(U\) has outgoing outside mass \(v\), and \(V\) has outgoing outside mass \(s\). Replacing one block preserves the other block's relevant outside mass and incidence. All replacements below are actual finite weighted tournaments. There is no assumption that independently chosen moments or scores are jointly realizable.

## Two-atom replacement theorem

**Theorem.** For \(h>0\) and \(\lambda\ge h/3\), the maximum of \(\Phi_T(\lambda)\) over finite weighted tournaments of mass \(h\) is attained by at most two positive atoms. Every tournament with at least three positive labels is strictly dominated by such a replacement.

**Proof.** Normalize \(h=1\), and put \(q=Q_T\), \(\ell=\lambda/h\). The [optimal tournament stability theorem](tournament-moment-frontier.md) gives

\[
\Phi_T(\lambda)\le\frac59-\frac54(q-1/3)^2+3\ell q.
\]

For \(0\le q\le3/5\), the right side is increasing in \(q\): its derivative is at least \(3\ell-2/3\ge1/3\). Hence

\[
\Phi_T(\lambda)\le\frac7{15}+\frac95\ell.
\]

The actual two-atom source \(5/6\to1/6\) has

\[
\Phi_{\rm pair}(\lambda)=\frac{25}{72}+\frac{13}{6}\ell,
\qquad
\Phi_{\rm pair}-\left(\frac7{15}+\frac95\ell\right)
=\frac{11}{30}\ell-\frac{43}{360}
\ge\frac1{360}>0.
\tag{2}
\]

For \(3/5\le q<1\), the exact high-moment frontier from the same theorem gives a maximizing actual tournament at this fixed \(q\): two atoms

\[
\frac{1+\sqrt{2q-1}}2
\longrightarrow
\frac{1-\sqrt{2q-1}}2.
\]

It keeps \(Q_T\) fixed and cannot decrease \(F_T\). The frontier's equality characterization makes the gain strict if the original support had at least three labels. At \(q=1\), the original positive support is already a singleton. Rescaling proves the claim. The zero-mass block can simply be removed. ∎

The maximizing replacement is explicit. Orient the larger atom \(a\) toward \(h-a\). Reversing a two-atom orientation to do this cannot lower its numerator, and

\[
\frac13\Phi_{\rm pair}(\lambda)
=-a^3+(h+2\lambda)a^2-2\lambda ha+\lambda h^2,
\quad h/2\le a\le h.
\]

The derivative is a concave quadratic, positive at \(h/2\), with value \(h(2\lambda-h)\) at \(h\). Therefore

\[
a_*=
\begin{cases}
\displaystyle\frac{h+2\lambda+\sqrt{h^2-2h\lambda+4\lambda^2}}3,
&h/3\le\lambda<h/2,\\[6pt]
h,&\lambda\ge h/2.
\end{cases}
\tag{3}
\]

The other atom has weight \(h-a_*\). Real algebraic replacement weights are allowed by the downstream arbitrary-real-weight theorem; the fixed receiver examples below use rational instances. No assertion is made here about this optimization for \(\lambda<h/3\).

## Uniform-cross rectangle

Assume \(u\le3v\) and \(v\le3s\). Apply the block theorem to \(U\) with \(\lambda=v\), and then to \(V\) with \(\lambda=s\). Equation (1) shows that neither replacement lowers \(F\). At most four tail atoms remain, so the original template now has at most seven positive labels. The [seven-label adjacent-pair theorem](seven-label-adjacent.md), together with its smaller-support and matching boundary cases, gives \(F\le5N^3/9\).

If either original block had at least three positive labels, its replacement is strict and the source already satisfies \(F<5N^3/9\). No further equality classification for this rectangle is asserted. Empty groups reduce to the [sole-type theorem](adjacent-one-type.md), and a vanished core label reduces to at most one missing pair. These observations also handle all degenerate boundaries without treating a zero-weight label as a blocker.

## Uniform-cross dominant cone

Assume \(s>0\), \(u\ge2v\), and \(v\ge2s\). Completing the square in the homogeneous stability inequality yields the valid bound

\[
\Phi_T(\lambda)
\le\frac59h^3+\lambda h^2+\frac95\lambda^2h.
\tag{4}
\]

Indeed, the difference between the right side and the stability majorant is

\[
\frac5{4h}\left(Q_T-\frac{h^2}3-\frac65h\lambda\right)^2\ge0.
\]

Apply (4) separately to the actual blocks in (1). Also use

\[
3y^2z\le\frac49s^3,\qquad 6xyz\le\frac32xs^2,
\qquad 3u(y^2+z^2)\le3us^2.
\]

Writing \(t=u+v\), the resulting exact polynomial comparison is

\[
5N^3-9F\ge xB(x)+C,
\]

where

\[
B(x)=5x^2+(15s-12t)x+\frac32s^2-24st+15t^2
\]

and

\[
\begin{aligned}
C={}&s^3-12us^2-\frac65vs^2+15su^2-24suv+6sv^2\\
&+6u^2v-\frac65uv^2.
\end{aligned}
\]

Here \(t\ge6s\). The negative of the discriminant of \(B\) is

\[
156t^2-120st-195s^2
=4701s^2+1752sr+156r^2>0,
\qquad r=t-6s\ge0.
\]

Since its leading coefficient is positive, \(B(x)>0\) for every real \(x\). Now set \(u=2v+\alpha\), \(v=2s+\beta\), with \(\alpha,\beta\ge0\). Exact expansion gives

\[
\begin{aligned}
C={}&\frac{977}{5}s^3+306s^2\beta+\frac{738}{5}s\beta^2+\frac{108}{5}\beta^3\\
&+\alpha\left(\frac{756}{5}s^2+\frac{636}{5}s\beta+\frac{114}{5}\beta^2\right)
+\alpha^2(27s+6\beta).
\end{aligned}
\tag{5}
\]

All nine coefficients are positive. Therefore, including \(x=0\),

\[
F\le\frac59N^3-\frac C9
\le\frac59N^3-\frac{977}{45}s^3
<\frac59N^3.
\]

The case \(s=0\) is already a matching boundary case. This proof discards several nonnegative terms, but always starts from actual block moments; it needs no simultaneous attainment of the discarded moment estimates.

## Actual merge diagnostic

The [earlier majority-tail obstruction](majority-tail.md) concerns the four direct missing-arc completions. Merging \(b,c\) into a single label \(M\) instead gives a different legal one-missing-pair reference \(L\), with exact relation

\[
F=F_L+3yz(y+2x-2u).
\tag{6}
\]

For the earlier actual family with \((x,y,z)=(2,2,1)\), \(u=v=2\), \(U\to V\), and \(V\) a singleton, the required payment in (6) is \(12\). Let \(Q,E\) be the internal second moment and score energy of the arbitrary \(U\)-tournament. The merged template has total nine, part second moment \(29+Q\), and full score energy \(78-2Q+E\). Its variance and coefficient-two joint lower bound are

\[
\mathcal V=\frac{26}{9}+\frac89Q-\frac{Q^2}{36}+E,
\qquad
J_2=\frac{Q^2}{36}+\frac{19}{9}Q+\frac{55}{9}+2E.
\]

For singleton \(U\), \(Q=4,E=0\), so \(\mathcal V=6\) and \(J_2=15>12\): this merged reference succeeds. For a balanced directed triangle of mass two, \(Q=4/3,E=8/9\), so

\[
\mathcal V=\frac{398}{81},\qquad J_2=\frac{871}{81},
\qquad J_{52/25}=\frac{22571}{2025}<12.
\]

Because the [optimal single-pair coefficient](pair-variance-optimal.md) obeys \(\beta_*<52/25\), its joint estimate also fails to pay (6) for this prescribed cycle example. This does not say that the merged estimate fails for every internal \(U\). Both examples lie in the rectangle already excluded above. Their actual source numerators are \(390\) and \(3406/9\), respectively, with total mass nine; neither is a counterexample. Replacing \(U\) by an atom increases the cycle example's numerator and brings it to the atom example where the merged estimate succeeds.

A direct transfer between \(a\) and an atomic \(U\) was also considered. With \(y=2,z=1,v=2,x+u=4\), its exact numerator is

\[
F(x)=348+21x+6x^2-3x^3,\qquad0\le x\le4.
\]

Its maximum is interior at \(x=7/3\); both endpoints have smaller numerator than the original \(x=2\). Thus this simple endpoint transfer does not prove a reduction. It was a fixed algebraic diagnostic, not a numerical search.

## Verification and resource

The [exact checker](majority-extension-check.py) and [primary record](majority-extension-result.json) verify eleven polynomial identities and retain the nine positive coefficients in (5). Four actual replacement pairs include a rational example where **both** blocks lie strictly below their singleton-compression thresholds, a low-moment threshold witness, a same-moment high-frontier replacement, and a singleton replacement. Three actual cone examples include two outside the rectangle. Two actual merged references distinguish the successful atom example from the failing cycle estimate.

All fifteen retained source, replacement, and merged templates pass the full four-label-multiset receiver, totaling 4,793 multiset checks. Full weights and edge lists are retained. These fixed examples calibrate the implementation; the analytic argument and cited finite-support theorem establish the arbitrary-support statements.

The primary run used 0.033850 process CPU seconds and 24,100,864 bytes peak RSS. The final independent review and replay resource ledger is recorded in [majority-extension-review.md](majority-extension-review.md). The batch allocation is five aggregate mathematical CPU seconds and 200 MB, with one execution worker, no native solver, and no numerical search. There were no failed primary executions. Source edits before the first execution corrected the polynomial-substitution call signature and used generic eligible saturation for the one-pair merged receiver; these were code-review fixes, not discarded runs.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/majority-extension-check.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/majority-extension-review.py
```

The complete \(100/111\) family remains open. The retained advance is the actual two-atom replacement and the two stated uniform-cross regions. Further exclusion work on its uncovered regions is deferred while the broader exploration returns to constructing actual templates outside the bounded families.
