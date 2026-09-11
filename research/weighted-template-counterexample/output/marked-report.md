# Optimal marked tournament bound

## Status

The counterexample objective remains open on 2026-09-12. The best verified limiting density remains exactly \(5/9\). This continuation proves the marked-tournament target from the [preceding report](flow-report.md), with a stronger optimal coefficient. It excludes the entire arbitrary-support adjacent-pair family with tail types \(000/111\), increasing the complete two-type exclusions from twelve to thirteen of twenty-eight.

The [entry](../ENTRY.md) still asks for an actual ordinary simple \(K_4^{(3)}\)-free family of limiting density strictly above \(5/9\). This restricted exclusion and its new tournament inequalities do not meet that counterexample objective. No new counterexample is claimed.

## Marked tournament theorem

Let a complete tournament have nonnegative real weights \(w_i\), total mass \(N\), and outgoing weighted scores \(d_i\). Define

\[
S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

For any marked vertex of weight \(s\) and outgoing score \(d\), the [new theorem](../work/marked-tournament.md) states

\[
\boxed{S\ge\frac49N^3+\frac59(s-d)_+^3.}
\]

The coefficient \(5/9\) is optimal, attained by a singleton marked at its positive vertex. For positive total mass, the only other equality case is a balanced directed three-cycle on the positive support. In that cycle case the marked label may also have zero weight, with arbitrary incident arcs. A zero-weight mark on singleton positive support is not an equality case. The all-zero case is interpreted directly.

The proof combines two elementary branches. Write \(u=N-s-d\) for the marked vertex's incoming mass and \(\delta=s-d>0\). If \(u\ge s\), the marked score and the incoming group's mean score differ by at least \(\delta\). Their conditional variance, together with the theorem below, gives the stronger bound \(S-4N^3/9\ge15\delta^3/16\). If \(s\ge u\), fix the tail and compare the marked weight \(s\) with the reference weight \(d\). After subtracting the target, its cubic term cancels. The remaining quadratic has an explicit nonnegative lower bound throughout this branch. The [independent review](../work/marked-tournament-review.md) checks both branches, their boundary overlap, scaling, and equality.

## Joint moment and score variance

For \(N>0\), put

\[
Q=\sum_iw_i^2,\qquad
\mu=\frac{N^2-Q}{2N},\qquad
V=\sum_iw_i(d_i-\mu)^2.
\]

The separately proved [joint inequality](../work/marked-variance.md) is

\[
\boxed{
S\ge\frac49N^3+
\frac{3(Q-N^2/3)^2}{4N}+\frac{15}{8}V.
}
\]

Its positive-total equality case is exactly the balanced directed three-cycle, allowing zero padding. Optimality of the coefficient \(15/8\) is not claimed. The earlier optimal moment-only coefficient \(5/4\) remains valid independently; one may take the maximum of those bounds.

The proof normalizes \(N=1\) and expands

\[
S-\frac49=
\left(\sum_iw_i^3-Q+\frac29\right)
+\frac34(Q-1/3)^2+3V.
\]

With at most one weight above \(1/3\), a capped moment argument makes the first bracket nonnegative. With two heavy weights, its possible negative value is controlled by the score variance forced at the losing heavy vertex. This gives a uniform proof at arbitrary support, including empty tails and second moments below \(1/3\).

The [partition consequence](../work/tail-variance-bound.md) retains the mean internal scores of original incidence types inside each merged block. Conditional Jensen turns those means into a lower bound on the block's variance. The joint theorem can then strengthen the internal-energy term in the expanded branch, while the original core offset and external corrections remain in place.

On 477 existing actual cases, this term improves 348 individual partition bounds beyond the installed optimal moment frontier. It does not improve their maximum over all partitions on any of those cases. The [independent audit](../work/tail-variance-review.md) checks the derivation and implementation. Thus the theorem provides a valid refinement, while an improvement of the full partition maximum is not established by these fixtures.

## Thirteenth two-type exclusion

Take the adjacent missing pairs \(ab,ac\), remaining core arc \(b\to c\), and core weights \(x,y,z\). Restrict positive tail labels to types \(000\) and \(111\). The core can be collapsed to a single marked tournament vertex of mass \(s=x+y+z\), whose outgoing score is the total type-\(111\) mass \(v\).

The [exact template connection](../work/marked-template-connection.md) gives the saturated density numerator

\[
F=N^3-S+3yz(2x+y-2v),
\qquad
\max_{x+y+z=s}3yz(2x+y-2v)=\frac49(s-v)_+^3.
\]

Consequently

\[
\boxed{F_*\le\frac59N^3-\frac19(s-v)_+^3.}
\]

For a specified core with \(s\le v\), a further explicit deficit is \(3yz[2(v-s)+y+2z]\). Thus \(y,z>0\) already force strict density below \(5/9\). In particular every positive three-label core in this family is strict.

At density \(5/9\), a positive collapsed mark must lie on a balanced cycle with one positive atom of each tail type; their three masses are \(N/3\), the type-\(111\) atom points to the type-\(000\) atom, and \(yz=0\). If the core has zero mass, equality means that the positive tail alone is a balanced cycle. These conditions include the zero-weight boundary completely.

The edge construction has a complete repeated-label legality proof. A separate receiver checks every four-label multiset in 1,947 explicit templates, totaling 243,042 multisets. Seven retained certificates also pass the existing independent receiver. The recorded integer conversion verifies the original exact identity \(9K'-5(3N)^3=-27G\); the new marked inequality proves that its hoped-for negative tournament gap cannot occur.

## Further conditional transfer

The [transfer frontier](../work/marked-transfer-frontier.md) gives an additional use of the marked theorem. If \(a,b\) have identical incidence toward every tail label, the tail types lie in \(\{000,001,110,111\}\). Collapse \(a,b\) to a marked vertex of mass \(x+y\), pointing to \(c\). If their common outgoing tail mass is \(p\), its score is \(z+p\), and the exact difference from the collapsed tournament numerator is \(3xz(2p-x)\). Therefore

\[
3xz(2p-x)\le\frac59(x+y-z-p)_+^3
\]

is a sufficient exclusion condition. This supplies new conditional regions for the remaining pairs \(001/110\), \(001/111\), and \(110/111\), as well as applying to larger type supports inside the displayed four-type set.

For example, in \(110/111\), take \(x=z=1\), \(y=3\), \(h_{110}=1/4\), and \(h_{111}=3/4\). The new screen gives a density upper bound \(1067/1944<5/9\), while all three earlier simple completion screens fail. The assertion allows arbitrary orientations and arbitrary splitting within those tail masses.

The same note records a legal five-label example where the collapse gain is positive but every marked-defect term in the collapsed tournament vanishes. This shows the limitation of applying the marked inequality alone to the resulting correction. That example has density \(12/25<5/9\); it is not a counterexample or a false positive of every stronger energy bound. No additional whole type pair is excluded by this conditional argument.

## Verification and resource

The marked theorem and joint variance proof passed independent analytic reviews. Their finite checks support the formulas and implementations; they do not replace the proofs for arbitrary real weights and unrestricted finite support.

* The joint variance checker verifies eight polynomial identities, 4,395 weighted tournaments, and 21,619 marked inequalities. It used 0.282433 process CPU seconds and about 22.7 MB resident memory. An initial launch failed before checker execution when macOS rejected the requested address-space limit; the successful run retained its CPU limit and measured resident memory within the allocation.
* The primary marked checker verifies four identities and 101,718 marked fixtures. Producer and independent replay together used 1.296695 CPU seconds, with peak resident memory below 23.1 MB.
* The template connection's two producer runs and supplemental independent receiver used 0.487699 CPU seconds. The second run corrected which already checked fixture was retained as the positive-core example.
* The partition producer's two runs used 1.379402 CPU seconds and less than 23.5 MB resident memory. The second run added explicit rational coercion at public interfaces following review. The independent audit used 1.884854 CPU seconds and about 28.9 MB, checking 158 separate fixtures, 2,427 partitions, and 1,736 variance decompositions; on its eight-type fixture it checked 129 selected partitions and counted all 4,140 partitions separately.

All computations were bounded exact checks. A marked-gap search was proposed, then canceled before any search source was written or any search run began. No native solver, new dependency, bulk seven-label enumeration, or new stochastic campaign was used in this continuation. Source hashes, complete certificates where applicable, and reproduction commands are linked from the proof notes.

## Remaining frontier

The complete support and denominator exclusions remain unchanged: at most six positive labels cannot beat \(5/9\); exactly seven positive labels require at least four missing pairs; rational weights require primitive denominator at least twelve under the earlier finite-bound premises. The new result does not complete the seven-label four-pair layer.

For exactly two adjacent missing pairs, the sole-type theorem excludes every single positive tail type. If exactly two types are positive, fifteen unordered type pairs remain after removing \(000/111\) from the preceding sixteen. The [earlier repair and transfer conditions](../work/adjacent-two-type.md) and new conditional marked transfer constrain those pairs. In particular, \(001/101\) and \(010/101\) retain a private-repair branch with a uniquely cheapest \(bc\) face; the new marked collapse does not directly identify their three core incidences.

Further progress needs compatible score information for those differing incidences, or a construction with more missing pairs outside the excluded classes. For three or more tail types, the existing pairwise flow criterion still does not guarantee simultaneous realization. The new variance identity retains additional score information but does not resolve that consistency problem. The strict-counterexample goal remains active.
