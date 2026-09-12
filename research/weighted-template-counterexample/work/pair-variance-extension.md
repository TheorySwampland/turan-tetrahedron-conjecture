# Joint variance bound for one missing pair

## Result

The complete quartic certificate passed independent coefficient and geometric coverage verification. The analytic reduction and its scope were independently reviewed as well.

Let a legal template have exactly one missing pair. Its nonnegative weights have total \(N>0\). Treat the missing pair as one part and every other label as a singleton part, and write

\[
Q=\sum_Pw_P^2,\qquad R=\sum_Pw_P^3,\qquad
d_i=\sum_{i\to j}w_j,
\]

\[
\mu=\frac{N^2-Q}{2N},\qquad
V=\sum_iw_i(d_i-\mu)^2.
\]

**Theorem.** The ordered numerator satisfies

\[
\boxed{
\frac59N^3-F\ge
\frac{3}{4N}\left(Q-\frac{N^2}{3}\right)^2
+\frac{15}{8}V.
}
\]

The result allows arbitrary support and nonnegative real weights. In particular, it covers the mixed incidence between a heavy missing-pair part and a heavy singleton, which was excluded from the preceding uniform-incidence argument. It is not asserted for an arbitrary missing matching: two missing parts can form a directed four-cycle, and the proof below does not cover that configuration. No optimality or equality classification is claimed for the coefficient \(15/8\).

The joint bound gives a new global sufficient condition for the [quantitative missing-pair target](two-mark-collapse-reduction.md). If the missing endpoints have weights \(s,z>0\), the first endpoint has outgoing score \(p<s\), and \(u=N-s-z-p\) is its incoming tail mass, then

\[
\boxed{
\frac59N^3-F\ge
\frac{3}{4N}\left(Q-\frac{N^2}{3}\right)^2
+\frac{15su}{8(s+u)}(s-p)^2.
}
\]

Consequently

\[
z\le\frac{5su}{8(s+u)}
\quad\Longrightarrow\quad
\frac59N^3-F>3z(s-p)^2.
\]

This sufficient region has no heavy-part restriction. The unrestricted quantitative target remains open. On the at-most-one-heavy-part region, the earlier [incoming-variance theorem](quantitative-pair-incoming.md) retains its stronger coefficient and weaker threshold on \(z\).

## Deficit reduction

Normalize \(N=1\). Saturation by every eligible distinct triple is legal for one missing pair. Any legal distinct-edge subset has smaller or equal numerator. The [matching identity](matching-theorem.md) gives

\[
F_{\rm sat}=1-r-3E,
\qquad E=\sum_iw_id_i^2,
\qquad \sum_iw_id_i=\mu=\frac{1-q}{2},
\]

where \(q,r\) are the normalized part moments. Define

\[
C=r-q+\frac29.
\]

The exact decomposition is

\[
\frac59-F_{\rm sat}
=C+\frac34(q-1/3)^2+3V.
\]

It is therefore enough to prove

\[
\boxed{C+\frac98V\ge0.}
\]

If at most one part exceeds \(1/3\), the capped-mass lemma gives \(C\ge0\). This leaves exactly two heavy parts of masses \(a,b>1/3\), with light total \(h=1-a-b<1/3\).

Put

\[
a=\frac13+x,\qquad b=\frac13+y,\qquad
\tau=x+y\in(0,1/3].
\]

For the light part masses, write

\[
\delta=h^2-\sum_{P\text{ light}}w_P^2,
\qquad
\varepsilon=h^3-\sum_{P\text{ light}}w_P^3.
\]

Then \(\delta\ge0\), \(0\le\varepsilon\le3h\delta/2\), and

\[
C=-3xy\tau+\delta-\varepsilon\ge-3xy\tau.
\]

In particular \(C\ge-3\tau^3/4\ge-\tau^2/4\). Also

\[
\mu=\mu_0+\frac\delta2,
\qquad\mu_0=ab+h(a+b),
\qquad
\mu-h\ge ab-h^2=\tau+xy-\tau^2\ge\frac23\tau.
\]

These estimates retain arbitrary splitting of the light mass into parts.

## Uniform heavy incidence

If both heavy parts are singletons, their cross orientation is uniform. Otherwise one is the unique missing-pair part and the other is a singleton. Their two cross arcs are either uniform or mixed; these exhaust the possibilities for exactly one missing pair.

In the uniform case, the receiving heavy part, of mass \(\beta>1/3\), has every label's score at most \(h\). Let its weighted mean score be \(m_\beta\le h\). Conditional Jensen between that part and its complement gives

\[
V\ge\frac{\beta}{1-\beta}(\mu-m_\beta)^2
\ge\frac{\beta}{1-\beta}(\mu-h)^2
>\frac29\tau^2.
\]

Consequently \(C+9V/8>0\). This argument also covers two heavy singletons outside a light missing-pair part. It does not assume that individual endpoints inside a receiving part have equal scores.

## Mixed heavy incidence

The remaining configuration has the paired mass \(a=s+z\), singleton mass \(b\), and cross arcs

\[
c\to B\to M,
\qquad w_M=s,\quad w_c=z,\quad w_B=b.
\]

The local names choose the receiving endpoint as \(M\); this is a relabeling for the variance proof, not an additional marked-score hypothesis. The score intervals are

\[
d_M\le h,\qquad d_c\ge b,\qquad s\le d_B\le s+h.
\]

Let \(W=a+b\) and \(G=b-h\). The weighted variance identity on these three heavy-part labels gives

\[
WV\ge
sz(d_M-d_c)^2+sb(d_M-d_B)^2+zb(d_c-d_B)^2.
\]

Indeed, the sum on the right equals \(W\) times their variance about their own weighted mean, which is at most \(W\) times their contribution about the global mean. The other labels contribute nonnegatively to \(V\).

The three score intervals imply the independent lower bounds

\[
\boxed{
WV\ge\mathcal Q:=szG^2+sb(s-h)_+^2+zb(G-s)_+^2.
}
\]

The full mean and all light splitting have disappeared from this sufficient estimate. The required remaining scalar inequality is

\[
\boxed{
9\mathcal Q-24(a+b)xy(x+y)\ge0
}
\]

on the closed domain

\[
x,y\ge0,\qquad x+y\le\frac13,\qquad
0\le s\le\frac13+x,
\]

with \(a=1/3+x\), \(b=1/3+y\), \(h=1/3-x-y\), and \(z=a-s\). The exact certificate described next proves this quartic inequality on the entire domain. It follows that

\[
\frac98V\ge\frac{9\mathcal Q}{8(a+b)}\ge3xy\tau\ge-C,
\]

which completes the mixed case and the joint theorem. The certificate includes zero endpoints and zero light mass. The denominator \(a+b\) stays positive throughout.

## Exact quartic certificate

The two planes \(s=h\) and \(s=G\) divide the domain into four closed convex rational polytopes. On each cell the positive-part squares in \(\mathcal Q\) are fixed ordinary polynomial expressions. Every cell is covered by a finite collection of rational tetrahedra.

For a tetrahedron with vertices \(v_0,\ldots,v_3\), substitute

\[
(x,y,s)=\sum_{j=0}^3t_jv_j,
\qquad t_j\ge0,\qquad\sum_jt_j=1.
\]

Constants in every affine form are homogenized with \(\sum_jt_j\). The resulting homogeneous quartic is expanded as

\[
\sum_{|\alpha|=4}c_\alpha t^\alpha.
\]

Every retained terminal tetrahedron has all \(c_\alpha\ge0\), checked with exact rational arithmetic. Positive multinomial factors distinguish these ordinary monomial coefficients from the normalized Bernstein coefficients, so their signs agree. Nonnegative coefficients prove the scalar inequality on that entire tetrahedron; a finite sample of parameter values is not used for the proof.

The [initial constructor](pair-variance-extension-check.py) enumerates cell vertices by exact active-constraint intersections and forms a fan from the cell center to each facet and from each facet center to its edges. The four cells have respectively 16, 12, 24, and 22 initial tetrahedra. It then uses centroid subdivision to depth three. The [initial record](pair-variance-extension-check.json) retains 178 certified terminal tetrahedra and 64 unresolved terminal tetrahedra after checking 298 nodes. Its status is explicitly incomplete. A negative coefficient at that stage is not a disproof of the quartic or a template counterexample.

The [continuation constructor](pair-variance-extension-resume.py) reads that exact frozen record and operates only on its 64 unresolved leaves. Longest-edge bisection produces 132 additional certified leaves after checking 200 nodes. The [continuation record](pair-variance-extension-resume.json) has zero remaining leaves and zero quartic obstructions. The complete proof consists of the initial 178 accepted leaves together with these 132 replacements: 310 terminal tetrahedra in total. All four cells, including \(x+y=0\), are covered. No restriction to an interior or small-excess subregion is imposed.

## Incoming consequence

Return to an arbitrary designated endpoint of the missing pair, with weight \(s>0\), outgoing score \(p<s\), and incoming tail mass \(u\). Every incoming label has score at least \(s\). The [two-group variance argument](quantitative-pair-incoming.md) gives

\[
V\ge\frac{su}{s+u}(s-p)^2.
\]

For \(u=0\), the right side is zero and the statement is direct. Substitution into the joint theorem proves the displayed incoming bound with coefficient \(15/8\), without any heavy-part restriction.

If \(z\le5su/[8(s+u)]\), it pays the target \(3z(s-p)^2\). Strictness follows from the positive moment-square term when \(Q\ne N^2/3\); at \(Q=N^2/3\), the [small-part-moment theorem](quantitative-pair.md) supplies strictness under \(s,z>0\), \(p<s\). Positive \(z\) automatically excludes \(u=0\) from this sufficient region. Homogeneity gives exactly the stated factors of \(N\).

## Exploratory reduction and limit

Before constructing the quartic certificate, an independent analyst obtained a purely scalar proof for \(\tau\le1/12\). With \(D=\mu-h\), the raw variance contributions of \(M\) and \(B\) give

\[
V\ge sD^2+b(D-s)_+^2
\ge D^3-\frac{D^4}{4b}.
\]

Here \(D\ge\tau(1-\tau)\) and \(D\le ab\), so

\[
\frac98V\ge
\frac98\tau^3(1-\tau)^3
\left(\frac{11}{12}-\frac\tau4\right)
\ge\frac34\tau^3+\frac{1937}{73728}\tau^3
\]

for \(\tau\le1/12\). This already pays \(3xy\tau\). The final quartic certificate proves the entire mixed domain independently of that cutoff, so the preliminary region is retained only as the analytic route to the full result.

The new theorem does not itself prove the unrestricted quantitative bound \(5N^3/9-F\ge3z(s-p)^2\). Outside its new global incoming threshold and the preceding sufficient regions, additional incidence information or a different argument is still required. No orientation or weight optimization search was run, and no candidate violating the target was produced.

## Review and resource

The mixed-case variance reduction and all score intervals were independently checked analytically before certificate construction. The [independent review](pair-variance-extension-review.md), [verifier](pair-variance-extension-review.py), and [result](pair-variance-extension-review.json) pass the complete theorem and certificate chain. The verifier imports no producer module. It independently reconstructs cell vertices by Cramer's rule, facet polygons by planar convex hulls, and the covering fan from an interior point. It then verifies both subdivision trees, consuming each terminal leaf exactly once and checking positive volumes and exact child-volume conservation. This establishes coverage and nonoverlapping interiors by the subdivision geometry, rather than relying only on a volume sum.

The four cells have volumes \(5/972,1/972,23/1944,13/1944\), summing to the independently integrated domain volume \(2/81\). They have respectively 75, 70, 83, and 82 final certified leaves. On all 310 leaves, independently written integer expansion checks all 10,850 homogeneous coefficients: 10,636 are positive and 214 are zero.

The initial exact construction used 0.251483 total process CPU seconds and 22,609,920 bytes maximum RSS. The continuation used 0.174495 total process CPU seconds and 23,330,816 bytes maximum RSS. Aggregate producer CPU was 0.425978 seconds. Both executions completed normally; the initial incomplete status was a retained certificate limitation, not an execution failure or a failed theorem. The independent verifier passed on its first and only run, using 0.154908 total process CPU seconds and 27,164,672 bytes maximum RSS. Aggregate computation across construction and independent verification was 0.580886 CPU seconds. No prior artifact was modified.

The construction commands are sequential because the continuation hashes and reads the initial record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/pair-variance-extension-check.py",run_name="__main__")'
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/pair-variance-extension-resume.py",run_name="__main__")'
```

Each command overwrites its own result JSON. Reconstructing the initial record changes its timing fields and hash, so both commands must be run when rebuilding this proof chain. To verify the frozen complete certificate directly, preserving every theorem record, use the independent verifier with a temporary output path:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-extension-review.py --output /private/tmp/pair-variance-extension-review-replay.json
```
