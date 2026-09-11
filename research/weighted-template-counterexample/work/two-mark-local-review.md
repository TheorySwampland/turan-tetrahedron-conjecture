# Review of the local designated-arc exclusion

## Verdict

**PASS.** The final [local exclusion theorem](two-mark-local.md) is valid for normalized \(\ell_1\) distance at most \(1/30\) from a balanced positive directed triangle. The gradient estimate, all locations of the two designated endpoints, the boundary continuation, and the terminal support argument check independently. No optimality of the radius is asserted.

The final note, checker source, and saved result were inspected, and their hashes were verified without rerunning the checker. A second analyst independently checked the gradient formula, its value on and outside the triangle, and the Lipschitz estimate. The fixture and retained-point audits below use source inspection and exact manual arithmetic; they do not constitute another search or producer replay.

The conclusion must retain its correct form: the optimized split gain is bounded for every designated arc; the expression \(3zp^2\) alone is the gain only in the region \(p\leq s\). A raw \(3zp^2\) assertion without that restriction is false even at the balanced-triangle reference vector when the mark has zero weight and points to two positive triangle vertices.

## Statement checked

Fix a finite tournament containing a directed triangle on a label set \(C\). Let \(v_j=1/3\) for \(j\in C\) and \(v_i=0\) otherwise. Take nonnegative weights \(w\) of total one, and set \(\eta=\|w-v\|_1\). For a designated arc \(M\to c\), put

\[
s=w_M,\qquad z=w_c,\qquad p=d_M-z,
\qquad S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

The local conclusion is

\[
1-S+3z\{p^2-(p-s)_+^2\}\leq\frac59.
\]

Equivalently, the designated-arc target \(S\geq4/9+3zp^2\) holds whenever \(p<s\). The reduction and legality of the optimized split are established in [the collapse note](two-mark-collapse-reduction.md).

If \(p\geq s\), the optimizing split has one zero core weight and is bounded by the matching theorem. If \(p=0\), \(s=0\), or \(z=0\), the gain is zero or the same matching boundary applies. A hypothetical strict counterexample therefore begins with \(0<p<s\) and \(z>0\), where its objective is the polynomial

\[
F(w)=1-S(w)+G(w),\qquad G(w)=3zp^2.
\]

## Gradient

Direct differentiation gives

\[
\partial_kS=3w_k^2+3d_k^2+6\sum_{i:i\to k}w_id_i.
\]

At \(v\), a triangle coordinate has derivative \(4/3\). For an outside coordinate with \(k\) outgoing neighbors in \(C\), its derivative is

\[
\frac{k^2-2k+6}{3}\geq\frac53,
\qquad k\in\{0,1,2,3\}.
\]

Thus moving mass from an outside coordinate to a triangle coordinate lowers \(S\) to first order by at least \(1/3\) at the reference vector.

Every Hessian entry lies in \([0,6]\) on the unit simplex. Its diagonal is

\[
\partial_k^2S=6\left(w_k+\sum_{i:i\to k}w_i\right)\leq6.
\]

For distinct coordinates with \(k\to l\),

\[
\partial_l\partial_kS
=6\left(d_k+\sum_{i:i\to k,\ i\to l}w_i\right)\leq6.
\]

The two sets in this last sum are disjoint, since a common incoming neighbor of \(k,l\) cannot also be an outgoing neighbor of \(k\). Symmetry handles the opposite orientation. Let \(\Delta=w-v\), so \(\sum_i\Delta_i=0\). Along the segment from \(v\) to \(w\), subtracting 3 from every entry of a Hessian row changes its scalar product with \(\Delta\) by zero. Integration therefore gives

\[
|\partial_kS(w)-\partial_kS(v)|\leq3\|w-v\|_1.
\]

The outside-minus-triangle derivative gap is consequently at least \(1/3-6\eta\).

## Gain term and endpoint location

Transfer weight only from an outside label \(i\ne c\) to a triangle label \(j\). The gain derivatives are

\[
\partial_kG=3p^2\mathbf1_{k=c}
+6zp\mathbf1_{M\to k,\ k\ne c}.
\]

Let \(\varepsilon=\sum_{i\notin C}w_i\). The triangle deviations sum to \(-\varepsilon\), so their absolute deviations sum to at least \(\varepsilon\). Hence \(\varepsilon\leq\eta/2\).

If \(c\notin C\), neither the donor nor recipient equals \(c\). Since \(z\leq\varepsilon\leq\eta/2\) and \(p\leq1\),

\[
|\partial_iG-\partial_jG|\leq6zp\leq3\eta.
\]

If \(c\in C\) and \(M\in C\), the fixed triangle orientation has exactly one positive reference outneighbor of \(M\), namely \(c\). Hence \(p(v)=0\), and \(p(w)\leq\varepsilon\leq\eta/2\).

If \(c\in C\) and \(M\notin C\), then \(s\leq\eta\). In the open region \(p<s\), \(M\) cannot point to either other triangle vertex: such a neighbor would contribute at least \(1/3-\eta>\eta\) to \(p\), a contradiction. This argument requires only \(\eta<1/6\), satisfied by the stated radius \(1/30\). Thus \(p(v)=0\) also in this case, and \(p\leq\varepsilon\leq\eta/2\).

When \(c\in C\) and \(j\ne c\), the derivative difference is at most \(6zp\leq3\eta\). When the recipient is \(j=c\), its gain derivative is \(3p^2\), while the donor's gain derivative is either zero or \(6zp\). These terms are subtracted, not added. Thus, for \(\eta\leq1\),

\[
|\partial_iG-\partial_jG|
\leq\max(6zp,3p^2)\leq3\eta.
\]

These cases include an outside marked vertex being the donor. The donor is never \(c\); a triangle recipient may be \(c\), and its derivative is already included.

## Transfer and continuation

Fix any triangle recipient \(j\), and process the outside labels other than \(c\) one at a time. Transfer a donor's weight continuously into \(j\). Total mass remains one. For a transfer amount \(\alpha\), the outside absolute deviation decreases by \(\alpha\), while the recipient's absolute deviation from \(1/3\) increases by at most \(\alpha\). Hence the \(\ell_1\) distance never increases.

Throughout the open region \(0<p<s\), the Hessian and gain estimates give

\[
\frac{dF}{d\alpha}
=\partial_iS-\partial_jS+\partial_jG-\partial_iG
\geq\frac13-9\eta\geq\frac1{30}>0
\qquad\left(\eta\leq\frac1{30}\right).
\]

For each donor, stop at the first of its exhaustion or a boundary \(p=0\), \(p=s\), or \(s=0\). These quantities vary linearly during one transfer, so their first hitting times are well defined; if a boundary is never reached, the donor is exhausted in a finite amount of transfer. A positive donor and an interior starting point permit a positive initial transfer interval.

At \(p=0\), the gain is zero and the ordinary tournament theorem applies. At \(p=s\), the full optimized objective agrees continuously with the matching endpoint. If \(s=0\) is approached from \(0<p<s\), then \(p=0\) in the limit, so this is already an ordinary boundary. None of these boundary points can retain a strict counterexample. Continuity and the strictly increasing objective contradict the assumed starting counterexample if any such boundary is hit.

Otherwise each transfer removes one outside label other than \(c\), and there are finitely many labels. At termination, the tournament has positive support contained in \(C\cup\{c\}\), of size at most four. Its optimized legal split has support at most five and is excluded by the established finite-support theorem; for example, this is included in [the complete six-label exclusion](six-label-complete.md). This again contradicts the strict counterexample preserved by every transfer.

Thus the local exclusion is established at radius \(1/30\). The proof gives a neighborhood exclusion at arbitrary support; it does not prove the designated-arc target outside that neighborhood.

## Final artifact inspection

The [checker](two-mark-local-check.py) implements the displayed energy, gradient, Hessian, and full piecewise optimized objective using `Fraction` arithmetic. Each transfer stops at the minimum of donor exhaustion and the first zero of \(p\) or \(s-p\). The source checks the distance, simplex constraints, derivative bounds, and the exact endpoint increase of at least the transferred amount divided by 30. An outside target is never a donor. Its endpoint counters distinguish an already closed boundary from a remaining support of at most four.

The source fixes five sizes \(n=4,5,6,7,8\), eight seeded orientation fixtures per size, and two weight profiles. Thus it produces \(5\cdot8\cdot2=80\) weighted fixtures; these are cases, not a claim of distinct isomorphism classes. The first profile has outside mass \((n-3)/6000\). The second has outside mass \(100/6000\), hence exactly \(1/30\) distance, giving 40 fixtures on the radius boundary.

The deterministic loop counts independently reconcile with [the saved result](two-mark-local-result.json):

* Baseline outside-gradient checks: \(8(1+2+3+4+5)=120\).
* Hessian point checks: three per weighted fixture, totaling 240.
* Exact cubic finite-difference checks: one per weighted fixture, totaling 80; the displayed four-value differentiation formula is exact for a cubic.
* Designated-arc paths: \(16\{\binom42+\binom52+\binom62+\binom72+\binom82\}=1280\).
* The recorded endpoint counts satisfy \(1168+112=1280\). The source increments the positive-transfer counter once per completed positive step; the saved count is 839. This path-dependent count was inspected in the record, not regenerated.

The saved run records 0.536027 CPU seconds and 23,445,504 bytes of peak resident memory. The source enforces a ten-second CPU limit and checks its measured memory against 200,000,000 bytes. Its fixed seeded orientations are verification fixtures, not a stochastic optimization campaign. The reproduction command in the final note uses `runpy.run_path` without running `main`, then calls `fixtures()` and `retained_distances()` and prints their results. It therefore does not overwrite the saved result. No nonexistent command-line output option remains.

## Retained-point classification

The checker reads the previously frozen search result and tests every directed triangle using its exact arc list. The stored search weights all have total 720. For a candidate cycle \(C\), the normalized distance simplifies to

\[
\|w-v_C\|_1=2\left(1-\sum_{i\in C}\min(w_i,1/3)\right).
\]

Inspecting the weights and orientation rows independently confirms all twelve recorded minima. In eleven records, the listed cycle uses the three largest weights after capping at 240 in the integer scale, which proves minimality immediately. In `distributed_7`, the two largest weights are 229 and 155. The heavier third choices of weights 83 and 73 do not form a cycle with them; the recorded third weight 72 does. Any triple omitting either of the two largest weights has smaller total than \(229+155+72=456\). This proves that exceptional minimum as well.

| Collapsed size | Concentrated minimum distance | Inside radius | Distributed minimum distance | Inside radius |
| --- | --- | --- | --- | --- |
| 7 | \(1/72\) | Yes | \(11/15\) | No |
| 8 | \(7/360\) | Yes | \(43/60\) | No |
| 9 | \(11/360\) | Yes | \(77/90\) | No |
| 10 | \(1/36\) | Yes | \(7/8\) | No |
| 11 | \(11/360\) | Yes | \(8/9\) | No |
| 12 | \(11/180\) | No | \(347/360\) | No |

Thus exactly five concentrated records lie inside the proved neighborhood, and the other seven records lie outside. Being outside makes no claim about satisfying or violating the global target. The dependent search-result hash in the local record also matches the read-only hash check: `fa2efbd4e4a144efe10d91485c9bc9aff3a768b8819652320ac2f67ee936005f`.

## Frozen artifact

The reviewed files have the following independently checked SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| [Final theorem](two-mark-local.md) | `a43da70363ae07a12f5fe2cc6fc863460d6554f8b03149461ab4818e5221ea03` |
| [Checker source](two-mark-local-check.py) | `35ba3660f8b3ba7f5a9b9971ddbfa97fb8de4d4f94a18de732b520a4df09a700` |
| [Saved result](two-mark-local-result.json) | `e17762b30aa7f626da78cf1e5320067c8c394dd9b2eddb99b7ebf211561f4dc8` |

The source hash recorded in the result and quoted by the final note agrees with the source file. This review is frozen against these versions. The finite checks support implementation correctness; the arbitrary-support neighborhood theorem rests on the analytic proof reviewed above.
