# Local exclusion around a balanced cycle

## Theorem

Let a finite complete tournament have nonnegative real weights \(w_i\) of total mass \(N>0\). Suppose three labels form a directed cycle \(C\), and

\[
\sum_{i\in C}\left|w_i-\frac N3\right|
+\sum_{i\notin C}w_i\le\frac{N}{30}.
\]

For every designated arc \(M\to c\), put \(s=w_M\), \(z=w_c\), and \(p=d_M-z\). Then the [designated-arc target](two-mark-collapse-reduction.md) holds:

\[
\boxed{
S\ge\frac49N^3+3z\{p^2-(p-s)_+^2\},
\qquad S=\sum_iw_i^3+3\sum_iw_id_i^2.
}
\]

The radius \(1/30\) is a sufficient explicit constant; optimality is not claimed. The number of labels, their smaller weights, and all arcs incident to labels outside the cycle are unrestricted. The proof removes small labels by weight transfer while keeping every orientation fixed. It reduces any alleged violation to a matching boundary or a tournament with at most four positive labels, whose inverse split is already excluded.

Thus a counterexample obtained by this inverse-split construction must lie outside this neighborhood of every balanced positive cycle in its collapsed tournament. This local statement does not prove the global designated-arc target or a global stability estimate. The [independent review](two-mark-local-review.md) checks the transfer argument and all endpoint cases.

## Normalized objective

Normalize \(N=1\) and put \(v_i=1/3\) for \(i\in C\), and zero otherwise. Write

\[
\eta=\|w-v\|_1\le\frac1{30}.
\]

The optimized inverse-split numerator is the continuous function

\[
\mathcal F(w)=1-S(w)+3z\{p^2-(p-s)_+^2\}.
\]

The matching endpoint already excludes \(p\ge s\); \(p=0\) or \(z=0\) needs only the ordinary tournament theorem. Therefore an alleged violation \(\mathcal F(w)>5/9\) must have

\[
0<p<s,\qquad z>0.
\]

On this open region, write \(G(w)=3zp^2\), so \(\mathcal F=1-S+G\). All derivatives below are derivatives of the homogeneous polynomials in the ambient weight coordinates. A transfer between two weights keeps the total fixed, so the derivative of \(N^3\) cancels along that transfer.

## Energy gradient

Direct differentiation gives

\[
\partial_i S(w)=3w_i^2+3d_i^2
+6\sum_{k\to i}w_kd_k.
\]

For a heavy cycle label \(j\in C\),

\[
\partial_jS(v)=\frac43.
\]

For a label \(i\notin C\), let \(k\in\{0,1,2,3\}\) count its outneighbors in \(C\). Its score at \(v\) is \(k/3\), and it receives arcs from the other \(3-k\) cycle labels. Hence

\[
\partial_iS(v)=\frac{k^2-2k+6}{3}\ge\frac53,
\qquad
\partial_iS(v)-\partial_jS(v)\ge\frac13.
\]

These comparisons hold for every orientation outside the specified cycle, including the marked labels.

Every entry of the Hessian of \(S\) lies in \([0,6]\) on the probability simplex. On the diagonal,

\[
\partial_i^2S=6\left(w_i+\sum_{k\to i}w_k\right)\le6.
\]

For distinct labels with \(i\to j\),

\[
\partial_j\partial_iS
=6\left(d_i+\sum_{k\to i,\ k\to j}w_k\right)\le6.
\]

The outgoing neighbors of \(i\) and the common incoming neighbors of \(i,j\) are disjoint. Symmetry handles the opposite arc. For \(\Delta=w-v\), the coordinates sum to zero. Subtracting 3 from a Hessian row therefore leaves its scalar product with \(\Delta\) unchanged and bounds its absolute value by \(3\|\Delta\|_1\). Integration along the segment from \(v\) to \(w\) gives \(|\partial_iS(w)-\partial_iS(v)|\le3\eta\), uniformly in the label and support size. Thus, for every outside donor \(i\) and cycle recipient \(j\),

\[
\partial_iS(w)-\partial_jS(w)
\ge\frac13-6\eta.
\]

## Gain gradient

Define \(\alpha_i=1\) when \(M\to i\) and \(i\ne c\), and zero otherwise. In particular, \(\alpha_M=\alpha_c=0\), and \(p=\sum_i\alpha_iw_i\). Then

\[
\partial_iG(w)=3p^2\mathbf 1_{i=c}+6zp\alpha_i.
\]

Choose any positive donor \(i\notin C\) other than \(c\), and a recipient \(j\in C\). Write \(\varepsilon=\sum_{i\notin C}w_i\). The cycle deviations sum to \(-\varepsilon\), so their absolute deviations sum to at least \(\varepsilon\). Consequently \(\varepsilon\le\eta/2\).

If \(c\notin C\), its weight is at most \(\eta/2\). Neither endpoint of this transfer is \(c\), so

\[
|\partial_iG(w)-\partial_jG(w)|\le6zp\le3\eta.
\]

If \(c\in C\), then \(p(v)=0\) for any arc in the open region under consideration. When \(M\in C\), the designated arc is its unique outgoing arc within the three-cycle. When \(M\notin C\), its weight is at most \(\eta/2\), whereas each cycle weight is at least \(1/3-\eta>\eta/2\). An additional outgoing cycle neighbor other than \(c\) would therefore force \(p>s\), contrary to the open-region hypothesis. In both cases only outside weights contribute to \(p(w)\), giving \(p(w)\le\varepsilon\le\eta/2\).

When \(j\ne c\), the gain derivative difference is at most \(6zp\le3\eta\). When \(j=c\), the difference is \(6zp\alpha_i-3p^2\). These nonnegative terms are subtracted, so

\[
|\partial_iG(w)-\partial_jG(w)|
\le\max(6zp,3p^2)\le3\eta.
\]

This includes a transfer into \(c\) itself. The bounds allow \(M\) to be an outside donor, an outside label not yet removed, or a cycle recipient.

## Removing the outside weight

Transfer mass from a positive \(i\notin C\), \(i\ne c\), to any \(j\in C\). While \(0<p<s\), the directional derivative satisfies

\[
\frac{d\mathcal F}{dt}
=\partial_iS-\partial_jS+\partial_jG-\partial_iG
\ge\frac13-9\eta
\ge\frac1{30}>0.
\]

The transfer cannot increase the distance from \(v\): the donor's absolute difference decreases by exactly the transferred mass, while the recipient's absolute difference increases by at most that mass. All intermediate vectors therefore remain in the same closed \(1/30\) neighborhood. They keep the three cycle weights positive and keep \(z\) positive; an outside target \(c\) is never removed.

Continue until either the donor reaches zero or the open condition \(0<p<s\) reaches a boundary. The latter boundary has \(p=0\) or \(p=s\), since both are continuous affine functions along each transfer. It is already excluded by the ordinary or matching theorem. The objective is continuous there and has strictly increased, so it cannot be reached starting from an alleged violation.

Otherwise remove that zero donor and repeat. There are finitely many labels. If an outside marked label \(M\) would disappear, its weight \(s\) reaches zero and therefore the same boundary is reached first or simultaneously; it creates no extra case.

After all possible removals, the positive tournament has only the three cycle labels and possibly the outside target \(c\). Its optimized inverse split has at most five positive labels and is legal by the general collapse construction. The existing [five-label theorem](five-label-bound.md), or the stronger [seven-label adjacent-pair theorem](seven-label-adjacent.md), bounds it by \(5/9\). This again contradicts an alleged violation that has increased throughout the transfer.

This proves the normalized theorem. Homogeneity restores arbitrary positive total mass. Zero total gives the separate trivial zero identity without any normalization.

## Check and limitation

The proof supplies an explicit neighborhood at unrestricted finite support. The gradient estimates and monotone distance argument do not depend on a finite sample of weights or arcs. The [exact check](two-mark-local-check.py) uses rational arithmetic on 80 actual tournaments with 4–8 labels, including weight vectors on the radius boundary. It checks 120 baseline gradient patterns, 240 Hessian evaluations, 80 finite-difference cubic identities, and 1,280 designated-arc transfer paths. The paths contain 839 positive transfers and finish at 1,168 closed-boundary endpoints and 112 small-support endpoints. Every reconstructed objective respects the density bound. These fixtures calibrate the formulas and implementation; the proof covers arbitrary finite support.

The [record](two-mark-local-result.json) also reads the twelve previously retained search points and computes their minimum normalized distance over every directed triangle on their labels. It does not run another search. The concentrated best points at collapsed sizes 7, 8, 9, 10, and 11 have distances \(1/72,7/360,11/360,1/36,11/360\), respectively, all at most \(1/30\). The size-12 best has distance \(11/180\), and all six distributed records lie outside this neighborhood. Thus five of the six concentrated best points belong to a region now excluded analytically, while the local theorem makes no classification claim for the other seven records.

One successful verification run used 0.536027 CPU seconds and 23,445,504 bytes of peak resident memory, within a ten-second and 200 MB allocation. There was no failed run, stochastic search, native solver, or dependency installation. The independent proof review required no code execution. The checker source SHA-256 is `35ba3660f8b3ba7f5a9b9971ddbfa97fb8de4d4f94a18de732b520a4df09a700`; the result pins the previously frozen search result rather than modifying it.

From the repository root, reproduce the bounded verification without overwriting the saved result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python - <<'PY'
import json
import resource
import runpy

resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
check = runpy.run_path('research/weighted-template-counterexample/work/two-mark-local-check.py')
print(json.dumps({'counter': check['fixtures'](),
                  'retained_search_distance': check['retained_distances']()}, indent=2))
PY
```
