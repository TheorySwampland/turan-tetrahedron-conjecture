# Independent middle cube certificate review

The independent arithmetic audit passes for the entire closed mass box

\[
s>0,\qquad \frac{12}{25}s\le p\le s,\qquad
s\le u\le2s,\qquad 0\le z\le\frac s2.
\]

It establishes

\[
B_{**}\ge\frac49(s+z+u+p)^3+3zp^2,
\]

where

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2
 +\frac{3[z(u+p)+u(s+p)]^2}{u+p+z}.
\]

This is a scalar certificate. Its application to actual templates depends separately on the endpoint-cube reduction and boundary analysis. The audit does not assume that fractional atom flows are realizable tournament orientations.

## Independent construction

The [review source](endpoint-cube-middle-review.py) imports no producer or shared mathematical helper. It first normalizes \(s=1\), then multiplies every weight by fifty:

\[
S=50,\qquad P=50-26a,\qquad U=50+50b,\qquad Z=25c.
\]

All initial polynomial operations therefore use integer coefficient dictionaries written specifically for this review. The expanded integer quartic is divided by \(50^4\) to obtain

\[
Q(a,b,c)=9(u+p+z)
\left(B_{**}-\frac49N^3-3zp^2\right).
\]

The reviewer independently reconstructs all thirty-one nonzero power coefficients and compares them exactly with the producer's record.

The Bernstein conversion uses a different mechanism from the producer. It constructs the one-variable polynomials

\[
\binom4i x^i(1-x)^{4-i},
\]

takes their tensor products, and solves for their coefficients by triangular elimination in the ordinary power basis. The final expanded residual is zero. This supplies an exact identity

\[
Q(a,b,c)=
\sum_{i,j,k=0}^{4}\gamma_{ijk}
\binom4i a^i(1-a)^{4-i}
\binom4j b^j(1-b)^{4-j}
\binom4k c^k(1-c)^{4-k}.
\]

All 125 reconstructed coefficients agree with the producer: 121 are positive and four are zero. The zero indices are

\[
(0,0,0),\quad(0,0,1),\quad(0,1,0),\quad(1,0,0).
\]

Every basis function is nonnegative on \([0,1]^3\), so the identity proves \(Q\ge0\) on the complete box. These four zero coefficients are not asserted to describe the polynomial's entire zero set. The affine coordinate map

\[
\frac ps=1-\frac{13}{25}a,\qquad
\frac us=1+b,\qquad \frac zs=\frac c2
\]

covers precisely the displayed mass box after normalization, including all boundary values. Since \(u+p+z>0\), clearing the denominator preserves the inequality. Homogeneity restores arbitrary \(s>0\).

## Additional analytic identity

The same invocation independently checks four identities supporting the reviewer's stationary-branch argument. These checks were added before the only invocation; there was no supplemental run.

Write \(H=p+z\), \(k=pz\), \(D=u+H\), and

\[
C_0=s^3+u^3+H^3+3sH^2
 +\frac{3u^2(s+H)^2}{u+H}-\frac49(s+u+H)^3.
\]

The first identity is

\[
B_{**}-\frac49N^3-3zp^2
=C_0+\frac{3k}{D}\left[u(2s+z)-H^2-p^2\right].
\]

The second expands \(9(u+H)C_0\) after \(s=1\) and \(u=1+c\). The third substitutes \(H=1+d\), \(c=dt\), giving

\[
9(u+H)C_0
=d^2(t-2)^2[9+d(t+7)]+d^4K(t),
\]

where the fourth identity is

\[
K(t)=5t^4-7t^3+3t^2-7t+5
=(t-1)^2(5t^2+3t+5)-t^2.
\]

The signs and domain splits accompanying these identities are analytic. They establish the stronger stationary-only conclusion for \(s\ge p>0\), \(u\ge s\), \(0\le z\le s/2\), and

\[
\lambda=\frac{z(u+p)+u(s+p)}{u+p+z}\le u.
\]

They are logically separate from the full-box Bernstein certificate used in the main assembly. In particular, checking the identities does not by itself check the analytic sign argument.

## Prose alignment

The complete [primary scalar note](endpoint-cube-middle.md) has received a final analytic and source-to-prose read. Its coefficient identity, normalized box, positive denominator, boundary coverage, coefficient counts, and resource accounting agree with the sources and stored results.

The additional stationary argument also passes. For \(H\le s\), both the displayed baseline terms and the correction bracket are nonnegative. For \(s<H\le3s/2\), the \(t\)-split at \(3/2\) proves \(C_0>0\), using the stated \(27/16\), \(47/16\), and \(89/4\) constants. The identities \(k-sd=(s-p)(s-z)\) and \(\lambda\le u\iff k\le u(u-s)\) force \(u-s>2d/3\), which makes the correction bracket positive. The note correctly retains the large-group loss as a separate obligation and identifies this appendix as unnecessary for the main full-box application.

The primary note's historical producer wrapper includes an inert environment-variable misspelling and an active bytecode-suppression variable. This is disclosed consistently and is not treated as a failed mathematical invocation. The reviewed primary-note hash is pinned below; this prose inspection caused no further mathematical execution.

## Resource and provenance

The predeclared independent allowance was one mathematical process CPU second and 200,000,000 bytes peak resident memory, with one worker. The review source installs a hard one-second CPU limit immediately after importing the standard resource module and before its arithmetic or file-processing imports. The first and only mathematical invocation passed. It recorded 0.035067 process CPU seconds before export, including startup and imports, and 22,577,152 bytes peak RSS. There were no failed mathematical invocations, retries, scans, solvers, or package installations. An initial document-writing tool call had a JavaScript quoting error before any command or file write; it did not execute mathematics.

The [review result](endpoint-cube-middle-review.json) stores every reconstructed Bernstein coefficient, both coefficient-count reconciliations, the zero residual, the four additional identity names, source/data hashes, and the resource record. Input hashes are checked before and after the audit. The producer source, producer result, shared producer dependency, and earlier research records were not changed.

The exact invocation from the repository root was:

~~~sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/endpoint-cube-middle-review.py
~~~

The source refuses to overwrite an existing result. A future replay can preserve this record by supplying a new output path:

~~~sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/endpoint-cube-middle-review.py /private/tmp/endpoint-cube-middle-review-replay.json
~~~

The producer separately recorded one successful invocation using 0.034820 process CPU seconds and 23,085,056 bytes peak RSS. The producer and independent reviewer therefore have a combined recorded pre-export process CPU of 0.069887 seconds. Export and teardown lie outside these snapshots; the reviewer's hard CPU limit remains active through them.

| File | SHA-256 |
| --- | --- |
| [Primary scalar note](endpoint-cube-middle.md) | 8cd8a036f06e6dee40d150f44dfb1c9bf85b581b2756699c1c4793a602b26206 |
| [Producer source](endpoint-cube-middle.py) | 19d63ea47b9f9ee07a3b07e42794dcf4f371bee8bd44966438a7dd8ac1f57678 |
| [Producer result](endpoint-cube-middle-result.json) | dffd6b1b4b430cc7f28792483ee80e9f12b82351c1eecfaaf44f76aad1c6a5ad |
| [Producer helper](quantitative-pair-check.py) | 19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797 |
| [Review source](endpoint-cube-middle-review.py) | 9a6a1d3d4868df430c039bf0f20a5fef2b127f6145b900ba8dba91efd0ff58b6 |
| [Review result](endpoint-cube-middle-review.json) | 31178d1073e6130eeb974aea5972739110ae1251dcec3478e59dfaa35758de20 |
