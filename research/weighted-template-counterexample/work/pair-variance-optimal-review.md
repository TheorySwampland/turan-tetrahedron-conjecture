# Review of the optimal single-pair variance coefficient

## Result

PASS. Two independent analytic derivations accept the [optimal-coefficient theorem](pair-variance-optimal.md), including its boundary cases, attainment, and strict incoming consequence. The [independent verifier](pair-variance-optimal-review.py) additionally passes the exact polynomial identities, root enclosure, complete retained fixture coverage, direct numerator calculations, and literal repeated-label legality checks. Its [record](pair-variance-optimal-review.json) preserves the independent counts, resources, and hashes.

The optimality statement concerns the coefficient of \(V\) with the displayed second-moment term fixed. It applies to exactly one missing pair, arbitrary finite support, and nonnegative real weights. It is not a theorem for arbitrary missing matchings, an optimal incoming-mass threshold, or a strict density counterexample.

## Moment and uniform reduction

Normalize total mass to one. The saturation deficit is \(C+3(q-1/3)^2/4+3V\). The cases with \(C\ge0\) are immediate because \(\beta_*<3\). Otherwise there are two heavy parts. The established light-moment inequality gives

\[
C\ge-3xy(x+y)=t^3(2/9-a_1b_1),
\quad t=3(x+y)>0,
\quad a=h+ta_1,\ b=h+tb_1,
\quad a_1+b_1=1.
\]

Both normalized heavy masses lie strictly between \(1/3\) and \(2/3\). This is a moment inequality, without a physical merging assumption.

For uniform incidence, the heavy-part mean scores differ by at least \(b-h=tb_1\). Apply Jensen within each part, discard mass \(h\) from each of its nonnegative squared contributions, and minimize the retained common center. This gives \(V\ge t^3a_1b_1^3\). The displayed quartic comparison has the correct factor \(72\) and positive lower bound \(13/54\). Hence \(C+2V/3>0\), supplying coefficient \(7/3\) in this branch. This covers two heavy singletons even when the missing pair is light.

## Mixed extraction

The mixed scores satisfy \(d_M\le h\), \(d_c\ge b\), and \(d_B\in[s,s+h]\), with \(s+z=a\). Drop the light-label contributions and minimize over these intervals and a free center. After minimizing the scores at a fixed center \(m\), the relaxed objective is

\[
\phi(m)=s(m-h)_+^2+z(b-m)_+^2
+b\operatorname{dist}(m,[s,s+h])^2.
\]

It is convex. At \(h\), its derivative is nonpositive. At \(b\), the only possibly negative contribution occurs when \(s>b\); the derivative then equals \(2(b^2-sh)>0\), because

\[
sh\le ah\le(1-b)^2/4<b^2.
\]

Thus a minimizing center lies in \([h,b]\), and the minimizing scores are \((h,b,d)\), where \(d\in[s,s+h]\) and \(d\ge h\). The primary note's explicit interval-distance expression follows by centering the two endpoints first and then the heavy singleton. No independently chosen score summary is asserted realizable.

Put \(\rho=(d-h)/t\). If \(0\le\rho\le a_1\), the retained weights are \(t\rho,t(a_1-\rho),tb_1\). The discarded weights are \(s-d+h,d-s,h\), all nonnegative. Subtracting \(h\) from the scores, scaling by \(t\), and minimizing the retained center gives

\[
V\ge t^3V_{\rm path}(a_1,b_1,\rho).
\]

If \(\rho>a_1\), then \(d>a\) and \(s\ge d-h>ta_1\). Retain only \(ta_1\) at \(M\) and \(tb_1\) at \(B\). Their score difference is \(t\rho>ta_1\), giving \(V>t^3a_1^3b_1\), exactly the path endpoint comparison required by the proof.

The scaling factor is cubic, accounting for one weight factor and two score factors. Zero endpoint weights follow directly or by continuity. The case \(t=0\) is handled before division. When \(C<0\), the resulting path variance is strictly positive, so the ratio comparison has no zero denominator.

## Path optimum and incoming region

Independent direct computation gives

\[
V_{\rm path}=b(\rho-b/2)^2+b^3(3/4-b),
\qquad C_{\rm path}=2/9-b(1-b).
\]

The minimizing split \(\rho=b/2\) is feasible, with both endpoints positive. For the resulting ratio \(f\),

\[
f'(b)=-\frac{72b^3-135b^2+86b-18}{36b^4(3/4-b)^2}.
\]

The numerator polynomial has derivative \(216(b-5/8)^2+13/8>0\) and opposite signs at \(1/3,2/3\). Therefore its unique root is the unique maximum of \(f\); the endpoint ratios are zero. The stronger rational bracket and the positive polynomial proving \(f<1\) both check, so \(\beta_*>2\). The path at \(b=1/2\) gives \(\beta_*\le19/9<7/3\), separating the uniform branch.

At the maximizing root, the three-label edge relation \(\{ccB,BBM,McB\}\), with weights \((b_*/2,1-3b_*/2,b_*)\), is legal and attains equality in the joint bound. Thus every larger coefficient fails on an actual template. Continuity gives the same failure at sufficiently close rational weights; this concerns the variance inequality, not the density objective.

The homogeneous quantity \(C_N=R-NQ+2N^3/9\) is correctly used for the integer witness and incoming corollary. For \(Q=N^2/3\), part Cauchy gives \(C_N\ge0\). Positive incoming mass and \(p<s\) give \(V>0\), so the original coefficient \(3\) in the deficit is strictly stronger than \(\beta_*\) at this boundary. This proves the stated strict sufficient incoming region without claiming its optimality.

## Independent implementation

The verifier imports neither the producer nor any repository helper. A separately implemented exact polynomial ring checks eleven identities, using formal differentiation for the critical polynomial and ratio numerator. It independently performs the 64 rational bisections. Both the ratio numerator and denominator increase on the retained bracket below \(1/2\), so their opposite-endpoint quotients give correctly directed coefficient bounds. The result confirms

\[
207/100<\beta_{\rm lower}<\beta_*<\beta_{\rm upper}<208/100.
\]

The verifier requires precisely the eight stated profiles and orientation sets, rejecting duplicates or omissions. It recovers arcs from repeated edges, independently checks the complete eligible distinct-edge set, and then tests every four-label multiset literally. Ordered numerators use direct monomial multiplicities. Scores, part moments, centered variance, homogeneous deficit, and every retained receiver field are recomputed. Every fixture also satisfies the bound at \(\beta_{\rm upper}\), a stronger finite comparison than the exact coefficient.

The 96 fixtures comprise 16 three-label, 64 four-label, and 16 five-label templates. Their 3,600 multiset checks equal \(16\cdot15+64\cdot35+16\cdot70\). The case counts match exactly: 44 uniform-heavy, 48 mixed-heavy, and four at-most-one-heavy fixtures. The integer path witness has \(N=48\), \(Q=1160\), \(R=28224\), \(C_N=-2880\), \(V=9317/3\), and \(F=52602\), giving precisely \(19311/9317\).

These checks verify implementation and retained data. The analytic extraction and optimizer argument, rather than the finite fixture set, establish arbitrary-support coverage and optimality.

## Resource and provenance

The first and only independent execution passed in 0.044103 total process CPU seconds, with peak RSS 27,033,600 bytes, within the separate two-second and 200 MB allocation. The timer includes process startup and imports but precedes result export and shutdown. There were no failed or discarded invocations, searches, native solvers, or further numerical probes. The two analytic reads required no execution. The producer and its dependencies remained unchanged.

The independent result pins the producer source and record at:

* `pair-variance-optimal.py`: `0c7b3213cfb98e0885a83ca3fd9a6e2d69332ba93350ab08936d85f21a87b1cb`.
* `pair-variance-optimal.json`: `5b8d820b5d51b4db0b19b28ed19a9d85fbb8883de2854622dbc2eb2940a6bff1`.

It also checks the producer's two dependency hashes and rechecks every input after verification. The independent source hash is `94ead40c4b4d8ac9537efe71d27cc8bd4ae63f777a34bebb800ffe03d8d196ce`.

The final primary proof was read in full after its verification section was completed and is pinned at `84e1c81fa3e9614443f335e6ce78e9075564c0113f2905065cb55c8e0a10d192`. Its stated producer-plus-review CPU snapshot total, 0.081784 seconds, matches the two retained records and keeps final export and shutdown outside that measured interval. This final prose audit required no additional execution of either checker.

From the repository root, preserve the frozen records by choosing a fresh output:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-optimal-review.py --output <fresh-review-json>
```
