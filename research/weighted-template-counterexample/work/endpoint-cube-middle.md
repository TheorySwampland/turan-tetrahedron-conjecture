# Middle endpoint inequality

The unconstrained pooled-score minimum satisfies

\[
B_{**}\ge\frac49N^3+3zp^2
\tag{1}
\]

throughout the closed real mass region

\[
s>0,\qquad \frac{12s}{25}\le p\le s,\qquad
s\le u\le2s,\qquad0\le z\le\frac s2,
\]

where \(N=s+u+p+z\) and

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2
 +\frac{3[z(u+p)+u(s+p)]^2}{u+p+z}.
\]

This is a scalar inequality on the entire stated box after normalization; it does not require that its unconstrained minimizing scores have a common actual realization. The [endpoint hexagon argument](endpoint-hexagon.md) supplies the separate actual-group bridge used by the [full designated-arc assembly](endpoint-cube.md).

## Exact box certificate

By homogeneity set \(s=1\), and use the bijective coordinates

\[
p=1-\frac{13}{25}a,\qquad u=1+b,\qquad z=\frac c2,
\qquad(a,b,c)\in[0,1]^3.
\]

Let \(D=u+p+z>0\). Clearing the positive denominator gives the polynomial

\[
\begin{aligned}
G={}&9D\left(1+z^3+u^3+p^3+3(z+p)^2-3zp^2\right)\\
&+27\left[z(u+p)+u(1+p)\right]^2-4D(1+D)^3\\
={}&9D\left(B_{**}-\frac49N^3-3zp^2\right).
\end{aligned}
\]

The [exact source](endpoint-cube-middle.py) expands this polynomial into 31 nonzero power coefficients and converts it to tensor Bernstein degree \((4,4,4)\). For power coefficients \(g_\ell\), the conversion is

\[
b_k=\sum_{\ell\le k}g_\ell
 \prod_{j=1}^3\frac{\binom{k_j}{\ell_j}}{\binom4{\ell_j}},
\qquad k\in\{0,1,2,3,4\}^3.
\]

Thus, identically,

\[
G(a,b,c)=\sum_k b_k
\prod_{j=1}^3\binom4{k_j}x_j^{k_j}(1-x_j)^{4-k_j},
\quad (x_1,x_2,x_3)=(a,b,c).
\]

All 125 coefficients in the [complete result](endpoint-cube-middle-result.json) are nonnegative: 121 are positive and four are zero. Every basis factor is nonnegative on the closed cube. This proves \(G\ge0\), hence (1), on the whole mass region. No subdivision, grid, optimization, or sample-based sign inference is used.

An independently written [review program](endpoint-cube-middle-review.py) reconstructs the rational polynomial, agrees with all 31 power coefficients and all 125 Bernstein coefficients, and converts the entire tensor expansion back to the original polynomial with zero residual. Its [record](endpoint-cube-middle-review.json) and [analytic review](endpoint-cube-middle-review.md) distinguish coefficient verification from the actual-template reduction.

## Additional stationary inequality

A separate analytic argument proves a larger, conditional scalar region. Suppose

\[
0<p\le s,\qquad u\ge s,\qquad0\le z\le s/2,
\qquad
\lambda=\frac{z(u+p)+u(s+p)}{u+p+z}\le u.
\]

Then (1) still holds, without an upper bound on \(u\) or a lower ratio bound on \(p/s\). This statement concerns \(B_{**}\) alone; for actual groups with \(u>2s\), the separate loss \(\Phi\) still needs to be paid. The full assembly uses the box certificate above and does not rely on this appendix.

Put \(H=p+z\), \(k=pz\), \(D=u+H\), and define

\[
C_0=s^3+u^3+H^3+3sH^2
 +\frac{3u^2(s+H)^2}{u+H}-\frac49(s+u+H)^3.
\]

Exact expansion gives

\[
B_{**}-\frac49N^3-3zp^2
=C_0+\frac{3k}{D}\left[u(2s+z)-H^2-p^2\right].
\tag{2}
\]

First, \(C_0\ge0\) whenever \(u\ge s\) and \(H\le3s/2\). Normalize \(s=1\), write \(u=1+c\), and let \(h=H\). Then

\[
\begin{aligned}
9(u+h)C_0={}&(h-1)^2(h+1)(5h+13)
-c(h-1)(7h^2+10h+19)\\
&+3c^2(h^2-h+3)+(8-7h)c^3+5c^4.
\end{aligned}
\tag{3}
\]

For \(0\le h\le1\), all displayed terms are nonnegative. Otherwise write \(h=1+d\), where \(0<d\le1/2\), and \(c=dt\). The same polynomial equals

\[
d^2(t-2)^2[9+d(t+7)]+d^4K(t),
\]

where

\[
K(t)=5t^4-7t^3+3t^2-7t+5
=(t-1)^2(5t^2+3t+5)-t^2.
\tag{4}
\]

If \(0\le t\le3/2\), dropping nonnegative terms gives a lower bound

\[
d^2[9(2-t)^2-d^2t^2]
\ge\frac{27}{16}d^2>0.
\]

Indeed \(9(2-t)^2-t^2/4\) decreases on this interval and has value \(27/16\) at its right endpoint. If \(t\ge3/2\), then \(K(3/2)=47/16\), \(K'(3/2)=89/4\), and \(K''(t)=6(10t^2-7t+1)>0\); hence \(K(t)>0\). This proves the claim about \(C_0\).

It remains to check the bracket in (2). If \(H\le s\), it is at least \(sz\ge0\). Otherwise put \(H=s+d\), so \(0<d\le s/2\). Since \(p\le s\) and \(z\le s/2\), one has \(z\in[d,s/2]\), and the identity \(k-sd=(s-p)(s-z)\ge0\) gives \(k\ge sd\). The condition \(\lambda\le u\) is exactly

\[
k\le u(u-s).
\]

Writing \(u=s+c\), these inequalities imply \(c>2d/3\): the opposite inequality would give \(c(s+c)\le8sd/9<sd\). Therefore

\[
\begin{aligned}
u(2s+z)-H^2-p^2
&\ge c(2s+d)-d(s+d)\\
&>\frac{d(s-d)}3>0.
\end{aligned}
\]

Both terms of (2) are nonnegative, proving the additional statement. The independent exact review also verifies all four identities (2)–(4), including the intermediate \(d,t\) substitution. The reviewer derived this appendix analytically; the parent analyst separately checked its case split and signs. This proof contribution is distinct from that reviewer's independent reconstruction of the producer's Bernstein certificate.

## Resource and provenance

The producer's first and only mathematical invocation passed, recording 0.034820 process CPU seconds before export and peak RSS 23,085,056 bytes. The independent verifier's first and only invocation recorded 0.035067 seconds before export and 22,577,152 bytes. The combined recorded CPU is 0.069887 seconds. Both figures include startup and imports through the resource sample, and exclude final serialization and teardown. There were no failed mathematical runs, retries, parameter scans, optimization calls, or dependency installations.

The producer's exact command from the repository root was

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHECACHEPREFIX=/private/tmp/turan-pycache PYTHONDONTWRITEBYTECODE=1 uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(4,4)); runpy.run_path("research/weighted-template-counterexample/work/endpoint-cube-middle.py",run_name="__main__")'
```

The historical command includes an inert misspelling, `PYTHONPYCACHECACHEPREFIX`; `PYTHONDONTWRITEBYTECODE=1` independently prevented bytecode writes. This did not change the mathematics or cause a failed invocation. The four-second CPU limit was installed before the local mathematical source was loaded. The verifier installed a one-second limit before its arithmetic imports; its exact command and measured record are retained in its review.

The producer writes a fixed result path; preserve the retained result before reproducing it. The frozen polynomial helper was imported without invoking its main routine. File hashes are

| Artifact | SHA-256 |
| --- | --- |
| Producer | `19d63ea47b9f9ee07a3b07e42794dcf4f371bee8bd44966438a7dd8ac1f57678` |
| Producer result | `dffd6b1b4b430cc7f28792483ee80e9f12b82351c1eecfaaf44f76aad1c6a5ad` |
| Frozen helper | `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797` |

No earlier proof source or result was edited, and this subtask made no commit.
