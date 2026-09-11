# Independent two-mark review

## Verdict and scope

The [optimized-collapse note](two-mark-collapse-reduction.md) passes independent analytic review. In particular, its source case proves the complete arbitrary-support exclusion of the \(110/111\) adjacent-missing-pair family. Its strictness assertion when the weights of \(b,c\) are positive is correct.

The general designated-arc inequality remains open:

\[
S\ge\frac49N^3+3z\{p^2-(p-s)_+^2\},
\]

where \(M\to c\), the endpoint weights are \(s,z\), and \(p=d_M-z\). This review does not claim a counterexample or a full proof. The reviewed primary note has SHA256 `ea32fa03cb80d49296ecc744b67cfdfdfb8d44f51f56eb914e08220d6f892451`.

The [independent checker](two-mark-review.py) and [record](two-mark-review.json) retain nine rational polynomial identities and one exact actual-tournament calibration. They import only polynomial arithmetic from the frozen [earlier review helper](marked-variance.py), not the primary derivations or any search implementation. The unrestricted real-weight statements below follow from the analytic arguments, not from that finite calibration.

## Collapse and legality

Write the two split weights as \(x,y\), with \(x+y=s\). Both labels inherit \(M\)'s incidence to every other tail label. The missing pairs are \(ab,ac\), and \(b\to c\) remains present.

A quartet containing at most one missing pair has at least five arcs and therefore has a vertex with two outgoing arcs, preventing an eligible tetrahedron. The only other quartets are \(abcd\). If \(a,b\to d\), then \(b\) sends arcs to both \(c,d\). If \(d\to a,b\), then \(d\) has two outgoing arcs. Thus these quartets also have an ineligible triple. Saturating eligible triples is legal, including the repeated-label constraints already encoded by the absence of opposite arcs and of distinct triples containing an outgoing fan.

The loss in the \(a,b,c\) contribution relative to \(M,M,c\) is \(-3zx^2\). The new eligible triples \(acd\), for other outneighbors \(d\) of \(M\), contribute \(6xzp\). Contributions involving \(a,b,d\) restore exactly the cross terms lost by replacing \(s^2\) by \(x^2+y^2\). All other contributions agree under the collapse. This gives

\[
F-F_T=3zx(2p-x).
\]

The maximum occurs at \(x=\min(p,s)\). If \(p\ge s\), the maximizing boundary has \(y=0\), and the matching theorem applies. For \(p<s\), the exact required gain is \(3zp^2\). The cases \(p=0\) or \(z=0\) need only the ordinary tournament bound.

Deleting the designated arc before splitting gives the exact one-missing-pair comparison

\[
F_{\rm pair}=F_T+3sz(2p-s),\qquad
F_{\rm opt}-F_{\rm pair}=3z(s-p)^2.
\]

The difference is positive in the substantive open regime. A nonnegative matching deficit alone therefore does not establish the stronger target. The primary note correctly distinguishes this missing quantitative estimate from the established matching theorem.

## Source proof and entire pair exclusion

When \(M\) is a source, let \(t=z+p\). The ordinary theorem on its tail gives

\[
9\left(S-\frac49(s+t)^3-3zp^2\right)
\ge f(s)-27zp^2,
\quad f(s)=5s^3-12s^2t+15st^2.
\]

The derivative identity in the primary proof is exact. For \(s\ge p\), its endpoint expression has the explicit positive-square form

\[
f(p)-27zp^2
=p\left[15\left(z-\frac3{10}p\right)^2
+\frac{133}{20}p^2\right]\ge0.
\]

For \(s>p\), strictness follows from \(f\)'s strict increase away from the trivial zero point. This includes a zero tail by direct evaluation of \(5s^3\).

In the \(110/111\) family, both split labels point toward every positive tail label. Their collapse \(M\) is consequently a source. The source proof covers \(p<s\), and the matching boundary covers \(p\ge s\). In the latter case, if \(y,z>0\),

\[
3sz(2p-s)-3xz(2p-x)
=3zy(2p-2s+y)>0.
\]

This proves the stated strictness with positive \(b,c\), with no assumption that \(a\) is positive. Zero labels may be removed throughout. This source argument does not exclude the entire larger four-type family.

## Shift and arc reversal

The fixed-tail shift from \(s=p\), including the coefficient of every power of \(s-p\), agrees with an independently derived expansion. The negative derivative example is an actual complete tournament. With weights \((M,c,P,I)=(1,3/5,1,1)\) and the six stated arcs, direct rational evaluation gives

\[
H(1)=\frac{21}{25},\qquad
H(1+\delta)-H(1)
=-\frac35\delta+\frac65\delta^2+\frac59\delta^3.
\]

This defeats a general monotone-shift argument, while its positive boundary margin prevents it from being a counterexample to the proposed inequality.

Let \(r=d_c\) before reversing \(M\to c\). The exact score change is

\[
S'-S=3sz\{s-z+2(r-p)\}.
\]

For \(y=s-p>0\), the optimal marked theorem applied to \(M\) in the reversed tournament gives the primary note's sufficient bound

\[
S-\frac49N^3-3zp^2
\ge\frac59y^3+3z\{s(z-2r)-y^2\}.
\]

In particular, the simpler condition \(s(z-2r)\ge(s-p)^2\) suffices using just the ordinary tournament bound after reversal. Both versions have been independently checked. Neither has an automatically nonnegative right side for every admissible set of data.

## Additional moment exclusion

These further sufficient regions were derived independently during this review. Normalize \(N=1\), and let \(q=\sum_iw_i^2\). In the remaining regime \(s>p>0\), \(z>0\), total mass gives \(z<1-2p\), so

\[
3zp^2<3p^2(1-2p)\le\frac19.
\]

The final inequality follows from the exact factorization

\[
\frac19-3p^2(1-2p)
=\left(p-\frac13\right)^2(6p+1).
\]

Thus every tournament with \(S\ge5/9\) satisfies the target strictly in this substantive regime.

For small \(q\), the moment and score Jensen bounds give

\[
S\ge q^2+\frac34(1-q)^2.
\]

This is at least \(5/9\) whenever

\[
q\le\frac{9-4\sqrt2}{21}.
\]

The threshold comes from \(63q^2-54q+7\ge0\); it can therefore be tested using exact rational polynomial comparisons with the appropriate root interval.

For \(q\ge3/5\), the proved [high-second-moment frontier](tournament-moment-frontier.md) gives

\[
S\ge\Phi(q),\qquad
\Phi(q)=\frac{1+3q-3(1-q)\sqrt{2q-1}}4.
\]

It is increasing on this interval. Writing \(v=\sqrt{2q-1}\ge1/\sqrt5\), its derivative is \(3(3v^2+2v-1)/(8v)>0\). Hence

\[
S\ge\Phi(3/5)=\frac{7-3/\sqrt5}{10}>\frac59.
\]

The last comparison is equivalent to \(13\sqrt5>27\), whose positive sides satisfy \(845>729\) after squaring. Thus both outer second-moment regions are excluded analytically.

## Remaining scope and resource

The current [seven-label adjacent-pair theorem](seven-label-adjacent.md) excludes every template with at most seven positive labels and at most two missing pairs, using the complete six-label result for smaller support. An optimized split adds at most one positive label. Therefore the designated-arc target is already established for every collapsed tournament with at most six positive labels. A strict violation would need at least seven positive labels before splitting and at least eight afterward.

After the present screens, any still-possible violation in normalized form must have intermediate second moment

\[
\frac{9-4\sqrt2}{21}<q<\frac35,
\qquad S<\frac59,
\]

must have a nonsource first endpoint, and must fail the nonnegative marked-reversal screen. These are necessary conditions only. No theorem excludes their intersection in this review.

The checker completed once, using 0.001371 process CPU seconds and 23,199,744 bytes maximum RSS on macOS. It used a 20-second CPU cap and stayed below the 250 MB allocation. No stochastic search, native solver, or broad finite enumeration was run by this reviewer. The analytic child independently checked the ordinary arc-reversal screen and both moment exclusions; the source proof and marked-reversal strengthening were separately reviewed against the primary note.

From the repository root, reproduce the exact check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(20,20)); runpy.run_path("research/weighted-template-counterexample/work/two-mark-review.py",run_name="__main__")'
```
