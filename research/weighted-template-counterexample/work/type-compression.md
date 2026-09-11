# Compression within a tail type

## Result

Consider the general adjacent-missing-pair class, with missing pairs \(ab,ac\), arc \(b\to c\), core weights \(x,y,z\), and a complete tournament on the tail. Let \(t\) be the total tail mass. A tail label has type \(\sigma\in\{0,1\}^3\), where a one means that the corresponding core label points toward it. Define

\[
L_\sigma=\sum_{j\in\{a,b,c\}:\,\sigma_j=0}w_j.
\]

Thus \(L_\sigma\) is the outgoing mass from a type-\(\sigma\) label into the core.

**Compression theorem.** If \(2L_\sigma\ge t\), all positive labels of type \(\sigma\) can be replaced by one of them, carrying their total mass, while keeping all core weights, all other type masses, and all surviving pair directions fixed, without lowering the best legal saturated numerator. Every step that removes a positive label strictly increases that numerator.

The condition and conclusion are valid at arbitrary finite support and for nonnegative real weights. The theorem applies separately to every type satisfying the condition. It preserves the actual weighted tail and its directions; it does not replace group moments by independently chosen numbers.

**Density corollary.** If at most four tail types are positive and every positive type satisfies \(2L_\sigma\ge t\), the original template has density at most \(5/9\). After compression there are at most seven positive labels and at most two missing pairs, so the [seven-label adjacent-pair theorem](seven-label-adjacent.md) applies. If some type initially contains two positive labels, the original density is strictly smaller than \(5/9\).

This is a conditional exclusion across multiple type supports. It does not exclude any additional entire two-type family at unrestricted weights. The [independent review](type-compression-review.md) checks the interpolation, repair, and finite-support reduction. The private \(001/101\) application is developed further in the separate private-tail analysis.

## Exact repair and dependence on a type

Write \(F_*\) for the maximum numerator at the given weighted orientation. The [adjacent-pair reduction](adjacent-two-type.md) proves that all eligible distinct triples can be retained except for a minimum cover of the tetrahedra consisting of the core and one type-\(101\) label. Its exact penalty is

\[
P=6\min\{xyz,\ \min(xy,xz,yz)h_{101}\},
\]

where \(h_{101}\) is that type's total mass. An arbitrary admissible subtemplate has numerator at most \(F_*\). The penalty depends on type mass, and hence stays constant during every transfer inside a fixed type. A single minimizing repair cover can be used throughout the transfer, including its endpoints and any tie between covers.

The core contribution to \(F_*\), apart from terms affine in the individual weights of a fixed type \(\sigma\), is exactly

\[
3L_\sigma Q_\sigma,
\qquad Q_\sigma=\sum_{i\text{ of type }\sigma}w_i^2.
\]

Terms involving a different type are directed cross flows. Under the transfer of weight between two fixed labels in \(\sigma\), every such flow is affine. All other nonlinear terms are contained in the ordinary saturated tail numerator

\[
F_{\rm tail}=t^3-\sum_iw_i^3-3\sum_iw_ie_i^2,
\qquad e_i=\sum_{i\to j\text{ in tail}}w_j.
\]

These facts hold for any number of positive types. They follow by sorting the repeated and distinct core contributions, or directly from the general saturation formula.

## Endpoint interpolation

Take two positive labels \(i,j\) of the same type, oriented \(i\to j\). Fix their combined weight \(r\), and put \(w_i=v,w_j=r-v\). Keep every other weight and every arc fixed. Partition the other tail labels into four classes, with masses

\[
\begin{array}{c|c}
\text{Direction relative to }i,j&\text{Mass}\\\hline
i\to k,\ j\to k&A\\
k\to i,\ k\to j&B\\
i\to k\to j&C\\
j\to k\to i&D
\end{array}
\qquad A+B+C+D=t-r.
\]

Define

\[
\Lambda=2A+C-D+2L_\sigma.
\]

The dependence of the tail numerator plus \(3L_\sigma Q_\sigma\) on \(v\), after omitting affine terms, is

\[
3(r+2A+C-D+2L_\sigma)v^2-3v^3.
\]

For example, the two moving tail scores are \(e_i=r-v+A+C\) and \(e_j=A+D\). An outside score changes with slope \(-1\) on class \(C\), with slope \(+1\) on class \(D\), and is constant on the other two classes. Substituting these scores into \(F_{\rm tail}\) gives the displayed quadratic and cubic coefficients.

Subtracting the linear interpolation between endpoints therefore gives the exact identity

\[
\boxed{
F_*(v)-\left(\frac{r-v}{r}F_*(0)+\frac vr F_*(r)\right)
=3v(r-v)(v-\Lambda).
}
\]

Equivalently, if \(\alpha,\beta\) are the two labels' outgoing masses in the remaining tail and \(\gamma\) is the mass in \(j\to k\to i\), then \(\Lambda=\alpha+\beta-2\gamma+2L_\sigma\). This notation gives the same four class coefficients \(2,0,1,-1\).

Since

\[
2A+C-D\ge-(t-r),
\qquad
\Lambda\ge2L_\sigma-t+r,
\]

the hypothesis \(2L_\sigma\ge t\) gives \(\Lambda\ge r\). For \(0<v<r\), the boxed difference is strictly negative. Thus at least one endpoint has strictly larger numerator. Choose that endpoint and delete the zero-weight label. Its remaining arcs and core incidence are inherited from the original tournament.

The total tail mass, every type mass, and \(L_\sigma\) are unchanged, so the condition persists. Repeating removes all but one positive label in that type after finitely many strict improvements. Applying this argument to each qualifying type proves the compression theorem. Zero-weight labels can be deleted initially. If a core weight or the whole tail is zero, the density corollary also follows directly from the previously proved matching or smaller-support case.

## Exclusion condition by type

The outgoing core masses are explicit:

| Type | \(L_\sigma\) |
| --- | --- |
| \(000\) | \(x+y+z\) |
| \(001\) | \(x+y\) |
| \(010\) | \(x+z\) |
| \(011\) | \(x\) |
| \(100\) | \(y+z\) |
| \(101\) | \(y\) |
| \(110\) | \(z\) |
| \(111\) | \(0\) |

In particular, a counterexample with at most four positive types must contain a positive type for which \(2L_\sigma<t\). A positive \(111\) group cannot satisfy the compression condition when \(t>0\).

For \(001/101\), the single condition \(2y\ge t\) suffices to compress both types and exclude the entire weight region. If only \(2(x+y)\ge t\), the \(001\) group alone can still be compressed. For \(001/110\), the sufficient pair of conditions is \(2(x+y)\ge t\) and \(2z\ge t\). All statements concern actual templates and remain valid when the optimal repair cover is chosen again afterward.

## Sharpness of the uniform threshold

The coefficient \(1/2\) in \(L_\sigma\ge t/2\) cannot be reduced for a blanket within-type endpoint-compression assertion. Take only type \(000\) in the tail, with two labels \(i\to j\). Let the positive core weights sum to \(L\), take \(t>2L\), and choose \(2L<v<t\). There is no other tail label, so \(\Lambda=2L\). The two endpoint numerators are equal because a sole remaining tail label has the same incidence in either case. The interpolation identity yields

\[
F_*(v)-F_*(0)=F_*(v)-F_*(t)
=3v(t-v)(v-2L)>0.
\]

For every smaller proposed coefficient, one can choose \(L/t\) between it and \(1/2\), so both endpoint merges fail despite the weaker proposed condition. This is a sharpness statement about the uniform transfer rule, not about the density bound or other simultaneous changes of weights and directions.

An exact legal instance has weights

\[
(a,b,c;i,j)=(2,2,2;13,1),
\]

with both tail labels pointing toward all core labels and \(i\to j\). Its numerator is \(3639\), while either endpoint has numerator \(3600\), a strict loss of \(39\). Its density \(3639/8000\) is below \(5/9\).

## Verification and resource

The [checker](type-compression-check.py) and [result](type-compression-result.json) preserve exact integer templates and use the independent full-multiset receiver. They verify 2,560 interpolation identities in 512 orientation and core-weight fixtures, covering all eight target types, all sixteen relative direction patterns for two outside tail labels, and four core-weight profiles. All five repair branches occur. The 1,440 applicable strict endpoint comparisons pass.

A separate deterministic set contains all 98 nonempty type supports of size at most four from \(000\) through \(110\), with two initial labels in each positive type. All 294 compression steps strictly improve the numerator; each final template has at most seven positive labels and satisfies the density bound. The exact five-label sharpness fixture and both endpoints are also retained. In total, 4,371 complete-template checks cover 1,226,435 four-label multisets. These finite checks calibrate the formulas and implementation; the arbitrary-support theorem follows from the proof above.

One successful run used 0.994424 CPU seconds and 26,247,168 bytes of peak resident memory, within a ten-second and 200 MB allocation. No failed run, stochastic optimization, native solver, or new dependency was used. The source, dependency hashes, exact counts, and retained obstruction are in the result. The independent analytic derivation did not execute the producer.

From the repository root, reproduce the bounded verification into a fresh record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/type-compression-check.py --output <fresh-compression-json>
```
