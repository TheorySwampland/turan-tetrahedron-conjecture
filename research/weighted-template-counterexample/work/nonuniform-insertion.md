# Nonuniform repeated insertion

Two continuous results narrow the repeated-insertion route at a cyclic baseline with balanced macroclass weight totals. First, an improvement requires an inserted reverse arc from a lighter active center toward a heavier active center. Second, **every repair using the common-arc branch at all centers has density at most the baseline**, with arbitrary weights, support, and insertion count. Both statements have independent analytic review.

The remaining balanced case must use a genuinely cheaper spoke branch and an upward weight transition between active centers. It is not excluded by the arguments below. Unbalanced macroclass totals also remain outside these two continuous conclusions. No strict counterexample is produced.

## Exact starting formula

Use the [multiple-center formula](multi-center.md) for a cyclic baseline with macrotypes \(AAB,BBC,CCA,ABC\). The macroclass totals are all \(s>0\). Work first with positive label weights; zero-weight labels can be removed without changing density. An active center is the source of at least one retained repeated insertion on this positive support.

For each active center \(a\), write \(x_a\) for its weight, \(y_a\) for its internal-target mass, \(z_a\) for its reverse-target mass, \(t_a=y_a+z_a>0\), and \(u_a\) for its incoming reverse mass from the successor class. Put

\[
m_a=\min(x_a,2t_a).
\]

The exact best numerator change is

\[
\frac{\Delta K}{3}
=\sum_a x_a\left[x_at_a-z_a^2-(s-u_a)m_a\right].
\]

For real weights this denotes the homogeneous density-numerator change. The optimal common-arc branch has \(m_a=x_a\); the strictly cheaper spoke branch requires \(2t_a<x_a\) and \(s-u_a>0\). If \(s=u_a\), no surviving successor star remains and the branch is immaterial.

Reassign each incoming-discount contribution to the source of the corresponding reverse insertion. Define

\[
R_a=\sum_{a\to b\text{ reverse}\atop b\text{ active}}x_bm_b.
\]

Then the exact identity becomes

\[
\boxed{\frac{\Delta K}{3}
=\sum_a x_a\left[x_at_a-z_a^2-sm_a+R_a\right].}
\]

The sum includes only active reverse targets; passive targets contribute to \(z_a\), but not to \(R_a\).

## Nonincreasing reverse target

Suppose every inserted reverse arc with an active target satisfies \(x_b\le x_a\). Passive target weights are unrestricted. Since \(m_b\le x_b\), one has

\[
R_a\le x_a z_a.
\]

For a common-branch center, its reassigned contribution is exactly

\[
-x_a\left[
(z_a-x_a)^2+x_a(s-x_a-y_a)+(x_az_a-R_a)
\right]\le0.
\]

Every term inside the brackets is nonnegative. For a spoke-branch center, \(m_a=2t_a<x_a\), and

\[
\begin{aligned}
x_a[x_at_a-z_a^2-2st_a+R_a]
&\le x_a[t_a(x_a-2s)+x_az_a-z_a^2]\\
&\le x_a[2t_a(x_a-s)-z_a^2]\le0.
\end{aligned}
\]

This contribution is strictly negative. If \(z_a>0\), the last square gives strictness; if \(z_a=0\), use \(t_a(x_a-2s)<0\) in the preceding expression.

Thus \(\Delta K\le0\). In particular, arbitrary passive weights cannot produce an improvement when all positive active centers have one common weight. This strictly extends the earlier unit-weight obstruction.

For a nonempty equality case, all centers are common, \(y_a=s-x_a\), \(z_a=x_a\), and \(R_a=x_az_a\). Equality in the target bound forces every positive reverse target to be active with weight \(x_a\) and \(m_b=x_a\). Since its total mass is \(x_a\), there is exactly one such target. Full internal target sets permit at most one active center per macroclass, because two would insert opposite internal arcs. Hence equality is exactly the previously identified three equal-weight centers, one per class, with full internal fans and the reverse center cycle. Statements about counts of centers are understood after removing zero-weight labels and insertions incident to them; no positive insertion gives the trivial zero-change case.

## All common-arc repairs

The weight-order condition can be removed when every active center uses the common-arc repair. The result applies to that prescribed repair even when a spoke repair would be cheaper.

Fix the active set. Within one macroclass, orienting an internal pair from the heavier active center toward the lighter maximizes its contribution. Each active center should target every passive label in its class. These choices give an upper bound on every actual internal insertion pattern; an activity restriction is not needed for an upper bound.

Sort the active weights of the class as \(x_1\ge x_2\ge\cdots>0\), and set \(P_j=\sum_{i\le j}x_i\). The maximum internal contribution minus common-arc deletion cost is

\[
-\sum_j x_j^2P_j.
\]

After reassigning incoming discounts, a source of weight \(x\) has reverse contribution

\[
\mathcal R_T(x)=x\left[xz+\sum_{b\in T\text{ active}}w_b^2-z^2\right],
\qquad z=\sum_{b\in T}w_b,
\]

where \(T\) is its selected predecessor subset. The reverse choices are independent across sources once the active set is fixed.

### Reverse bound

Let \(M\) be the largest active predecessor weight, or zero if that class has no active center. Then

\[
\mathcal R_T(x)\le\frac{x(x+M)^2}{4}
\]

for every target subset, because \(\sum_{b\in T\text{ active}}w_b^2\le Mz\).

There is also the sharper bound

\[
\mathcal R_T(x)\le x^2M\qquad(0<x\le2M).
\]

To prove it, maximize over all predecessor subsets. A passive-only subset has reward at most \(x^3/4<x^2M\). If an optimal subset contains an active target of weight \(v\), deleting that target cannot improve it. Thus the mass \(q\) of its other targets satisfies \(q\le x/2\). Replacing that target by a largest active predecessor of weight \(M\), if not already selected, changes the reward divided by \(x\) by

\[
(M-v)(x-2q)\ge0.
\]

Once \(M\) is selected, write \(q\) for the remaining target mass. The reward divided by \(x\) is at most

\[
xM+(x-2M)q+\sum_{b\text{ remaining active}}w_b^2-q^2\le xM.
\]

These bounds imply \(\mathcal R_T(x)\le x^2\max(x,M)\). When \(x>2M\), the universal bound also gives \(\mathcal R_T(x)\le9x^3/16\).

### Class bound

Let \(L\) be the maximum active weight in the source class. A class with no active center contributes zero. Otherwise its total contribution, including its internal cost, is at most

\[
\boxed{\begin{cases}
L^2(M-L)+(M-L)_+^3/6,&L\le2M,\\
-7L^3/16,&L>2M.
\end{cases}}
\]

If \(L>2M\), the largest source contributes at most \(-7L^3/16\); every other source contributes at most \(x_j^2(\max(x_j,M)-P_j)\le0\).

If \(L\le2M\), every source has \(\mathcal R_T(x_j)\le x_j^2M\). The largest source gives \(L^2(M-L)\). The positive tail is bounded by \((M-L)_+^3/6\), using the telescoping inequality

\[
x^2(R-x)\le\frac{R^3-(R-x)^3}{6},\qquad0\le x\le R.
\]

The difference is \(x(3R^2-9Rx+7x^2)/6\), which is positive for \(x>0\); the quadratic has negative discriminant. Once a running tail sum exceeds \(M-L\), all subsequent contributions are nonpositive and can be discarded for this upper bound.

The same identity shows that every class has positive part at most \(M^3/6\): for \(L<M\),

\[
\frac{M^3}{6}-L^2(M-L)-\frac{(M-L)^3}{6}
=\frac{L(3M^2-9ML+7L^2)}6\ge0.
\]

### Cyclic summation

If every class maximum satisfies \(L\le2M\), summing the first class bound gives

\[
\frac{\Delta K}{3}
\le-D+\frac16\sum(M-L)_+^3\le0,
\]

where the sums cycle over the three classes and

\[
D=\sum L^3-\sum L^2M
=\frac13\sum(L-M)^2(2L+M)
\ge\frac13\sum(M-L)_+^3.
\]

Otherwise, let \(H\) be a global maximum, \(G\) its predecessor maximum, and \(J\) the third maximum. If \(G<H/2\), the \(H\) class contributes at most \(-7H^3/16\), and the other two together contribute at most \(H^3/3\), giving a strict negative bound.

If \(G\ge H/2\), the violated ratio must be \(G>2J\). The three contributions are bounded by

\[
-H^2(H-G),\qquad-7G^3/16,\qquad H^3/6.
\]

When \(G\le3H/4\), the first negative term has magnitude at least \(H^3/4\). When \(G\ge3H/4\), the second has magnitude at least \(189H^3/1024>H^3/6\). Both cases are strictly negative. Empty active classes are included in these comparisons.

Equality in the nonempty case requires equal positive class maxima. Any second active center in a class then contributes strictly negatively, so exactly one active center remains per class. Equality in the internal and reverse bounds gives full internal fans and exactly the predecessor active target. Thus the equality family is again the canonical three equal-weight center switch. Its edge relation compresses to six groups.

For zero weights, count the actual common-deletion centers with positive weight, before reclassifying activity on the reduced support. Equality has either no such center or exactly the three centers just described; full target sets and singleton reverse targets refer to positive-weight labels. A positive center that only inserted toward zero-weight labels may still have lost its old common fan, so it cannot simply be discarded from this equality accounting.

## Remaining mixed mechanism

For an arbitrary spoke center, no weight-order assumption is needed to see that its reassigned contribution is negative: \(R_a\le\sum_{b\text{ active target}}x_b^2\le z_a^2\), so

\[
x_a[x_at_a-z_a^2-2st_a+R_a]
\le-x_at_a(2s-x_a)<0.
\]

This does not close the mixed case. A spoke center still supplies \(x_bm_b\) to another center's target reward; deleting its negative summand would retain that reward without its incidence cost. No such deletion is used in the proof.

Any balanced positive change must therefore include a genuinely cheaper spoke center, and must also include a common center satisfying

\[
R_a>x_az_a+(z_a-x_a)^2+x_a(s-x_a-y_a).
\]

In particular, that common center must have an active reverse target \(b\) with \(\min(x_b,2t_b)>x_a\). These are necessary conditions, not a construction or a sufficiency claim.

## Corrected finite optimization

The finite check at balanced denominator \(Q=12\) was planned before the full continuous common-branch theorem was completed. It remains an exact calibration of a broad insertion optimization.

One proposed shortcut was rejected before execution: for a fixed set of true active centers, heavier-to-lighter internal orientation need not maximize the objective if every center is then forced to retain a nonempty outgoing set. With macro weights \((2,1,1)\), \((4)\), \((4)\), the greedy internal orientation plus the forced nonempty reverse target at its sink gives \(\Delta K=-81\), whereas an internal three-cycle gives \(-51\). Both are legal. The rejected fixed-active-set claim is retained in the [exact record](nonuniform-insertion-result.json).

The correct global reduction uses a set of *designated common-deletion centers*, allowing some to have no inserted outgoing edge. Their entire old successor fan is still deleted and charged. Internal pair choices can then be optimized independently, and empty reverse subsets are allowed. A designated center that ends with no insertion can be dropped: restoring its unforced old successor arcs preserves legality and cannot decrease density. If incoming reverse insertions already forced deletion of the entire fan, there is no arc to restore. Thus global maximization over all designated sets is exact, although fixed true-active-set maximization was not.

Each macroclass has one of the five positive integer partitions of four:

\[
(4),\ (3,1),\ (2,2),\ (2,1,1),\ (1,1,1,1).
\]

Cyclic rotation reduces their 125 ordered triples to 45 cases. Equal-weight label permutation reduces the designated sets to 2,960 profiles. The empty profile accounts for 45 cases; 860 profiles with one common center weight are bounded analytically. The remaining 2,055 heterogeneous profiles were optimized by the corrected internal rule and exact independent predecessor-subset enumeration, evaluating 69,668 reverse subsets. Every heterogeneous optimum was strictly negative. Including the empty move, the exact overall maximum change is zero.

The computation compared each optimized polynomial score with a reconstructed legal edge set. Every retained best heterogeneous state passed the full four-label-multiset receiver. Four continuous-theorem fixtures and all four variants of the rejected activity shortcut were checked separately. No floating-point optimizer was used. The finite result covers balanced integer weights of macro total four and common-arc repair; the continuous theorem above supplies the unrestricted-weight common-branch exclusion.

## Review and resource

One analytic child derived the target-order and common-branch bounds; a [separate durable review](nonuniform-insertion-review.md) independently checked the reverse maximization, telescoping inequality, cyclic ratio cases, equality conditions, source, and stored record. The fixed-active-set shortcut was corrected during review before any mathematical invocation. It was a rejected formula, not a failed program run.

[nonuniform-insertion-check.py](nonuniform-insertion-check.py) produced [nonuniform-insertion-result.json](nonuniform-insertion-result.json) in one successful invocation. The exact finite scan used 0.301986 process CPU seconds; total process CPU was 0.462581 seconds, with peak RSS 39,682,048 bytes. This stayed within the three-second scan allocation and the ten-second/200-MB route allocation. There was no failed or censored execution, native solver, or bulk numerical search. The interpreter was CPython 3.14.6; recorded load averages appear in the JSON.

Reproduce from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/turan-nonuniform-insertion-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-nonuniform-insertion-pycache uv run --no-project python research/weighted-template-counterexample/work/nonuniform-insertion-check.py --output /private/tmp/nonuniform-insertion-recheck.json
```

The script imports the earlier exact repair implementation without modifying it and records its hash and the receiver hash. Current SHA-256 hashes:

* `nonuniform-insertion-check.py`: `a2e9611515234010a3b0f6ca7f61c2a3f07fdddac4e131649d64e9b1bfb8abc6`.
* `nonuniform-insertion-result.json`: `770c2918bf9c76cd428ab6417bd4fae0603f9df98a86a39d80ecb0a2633c42ca`.

The balanced mixed-repair problem remains open for arbitrary weights. For an unbalanced baseline, even a positive change must also exceed the initial three-class density deficit before it can meet the strict counterexample criterion.
