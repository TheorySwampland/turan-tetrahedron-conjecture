# Crossing-sum-thirty-five report

## Result

The complete crossing-sum-thirty-five boundary is closed for improvement in the fixed RBRB route. Accepted hand proofs and the new seventy-two-placement **UNSAT_VERIFIED** result, with independent execution review **PASS**, give the necessary conditions

\[
\boxed{B\le34,\qquad N_{\mathrm{sat}}\le2.}
\]

Here \(N_{\mathrm{sat}}\) counts the three-row supports whose crossing counts sum to eighteen. The ordinary counterexample objective remains unresolved, and the best actual verified limiting density remains \(5/9\). The saturated-triangle bound was established independently of the new seventy-two-placement run.

The route fixes the twelve-label ordered RBRB equality seed, retains all its old edges, gives equal masses to the three cells of each row, and adds one new label through an old-pair link while omitting every repeated-new-label edge \(xxi\). For its row-count matrix A, write

\[
B=\sum_{i<j}b_{ij},\qquad C=5J-A.
\]

Improvement requires a negative quadratic value of C at positive row masses. All crossing-boundary conclusions below retain this fixed route. The [previous canonical report](row-zero-boundary-report.md) and its [accepted assembly review](../work/row-zero-boundary-report-review.md) remain the historical source for the preceding finite result.

## Complete crossing boundary

The reviewed [crossing-sum classification](../work/row-cross-sum-thirty-five.md), with its [review](../work/row-cross-sum-thirty-five-review.md), gives \(B\le35\) under improvement and exactly five necessary crossing patterns at equality. In analysis edge order \(01,02,03,12,13,23\), their complete coverage is:

| Crossing vector | Saturated triangles | Complete exclusion |
| --- | ---: | --- |
| \((7,6,6,5,5,6)\) | 3 | Complete Schur reduction and preceding verified 48-placement C1/C2 exclusion |
| \((7,5,6,6,5,6)\) | 2 | Complete T1/T2/T3 reduction and new verified 72-placement exclusion |
| \((6,5,7,7,5,5)\) | 2 | Positive definite lower matrix from disjoint seven-block endpoints |
| \((6,6,6,6,6,5)\) | 2 | Literal crossing obstruction with full independent review PASS |
| \((5,6,7,7,6,4)\) | 2 | Positive definite lower matrix from disjoint seven-block endpoints |

These are matrix-index assignments to the fixed physical rows. Neither the classification nor its placement counts assume that arbitrary row permutations preserve seed legality.

The [disjoint-seven proof](../work/row-disjoint-seven-boundary.md), with [full review](../work/row-disjoint-seven-boundary-review.md), closes the third and fifth rows uniformly over their internal assignments. Every row is an endpoint of a count-seven block, so the retained improving-endpoint theorem bounds every internal count by two. Both actual deficit matrices dominate explicit positive definite matrices by nonnegative diagonal differences. The argument needs no new unit-score calculation, zero-endpoint strengthening, or finite realization test.

The accepted [five-six/one-five crossing proof](../work/row-near-six-crossing.md), with [full independent review](../work/row-near-six-crossing-review.md), is stronger than an internal-profile exclusion. It rules out the fourth row's crossing assignment itself, including the case with every internal pair absent. Its scope is independent of row masses, unit score, and improvement. The cover graph has two ordinary components and one component with two degree-two vertices. The proof retains both possible mechanisms: an all-six cover assignment with one extra missing pair, and a separate exceptional component. Literal old triples exclude both. It does not silently impose exact cover equality on the two deficient covers.

Separately, the reviewed [formal classification](../work/row-five-six-boundary.md), with [review](../work/row-five-six-boundary-review.md), found nineteen normalized negative matrices for that fourth crossing vector under the stated aggregate, proper-principal, and two literal face filters. They represent fifty-eight diagonal assignments for a fixed count-five edge and 348 distinct physical matrix placements; one formal type has a singular all-six \(333\) proper face. Those are hand counts of formal matrices, not realized links or an executed search. The crossing-only theorem now excludes every actual realization independently of that nineteen-type list. No 348-placement native union is needed or claimed.

All five rows of the table are now closed for improvement. Integrality yields \(B\le34\). The native result alone has only its exact seventy-two-matrix scope; the complete five-pattern classification and each separate exclusion are needed for the global crossing bound.

## Number of saturated triangles

The accepted [lower three-saturated proof](../work/row-three-saturated-lower.md), with [full review](../work/row-three-saturated-lower-review.md), already establishes

\[
N_{\mathrm{sat}}\le2
\]

for every improving link in the fixed route, at every crossing sum. This conclusion does not depend on the new seventy-two-profile attempt.

For exactly three saturated triangles, name their common row zero and let S be the sum of its three incident crossing counts. Their equations give \(B=54-S\). The improving crossing maximum seven forces \(B\ge33\), while the fourth unsaturated triangle gives \(B\le35\). The new hand proof closes sums thirty-four and thirty-three by positive definite lower forms for incident counts \(677\) and \(777\), respectively.

At sum thirty-five, the [complete earlier Schur reduction](../work/row-three-saturated-boundary.md) leaves exactly the twenty-four C1 and twenty-four C2 placements already excluded by the [preceding verified union](../work/row-zero-anchor-execution-review.md). Four saturated triangles are closed by the retained saturation assembly and all-six literal obstruction. The at-most-two conclusion therefore combines the new hand squares with those explicitly retained older results. It excludes improvement, not every legal link with three or four saturated triangles.

## New seventy-two-profile target

The reviewed [seven-five-six reduction](../work/row-seven-five-six-boundary.md), with [full independent review](../work/row-seven-five-six-boundary-review.md), is complete for the remaining crossing vector \((7,5,6,6,5,6)\). A count-seven endpoint has internal count zero, the other has count at most two, and proper-support closure permits an exact leaf Schur reduction. Both leaf deficits at least two give a positive definite lower matrix. The two placements of a deficit-one leaf then leave exactly:

| Tag | Internal counts | Final old row cell masses | \(\lambda\) in \(Cw=-\lambda\mathbf1\) | Placements |
| --- | --- | --- | ---: | ---: |
| T1 | \((0,2,4,3)\) | \((6,10,20,12)\) | 2 | 24 |
| T2 | \((0,1,4,3)\) | \((36,50,130,82)\) | 2 | 24 |
| T3 | \((0,2,3,4)\) | \((17,21,32,46)\) | 3 | 24 |

Each has positive definite proper principal matrices and a negative full form at a positive vector. The three placement families are disjoint. An equality case of the Schur determinant is retained as positive semidefinite and supplies no fourth negative type.

The masses in the table are already final, repeated across each row's three old cells, with new-label mass one. T3 deliberately uses \(\lambda=3\): imposing the other targets' right-hand side \(-2\mathbf1\) would give noninteger masses. The exact conditional construction controls are:

| Tag | Q | K | \(9K-5Q^3\) |
| --- | ---: | ---: | ---: |
| T1 | 145 | 1693728 | 427 |
| T2 | 895 | 398287728 | 2677 |
| T3 | 349 | 23616324 | 4171 |

These positive margins do not assert literal realization. A SAT outcome would still require the complete native and canonical formula checks, exact profile and mass checks, and all 1820 literal four-label-multiset checks before independent candidate review.

## New execution

The [new allocation and outcome](../work/row-b35-anchor-experiment.md) are separate from the terminal forty-eight-profile C1/C2 attempt. The allocation provided twenty aggregate CPU seconds, 200000000 memory bytes, and 20000000 bytes per output file for one preflight, one pilot, one CaDiCaL call, and at most one conditional DRAT check. No unused balance from the preceding attempt carried forward. The attempt is terminal, with no retry or expanded target authorized.

Source commit 8ef85b6 froze all three new programs, the 191-pin [manifest](../work/row-b35-anchor-source.json), pre-execution allocation, and complete [static source review PASS](../work/row-b35-anchor-source-review.md) before execution. The exact union retains the actually preflighted frontier base of 1188 variables and 4121 clauses. Seventy-two selectors add nineteen nonconstant exact-count bounds per profile and one selector disjunction. The saved formula has the prescribed **1260 variables and 5490 clauses**. New hand implications were not silently added to the base.

The prescribed preflight passed seventy-two positive suffix profiles, seventy-two all-false cases, 5112 wrong selectors, 1368 one-count shifts, and seventy-two formal arithmetic records. Forty-eight directed shifts join T1 and T2 under the same placement; T3 has no such adjacency. These controls concern the exact suffix and arithmetic, not actual legal primary fixtures.

After the root inspected the complete passing preflight, the sole pilot called CaDiCaL once with seed 6091501. It returned clean exit 20 and closed a complete 545732-byte proof. The one conditional DRAT-trim call returned zero with the exact terminal s VERIFIED. The retained pilot status is **UNSAT_VERIFIED**, and the full [independent execution review](../work/row-b35-anchor-execution-review.md) is **PASS**. Both final resource guards passed. The audit checked all 191 source pins, eight matching archives, nineteen runtime artifacts, saved formula and control records, and native terminal and resource scopes without mathematical replay.

The saved [CNF](../work/row-b35-anchor-pilot.cnf) has SHA-256 9b4a9d96f82bc3135dd42461c1eb364b52bc5147b7578d36b25e91fb74830535. The [complete proof](../work/row-b35-anchor-pilot.drat) has SHA-256 85ec4bfa454662e1a59897ce1c5c2457a9f44ccfa1c77198f6803818d6a0d069. The manifest identity is 7af6ae8bb11c83046c05f0f334fefe4b817f381b6711f543bffa9c1aa4a9bcb4. No proof was replayed for this report.

| Prescribed command | External user CPU | External system CPU | Complete CPU | External wall |
| --- | ---: | ---: | ---: | ---: |
| Preflight | 1.90 | 0.06 | 1.96 | 2.16 |
| Pilot, solver, and proof check | 0.28 | 0.07 | 0.35 | 0.42 |
| Total at displayed precision | 2.18 | 0.13 | **2.31** | **2.58** |

The 2.58 seconds are the sum of the two command wall times and exclude the intervening root inspection. The narrower body CPU samples are 1.900228 and 0.290922 seconds, totaling 2.191150. They overlap the complete-command intervals and are not added. The conservative mathematical-process RSS bound is \(32538624+2\cdot52592640=137723904\) bytes, below 200000000. This sum of individual peaks covers the controller, one native child, and one synchronous monitor; it is not a simultaneous whole-launcher measurement and excludes the outer shell, time, and uv processes. The aggregate watchdog is sampled. Body samples omit interpreter/import startup and final export/teardown, which the external command timers include.

There were two controller commands and two formula generations, one solver call, and one proof-checker call. All nineteen runtime artifacts remained within the file cap. There was no setup, failed mathematical invocation, retry, historical replay, candidate decoder, or literal receiver execution. The statically reviewed positive reception path was not invoked.

Evidence commit 27c0f28 retains the nineteen runtime artifacts, completed allocation Outcome, and execution review. The native logs and their original whitespace remain unchanged. The [new ledger](../work/row-crossing-35-ledger.json) connects the accepted proof chain and new execution with the retained earlier report identities; the separate [assembly review](../work/row-crossing-35-report-review.md) checks this report and the final scoped handoff.

The earlier C1/C2 union remains a separate historical premise: it had forty-eight profiles, dimensions 1236/5034, a verified complete UNSAT proof, and 0.97 complete-command CPU seconds at displayed precision. Its mathematical controls and certificate were not replayed for this report. The older A0/A1/B union was another different forty-eight-profile experiment and is likewise not the new target.

## Two-label consequence and remaining direction

The reviewed [two-label low-score theorem](../work/row-two-label-low-score.md), with [full review](../work/row-two-label-low-score-review.md), closes cooperation between two old-pair links when each is nonimproving at the chosen homogeneous old row masses and outgoing repeated-new-label/old-label edges are omitted. It permits arbitrary positive unequal new masses and every legal mixed and new-only edge.

Writing S for the old row-mass sum, a,b for the new masses, and \(\delta_j=5S^2-W_j\ge0\) for each pointwise deficit of the weighted old-pair score \(W_j\), the exact bound is

\[
9K-5Q^3
\le-27(a\delta_x+b\delta_y)
-\frac92S(a+b)^2-(a+b)^3<0.
\]

Thus an omitted-outgoing two-label improvement would already supply an improving one-label old-pair link at the same old masses. Arbitrary deleted sublinks of two clone links satisfy these pointwise assumptions at every positive homogeneous row-mass vector, including nonempty deletions with genuinely lower unit scores. Unit score below eighty alone does not establish the required weighted deficit inequalities.

Allowing outgoing repeated-new-label/old-label edges remains a distinct open possibility. The same note gives an exact quadratic coefficient criterion for a fixed actual legal pattern and mass ratio, together with tests that each individual one-label restriction remains nonimproving for every positive new mass at those same old masses. No legal pattern satisfying those cooperative conditions has been produced. The theorem does not settle three or more new labels or changes to the old seed edges.

Remaining improving one-label candidates have \(B\le34\), zero to two saturated triangles, internal counts between zero and four with total at most eleven, and each crossing count at most seven. Every count-seven block has one empty internal endpoint and the other count at most two. The retained proper-support closure and exact full-support criterion still apply. These are necessary conditions, not a complete classification or an existence claim.

No actual construction has been found in that remainder. Lacia prepared this report by hand, source reading, and metadata inspection only; no mathematical execution or historical replay was performed for this writing task. The full fixed-seed route and the ordinary strict-density counterexample objective remain open.
