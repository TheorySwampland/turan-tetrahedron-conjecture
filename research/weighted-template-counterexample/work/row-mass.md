# Row mass deformation

## Constructive mechanism

The [paired boundary theorem](paired-link-unequal.md) fixes every old weight of the twelve-label red/blue/red/blue seed. This route changes the old row masses while retaining a legal equality seed, then adds a new label with an arbitrary old-pair link. Its weighted score may improve even if its unit-weight score does not. A strict weighted link excess gives an explicit rational counterexample by the retained exact extension conversion.

Give each of the three labels in old row \(r\) weight \(z_r>0\), and set \(S=\sum_rz_r\). The old template remains legal and has \(Q_0=3S,K_0=15S^3\). For a legal pair link \(L\), define the symmetric four-row coefficient matrix \(A\) by counting selected ordered pairs between rows. A selected loop contributes one to its diagonal entry and a selected within-row nonloop pair contributes two. Then

\[
W(z)=z^TAz,\qquad F(z)=W(z)-5S^2.
\]

The [independent analytic preflight](row-mass-preflight.md) derives the complete weighted formula, exact conversion, and structural restrictions. At \(z=\mathbf1\), the checked single-link maximum is 80. For a link attaining 80, put \(h_r=\sum_sA_{rs}\); the four integers sum to 80, and the row derivatives of \(F\) are \(2h_r-40\).

Thus every nonconstant row gradient has a row with \(h_r\ge21\). Choosing that row mass five and the other row masses four gives

\[
F(4\mathbf1+e_r)=8(h_r-20)+(A_{rr}-5)\ge3.
\]

After multiplying the old masses by ten and giving the new label weight one, a legal witness would have

\[
Q=511,\qquad K\ge74129400,\qquad 9K-5Q^3\ge445.
\]

These are conditional values, not a constructed template. This target changes old relative weights and is outside the completed fixed-weight boundary theorem.

## Finite model

The [pure model](row-mass-model.py) retains all 78 old-pair link variables and all 184 old-edge legality clauses from the frozen row-link source. It requires the unit link score to be at least 80 and at least one of the four row sums to be at least 21. The previous checked bound makes the first requirement equality. No permutation of the differently positioned rows is assumed to be a symmetry.

Four fresh selectors express the disjunction. Each selected row activates one weighted totalizer, whose coefficients on the original pair variables are one for its loops, two for its internal nonloop pairs, one for pairs crossing that row, and zero otherwise. Auxiliary ranges are disjoint from the original link encoding, all selectors, and each other. No literature-dependent finite-count cut is added to the CNF.

The prescribed preflight checks four clone matrices against \(A=5J\), 32 clone selector/threshold controls, and 24 synthetic guarded-row assignments at scores 20, 21, and 22. The synthetic controls only test the new encoding; they are not asserted to be legal templates. One actual weighted clone fixture is sent to the unchanged literal receiver, with expected \(Q=511,K=74128500\), and margin \(-7655\). This requires 1,820 four-label-multiset checks and does not rerun the original row-link campaign.

A returned SAT assignment must satisfy every emitted clause before the model constructs the exact thirteen-label integer-weight template. It recomputes its weighted score, verifies the conversion identity, and performs literal legality and strict-margin reception. A completed UNSAT trace requires the independent checker before supporting an exclusion. UNKNOWN has no infeasibility interpretation.

## Allocation and execution boundary

This new route has a local allocation of sixteen aggregate mathematical CPU seconds, 200,000,000 bytes of memory, the inherited 20,000,000-byte native file cap, and one worker. The [separate launcher](row-mass-run.py) reserves output names, archives its model and itself before execution, pins its dependencies and analytic preflight, and uses the frozen interruption-safe native wrapper. Trace hashing and child cleanup remain in finalizers.

After source review, the lead authorizes one prescribed preflight, with a one-second soft and two-second hard process CPU limit. Inspect its actual complete-command time before one native pilot. The pilot has seven solver CPU seconds and at most six checker CPU seconds, with eight/seven-second outer wall limits and a 14.5-second aggregate body watchdog including monitor children. Its checker starts only if the body has used at most eight CPU seconds. The preflight and complete-command overhead must fit the remaining 1.5-second reserve; the two-second preflight hard limit alone does not ensure that condition.

The requested solver seed is 6091206, within the range displayed by the preceding solver. Native work is sequential. A failure does not authorize a larger run automatically, and sources or records from a failed invocation must remain intact. The closed fixed-weight targets receive no new run.

An UNSAT certificate for this first-derivative target would establish \(h_r=20\) for every unit-score-80 link. On its own, that would leave second-order row deformations and lower unit scores outside the conclusion. The [independent mechanism study](row-mass-mechanism.md) investigates matrix criteria for those remaining weighted directions separately; its analytic claims require their own review before being used to strengthen the outcome.

## Initial execution

The [static source review](row-mass-source-review.md) passed before execution. The prescribed preflight then passed every control and the one literal fixture, using 0.15 complete-command CPU second. It built a formula with 1,581 variables and 10,586 clauses. The original score-80 link formula has 901 variables and 8,157 clauses; row selectors are 902 through 905. The source snapshots and all dependency hashes matched the reviewed files. The preflight cost left 15.85 CPU seconds in the initial allocation, sufficient for the planned 14.5-second pilot body and command reserve.

The solver returned 20 with `s UNSATISFIABLE` and a complete 13,278,986-byte binary DRAT trace. Its requested and displayed seed were both 6091206. The first proof checker then stopped with `SIGXCPU` (return code \(-24\)) at its six-second process CPU limit. Its buffered log is empty and supplies no verification or progress evidence. The [initial pilot record](row-mass-pilot-run.json) correctly remains **UNSAT_UNCHECKED**. No row-gradient identity or weighted exclusion is inferred from that unverified status.

The complete-command pilot used 12.47 CPU seconds. With the preflight, the initial total is 12.62, within sixteen seconds. The narrower invocation-body intervals sum to 12.543306 seconds; these overlap the external measurements and are not added to them. The largest combined producer/child peak-RSS upper sum is 123,305,984 bytes, below the 200 MB allowance. There was one mathematical preflight, one solver, and one censored proof checker.

## Verification-only revision

The complete proof already exists, so a separate check can change the mathematical status without repeating any search or encoding work. The remaining 3.38 seconds of the original allocation would be insufficient for a check already known to exceed six seconds. The lead therefore explicitly revises this route's local allocation from sixteen to twenty-six CPU seconds solely for one checker-only recovery. The original limit and censored invocation remain in their immutable records. This is a deliberate allocation revision, not compliance with the original sixteen-second ceiling.

The [separate recovery source](row-mass-proof-recovery.py) pins the exact pilot record, CNF, complete DRAT trace, resource helper, and frozen native runner. It imports no mathematical model, invokes no solver, reserves new outputs, archives its own bytes, and checks that its inputs remain unchanged afterward. It gives the same independent checker ten CPU seconds and eleven wall seconds, with an 11.5-second aggregate body watchdog. Adding that watchdog to the already measured 12.62 seconds leaves 1.88 seconds for the complete-command reserve under the revised allocation. Source review must precede this single recovery. There is no automatic further retry.

The [mechanism review](row-mass-mechanism-review.md) independently verifies a useful strengthening that remains conditional on successful finite checking: if the gradient target is excluded, every score-80 link is dominated by \(5S^2\) for all positive row masses, because the row-pair inequalities make its zero-gradient matrix positive semidefinite. The same reviewed note supplies a five-support cofactor criterion for all lower-score weighted gains. It does not assert that a realizing link exists.

## Verified result

After the [recovery source review](row-mass-recovery-review.md) passed, the one checker-only recovery returned zero with `s VERIFIED`. It read all 13,278,986 bytes of the same proof and the same 1,581-variable, 10,586-clause formula. Its [result](row-mass-proof-recovery-result.json) records **UNSAT_VERIFIED**, with unchanged input hashes. The [original pilot](row-mass-pilot-run.json) remains `UNSAT_UNCHECKED`, accurately retaining the first censored check. The [execution review](row-mass-execution-review.md) distinguishes these two stages; the [ledger](row-mass-ledger.json) freezes the complete inventory.

The verified formula excludes every legal link with unit score at least 80 and a row sum at least 21. In particular, every link with unit score exactly 80 has four row sums equal to twenty. Combining this with the independently reviewed row-pair and signed-Laplacian argument proves

\[
W(z)\le5\Bigl(\sum_rz_r\Bigr)^2
\qquad(z_r>0)
\]

for every such link. Adding a new label of any positive weight \(a\), with that link and no outgoing repeated edges, then has margin

\[
27a\bigl[W(z)-5S^2\bigr]-45Sa^2-5a^3<0.
\]

This closes the entire unit-score-80 link family for arbitrary positive old row masses and arbitrary positive new weight. The final theorem uses the explicit checked CNF and the literal row-pair argument; it does not use the optional ordinary-thirteen-vertex refinement from the analytic preflight. It leaves links with unit score below 80, outgoing repeated new-label edges, changes of the old edge relation, and more general old weight patterns outside its scope.

| Invocation | Outcome | Complete-command CPU second | Invocation-body CPU second | Combined peak RSS upper, byte |
| --- | --- | ---: | ---: | ---: |
| Prescribed preflight | PASS | 0.15 | 0.112008 | 31,358,976 |
| Solver and initial proof check | UNSAT_UNCHECKED; checker `SIGXCPU` | 12.47 | 12.431298 | 123,305,984 |
| Checker-only recovery | UNSAT_VERIFIED | 6.72 | 6.685554 | 118,800,384 |
| Total CPU / maximum RSS upper | One solver, two checker calls | 19.34 | 19.228860 | 123,305,984 |

The total includes the censored verification. It exceeds the original sixteen-second allocation and is within the explicitly revised twenty-six-second allocation at the external reports' displayed precision. No solver or mathematical preflight was repeated. Subsequent metadata inspection and analytic review add no mathematical invocation. The best actual verified limiting density remains exactly \(5/9\); no strict candidate was produced.

## Reproduction and next target

The retained commands were run from the repository root with the following common prefix, followed by the indicated stage or script:

```sh
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/row-mass-run.py preflight
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/row-mass-run.py pilot
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/row-mass-proof-recovery.py
```

Standard output and external timing were redirected to the corresponding retained command logs and `.time` files. The sources reserve their output names and are intended to regenerate records only in a separate copy where those generated paths are initially absent. The recovery additionally pins the original pilot record and inputs; a fresh solver run's timing-dependent record will not have that historical identity. Directly replaying the retained checker command on the saved CNF and proof verifies the finite certificate without generating a new model or solver result. The retained run used Python 3.14.6, CaDiCaL 3.0.1, and the exact native binary hashes recorded in its JSON files.

The next weighted first-order question is a legal link with unit score at most 79 that passes one of the five reviewed cofactor sign conditions. Unlike a weight grid, that finite Boolean-and-cofactor target covers every possible positive row-mass improvement in this fixed-edge, no-outgoing-edge model and supplies exact integer masses if satisfiable. Its representation is proved, but an implementation and a feasibility result remain absent. The formal score-78 profile rejected by the three-row covering cut is not a candidate for this next task.
