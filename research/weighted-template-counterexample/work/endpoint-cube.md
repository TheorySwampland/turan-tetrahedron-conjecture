# General designated-arc theorem

The quantitative target holds for every designated arc of an arbitrary finite weighted tournament. Consequently every adjacent-pair template in the full four-type family \(\{000,001,110,111\}\) has weighted ordered density at most \(5/9\). Equivalently, the previously open quantitative single-missing-pair inequality now holds without a moment, support, or incidence restriction.

This closes the designated-arc route. Other adjacent-pair type families and more general missing-pair graphs remain outside this theorem, and the strict counterexample objective remains open.

## Statement

Let \(T\) be a complete tournament with nonnegative real vertex weights, total mass \(N\), and outgoing scores \(d_i\). Put

\[
S_T=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

For a designated arc \(M\to c\), let the endpoint weights be \(s,z\), and let \(p=d_M-z\) be the outgoing tail mass of \(M\). Then, whenever \(0\le p\le s\),

\[
\boxed{S_T\ge\frac49N^3+3zp^2.}
\tag{1}
\]

The substantive proof below treats \(s>p>0,z>0\). The zero and equality boundaries follow from the ordinary tournament and matching theorems, as detailed below.

The [designated-arc reduction](two-mark-collapse-reduction.md) optimizes the split of \(M\) into two labels with identical tail incidence. In the substantive regime, its maximizing core weights are \((p,s-p,z)\), and its ordered numerator is

\[
F=N^3-S_T+3zp^2.
\]

Its four possible tail types are precisely \(000,001,110,111\). Therefore (1) gives \(F\le5N^3/9\). Nonoptimal splits have no larger numerator. If the optimizing split reaches a zero core weight, including \(p\ge s\), the [matching theorem](matching-theorem.md) already supplies this bound. An eligible saturation bounds every legal subtemplate with the same repeated-edge orientation.

## Actual group reduction

Let \(I\) be the incoming tail of \(M\), of mass \(u\), and \(P\) its outgoing tail, of mass \(p\). Within \(I\), let mass \(v\) point to \(c\); within \(P\), let mass \(h\) point to \(c\). These are respectively types \(000\) and \(110\). Let \(X=W_{I\to P}\) be the actual weighted cross flow. Then

\[
0\le X\le up,\qquad0\le v\le u,\qquad0\le h\le p.
\]

For \(u,p>0\), the group means and the score of \(c\) are

\[
a=s+\frac{X+zv}{u},\qquad
b=u+\frac{zh-X}{p},\qquad
k=u-v+p-h.
\]

Define

\[
B=s^3+z^3+u^3+p^3+3s(z+p)^2+3ua^2+3pb^2+3zk^2.
\]

The [endpoint hexagon proof](endpoint-hexagon.md), with [independent analytic review](endpoint-hexagon-review.md), establishes the following actual-energy bounds:

\[
S_T\ge\min B\quad\text{if }p/2\le u\le2s,
\tag{2}
\]

\[
S_T\ge\min B-\Phi\quad\text{if }u>2s,
\qquad \Phi=\frac{u(5u-9s)^2}{45}.
\tag{3}
\]

Here the minimum is over the displayed scalar cube. These comparisons start from the actual internal group moments and scores. For the outgoing group, an affine correction below its atom threshold is minimized at a feasible threshold point. For a large incoming group, the optimal tournament stability theorem supplies exactly the constant loss \(\Phi\). No common realization of arbitrary cube coordinates or independent moments is assumed.

The cube expression has rank two. Set \(y=X+zv\), \(t=v+h\). Its exact projection is

\[
0\le t\le u+p,\qquad
\max(0,z(t-p))\le y\le up+z\min(u,t).
\]

On this hexagon, \(a=s+y/u\), \(b=u+(zt-y)/p\), \(k=u+p-t\). The only possible boundary minimum is the open left edge \(y=0,0<t<p\), governed by the previously proved lower-flow lemma. At an interior minimum, all three pooled scores are equal:

\[
\lambda=a=b=k
=\frac{z(u+p)+u(s+p)}{u+p+z}.
\]

Their unrestricted common-score value is

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2
 +\frac{3[z(u+p)+u(s+p)]^2}{u+p+z}.
\tag{4}
\]

Strict convexity gives \(\min B\ge B_{**}\), even when that unconstrained point is outside the hexagon. The unrestricted value is not universally above the target; it is used only on domains where its sign is proved.

The complete boundary classification also proves (1) for all \(u\le s\): the lower edge is the old lower-face theorem, and any interior minimum lies within the previously certified three-type stationary rectangle. The small range \(u\le p/2\), including \(u=0\), is handled separately by the incoming-profile shift before division by \(u\). This result needs no restrictions on \(p/s\) or \(z/s\).

## Complete mass division

Assume henceforth \(s>p>0,z>0\). The [common incoming flip theorem](common-incoming-flip.md) already proves the target whenever

\[
p\le\frac{12s}{25}\quad\text{or}\quad z\ge\frac s2.
\]

That theorem depends on the previously completed three-type family and earlier variance bounds, not on this four-type extension. It can therefore be applied here without circularity. It remains to consider

\[
\frac{12s}{25}<p<s,\qquad0<z<\frac s2.
\tag{5}
\]

The following cases exhaust every nonnegative \(u\).

| Incoming mass | Valid bound |
| --- | --- |
| \(0\le u\le s\) | The complete endpoint hexagon theorem proves (1). |
| \(s\le u\le2s\) | Equation (2) and the middle scalar box give \(S_T\ge\min B\ge B_{**}\ge4N^3/9+3zp^2\). |
| \(u\ge3s\) | The coefficient-two incoming bound applies because \(z<s/2\le2su/[3(s+u)]\). |
| \(2s<u<3s\), with \(z\le2su/[3(s+u)]\) | The same incoming bound applies directly. |
| \(2s<u<3s\), with \(z>2su/[3(s+u)]\) | Here \(4s/9<z<s/2\); equation (3) and the large scalar box prove (1). |

The [middle box theorem](endpoint-cube-middle.md) holds on the full closed region

\[
\frac{12s}{25}\le p\le s,\qquad s\le u\le2s,\qquad0\le z\le s/2.
\]

After clearing the positive denominator, its exact tensor Bernstein certificate has 125 coefficients, all nonnegative. It applies whether or not the common-score stationary point is feasible.

For the large box, the condition \(u>2s\) gives

\[
\frac{2su}{3(s+u)}>\frac{4s}{9}.
\]

Thus the last row lies inside the full closed domain of the [large scalar theorem](endpoint-cube-large.md):

\[
2s\le u\le3s,\qquad4s/9\le z\le s/2,
\qquad12s/25\le p\le s.
\]

Its exact 100-coefficient Bernstein certificate proves the stronger uniform bound

\[
B_{**}-\Phi-\frac49N^3-3zp^2
\ge\frac{1474634}{2657205}s^3>0.
\]

Equations (2) and (3) preserve the direction of every lower bound. In particular the large branch retains \(\Phi\); no unpenalized atom or finite-corner theorem is substituted there. This completes (1) for every substantive designated arc.

If \(p=0\) or \(z=0\), the bonus in (1) vanishes and the ordinary tournament bound applies. At \(p=s\), the inverse split has a zero core label and the matching theorem proves (1). Zero-weight labels can be removed throughout. These cases also include zero total mass homogeneously, without using normalized formulas.

## Quantitative single-pair consequence

Consider any legal template whose repeated-edge orientation is complete except for one missing pair \(\{M,c\}\). Let its endpoint weights be \(s,z\), and let \(p\) be the outgoing score of \(M\) in this partial orientation. Write \(F_{\rm pair}\) for its ordered numerator. Then

\[
\boxed{\frac59N^3-F_{\rm pair}\ge3z(s-p)_+^2.}
\tag{6}
\]

To prove this, add \(M\to c\) to obtain a complete tournament \(T\). For the eligible saturation of the partial orientation, the [single-pair moment identity](matching-theorem.md) gives

\[
F_{\rm pair}^{\rm sat}
=N^3-S_T+3sz(2p-s).
\]

For example, this follows by merging the missing endpoints in the cubic part moment and replacing the score \(p+z\) at \(M\) by \(p\): the cubic moment increases by \(3sz(s+z)\), while three times the score energy decreases by \(3s(2pz+z^2)\). Every legal subtemplate has no larger numerator than this saturation.

For \(0\le p\le s\), inequality (1) yields

\[
\frac59N^3-F_{\rm pair}
\ge3zp^2-3sz(2p-s)=3z(s-p)^2.
\]

For \(p\ge s\), the right side of (6) is zero, and the ordinary matching bound supplies the conclusion. A zero endpoint weight is harmless. Reversing the roles of the two missing endpoints gives the corresponding second bound with their weights and outgoing scores exchanged. These two bounds may be maximized; the argument does not add their right sides.

## Verification and scope

The [hexagon review](endpoint-hexagon-review.md) checks the actual score bridge, exact projection including its boundary fibers, every edge and vertex of the minimum classification, and the transfer into the earlier stationary certificate. The [middle review](endpoint-cube-middle-review.md) independently reconstructs its polynomial and all 125 coefficients, then expands the tensor Bernstein expression back to the original polynomial. The [large review](endpoint-cube-large-review.md) independently checks its full polynomial, affine box map, forward and inverse conversion, coefficient signs, and homogeneous gap. The [full external assembly review](endpoint-cube-external-review.md) checks the combination, boundaries, fixed calibration, and quantitative consequence.

The exact certificates prove continuous scalar inequalities. They are not finite searches over weight vectors or tournament templates. No candidate search was performed in this continuation. The middle note also retains a stronger conditional stationary inequality derived analytically, but this assembly does not depend on it.

The final [fixed checker](endpoint-cube-check.py) and [result](endpoint-cube-check-result.json) verify four exact polynomial identities: pooled score conservation, weighted square completion, the corrected outgoing-threshold derivative, and the single-pair deficit consequence. Seven prescribed actual tournaments each have all four types positive. They cover \(u\le s\), the compact middle box, the residual large-\(\Phi\) region, \(u\ge3s\), both old flip mass regions, and an outgoing group below its atom threshold. The inverse templates have respectively 8, 11, 11, 9, 9, 11, and 9 positive labels.

For each fixture the program reconstructs three complete edge lists: the ordinary tournament saturation, the optimized inverse split, and the one-missing-pair saturation. It independently sums their ordered numerators and checks every four-label multiset directly. All 21 receiver objects pass all 11,508 multiset checks. The program also checks actual group means and the two quantitative missing-endpoint floors separately. One fixture has a positive floor at each endpoint; their right sides are maximized, never added. These fixed examples calibrate the bridge and conversion, while the theorem itself follows from the complete analytical mass division and scalar certificates.

The first invocation of this new checker stopped at its symbolic conservation assertion, before any fixture. With \(a_i=ua\) and \(b_p=pb\), it incorrectly asserted \(pa_i+ub_p+upzk=upK\) instead of the correct conservation \(a_i+b_p+zk=K\). The mathematical notes and earlier certificates already used the correct identity. The [initial source snapshot](endpoint-cube-check-initial.py) and [failure record](endpoint-cube-check-failure.json) preserve the error, command, and traceback. Only the new checker's transcription and its failure accounting were corrected; no frozen proof source or result was changed.

| Mathematical invocation | CPU before export | Peak RSS bytes |
| --- | ---: | ---: |
| Middle producer | 0.034820 s | 23,085,056 |
| Independent middle verifier | 0.035067 s | 22,577,152 |
| Large producer | 0.046914 s | 24,854,528 |
| Corrected fixed calibration | 0.032905 s | 22,953,984 |

The four successful invocations total 0.149706 recorded process CPU seconds, with largest retained peak RSS 24,854,528 bytes. These snapshots include startup and imports through their resource samples and exclude final serialization and teardown. The failed calibration invocation retained neither a CPU sample nor an RSS sample; its entire four-second hard CPU limit is charged conservatively as four CPU seconds, not reported as a measurement. There were five mathematical invocations in all, including that one failure and its one corrected run. No subdivisions, parameter scans, optimizers, or new dependencies were used.

The middle producer, independent replay, and corrected calibration total 0.102792 recorded seconds. Adding the conservative failure charge gives 4.102792 seconds against this route's allowance, initially five seconds and subsequently revised to six. The large producer used a separate five-second allowance. Successful measured memory samples were below the 200 MB cap; the failed invocation's memory usage was not retained. Analytic hexagon and assembly reviews executed no mathematical program. Historical commands, wrapper limits, hashes, and exact records for the two scalar checks are retained in their notes.

The corrected fixed-check invocation was

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy,signal; resource.setrlimit(resource.RLIMIT_CPU,(1,1)); signal.setitimer(signal.ITIMER_PROF,0.75); runpy.run_path("research/weighted-template-counterexample/work/endpoint-cube-check.py",run_name="__main__")'
```

Both CPU guards were installed before loading its mathematical source. The checker and its initial snapshot use a fixed result path; preserve the retained result before reproduction. The failure record retains the distinct initial command and its four-second limit.

The newly proved four-type family has all its two-type subsets already counted among the twenty-two excluded pairs, so that count does not increase. The six remaining two-type pairs listed in the [previous report](../output/tail-collapse-report.md), as well as other multiple-type and missing-graph families, remain separate. This result provides a general quantitative single-pair theorem and closes one complete construction route; it does not supply a strict counterexample or establish the unrestricted Turán conjecture.
