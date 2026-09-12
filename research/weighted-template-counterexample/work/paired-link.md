# Joint insertion of two new labels

## Constructive purpose

The [complete single-label obstruction](row-outgoing.md) fixes the twelve-label red/blue/red/blue seed and all its old weights and edges. It leaves joint insertions open. Two new labels create mixed terms through edges \(ixy\), so the sum of two individually nonimproving moves need not describe their joint density. This route tests that mechanism with an exact counterexample conversion.

Keep the old seed with \(Q_0=12,K_0=960\). Allow arbitrary \(ijx,ijy,xxi,yyi,ixy\) edges, including old-label loops in the first two groups. Omit \(xxx,xxy,xyy,yyy\). The full repeated-label legality conditions and variable counts are proved in the [independent preflight](paired-link-preflight.md). The [pure mathematical model](paired-link-model.py) implements 192 edge variables and 602 legality clauses. A second, literal construction of those clauses uses all 2,380 four-label multisets on fourteen labels.

Let the two old-pair link scores be \(W_x,W_y\); let \(D_x,D_y\) count \(xxi,yyi\) edges; and let \(E\) count \(ixy\). Write \(B=D_x+D_y+2E\). Require both link scores to be at least 80. The already checked single-link theorem implies they are then exactly 80. At equal new weights \(\varepsilon\), the margin is

\[
9K-5Q^3=\varepsilon^2(27B-720-40\varepsilon).
\]

The strict integer target is therefore \(B\ge27\). Any satisfying assignment immediately gives a rational counterexample by assigning weight five to every old label and weight one to each new label. At the first score \(B=27\), this would give

\[
Q=62,\qquad K=132405,
\qquad 9K-5Q^3=5.
\]

These are conditional values. The launcher checks every CNF clause. The model's decoder constructs the complete fourteen-label edge list and uses the unchanged literal receiver to verify legality and the exact strict margin before accepting a candidate.

## Analytic frontier

The [independent frontier](paired-link-frontier.md) combines the existing missing-position count with the accepted ordinary thirteen-vertex bound. It leaves seven possible aggregate profiles up to exchange of the new labels. Both profiles with eleven mixed edges are impossible. Five necessary candidates remain: two with loop counts \((4,4)\) and nine mixed edges, and three with loop counts \((4,6)\) and ten mixed edges. All have 221 distinct edges in their ordinary one-copy realization.

The ten-mixed-edge cases obey strong additional incidence conditions; the nine-mixed-edge cases have a four-unit pair-count deficit bound. These statements narrow the model without supplying a realizing assignment. The initial CNF keeps only complete legality and the three exact score thresholds. It does not add the literature-dependent frontier cuts, so its formula has no finite-count assumption built into its clauses.

The target fixes the old seed and old relative weights, uses equal new weights at the zero first-derivative boundary, and omits the two mixed new-only edges. An UNSAT proof for this target would leave unequal new directions, nonboundary link scores, different old data, and additional new labels outside its conclusion.

## Prescribed control and allocation

One preflight compares the analytic and literal legality formulas, then checks three actual clone-based fixtures with old images \((0,0),(0,1),(0,3)\). The latter two delete the \(xyy\) edge from the full clone pullback; deletion preserves legality. All have link scores 80 and outgoing degrees four, with mixed-edge counts respectively four, eight, and seven. Their numerators at unit weights are \(1464+6E\). The receiver checks 7,140 four-label multisets across these three objects, in addition to the 2,380 symbolic multisets used to compare clauses. The \((0,1)\) fixture passes the relaxed threshold \(B\ge24\); all three fail the strict threshold 27. Canonical assignments also check the remapped auxiliary variables of all three totalizers.

The separate [launcher](paired-link-run.py) reserves output names exclusively, archives its own source and the model before execution, pins all imported source identities, and retains results in a finalizer. Native execution reuses the already reviewed interruption-safe process wrapper. The mathematical model does not launch a solver on import.

The local allocation is twenty aggregate CPU seconds, 200 MB, and one worker. The fixed preflight has a one-second soft and two-second hard process limit. One native pilot may use ten solver CPU seconds and, on completed UNSAT, six proof-checker CPU seconds. Its aggregate watchdog is 17.5 CPU seconds, including monitor children; complete-command external timers account for startup and teardown separately. Native work is sequential. A timeout or unchecked proof is not an exclusion, and a pilot failure does not authorize a larger run automatically.

Source and launcher review precede the one mathematical preflight. A passed preflight is inspected before the native pilot. No new mathematical model or second solver invocation is authorized by a mere launcher correction; any failed source and run record must remain available.

## Initial execution

The fixed preflight passed. Its literal clause comparison covered 2,380 four-label multisets; all three actual fourteen-label fixtures passed 7,140 receiver checks. The complete initial formula has 2,056 variables and 17,558 clauses. The [preflight result](paired-link-preflight-result.json) retains all three literal templates and exact scores.

The first native invocation stopped with `SIGXFSZ` (return code \(-25\)) when its incomplete binary DRAT trace reached the inherited 20,000,000-byte file-size limit. It had not reached its ten-CPU-second allowance and produced no SAT or UNSAT result line. The [pilot record](paired-link-pilot-run.json) correctly says `UNKNOWN`; no proof checker was invoked. The trace, original source snapshots, exact CNF, logs, and whole-command timing remain unchanged. A file-size stop does not exclude the target.

The complete-command CPU measurements are 0.15 second for the preflight and 6.16 seconds for the pilot, totaling 6.31 at displayed precision. Their narrower invocation-body timers sum to 6.192786 seconds. The largest recorded combined peak-RSS upper sum is 77,758,464 bytes. The original twenty-second route allocation therefore has 13.69 recorded CPU seconds remaining before a further scoped computation.

## Structural strengthening

The existing analytic frontier supplies a reason to change the formula before another solve. The [strengthening review](paired-link-strengthening-review.md) proves that every original target has a representative, after possibly exchanging the two new labels, with the first loop count four and one of two exact count branches. It also supplies twelve ordinary-deletion inequalities and the forced pair structure in the ten-mixed-edge branch. Every cut is necessary for the target under the recorded finite premises and the checked single-link maximum.

The [separate adapter](paired-link-strengthened-model.py) retains the entire original formula and appends those constraints with one new selector and disjoint auxiliary ranges. This is an additional constrained search; it is not a claim that the initial formula was faulty or that its incomplete proof establishes anything. A checked proof for the new CNF would transfer to the original target through the independently reviewed cuts and new-label symmetry argument.

The new preflight checks 96 guarded cardinality assignments, including positive and negative input literals, both guard signs, both guard values, and threshold boundaries. It does not replay the old literal receiver checks. The [separate launcher](paired-link-strengthened-run.py) archives both new sources and pins the original model, analytic premises, and inherited process wrapper.

The lead authorizes one strengthened pilot within the remaining original allocation: six solver CPU seconds, at most five proof-checker CPU seconds, a 12.5-second invocation-body watchdog, the same 200 MB allowance and 20 MB native output cap, and one worker. Its preflight and complete-command timings must be added to the already spent 6.31 seconds. This revision is justified by the proved constraints and preserves the initial failed invocation; it does not increase the route allocation or authorize another larger retry automatically.

## Review handoff

Before the strengthened preflight, the lead re-read the adapter and launcher and confirmed their SHA-256 identities: adapter `b9c24249b9aee63b83d1e61b4a50a1fbab2efd3017fd44981ae9908462ac1d2a`, launcher `681d6880e8d1d2afd1c569cc39ce48502e200a3ce87fa6dc216c8d02de7e237e`. The independent adapter review is complete in [the strengthening review](paired-link-strengthening-review.md), whose frozen SHA-256 is `df89824a299523b0013d77ffa98e1efba866756eb0c03fe059e620ccc008639a`.

The independent launcher reviewer delivered a static PASS in the collaboration message before its service session reached a usage limit. That message confirmed the new output paths, six/five-second native CPU limits, seven/six-second wall limits, 12.5-second aggregate watchdog, checker gate, dependency and premise hashes, and preserved cleanup, SAT reception, and trace finalizer. It explicitly required inspecting the new preflight's complete-command time: the prior 6.31 seconds plus the pilot watchdog leave only 1.19 seconds for this preflight and command overhead. The reviewer did not finish appending that message to its file; [the original preflight review](paired-link-preflight.md) remains frozen at `3b79934d61a228b9e2475a5388ae128ae237f6ccb3a06068cb3533349c16d572`. This paragraph is the lead's record of the delivered review, not a claim that the independent file contains it.

Both current review agents subsequently reported a service usage-limit error. Neither ran a mathematical preflight or a native solver. The completed source reviews and the lead's direct source inspection support the one already scoped preflight; actual execution and resource compliance still require inspecting its output.

## Strengthened execution

The strengthened preflight passed all 96 prescribed guarded-cardinality controls. It built a formula with 3,918 variables and 23,135 clauses, retaining the original 2,056-variable, 17,558-clause formula as its unchanged prefix. The selector is variable 2,057. Its [result](paired-link-strengthened-preflight-result.json) and [invocation record](paired-link-strengthened-preflight-run.json) match the reviewed sources and frozen dependencies. Complete-command CPU was 0.11 second, leaving 13.58 seconds of the original route allocation before the strengthened pilot.

The strengthened pilot returned **UNSAT_VERIFIED**. CaDiCaL returned 20 without censoring; its independent DRAT checker returned zero and `s VERIFIED` after reading all 7,582,445 proof bytes. The [invocation record](paired-link-strengthened-pilot-run.json) pins the exact [CNF](paired-link-strengthened-pilot.cnf), [complete proof](paired-link-strengthened-pilot.drat), source snapshots, dependencies, analytic premises, native binaries, and both commands. The formula SHA-256 is `8071779563f5fb2519080f72c3318e09baa9971d4bce438d620b8407af5d6a98`; the proof SHA-256 is `a57392a803e096f2ce99d6c7f489b2c01f3b5ec6658bb041b914cf50ff5fb03a`.

The checked proof establishes unsatisfiability of the strengthened CNF. Its transfer to the original balanced boundary target uses the independently reviewed frontier inequalities and the new-label exchange symmetry. Under the retained finite count premises, every legal paired extension in this model with \(W_x=W_y=80\) therefore has \(B\le26\). At every equal positive new weight, its margin is at most \(-\varepsilon^2(18+40\varepsilon)<0\). No strict template was found. The initial incomplete trace remains UNKNOWN and contributes no proof to this conclusion.

| Invocation | Outcome | Complete-command CPU second | Invocation-body CPU second | Combined peak RSS upper, byte |
| --- | --- | ---: | ---: | ---: |
| Initial preflight | PASS | 0.15 | 0.073046 | 35,389,440 |
| Initial pilot | UNKNOWN, `SIGXFSZ` | 6.16 | 6.119740 | 77,758,464 |
| Strengthened preflight | PASS | 0.11 | 0.045095 | 31,817,728 |
| Strengthened pilot and proof check | UNSAT_VERIFIED | 7.26 | 7.220209 | 110,051,328 |
| Total CPU / maximum RSS upper | Two solver invocations, one proof checker | 13.68 | 13.458090 | 110,051,328 |

The complete-command totals are sums at the external timers' displayed precision. The narrower body intervals exclude startup and final export; they are not substituted for the external accounting. Native work was sequential. Every recorded memory upper bound is below 200,000,000 bytes. No additional solve or proof replay is needed to accept the already checked result. The [artifact ledger](paired-link-ledger.json) records the retained execution inventory; metadata inspection does not rerun the mathematics.

The commands requested seeds `2026091204` and `2026091205`, but both solver logs display the effective option `--seed=2000000000`. The immutable invocation records retain the requested values. These were two different reviewed formulas, not two runs demonstrated to use distinct effective random seeds. The independent execution reviewer identified this provenance detail while inspecting the raw logs.

The [independent execution review](paired-link-execution-review.md) passed after comparing all forty recorded hash references, the source archives, both CNFs, native logs and binaries, timing, and memory records. It performed no new mathematical invocation or proof replay. A new reviewer spawn first failed at the thread limit; reusing the existing assembly reviewer completed this separate audit successfully.

## Reproduction

Run the following stages from the repository root in a separate copy of the unit whose generated `paired-link-*-preflight-*` and `paired-link-*-pilot*` output paths are initially absent. Preserve all source files and the four analytic premise files named by the launcher. The launchers deliberately refuse to overwrite retained records. For the initial source, the corresponding output prefixes omit `strengthened-`.

```sh
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/paired-link-run.py preflight
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/paired-link-run.py pilot
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/paired-link-strengthened-run.py preflight
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/paired-link-strengthened-run.py pilot
```

The retained run used Python 3.14.6, CaDiCaL 3.0.1, and the exact DRAT checker binary pinned in the pilot record. The actual commands redirected standard output and external timing to the separate retained command logs and `.time` files. Reproduction is explanatory, not an instruction to repeat the completed computations in this working tree. A fresh solver run may follow a different time profile; the saved proof already supplies the reproducible Boolean certificate for this result.
