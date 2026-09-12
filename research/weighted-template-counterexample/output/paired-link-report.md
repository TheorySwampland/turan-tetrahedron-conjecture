# Paired extension report

## Result

The counterexample goal remains unresolved. No ordinary simple tetrahedron-free construction with limiting density strictly greater than \(5/9\) was found. The best actual verified limiting density remains exactly \(5/9\).

The new result excludes every two-label extension at the zero first-derivative boundary of the fixed twelve-label red/blue/red/blue seed. Retain all old edges and equal old weights, and require both old-pair link scores to be 80. Then every legal extension has density strictly below \(5/9\), for arbitrary positive weights of the two new labels and every legal new-only edge. This is a restricted extension theorem, conditional on the recorded finite ordinary bounds and the previously checked single-link maximum.

The proof combines a complete SAT certificate for a balanced target with a separate analytic extension to unequal weights. The [preceding constructive frontier report](constructive-frontier-report.md) records the seed, the exact single-link maximum, the complete one-label obstruction, and other constructive routes. The present result does not settle extensions with a lower link score, changed old relative weights or edges, or more new labels.

## Constructive target and certificate

The old seed has twelve unit-weight labels, numerator \(K_0=960\), and density \(5/9\). For each new label, allow an arbitrary old-pair link, including repeated old labels, together with arbitrary outgoing repeated edges. Also allow arbitrary mixed edges \(ixy\). Initially omit all new-only edges.

With old-pair link scores \(W_x=W_y=80\), outgoing degrees \(D_x,D_y\), and \(E\) mixed edges, set \(B=D_x+D_y+2E\). Equal new weights \(\varepsilon\) give the exact margin

\[
9K-5Q^3=\varepsilon^2(27B-720-40\varepsilon).
\]

The first strict target is \(B\ge27\). A realizing assignment at \(B=27\) would yield a fourteen-label rational certificate with old integer weights five, new weights one, \(Q=62,K=132405\), and margin five. These are conditional conversion values; no such assignment exists under the retained premises.

The [paired model and execution note](../work/paired-link.md) records complete repeated-label legality: 192 edge variables and 602 distinct clauses. One prescribed preflight independently constructed these clauses from all 2,380 four-label multisets, checked three actual fourteen-label fixtures through 7,140 literal receiver checks, and checked the exact score encodings.

The first 2,056-variable, 17,558-clause formula returned UNKNOWN when its incomplete DRAT trace reached the inherited 20,000,000-byte file limit. The [analytic frontier](../work/paired-link-frontier.md), committed separately as `d420361`, then justified additional necessary constraints and a new-label symmetry reduction. These leave five aggregate balanced profiles and force substantial pair structure in the ten-mixed-edge branch. The original formula survives unchanged as the prefix of the strengthened instance.

The strengthened formula has 3,918 variables and 23,135 clauses. After 96 prescribed guarded-cardinality controls passed, one solver returned UNSAT and the independent DRAT checker verified its complete 7,582,445-byte proof. Therefore \(B\le26\) for every legal target assignment, using the reviewed transfer from the strengthened clauses. The [source review](../work/paired-link-strengthening-review.md), [execution review](../work/paired-link-execution-review.md), and [artifact ledger](../work/paired-link-ledger.json) separate the analytic premises, Boolean certificate, and actual execution. The computational batch was committed as `d12c459`.

## Arbitrary positive new weights

The [unequal-weight deduction](../work/paired-link-unequal.md), with its [independent review](../work/paired-link-unequal-review.md), requires no new mathematical execution and was committed separately as `296da51`. For new weights \(a,b>0\), the exact margin without new-only edges is

\[
-(180-27D_x)a^2+2(27E-180)ab-(180-27D_y)b^2-5(a+b)^3.
\]

Single-link loop bounds, ordinary deletion counts, and the checked balanced bound leave only one aggregate profile that could have a positive quadratic direction: loop counts \((4,6)\), outgoing degrees \((5,1)\), and ten mixed edges. Every six old labels contain an old distinct triple. Applying that fact to the six unlooped vertices of the second link forces a missing pair. Replacing that label's outgoing set by the pair's endpoints is legal and produces outgoing degrees \((5,2)\), contradicting the already checked target \(B\ge27\). Hence the quadratic is nonpositive in every positive direction.

Legality allows at most one new-only edge, either \(xxy\) or \(xyy\). Its margin contribution is at most \(4(a+b)^3\), by

\[
4(a+b)^3-27a^2b=(a-2b)^2(4a+b)\ge0
\]

or the exchanged identity. The complete boundary extension thus satisfies

\[
9K-5Q^3\le-(a+b)^3<0.
\]

This final analytic step extends the theorem beyond the equal-weight, omitted-new-only-edge scope of the native instance. It does not change what that instance alone proves.

## Premise and resource

The finite ordinary bounds \(b_{11}\le102\) and \(b_{13}\le174\) are accepted external inputs, with versioned provenance in [finite bound transfer](../work/finite-bound-transfer.md). Their original computations were not re-proved locally in this continuation. The exact row-link maximum 80 has its previously retained local SAT certificate. The new source reviews verify why these facts supply necessary cuts; DRAT verifies the resulting finite Boolean formula.

| Invocation | Outcome | Complete-command CPU second |
| --- | --- | ---: |
| Original preflight | PASS | 0.15 |
| Original pilot | UNKNOWN at the file-size cap | 6.16 |
| Strengthened preflight | PASS | 0.11 |
| Strengthened pilot and checker | UNSAT_VERIFIED | 7.26 |
| Total | Two solvers, one checker | 13.68 |

The total is within the chosen twenty-CPU-second local allocation at the timers' displayed precision. The largest recorded combined peak-RSS upper bound is 110,051,328 bytes, below 200 MB. Native work was sequential. The original censored trace, all source snapshots, logs, command records, and timings remain unchanged. The strengthened result does not retroactively turn the original UNKNOWN into an UNSAT result. Both logs display effective seed 2000000000, although their commands requested different larger values.

Two source-review agents encountered service usage limits after delivering their static reviews. The lead preserved the completed file and message handoff. A further spawn hit the thread limit; reusing the existing assembly reviewer completed the execution and analytic reviews. These service events involved no hidden mathematical invocation. Metadata inspection added no solver call or proof replay. Commits used only explicit frozen paths in this unit, leaving concurrently reviewed files for their own batches.

The [report assembly review](../work/paired-link-report-review.md) checks this final scope, the orientation updates, and the separation between measured computation and subsequent analytic deductions.

## Remaining direction

Retire this boundary search. A larger timeout, a new effective seed, unequal new weights, or adding a new-only edge cannot escape the proved theorem. A new constructive route must change an assumption that matters: a lower old-pair link score with a finite positive-weight gain, changed old weights or old edges, or more than two jointly inserted labels.

One concrete untested mechanism is to vary the old row masses while retaining a colored-row equality seed, then derive the joint-insertion margin before choosing any finite encoding. The unit-weight finite-count cuts do not automatically transfer to that weighted problem. This is an opening in the present proof, not evidence of an improving example or authorization to repeat the closed pilot on a larger grid. A new route should first exhibit a complete legal parameterization and an exact potential improvement outside the established exclusions.
