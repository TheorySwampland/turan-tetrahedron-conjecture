# Independent review of nonuniform repeated insertion

The two continuous conclusions in [nonuniform-insertion.md](nonuniform-insertion.md) pass independent analytic review: at a cyclic baseline with equal macroclass totals, nonincreasing active reverse targets cannot improve the density, and no prescribed all-common-arc repair can improve it, for arbitrary finite support and nonnegative real weights. The corrected finite optimization also matches these claims in its stated scope. Neither result excludes the remaining balanced mixed-branch case or an unbalanced baseline, and neither supplies a counterexample.

This review was completed on 2026-09-12 by the independent review branch `/root/enumeration/common_branch_review`, with a further independent analytic check of the reverse inequality and unused-designation restoration. The unit's [ENTRY.md](../ENTRY.md) was read in full. The review inspected the proof, complete verifier source, and stored result using read-only extraction and hash checks. It did not rerun the mathematical verifier or conduct a new search or experiment.

## Analytic scope

The starting formula agrees with the exact repair decomposition in [multi-center.md](multi-center.md). Reassigning the incoming discount to each reverse-insertion source gives the stated term

\[
x_a\left[x_at_a-z_a^2-sm_a+R_a\right],
\qquad R_a=\sum_{a\to b\text{ reverse}\atop b\text{ active}}x_bm_b.
\]

Passive reverse targets contribute to target mass but not to this reward. Under the nonincreasing-target hypothesis, \(x_bm_b\le x_ax_b\), giving \(R_a\le x_az_a\). The displayed common-center decomposition is an exact algebraic identity with three nonnegative components. The spoke-center bound is strictly negative on positive support, including the separate \(z_a=0\) case. The equality argument consequently forces full internal fans and the reverse cycle on three equal-weight centers.

The all-common theorem concerns the prescribed repair that deletes each center's surviving old common arcs. It remains valid when a spoke choice would be cheaper. In that case its change is obtained by replacing the minimum in the exact optimum formula by \(x_a\); it must not be described as the optimum over all repair branches.

For fixed centers, each internal active/passive pair is optimally oriented toward the passive label, and an active/active pair is optimally oriented from a heavier label to a lighter one. Permitting every such pair gives an upper bound even if a resulting designated center has no outgoing insertion. With descending active weights and inclusive prefix masses \(P_j\), the resulting internal term minus the full common cost is exactly \(-\sum_jx_j^2P_j\).

## Reverse inequality

For a source of weight \(x>0\), write \(F=\mathcal R_T(x)/x=xz+Q-z^2\), with \(Q\) the sum of squared active-target weights and \(M\) the largest available active predecessor weight. The universal bound follows from \(Q\le Mz\) and maximizing the scalar quadratic:

\[
\mathcal R_T(x)\le\frac{x(x+M)^2}{4}.
\]

The sharper inequality for \(x\le2M\) is also valid. Maximization over all predecessor subsets is a permissible relaxation. If a maximizing subset contains a positive active target \(v\), deletion optimality gives \(q\le x/2\) for its remaining mass. Replacing \(v\) by an available largest target \(M\), when none is already selected, changes \(F\) by \((M-v)(x-2q)\ge0\). Once \(M\) is selected,

\[
F=xM+(x-2M)q+Q_{\mathrm{remaining}}-q^2\le xM,
\]

because \(Q_{\mathrm{remaining}}\le q^2\). A passive-only selection has reward at most \(x^3/4<x^2M\). This proves \(\mathcal R_T(x)\le x^2M\), without any restriction on passive-target weights.

For \(0<x<2M\), equality in this sharper bound requires exactly one positive target, active and of weight \(M\). At the endpoint \(x=2M\), one additional positive active target can also tie; this endpoint does not create an extra equality family in the class argument, whose final nonempty equality case has \(x=M\). Positive passive reverse targets cannot occur in that equality case.

## Class and cyclic bound

The tail estimate is valid: the difference between its right and left sides is

\[
\frac{x(3R^2-9Rx+7x^2)}6>0\qquad(x>0),
\]

and the quadratic is positive definite. Telescoping applies while the remaining mass is positive; after the prefix exceeds \(M\), actual terms are nonpositive and may be discarded for this upper bound. The two class bounds and the universal positive-part bound \(M^3/6\) follow, including \(M=0\).

The cyclic identity

\[
\sum L^3-\sum L^2M
=\frac13\sum(L-M)^2(2L+M)
\]

is exact with cyclic predecessor indexing. Its comparison with \(\sum(M-L)_+^3/3\) proves nonpositivity when all ratios satisfy \(L\le2M\). In the remaining case, the global-maximum split covers every cyclic arrangement. If its predecessor is below half the maximum, \(-7/16+1/3<0\). Otherwise the failed ratio is at the predecessor; the split at \(3H/4\) is valid, with \(189/1024>1/6\). Empty active classes introduce no omitted case.

Nonempty equality requires equal positive class maxima. Any positive active tail then contributes strictly negatively. Equality therefore leaves exactly one positive center per class, equal weights, every positive internal passive target selected, and only the predecessor center as a positive reverse target. This is the canonical center switch, whose edge relation has a quotient with at most six groups.

Zero weights need the distinction now present in the proof. For a prescribed common repair, count positive-weight actual common-deletion centers before discarding zero-weight labels. A positive center whose insertions only reach zero-weight labels can still incur a positive common-deletion cost. Equality has either no positive common-deletion center or the three-center configuration just described. Zero-weight centers and targets do not impose additional equality conditions. For the optimum over branches, restriction to positive support is harmless: zero-cost insertions can be repaired through zero-cost deletions.

The remaining-mechanism statement also passes review. For every spoke center, \(R_a\le\sum_bx_b^2\le z_a^2\), so its reassigned term is strictly negative on positive support. This does not permit removal of that center while keeping rewards at other centers. A positive total requires a common center with the stated strict reward inequality, hence an active reverse target satisfying \(m_b>x_a\), together with a genuinely cheaper spoke choice elsewhere. These are necessary conditions only.

## Designated-center correction

The rejected fixed-true-active-set shortcut is correctly excluded from the argument. The four stored examples distinguish the forced-nonempty greedy pattern, an internal cycle, an unused designated center, and removal of that unused designation. Their recorded changes are respectively \(-81,-51,-45,-33\).

Allowing unused designated common-deletion centers resolves the activity constraint while preserving the charged objective. If a designated center \(a\) has no inserted outgoing arc, restore each old successor arc except those opposite retained reverse insertions. Reciprocal conflicts remain absent. Any new fan would be centered at \(a\) and use only old arcs, so baseline legality excludes a retained old triple completing it. No distinct edge is added. Restoration therefore preserves legality and increases the numerator by exactly

\[
3x_a^2(s-u_a)\ge0.
\]

The wording “cannot decrease” is necessary: when \(u_a=s\), the entire fan was already forced away and there is nothing to restore. Removing all unused designations yields the ordinary common repair with the same insertion set. Thus maximization over all designated sets and over actual active sets agrees, although their maxima for a fixed set need not agree. The equal-designated-weight profiles skipped by the finite scan are validly bounded by the nonincreasing-target theorem after this restoration.

## Source and record

The verifier implements the corrected reduction. It enumerates all positive integer partitions of macro total four, uses cyclic rotation only for the three macroclasses, and uses equal-weight label permutation for designated profiles. For each heterogeneous profile, it includes every profitable internal pair in the stated orientation and enumerates every predecessor subset independently, including the empty subset. The reward credits squared target weights for designated targets, consistently with their charged common deletions.

The reconstructed template deletes reciprocal arcs, all designated outgoing old arcs, and old distinct triples with an outgoing fan. The program compares its exact integer score against the optimized polynomial for every searched profile. It invokes the full four-label-multiset receiver on each retained best heterogeneous witness; the four analytic fixtures and four activity-correction examples also have receiver checks through the recorded repair or direct inspection. This source review found no discrepancy between the formula and reconstruction. The receiver and earlier repair implementation remain separately hashed dependencies, rather than independently reimplemented components of this review.

Read-only inspection of the stored record confirmed:

* All 45 shape cases are complete, and each stored profile count matches its profile list.
* The 2,960 profiles consist of 45 empty cases, 860 analytically bounded equal-center-weight cases, and 2,055 optimized heterogeneous cases.
* All 2,055 optimized changes are strictly negative; the 69,668 stored subset evaluations agree with the sum of case counts.
* All 42 retained best heterogeneous inspections report validity. The overall maximum including the empty move is recorded as zero.
* The record reports one successful invocation, no censorship, scan CPU time 0.301986 seconds, total process CPU time 0.462581 seconds, and peak RSS 39,682,048 bytes. These are producer-record measurements, not a second execution measured by this review.

The finite check establishes only its balanced integer/common-repair scope. The unrestricted real-weight common-repair conclusion rests on the analytic proof above. The balanced mixed-repair and unbalanced cases remain open.

## Reviewed version

The following SHA-256 values were checked directly. The proof-document hash identifies the mathematical revision reviewed here, before adding a link back to this review; a later cross-reference-only edit can change that document hash without changing the reviewed argument.

| Artifact | SHA-256 |
| --- | --- |
| [nonuniform-insertion.md](nonuniform-insertion.md) | `1b269c98a6c4f7e359ec06deba1cbe3b6312b1b66bd57a8347d99de76b0688a8` |
| [nonuniform-insertion-check.py](nonuniform-insertion-check.py) | `a2e9611515234010a3b0f6ca7f61c2a3f07fdddac4e131649d64e9b1bfb8abc6` |
| [nonuniform-insertion-result.json](nonuniform-insertion-result.json) | `770c2918bf9c76cd428ab6417bd4fae0603f9df98a86a39d80ecb0a2633c42ca` |
| [multi-center-check.py](multi-center-check.py) | `63c235d7da29d262fca26397b44f8053d8102def05868c7396549f1d39362c7a` |
| [template.py](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |

The source and dependency hashes embedded in the result match these files. Only this review document was created by this review branch; no mathematical artifact, prior file, or commit was changed.
