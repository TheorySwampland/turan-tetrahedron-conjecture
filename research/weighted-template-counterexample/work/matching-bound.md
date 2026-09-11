# Heavy-part score bound

The universal gap described in this historical development note is now closed by [the weighted matching-template theorem](matching-theorem.md), using the complete [noncyclic](matching-cross-case.md) and [directed-cycle](matching-cycle-bound.md) arguments. The pointwise bounds, proofs, and earlier search record below are retained as prerequisites and provenance.

## Result and scope

This note proves a stronger upper bound for arbitrary-support templates whose missing graph is a matching. It retains both lower and upper bounds on the heavy labels' outscores, then shows that splitting the remaining mass cannot improve the resulting relaxation. Its exact rational certificates exclude all six incumbents from [the targeted matching campaign](matching_survivor.md), including the three candidates that escaped the previous Jensen test.

The bound is a pointwise exclusion criterion, not a proof that every matching template has density at most \(5/9\). The remaining universal inequality reduces to four orientations between two parts of size at most two; that inequality is stated explicitly below and remains open in this record.

## Score interval

Use the notation of [the missing-pair reduction](missing-pair.md). Each singleton or missing pair is a part. For a part \(P\), let \(s_P\) be its total weight. Let \(d_i\) be label \(i\)'s weighted outscore, and let \(P_4\) be the exact minimum deletion cost over directed four-cycles.

It suffices to investigate two parts \(A,B\) with masses \(a,b>1/3\), since the previous part-moment argument excludes the other case. Write \(c=1-a-b\). The heavy parts together contain at most four labels. For each such label, set

\[
\ell_i=\sum_{\substack{j\in A\cup B\\i\to j}}w_j.
\]

Every heavy outscore obeys the two-sided interval

\[
\ell_i\le d_i\le\ell_i+c,
\qquad
\sum_{i\in A\cup B}w_i\ell_i=ab.
\]

The upper bound matters: a label with no heavy outneighbor cannot obtain more than \(c\) outgoing mass from the tail.

For the tail parts, define

\[
\delta=c^2-\sum_{P\ne A,B}s_P^2,\qquad
\varepsilon=c^3-\sum_{P\ne A,B}s_P^3.
\]

They satisfy \(\delta\ge0\) and \(0\le\varepsilon\le3c\delta/2\). Internal tail arcs contribute exactly \(\delta/2\) to the weighted score sum. Thus, for \(c>0\), the tail's average score is

\[
t+\frac{\delta}{2c},
\qquad 0\le t\le a+b,
\]

where \(ct\) counts only arcs from tail labels to heavy labels. The complete score-mean identity therefore becomes

\[
\sum_{i\in A\cup B}w_i d_i+ct
=ab+c(a+b)=:\mu_0.
\]

This feasible polytope is independent of \(\delta\).

## Exact quadratic bound

On that fixed polytope define

\[
E_\delta=
\min\left\{
\sum_{i\in A\cup B}w_i d_i^2+
c\left(t+\frac{\delta}{2c}\right)^2
\right\}.
\]

Jensen within the tail shows that the actual weighted score energy is at least \(E_\delta\). Consequently every legal template in this class satisfies

\[
F\le
1-a^3-b^3-c^3+\varepsilon-3E_\delta-P_4.
\]

This is already an exact, finite-dimensional upper bound at the given weights and orientation. It requires at most five score variables, irrespective of support size.

The minimizer of a bounded score problem with prescribed weighted mean has a simple rational certificate. There is a common parameter \(\lambda\); each score is \(\lambda\) clipped to its permitted interval. If the clipped scores have the required mean, they minimize the quadratic energy, because each separately minimizes \(d^2-2\lambda d\) on its interval and the weighted linear term is fixed. For rational input, sorting the interval endpoints and solving the affine mean equation gives rational \(\lambda\) and rational energy.

## Tail concentration

**Lemma.** Assume \(c>0\). Let \(\lambda\) be the clipping parameter for \(E_0\). Then

\[
c<\lambda\le\max(a,b),\qquad
E_\delta\ge E_0+\lambda\delta.
\]

In particular,

\[
\boxed{\;
F\le
1-a^3-b^3-c^3-3E_0
+\varepsilon-3\lambda\delta-P_4
\le1-a^3-b^3-c^3-3E_0-P_4.
\;}
\]

**Proof.** Put \(h=\max(a,b)\). At a proposed clipping parameter \(v\), let \(f(v)\) be the weighted mean of the clipped heavy scores and the clipped tail score in \([0,a+b]\). The tail ensures strict increase on that interval. At \(v=c\), the heavy upper bounds are inactive, and

\[
\begin{aligned}
\mu_0-f(c)
&=\sum_{i\in A\cup B}w_i\min(c,\ell_i)-c^2\\
&\ge\frac{c}{h}\sum_{i\in A\cup B}w_i\ell_i-c^2\\
&=c\bigl(\min(a,b)-c\bigr)>0.
\end{aligned}
\]

Here \(0\le\ell_i\le h\), so \(\min(c,\ell_i)\ge c\ell_i/h\).

At \(v=h\), each heavy score increases from its lower bound by \(\min(c,h-\ell_i)\). These increases have weighted total at least

\[
\frac{c}{h}\left(h(a+b)-ab\right)=ch.
\]

The tail score is \(h\), giving \(f(h)-\mu_0\ge c(h-\min(a,b))\ge0\). Hence \(c<\lambda\le h<a+b\); the tail coordinate of the minimizer for \(E_0\) is exactly \(\lambda\).

The objective defining \(E_\delta\) is jointly convex in the score variables and \(\delta\), and its feasible polytope is fixed. Its minimum as a function of \(\delta\) therefore has supporting derivative at zero equal to the minimizing tail score \(\lambda\). Equivalently, expand the quadratic at the minimizer of \(E_0\): the first-order contribution from a feasible change in scores is nonnegative, the explicit shift contributes \(\lambda\delta\), and the remaining square terms are nonnegative. Thus \(E_\delta\ge E_0+\lambda\delta\).

Finally,

\[
3\lambda\delta-\varepsilon
\ge(3\lambda-\tfrac32c)\delta
>\tfrac32c\delta
\]

when \(\delta>0\), while both sides of the correction vanish when \(\delta=0\). This proves the displayed density bound. If \(c=0\), there is no tail and \(\delta=\varepsilon=0\); the same final bound holds directly with fixed heavy scores, without dividing by \(c\) or asserting a unique clipping parameter.

The lemma and both clipping-parameter bounds passed independent analytic review. The lower bound \(\lambda>c\) was supplied during the root review and strengthens the initial estimate.

## Global cycle-penalty threshold

**Corollary.** Every formal matching saturation satisfies \(F_{\mathcal B}\le9/16\). Consequently every legal matching template satisfies

\[
F\le\frac9{16}-P_4.
\]

In particular, \(P_4\ge1/144\) excludes an improvement over \(5/9\), for arbitrary support and weights.

This follows by an elementary moment argument independently of solving the score problem. When at most one part exceeds \(1/3\), the earlier part-moment proof already bounds the formal saturation by \(5/9\). In the two-heavy-part case, let \(\mu_0=ab+c(a+b)\), \(r_0=a^3+b^3+c^3\), and retain \(\delta,\varepsilon\) as above. The actual mean and third moment are \(\mu=\mu_0+\delta/2\) and \(r=r_0-\varepsilon\), so

\[
r+3\mu^2-(r_0+3\mu_0^2)
=-\varepsilon+3\mu_0\delta+\frac34\delta^2\ge0.
\]

The last sign follows from \(\varepsilon\le3c\delta/2\) and \(\mu_0-c=ab-c^2>0\), including the case \(c=0\).

Write \(a=1/3+x,b=1/3+y,c=1/3-x-y\), and put \(s=x+y\le1/3\), \(p=xy\le s^2/4\). The exact identity

\[
\frac49-(r_0+3\mu_0^2)
=3\bigl(ps-(s^2-p)^2\bigr)
\]

is increasing in \(p\) for fixed \(s\). Hence it is at most

\[
\frac3{16}s^3(4-9s)\le\frac1{144}.
\]

The final polynomial is increasing on \([0,1/3]\), as its derivative is \(9s^2(1-3s)/4\). Thus \(r+3\mu^2\ge7/16\), and score Jensen gives \(F_{\mathcal B}\le9/16\). Subtracting the exact minimum cycle repair proves the corollary.

The formal saturation bound is sharp for a directed four-cycle with all four weights equal. That saturation is illegal; the necessary deletion makes its repaired density smaller. No novelty claim is attached to the \(9/16\) bound. The proof and the penalty threshold passed independent review, and the script checks the quartic identity exactly.

## Consequence for the saved candidate

[matching-bound.py](matching-bound.py) evaluates the score problems with exact rational arithmetic, reconstructs all six input templates, and records the clipped-score certificates in [matching-bound-result.json](matching-bound-result.json). All six already satisfy the weaker collapsed bound strictly below \(5/9\); keeping the tail correction can improve it further.

For the strongest six-label candidate that escaped the previous Jensen bound, the exact collapsed bound including cycle repair is

\[
F\le\frac59-\frac{9350113}{4105728000000}
\approx0.5555532782.
\]

Its candidate weights are \((1197,26,1203,1,1172,1)/3600\). The certified heavy scores and tail score are

\[
\left(
\frac{401}{1200},\
\frac{391}{1200},\
\frac{949217}{2851200},\
\frac{1223}{3600},\
\frac{949217}{2851200}
\right).
\]

The first two labels and the next two labels form the heavy parts. The interval constraints force the first, second, and fourth displayed scores to their boundaries; the third label and the tail have the common clipping score. These additional variance constraints close the small gap left by unrestricted Jensen.

## Why pair merging fails

Fix a missing pair of weights \(x,s-x\). Let \(T\) be the total weight of labels that see its two endpoints in different directions. The saturated density is quadratic in \(x\), with second derivative \(-6T\).

For a conflicting partner pair with weights \(u\le v\), its deletion cost along this transfer is

\[
6u\min\bigl(x(s-x),\,vx,\,v(s-x)\bigr).
\]

Where both moving weights are at most \(v\), subtracting this cost adds curvature \(12u\). Elsewhere the deletion cost is linear. That cycle contributes \(u+v\ge2u\) to \(T\), so the repaired density remains concave inside each region with a fixed cheapest deleted triple. At region boundaries, its derivative can jump upward. These facts permit interior local maxima; they do not justify endpoint merging.

There is an exact obstruction even when the cycle conflict graph has one edge. Take missing pairs \(ab,cd\), arcs

\[
a\to c\to b\to d\to a,
\]

and weights \((1,3,2,2)/8\). Optimal repair gives \(63/128\). Merging the first pair in either direction gives \(15/32=60/128\), and merging the second pair gives \(57/128\). Equalizing the first pair gives \(15/32\). Thus no missing pair can be merged without losing density while other weights and orientations are fixed.

In fact this is the sharp repaired density when both pair masses equal \(1/2\). Rotate the cycle so that \(b\) is a maximum weight and write

\[
a=\frac18+p,\qquad c=\frac14+q.
\]

The cheapest deletion is \(acd\), and direct expansion gives

\[
F=\frac{63}{128}-\frac32p^2-\left(\frac34-6p\right)q^2.
\]

Since \(b\ge a\), one has \(p\le1/8\), so both losses are nonnegative. The script verifies this cubic identity exactly on a rational interpolation grid and validates every comparison template with the full multiset checker. This obstruction rules out a naive leaf-pair merging argument even when the cycle conflict graph is a forest. Coupled changes to orientations and part masses are not excluded by it.

## Remaining universal inequality

After the tail-concentration lemma, an arbitrary-support matching exclusion would follow from

\[
a^3+b^3+c^3+3E_0+P_{AB}\ge\frac49,
\]

where \(P_{AB}\) is the cycle repair cost only when the two heavy parts themselves form a directed four-cycle. This drops other nonnegative cycle costs and therefore suffices for the full class.

For two heavy parts of size two, encode cross arcs by the \(2\times2\) matrix whose entry is one when the first part sends the corresponding arc to the second. Permuting endpoints and exchanging the two parts leaves four types: all arcs in one direction, one exceptional arc, two arcs in one row, and a directed four-cycle. The first type is already covered by the earlier part-moment proof. The other three clipped-score inequalities remain unproved here. A singleton heavy part can be represented by a zero-weight endpoint.

### Unclipped cycle case

**Lemma.** Suppose the heavy cross-orientation is a directed four-cycle and every heavy score interval contains \(\mu_0=ab+c(a+b)\). Then the proposed universal inequality holds strictly. Equality of \(\mu_0\) with an interval endpoint is allowed.

The constant score vector \(\mu_0\) is feasible, so \(E_0=\mu_0^2\). In a directed four-cycle the four lower score bounds are precisely the four endpoint weights, in some order. Their upper bounds therefore imply that every endpoint weight is at least

\[
\Delta=\mu_0-c=ab-c^2.
\]

Write \(a=1/3+x,b=1/3+y\), \(s=x+y\in(0,1/3]\), and \(p=xy\). Then

\[
\Delta=s+p-s^2\ge s(1-s)\ge\frac{2s}{3}.
\]

Order the four endpoint weights as \(u_1\le u_2\le u_3\le u_4\). The heavy part not containing \(u_4\) has both endpoints among the first three, so \(u_3\ge\min(a,b)/2>1/6\). Hence

\[
P_{AB}=6u_1u_2u_3>\Delta^2\ge\frac49s^2.
\]

The uncovered Jensen deficit satisfies

\[
J:=\frac49-(a^3+b^3+c^3+3\mu_0^2)
=3\bigl(ps-(s^2-p)^2\bigr)
\le\frac34s^3\le\frac14s^2.
\]

Consequently \(P_{AB}-J>7s^2/36>0\), proving the claim. If \(c=0\), the stated interval condition fixes all heavy scores at \(\mu_0\), and the same argument applies.

This lemma passed independent analytic review; no additional numerical search or script certificate is claimed. Any remaining directed-cycle case must have at least one optimized heavy score different from the common clipping parameter. The two other nonuniform cross-orientation cases remain open.

The primary probe sampled 120,000 parameter choices across all sixteen cross matrices, and an independent probe sampled 50,000 directed-cycle cases biased toward small endpoint weights; neither violated the proposed inequality. These probes consumed about 5.3 CPU seconds and supply only exploratory evidence. The persistent exact script certifies the six stated points, the global cycle-penalty threshold, and the pair-transfer obstruction; it does not certify this universal inequality. Omitting the heavy upper bounds produces counterexamples to the relaxation, so simplifying to lower outscore bounds alone is insufficient.

## Verification and reproduction

Independent artifact review reconstructed all six input orientations from their edge lists and checked the matching structure, both rational clipped-score certificates, weighted means, cycle costs, and full multiset legality. It confirmed the chain from actual density through the direct, corrected, and collapsed upper bounds; every collapsed bound was below \(5/9\). The isolated-cycle identity, sharpness argument, tail-concentration proof, clipping interval, and global penalty corollary also passed independent review. The exact certificate reproduction required approximately 0.03 CPU seconds; the bounded algebra probes remained below the allocated 60 CPU seconds.

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/matching-bound.py --output research/weighted-template-counterexample/work/matching-bound-result.json
```

The JSON records SHA-256 hashes of the final certificate source, its local dependencies, and the six-incumbent input record. The exact script verifies the stated certificates; it leaves the universal boxed-score inequality explicitly unproved.
