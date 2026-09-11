# Partition probe on five through eight types

## Result

The bounded search visited all 93 choices of five through eight positive tail incidence types. No positive exact upper-bound point was found. Its four retained rational incumbents, one per type count, also admit explicit finite template realizations. Their actual densities equal their complete partition upper bounds and are strictly below \(5/9\).

Together with the [earlier two-through-four-type campaign](adjacent-partition-probe.md), the search has visited every one of the 247 incidence supports of size at least two. This is coverage of the discrete support choices, not of their continuous masses, moments, or flows. The [sole-type theorem](adjacent-one-type.md) is an independent analytic exclusion. No universal bound for the multiple-type relaxation follows from these searches.

## Lazy evaluation

The objective remains the original partition-refined bound

\[
U=\min_{\Pi}U_\Pi
\]

from [the earlier partition proof](adjacent-flow-obstacle.md). The later moment and stability improvement is not substituted into this experiment. All positive type masses, second moments, and pair flows have the same parameterization as the [frozen baseline producer](adjacent-partition-probe.py), and the exact original core offset is preserved before merging types.

There are 52, 203, 877, and 4,140 partitions on five, six, seven, and eight types, respectively. Evaluating all of them for every proposal is avoidable. If the current incumbent has fully evaluated floating value \(u\), a single partition with \(U_\Pi\le u\) proves that a proposal cannot strictly improve that floating objective. It can be rejected immediately. An accepted proposal must finish all partitions. A CPU interruption discards an incompletely evaluated proposal.

The [producer](adjacent-partition-large.py) moves the last rejection witness or true minimizing partition to the front of the next evaluation order. It does not drop any partition. A rejecting witness is not recorded as the proposal's true minimizer. Partial minima are never stored as complete incumbent values. Exact rational arithmetic is reserved for the retained winners; floating comparison itself is not an exclusion certificate.

The implementation also caches calculations for each subset of types within a single proposal. Its mass, second moment, outgoing flow to its complement, \(M,I,L\), global external bounds, and mixed correction depend only on the subset. The individual-target term in \(\Psi\) depends on how the complement is partitioned and is therefore assembled separately from cached ordered block-pair quantities. Both branches of each type bound are evaluated. The original core offset remains outside this calculation.

## Initialization and domain

The core labels have strictly positive masses, as do the selected tail types. A bit equal to one continues to mean a core-to-tail arc. Moment ratios lie in \((0,1]\), and directional flow parameters use the same two feasible intervals as the earlier atom-flow probe.

Every initial mass is at least the floating target floor \(10^{-5}\). Distributed seeds use a positive simplex transformation that includes the floor. Some seeds concentrate near three masses of size \(1/3\), placing the additional types and core labels at the floor. Transfers enforce the floor and the `Point` constructor asserts strict positivity and the normalized total within floating tolerance. This avoids the earlier producer's unasserted positivity condition for discarded floating proposals.

Moment and flow mutations are bounded, and every proposal reconstructs all pair flows from the stated parameterization. The retained points are rationalized and checked for exact normalization, positivity, moment bounds, flow conservation, and atom inequalities. These necessary aggregate conditions alone are not generally sufficient for realization; the four saved winners happen to have a stronger property that makes their realizations explicit.

## Campaign

The seed is 973041. Supports are visited in decreasing size, cycling through all 93 choices before revisiting them. Restarts use 360 proposals unless the global CPU boundary interrupts them. Every incumbent and initial value used by the greedy search is fully evaluated. The [result](adjacent-partition-large-result.json) records a start, completion, and proposal count for each support.

| Operation | Count |
| --- | ---: |
| Discrete type support visited and fully initialized | 93 |
| Restart started | 117 |
| Restart completed | 116 |
| Mutation proposal | 41,944 |
| Accepted proposal after all partitions | 13,246 |
| Lazy rejection from a sufficient partition witness | 28,697 |
| CPU-interrupted proposal, discarded | 1 |
| Fully evaluated point, including initialization | 13,363 |
| Actual partition evaluation during search | 2,942,993 |

The proposal categories sum to 41,944. The fully evaluated point count is the sum of 117 initial points and 13,246 accepted proposals. The last restart is partial; no partial score becomes a winner. Only the best complete incumbent at each of the four type counts is retained for exact replay.

| Positive type count | Retained type set | Exact upper, shown approximately | Exact margin, shown approximately |
| ---: | --- | ---: | ---: |
| 5 | \(0,1,3,5,7\) | 0.5555391548849367 | \(-1.64006706189\times10^{-5}\) |
| 6 | \(0,1,3,4,6,7\) | 0.5555289841235804 | \(-2.65714319752\times10^{-5}\) |
| 7 | \(0,1,2,3,4,6,7\) | 0.5555196185819850 | \(-3.59369735706\times10^{-5}\) |
| 8 | \(0,1,2,3,4,5,6,7\) | 0.5555088936894419 | \(-4.66618661136\times10^{-5}\) |

Every exact margin in the record is a rational number strictly below zero. The main masses again concentrate near a boundary, while most extra types remain tiny. No global optimality is claimed.

## Exact realization

All four retained points have \(Q_\sigma=h_\sigma^2\). A finite positive weight list with this equality consists of one atom. The pair-atom condition and flow conservation then force

\[
A_{\sigma\rho}A_{\rho\sigma}=0,
\qquad
A_{\sigma\rho}+A_{\rho\sigma}=h_\sigma h_\rho.
\]

Thus every inter-type pair has a definite orientation and all aggregate data are jointly realized by one label per type. The three core labels and their type bits determine the remaining arcs; only the two prescribed adjacent core pairs are missing.

The [realization program](adjacent-partition-large-realize.py) adds every eligible distinct triple and applies the exact optimal repair. If type \(101\) is present, its single conflicting quartet loses a minimum-product face; otherwise there is no deletion. It converts all rational masses to positive integer weights using the common denominator and sends the complete template to the independent full-multiset receiver.

The four [retained templates](adjacent-partition-large-template.json) have eight, nine, ten, and eleven labels. All 2,541 four-label multisets pass. Their exact numerators and denominators give precisely the stored strongest partition upper values. This equality also has a direct explanation: at the singleton partition, each group has one label, so its cubic moment and conditional score Jensen term are exact. Every other partition remains an upper bound for the same construction.

The saved candidates are consequently actual legal finite templates, with negative strict counterexample margins. They are not positive counterexample certificates or new equality constructions.

## Verification and resource

Startup calibration compares all 5,272 partition values in one fixture at each type count with the frozen eager evaluator. The maximum floating difference is \(2.220446049250313\times10^{-16}\). Separate cutoffs on either side of the true minimum test lazy acceptance and rejection. This exercises the implementation; the rejection rule is justified by the minimum identity above.

The search used 20.000010 CPU seconds. Calibration, search, exact rationalization, and full partition evaluation of the winners together used 22.123716 CPU seconds, 22.855323 wall seconds, and 38,076,416 bytes of peak resident memory. These timers are captured before final JSON serialization and write. The separate finite realization used 0.011980 CPU seconds and 34,324,480 bytes.

The [independent review](adjacent-partition-large-review.md) reproduces all four points and all 5,272 partition values with a separate exact evaluator. A further independent checker verifies all 2,541 multisets and each exact density without importing the template receiver. These checks and a separate source inspection used 1.919940 CPU seconds, bringing the recorded producer, realization, and review total to 24.055636. The local allocation was 45 CPU seconds and 300 MB, with ten CPU seconds reserved for independent replay. No native solver or new dependency was used.

Reproduce from the repository root:

```sh
uv run --no-project research/weighted-template-counterexample/work/adjacent-partition-large.py --search-cpu 20 --output <fresh-result-json>
uv run --no-project research/weighted-template-counterexample/work/adjacent-partition-large-realize.py
```

The second command realizes the frozen default result and writes the template record. Because the search stops by CPU time, another run can stop at a different seeded proposal. Exact candidates, every partition upper value, complete realizations, and source hashes are retained so their arithmetic can be checked without repeating the search.
