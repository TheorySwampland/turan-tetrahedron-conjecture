# Independent review of the one-pair variance bound

## Result

**PASS.** The [independent verifier](pair-variance-extension-review.py) reconstructs the complete rational geometry and checks every coefficient in the combined initial and supplemental quartic certificate. The [review record](pair-variance-extension-review.json) contains the exact coverage counts, volumes, source hashes, and resource measurement. No producer module is imported, and neither producer source nor certificate record is modified.

The analytic argument in [pair-variance-extension.md](pair-variance-extension.md) also passes review. Consequently, for a legal template with exactly one missing pair, total weight \(N>0\), part second moment \(Q\), and unnormalized score variance \(V\),

\[
\frac59N^3-F\ge
\frac{3}{4N}\left(Q-\frac{N^2}{3}\right)^2+\frac{15}{8}V.
\]

Here the two missing endpoints form one part, all other labels form singleton parts, and \(F\) is the ordered numerator. The statement covers arbitrary finite support and nonnegative real weights. It does not assert the same bound for several missing pairs, prove the unrestricted quantitative designated-arc target, or classify equality.

## Independent coefficient check

The mixed heavy configuration has paired mass \(a=s+z=1/3+x\), singleton mass \(b=1/3+y\), light mass \(h=1/3-x-y\), and \(G=b-h\). Its certificate concerns

\[
P=9\{szG^2+sb(s-h)_+^2+zb(G-s)_+^2\}
-24(a+b)xy(x+y)
\]

on

\[
x,y\ge0,\qquad x+y\le1/3,\qquad0\le s\le1/3+x.
\]

The reviewer independently constructs the seven defining halfspaces for each choice of signs of \(s-h\) and \(s-G\). On every final tetrahedron, it substitutes barycentric coordinates and homogenizes the constants with their sum. A common positive denominator clears all vertex coordinates and the constant \(1/3\). It then enumerates the ordered choices of four linear factors directly using integer arithmetic. This implementation does not call the producer's polynomial convolution or coefficient function.

Each homogeneous quartic has 35 degree-four monomials, including any zero coefficients. All **10,850 coefficients** across **310 terminal tetrahedra** are nonnegative: **10,636 positive and 214 zero**. Dividing by the positive fourth power of the cleared denominator restores the exact original polynomial. Nonnegative coefficients prove the inequality everywhere in each simplex, including its boundary; no sampling of parameter values is used.

## Coverage check

The four sign regions are closed convex polytopes and cover the entire domain. Their interiors are disjoint because the two dividing forms have fixed opposite signs in different cells. Shared dividing planes cause no problem for the continuous positive-part expressions.

The reviewer independently enumerates every vertex using Cramer's rule on triples of bounding planes, retaining exactly the points satisfying all inequalities. These sets agree with the stored vertices. For each supporting facet, a planar monotone-chain convex hull supplies its cyclic polygon boundary. The resulting facet sets agree with the stored facet sets. This replaces the producer's Gaussian elimination and intersections of pairs of facets.

The average of all cell vertices is checked to lie strictly inside every defining halfspace. Each facet polygon is triangulated from its own interior vertex average. Coning these boundary triangles to the cell's interior point covers the convex cell with disjoint tetrahedron interiors. The reviewer checks that all 74 resulting root tetrahedra have positive volume and distinct vertex sets.

Coverage below those roots is verified by reconstructing subdivision trees and matching their terminal vertex sets to the records. A centroid split cones the four parent facets to the parent barycenter. Its children have disjoint interiors and each has exactly one quarter of the parent volume. An edge-midpoint split gives two tetrahedra on opposite sides of their common triangle, each with exactly half the parent volume. Every asserted child volume is independently checked by a determinant, and every internal node's total descendant volume equals its own volume.

Every stored terminal leaf is consumed exactly once. The initial tree has 56 internal nodes and 242 terminal leaves: 178 certified leaves and 64 unresolved leaves. The supplemental trees start at precisely those 64 unresolved leaves, have 68 internal nodes, and end at 132 certified leaves. None remains unmatched, duplicated, or unresolved. This establishes nonoverlap and coverage inductively; a volume sum alone is not used as a substitute for nonoverlap.

| Cell condition | Root tetrahedron | Initial certified | Initial unresolved | Supplemental certified | Final certified | Volume |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(s\le h,\ s\le G\) | 16 | 42 | 16 | 33 | 75 | \(5/972\) |
| \(s\le h,\ s\ge G\) | 12 | 38 | 16 | 32 | 70 | \(1/972\) |
| \(s\ge h,\ s\le G\) | 24 | 50 | 16 | 33 | 83 | \(23/1944\) |
| \(s\ge h,\ s\ge G\) | 22 | 48 | 16 | 34 | 82 | \(13/1944\) |
| Total | 74 | 178 | 64 | 132 | 310 | \(2/81\) |

All final leaf vertices satisfy their cell inequalities. The total volume independently agrees with

\[
\int_0^{1/3}\int_0^{1/3-x}(1/3+x)\,dy\,dx=\frac2{81}.
\]

The closed-cell coverage includes zero endpoints, zero heavy excess, zero light mass, and both dividing planes.

## Analytic argument

Normalize \(N=1\). The established matching saturation identity gives

\[
\frac59-F_{\rm sat}
=C+\frac34(q-1/3)^2+3V,
\qquad C=r-q+\frac29.
\]

For at most one part heavier than \(1/3\), the capped-mass argument gives \(C\ge0\). In the two-heavy-part case, write the masses as \(a=1/3+x\), \(b=1/3+y\), and put \(\tau=x+y\). Concentrating only the light part moments yields

\[
C=-3xy\tau+\delta-\varepsilon\ge-3xy\tau,
\]

because \(0\le\varepsilon\le3h\delta/2\le\delta\). This is an inequality of moments, not an assumption that an actual template can be physically merged.

For uniform incidence between the two heavy parts, the receiving part has mass \(\beta>1/3\) and mean score at most \(h\). Conditional Jensen gives \(V>2\tau^2/9\). Together with \(C\ge-\tau^2/4\), this proves \(C+9V/8>0\). Two heavy singleton parts are included. There is no possibility of two heavy missing-pair parts when exactly one pair is missing.

In the mixed case, label the three heavy-part vertices so that \(c\to B\to M\), with weights \(z,b,s\). The score bounds are

\[
d_M\le h,\qquad d_c\ge b,\qquad s\le d_B\le s+h.
\]

For their combined mass \(a+b\), the weighted pair-variance identity and conditional centering give

\[
(a+b)V\ge
sz(d_M-d_c)^2+sb(d_M-d_B)^2+zb(d_c-d_B)^2
\ge szG^2+sb(s-h)_+^2+zb(G-s)_+^2.
\]

The three pairwise lower bounds are simultaneous consequences of the same score intervals. They do not count a variance contribution twice: the complete weighted pair sum is first bounded by \((a+b)V\), and only then are its three summands bounded separately. The verified quartic therefore implies

\[
\frac98V\ge3xy\tau\ge-C.
\]

Uniform and mixed incidence exhaust the possibilities. The deficit identity now proves the joint bound for saturation. Any legal distinct-edge subset has no larger numerator, so the bound transfers to it. Restoring homogeneity gives the displayed factors of \(N\); all-zero weight data can be handled directly without division.

The final primary note's incoming consequence also checks. For a designated endpoint of weight \(s>0\), outgoing score \(p<s\), and incoming mass \(u\), every incoming label has score at least \(s\), giving

\[
V\ge\frac{su}{s+u}(s-p)^2.
\]

Thus \(z\le5su/[8(s+u)]\) pays the required correction \(3z(s-p)^2\). The moment-square term makes the comparison strict when \(Q\ne N^2/3\); at equality of the second moment, the earlier small-part-moment theorem gives strictness. Positive \(z\) excludes \(u=0\) from that sufficient region. The preliminary scalar proof for \(\tau\le1/12\), including its surplus \(1937\tau^3/73728\), is also consistent and is not needed for coverage of the final certificate.

## Resource and reproduction

The first and only independent checker run passed, using **0.154908 total process CPU seconds** and **27,164,672 bytes peak RSS**, within the authorized five-second and 200 MB limits. There were no failed or discarded runs, proposal searches, native solver calls, or producer-module imports. The process timer includes interpreter startup; final report writing is outside the recorded measurement.

Both producer source hashes and both producer record hashes are checked against their internal dependency references, then rechecked after the audit. The initial incomplete record remains unchanged and is interpreted together with its complete supplement. The finalized primary note agrees with this completed review, including the coefficient counts, cell volumes, analytic scope, and aggregate computation of 0.580886 CPU seconds.

From the repository root, reproduce the audit into a fresh file while preserving all frozen records:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-extension-review.py --output <fresh-review-json>
```

This command reconstructs geometry and certificate coefficients. It does not rerun either producer or perform orientation or weight optimization.
