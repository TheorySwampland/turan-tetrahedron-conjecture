# Crossing-sum-thirty-four report

## Result

The complete crossing-sum-thirty-four boundary is closed for improvement in the fixed one-label route. Every remaining improving candidate must have **crossing sum at most 33 and unit score at most 77**. The proof combines a complete hand classification with the verified exclusion of 468 exact count matrices. The ordinary counterexample objective remains unresolved, and the best actual verified limiting density remains `5/9`.

The fixed one-label route retains the twelve-label ordered RBRB seed and all its old edges, gives equal masses to the three cells in each row, and omits every repeated-new-label/old-label edge `xxi`. Write A for the row-count matrix, `a_i` for its diagonal counts, `b_ij` for its crossing counts, and

\[
B=\sum_{i<j}b_{ij},\qquad C=5J-A.
\]

The [preceding report](row-crossing-35-report.md) supplies `B≤34` and at most two saturated crossing triangles under improvement, with all four row masses positive, `a_i≤4`, and `∑a_i≤11`. A saturated triangle has crossing sum eighteen. These retained conclusions concern improvement in this fixed route; they are not unconditional upper bounds for every legal link.

## Complete hand reduction

The [seven-block classification](../work/row-crossing-34-seven.md), with [full independent review](../work/row-crossing-34-seven-review.md), gives exactly twelve aggregate crossing patterns at `B=34` containing a count seven. The four triangle deficits sum to four, and their possible multisets are `(3,1,0,0)`, `(2,2,0,0)`, and `(2,1,1,0)`. Seven patterns contain multiple sevens. Endpoint and empty-center implications give explicit positive definite lower matrices for all seven, uniformly over internal choices.

The remaining five single-seven patterns are closed by the [separate Schur proof](../work/row-crossing-34-single-seven.md) and its [independent review](../work/row-crossing-34-single-seven-review.md). Both orientations of the zero internal endpoint are retained. The only delicate pattern uses the accepted literal 043 and 224 exclusions on an all-six proper face; the proof does not silently replace proper-face semidefiniteness by strict definiteness. Thus an improving link at this crossing sum has every crossing at most six.

The loss from six on all six crossings is then two. The [complete remaining classification](../work/row-crossing-34-low.md), with [full review](../work/row-crossing-34-low-review.md), gives:

| Crossing pattern | Normalized negative types | Distinct physical matrix placements |
| --- | ---: | ---: |
| One count four, five counts six | 7 | 108 |
| Two adjacent counts five, four counts six | 13 | 264 |
| Two disjoint counts five, four counts six | 6 | 120 |
| Total | 26 | 492 |

The classification uses the retained internal-sum bound, proper-principal semidefiniteness, strict pair minors, and the applicable literal face and centered-row implications. Each branch has an exact copositivity criterion and an explicit positive negative-value witness. Equality cases are retained as positive semidefinite. Formal row permutations organize matrices and their placements; they do not assert physical symmetry of the seed.

Exactly two disjoint-five types are the historical A0/A1 targets, accounting for twelve placements each. Their accepted [execution review](../work/row-partial-anchor-execution-review.md) and [saturation report](row-saturation-report.md) remove precisely those 24 matrices. The full remaining realization target is therefore **24 normalized types and 468 placements**, distributed as `108+264+96` among the three families. This is a complete aggregate reduction.

## Literal equality face and crossing geometry

The new [333-face theorem](../work/row-333-face-extension.md), with [full independent review](../work/row-333-face-extension-review.md), proves that no actual legal link has a three-row face with internal counts `(3,3,3)` and all three crossings six, on any physical support. It is independent of improvement, row weights, and fourth-row data.

A count-three row must have either three loops or one ordinary pair and one loop. Crossing six excludes the three-loop alternative. The nine-triple cover then has exactly one missing pair per triple, reducing the loop columns to two phases on each normalized support. Necessary repeated-label and ordinary-pair clauses exclude every phase through explicit duplicate-cover violations. The independent review corrected one block attribution, from AC to BC in the exceptional support, before acceptance; the final proof and review retain that correction.

This removes all six singular formal types in the table above, or 72 placements. Their positive null face and negative outside coupling were valid formal mechanisms; the face itself has no literal realization. After both historical A0/A1 and this hand theorem, the analytically unclosed list has eighteen normalized types and 396 placements. The prescribed native union remains the complete 468-profile target and includes the 72 overlapping hand exclusions. No new face clause or changed target is inserted into the encoding.

The separately reviewed [crossing geometry](../work/row-crossing-34-geometry.md), with [review](../work/row-crossing-34-geometry-review.md), provides a different obstruction. Every all-six cover assignment has three pair-disjoint old-edge violations, so two extra missing pairs cannot repair it. Every actual low-crossing sum-thirty-four skeleton must therefore contain a cover component with no perfect matching. For the one-count-four pattern, component sizes `(8,6,6)` are also impossible; only the two split-surplus `(7,7,6)` regimes remain in that crossing-only analysis.

Those geometry results do not exclude all crossing skeletons at sum thirty-four. Their exact sixty-clause crossing formulation and the remaining nonmatching components are retained as a method record. Internal-pair feasibility is a separate question.

## Exact realization attempt

The [fresh allocation](../work/row-b34-boundary-experiment.md) provided twenty aggregate CPU seconds, 200000000 memory bytes, and 20000000 bytes per output file for one preflight, one pilot, one CaDiCaL call, and at most one conditional DRAT check. No preceding unused allowance carried forward. Sources, the [manifest](../work/row-b34-boundary-source.json), allocation, and the complete [independent static PASS](../work/row-b34-boundary-source-review.md) were frozen in commit `2d3ac8e` before execution. The manifest pins 63 work files and four unit-relative documents, including the actual retained runtime dependencies and directly relied-on accepted premises.

The unchanged, actually preflighted frontier base has 1188 variables and 4121 clauses. The union adds 468 selectors and 9192 nonconstant binary exact-count bounds, plus one selector disjunction. Its prescribed dimensions are **1656 variables and 13314 clauses**. There are 168 zero internal counts among the profiles; only their tautological zero lower bounds are omitted. Every upper bound remains present, and all singular-face profiles are retained.

The single [preflight](../work/row-b34-boundary-preflight-result.json) passed. It independently constructed profiles by their physical roles, checked the complete saved base and suffix, and tested 468 positive profiles, 468 all-false selector cases, 218556 ordered wrong-selector choices, and 9192 one-count shifts. The entire suffix topology was compared once; inactive negative-selector implications are automatically true. Each wrong selector had a directly checked false consequent. These compact controls cover all prescribed cases without repeatedly scanning the whole formula. They are semantic controls, not legal primary fixtures. The root read the complete resource-passing preflight and its controls before starting the pilot.

All 468 placements passed exact arithmetic checks, with 24 normalized records retained. For a raw positive integer direction w, let `d=−wᵀCw>0` and `S=sum(w)`. The prescribed scale

\[
L=\left\lfloor\frac{45S+5}{27d}\right\rfloor+1
\]

gives final old row cell masses `Lw` and new-label mass one. The conditional margin is `27L²d−45LS−5>0`. This does not assume a common value of `Cw`. A SAT result would require the complete native and canonical assignment, direct old-pair and count checks, the matching profile and masses, all 1820 literal four-label-multiset checks, and independent candidate review.

The sole [pilot](../work/row-b34-boundary-pilot-run.json) returned **UNSAT_VERIFIED**. CaDiCaL exited cleanly with code 20, and DRAT-trim exited cleanly with code 0 and `s VERIFIED`, with no censor or exception. The complete 2996724-byte [proof](../work/row-b34-boundary-pilot.drat) has SHA-256 `c17f83a2541d258f8832f291c032cad36f99296468ed319687785118c3965de7`; its 184269-byte [CNF](../work/row-b34-boundary-pilot.cnf) has SHA-256 `4106bd38d24cb016427f3dba75dda9aad4ff0262bff527ffe284a413ffdd76cb`. The complete [independent execution review](../work/row-b34-boundary-execution-review.md) passed, auditing the acceptance chain and preserved evidence without mathematical replay.

| Complete command | External CPU seconds | External wall seconds |
| --- | ---: | ---: |
| Preflight | 0.32 | 0.34 |
| Pilot, including solver and checker | 0.83 | 0.83 |
| Total at displayed precision | 1.15 | 1.17 |

The preserved external timers include interpreter startup and final export; the wall total excludes the root's interstage review. Overlapping body CPU samples total `1.074523` seconds and are not added. The conservative RSS upper bound is `150355968` bytes, covering controller peak `34455552` plus twice the largest reaped-child peak `57950208` for one native child and one synchronous monitor. Outer launchers are outside this explicit memory scope, and the aggregate watchdog is sampled. Both final resource guards pass, and all files are below the per-file cap.

All nineteen runtime artifacts are preserved, including six program archives and two manifest archives matching the frozen sources. There were exactly two controller commands, two formula generations, one solver, and one checker. No dependency setup, failed mathematical invocation, retry, source revision, historical replay, candidate decoder, or literal receiver occurred. Candidate reception was statically reviewed but not exercised. This allocation is terminal; unused allowance is not carried forward.

The new exclusion covers all 468 matrices in the complete low-crossing remainder. Together with the historical 24 A0/A1 placements, this closes all 492 classified matrices. The hand proofs close every sum-thirty-four pattern containing seven, and the preceding report already gives `B≤34`. Consequently every improving candidate in the fixed route satisfies

\[
B\le33,\qquad \mathbf1^\top A\mathbf1=\sum_i a_i+2B\le11+66=77.
\]

The independently retained bound of at most two saturated triangles still applies. This conclusion does not declare every legal sum-thirty-four link or crossing skeleton impossible; it excludes improvement at that sum under the stated route assumptions.

## Other construction mechanism

The [outgoing clone proof](../work/row-two-label-outgoing.md) establishes a deletion cost for arbitrary sublinks of the same specified top-red clone. If S is the old row-mass sum, `δ_j=5S²−W_j` is a link's ordered-score deficit, `D_j` is its outgoing old mass, and T is the mixed-support mass, actual legality gives

\[
\delta_x\ge(D_x-S)_+^2,\qquad
\delta_y\ge(D_y-S)_+^2,\qquad
\delta_x+\delta_y\ge(T-S)_+^2.
\]

The [complete coefficient proof](../work/row-two-label-outgoing-relaxation.md), with [full review](../work/row-two-label-outgoing-relaxation-review.md), now excludes improvement throughout this same-top-clone family with **arbitrary legal outgoing, mixed, and new-only edges**, at all positive new masses and positive homogeneous old row masses. It removes the earlier restriction `D_x,D_y≤S`. Weighted Cauchy and exact polynomial bounds close a relaxation using only the three deletion inequalities, mass caps, and the disjoint-support mass constraint when `xxy` or `xyy` is present. It does not assume coefficient realizability or use a finite native exclusion.

The independently reviewed [three-label proof](../work/row-three-label-cooperation.md), with [review](../work/row-three-label-cooperation-review.md), addresses a different route with outgoing repeated-new-label/old-label edges omitted. Under nonnegative individual deficits, it closes all full-clone old-pair links, even with different clone images, and the wider family having two ordinary pairs per old row in every link. Polynomial-identity equality links satisfy this condition; equality at a single chosen mass vector need not.

Any remaining three-label improvement must omit `xyz`, have common mixed-support mass greater than S, and have at least two mixed-support masses greater than `2S`. The note gives necessary and sufficient literal compatibility conditions and exact coefficient and finite-mass tests for a fixed actual pattern. No compatible improving pattern is supplied. Arbitrary deleted clones can lose the row-pair intersection property, so they are not all covered by the full-clone exclusion.

## Remaining question

The lower-sum one-label region `B≤33` remains open. Its actual crossing and internal-pair coexistence, including maximal internal completions of crossing skeletons, needs a further mechanism. Two-label links outside the common top-clone family and the remaining three-label compatibility and deletion-cost problem are also open. Changes to the old seed or its edges, unequal masses within a row, and other template families retain separate scope.

The [ledger](../work/row-crossing-34-ledger.json) and [assembly review](../work/row-crossing-34-report-review.md) connect the accepted evidence and this report. This is an exploration of the full ordinary strict-density counterexample objective; the restricted exclusions above do not prove the original conjecture.
