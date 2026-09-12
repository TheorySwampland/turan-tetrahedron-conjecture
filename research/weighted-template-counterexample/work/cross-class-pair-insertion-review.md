# Independent review of two cross-class insertion edges

## Scope and verdict

The complete repair formula and the coordinate-convexity reduction below pass analytic review. They exclude the specified two-edge insertion family at arbitrary finite nonnegative weights, conditional on the established [six-label theorem](six-label-complete.md) and the [single fixed-pair insertion exclusion](distinct-insertion-frontier.md). A second independent analyst also checked the full clause list, cost formula, both convex transfers, and their zero-coordinate limits. No numerical search or fixed-fixture execution was used in this derivation.

Start with the cyclic macroclass baseline \(AAB,BBC,CCA,ABC\). Distinguish labels \(a,d\in\mathcal A\), of weights \(x,y\); \(b,c\in\mathcal B\), of weights \(u,v\); and \(e\in\mathcal C\), of weight \(z\). Write the remaining macroclass masses as \(\alpha,\beta,\gamma\). Thus

\[
A=x+y+\alpha,\qquad B=u+v+\beta,\qquad C=z+\gamma.
\]

Protect exactly the two new distinct edges \(ade\) and \(abc\). Only old edges may be deleted, and no other new edges are allowed. Legality uses every four-position multiset, including repeated template labels. The five distinguished labels are distinct, so no four-position multiset contains both protected edges. All new obstructions are therefore the union of their individual obstructions, although their deletion variables can overlap.

## Complete obstruction and cost

The new edge \(ade\) forces, for every successor label \(q\in\mathcal B\), the clause \(\{adq,aeq,deq\}\). Its repeated-target quartet \((a,d,e,e)\) forces \(\{aee,dee\}\).

The new edge \(abc\) forces, for every successor label \(r\in\mathcal C\), the clause \(\{bcr,abr,acr\}\). Its repeated-target quartet \((a,a,b,c)\) forces \(\{aab,aac\}\).

Every other quartet containing one of the new edges retains an absent internal or reverse-macrotype face. Repeating either endpoint of its same-class pair leaves such an absent face; repeating its opposite-class target is precisely the reciprocal clause above. Since every new violation must contain a protected edge, this lists all constraints.

Only the three clauses obtained from \(q=b,c\) and \(r=e\) share old edges:

\[
\{adb,aeb,deb\},\quad
\{adc,aec,dec\},\quad
\{bce,aeb,aec\}.
\]

Divide their ordered costs by six, and put

\[
L=y\min(x,z),\quad V=xz,\quad k=\min(L,V),\quad
T=uvz,\quad h=u+v,\quad m=\min(u,v).
\]

For the first two clauses, the cheapest edge other than their shared edge has cost \(uL\) or \(vL\); their shared edges have costs \(uV\) and \(vV\). A minimum repair either uses \(bce\) and both private choices, one shared choice and the other private choice, or both shared choices. Extra redundant selections cannot decrease a nonnegative cost. Hence the exact normalized coupled cost is

\[
\begin{aligned}
M
&=\min\{T+hL,\ uV+vL,\ vV+uL,\ hV\}\\
&=h k+\min\bigl(T,(V-L)_+m\bigr).
\end{aligned}
\]

For the second expression, independently satisfy the first two clauses at cost \(hk\). If \(V\le L\), their shared choices already satisfy the third. Otherwise either add \(bce\), at cost \(T\), or upgrade the cheaper of the two private choices, at cost \((V-L)m\). This also checks the equality and zero-cost cases.

The remaining independent obligations cost

\[
6\beta k,
\quad6\gamma\min(uv,xu,xv),
\quad3z^2\min(x,y),
\quad3x^2\min(u,v).
\]

The first two expressions sum the corresponding independent clauses over residual labels in \(\mathcal B\) and \(\mathcal C\). The last two are the reciprocal repeated-target costs. These four sets of old edges and the coupled component are disjoint. In particular, a residual \(\mathcal A\) label creates no additional repair clause.

The exact optimized numerator change is therefore

\[
\boxed{\begin{aligned}
\Delta={}&6xyz+6xuv
-6\beta k-6\gamma\min(uv,xu,xv)\\
&-3z^2\min(x,y)-3x^2\min(u,v)-6M.
\end{aligned}}
\]

Every independent residual clause has the same coefficient comparison, so a uniform optimum exists on each residual class. Its full edge relation is a pullback on the eight groups

\[
a,d,b,c,e,\mathcal A_{\rm res},\mathcal B_{\rm res},\mathcal C_{\rm res}.
\]

No deleted edge involves two labels within a residual group. Thus this grouping respects incidences even when two distinct fine labels have the same image. The grouped certificate must still use complete repeated-position legality; the grouping is not justified by checking only distinct group labels.

## Two convex transfers close the family

Let

\[
K_*(x,y,u,v,z,\alpha,\beta,\gamma)=K_0(A,B,C)+\Delta,
\]

where \(K_0=3A^2B+3B^2C+3C^2A+6ABC\). Any other old-edge repair has numerator at most \(K_*\). Both transfers below preserve \(A,B,C\), and hence preserve \(K_0\), the denominator, and the threshold \(5(A+B+C)^3/9\).

First fix every weight except \(y,\alpha\), and write \(Y=y+\alpha\). On the closed segment \(0\le y\le Y\), let \(\alpha=Y-y\). The insertion gain is affine in \(y\). The quantities \(k=\min(y\min(x,z),xz)\), \(\min(x,y)\), and \(M\) are concave in \(y\): for \(M\), each of its four displayed alternatives is affine. All remaining repair costs are constant on this segment. The optimized numerator \(K_*\) is therefore convex in \(y\).

Its endpoints have \(y=0\) or \(\alpha=0\). At \(y=0\), remove the zero-weight label \(d\). Only the positive-weight insertion \(abc\) remains, so the previous fixed-pair exclusion bounds the resulting legal template. Indeed, \(M=z\min(uv,xu,xv)\) at this endpoint, and the full formula becomes precisely the single-insertion formula with successor mass \(z+\gamma\). Zero-weight repair obligations cannot create a larger numerator. Consequently a strict counterexample at an interior point would force a strict counterexample at \(\alpha=0\).

At that endpoint, now fix all weights except \(u,\beta\), and put \(U=u+\beta\), \(\beta=U-u\). The term \(-6\beta k\) is affine in \(u\), since \(k\) is fixed. The insertion gain is affine. The remaining variable repair costs \(\min(uv,xu,xv)\), \(\min(u,v)\), and \(M\) are minima of affine functions of \(u\). Thus \(K_*\) is again convex on \(0\le u\le U\).

At \(u=0\), remove the zero-weight label \(b\); only the insertion \(ade\) remains and is already excluded. Here \(M=vk\), so its successor cost is exactly \(6(U+v)k\), as in the single-insertion formula. At \(\beta=0\), the optimal uniform repair has at most six positive groups,

\[
a,d,b,c,e,\mathcal C_{\rm res},
\]

and the six-label theorem applies. Both endpoints are therefore at most the threshold, as is every point on the second segment, then every point on the first.

Equivalently, when \(Y,U>0\), coordinate convexity bounds the initial numerator by a convex combination of three boundary numerators. The coefficients are

\[
\frac{\alpha}{Y},\qquad
\frac{y}{Y}\frac{\beta}{U},\qquad
\frac{y}{Y}\frac{u}{U}.
\]

The first boundary deletes the \(ade\) insertion by setting \(y=0\), the second deletes \(abc\) after setting \(\alpha=0,u=0\), and the third has \(\alpha=\beta=0\). The coefficients sum to one, and all three boundary objects have the same macroclass masses. If \(Y=0\) or \(U=0\), one insertion is already zero-weight and the single-insertion bound applies directly.

This proves the arbitrary-weight threshold exclusion of this two-edge family. It does not assert \(\Delta\le0\) at every unbalanced baseline, and it does not cover additional protected edges. No parameter search is required for the reduction.

## Verification record

The frozen [producer](cross-class-pair-insertion.py) was inspected before execution. The seven literal grouped clauses, four coupled deletion options, residual choices, fine-group map, both single-insertion reductions, positive-support reduction, and Jensen coefficients agree with the derivation above. No prelaunch implementation defect was found on the six fixed inputs.

The [independent replay](cross-class-pair-insertion-review.py) then checked the frozen [producer result](cross-class-pair-insertion-result.json). Its [record](cross-class-pair-insertion-review.json) reports `PASS` on its first invocation. It imports only the frozen independent receiver, scoring, and clause-checking helpers from the previous review; it does not import or execute either producer and does not call a hitting-set optimizer.

All six fine templates pass the literal receiver, including the nonuniform 11-label pullback. Their original receivers check 2,651 four-label multisets. The full review checks 60 receiver occurrences and 17,134 multisets: original grouped and fine certificates, separately reconstructed saved minimum repairs, four intermediate or boundary points per fixture, and three reduced leaves per fixture. Deduplicating identical weight-and-edge certificates leaves 48 certificates and 12,763 multisets. These are occurrence counts and exact-certificate counts, respectively, not isomorphism counts.

The independent arithmetic verifies all six saved repair costs and reduced fine-clause counts, 835 fine pullback positions, 30 full formula rows, and 210 complete grouped clauses. The 30 formula rows comprise six originals and 24 intermediate or boundary points. Every row has exactly the seven clauses in the analytic classification. The optimum cost follows independently from the formula lower bound and the retained legal repair; no dynamic-programming replay is needed.

The replay also verifies six complete Jensen certificates, including their exact rational coefficients, both successive convexity inequalities, and the final upper bound. It checks 12 single-insertion reduced leaves by disjoint-clause lower bounds and six positive-support reductions by literal relabeling. The two single-insertion reductions have exactly the required aggregated successor mass. All reduced leaves preserve the corresponding numerator and total mass and have at most six labels. The reusable helper's legacy `transfer_records` counter is unused in this new driver; the 24 checked transfer points are counted in `formula_rows` and grouped into six `convex_certificates`.

All four coupled optimum branches occur among the six originals, and one original has a tied minimum. The only positive original change is \(\Delta=90\); its absolute margin remains \(9K-5N^3=-5206\). Every original absolute margin is negative. The saved convex slacks, in fixture order, are \(0,0,3,44/3,4,87/2\).

The independent invocation was exactly:

```sh
PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache /usr/bin/time -l uv run --no-project python research/weighted-template-counterexample/work/cross-class-pair-insertion-review.py
```

It passed without a failed or repeated invocation, using 0.073955 process CPU seconds through its final measurement and peaking at 27,934,720 resident bytes. The external command reported 0.07 user, 0.02 system, and 0.14 wall seconds at hundredth-second precision, with 28,016,640 bytes maximum RSS. The internal CPU counter includes process startup but precedes JSON export and teardown. The one-second hard CPU limit is installed before substantive imports; the local independent helper import is inside the main failure recorder. Initial standard-library imports precede that recorder, as the result explicitly states.

Together with the producer's 0.061328-second internal counter, the available measured subtotal is 0.135283 CPU seconds before the two exports and teardowns. The counters and external command timings cover different intervals and are not additive. The configured hard limits total three producer seconds plus one reviewer second, within the route's five-second allocation. Both observed resident peaks are below 200 MB. No mathematical execution was used in either analytic derivation or the second analyst's challenge.

Frozen SHA-256 values are:

* Producer source: `60d4aa11af51d73bcbcdc8e1c323b7eeba49920fcc0c45011ff073bb89735aa2`.
* Producer result: `fb6d99ab1e26b59367ff0472239c9b97566e99718688c00597c7294036f678a5`.
* Independent source: `ef0a5d84000b3af3c6c1128458e5219c912c94929ffa4f5f14b90c256fa9ecab`.
* Independent result: `3c4c59fbfbdcad57ce61af031fb214d40ac1b42b38a6ecbeb1f482d67a27528f`.

The replay verifies all five producer dependency hashes and the independent helper hash. No earlier source or result was changed. These fixed examples check the implementation and certificates; the arbitrary-weight family exclusion rests on the complete clause argument, coordinate convexity, and the established boundary theorems.
