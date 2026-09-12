# Legal upward completion and row-count geometry

## Target

The [preceding count pilot](row-cone.md) produced 128 independently certified safe cones and stopped at its assigned profile limit. It left the complete weighted link target unresolved. This continuation changes how each anchor is produced: greedily add legal old pairs before the exact five-support test. An independent analytic route also tightens the exceptional row-triangle covering bound from 21 to 18.

The constructive scope is unchanged: fixed twelve-label RBRB old edges, arbitrary positive masses equal within each old row, one arbitrary old-pair link, and omitted outgoing repeated edges \(xxi\). A strict support witness still has the exact positive-integer template conversion in the [row-mass mechanism](row-mass-mechanism.md). The new triangle cut is valid for every legal link, so it removes no candidate. Score-80 links remain excluded by the previously checked boundary theorem; the search retains unit score at most 79.

## Model change

The [row-triangle covering proof](row-triple-cover.md) supplies nine old edges on rows \(0,2,3\) whose cross pairs partition the 27 possible cross pairs. Summing their link-legality inequalities gives

\[
b_{02}+b_{03}+b_{23}\le18.
\]

This brings all four row triples to the same bound. The new [completion helper](row-completion.py) wraps the frozen `row-cone-model.py` formula and adds 45 clauses, with no new variables:

\[
\neg[A_{02}\ge a]\vee\neg[A_{03}\ge b]\vee\neg[A_{23}\ge c],
\qquad 1\le a,b,c\le9,\quad a+b+c=19.
\]

There are \(1+2+\cdots+9=45\) such triples. Every violating count vector dominates one of them, while a sum at most 18 satisfies them all. The resulting model has 1,188 variables and 4,008 clauses. The original 3,963 clauses, arithmetic gates, 74 shared thresholds, and independent certificate checker are unchanged.

The separate [geometry note](row-count-geometry.md) also exhibits aggregate integer matrices satisfying even stronger proposed bounds but having strict weighted directions. They are not literal legal links or counterexamples. They show why a count relaxation alone does not settle the target and why original Boolean legality remains essential.

## Completion contract

For each returned SAT assignment, the worker first checks the entire current CNF. It then visits the 78 old-pair variables in fixed lexicographic order and attempts every initially absent pair once. Every accepted addition must preserve all original negative legality clauses and every integer upper bound, including score at most 79, diagonal sum at most 17, ordered row-pair sums at most 10, and all triangle cross sums at most 18. The helper validates the initial and final canonical assignments against the complete current CNF. Direct-guard and canonical inconsistencies are implementation errors.

All existing cone clauses are disjunctions of upward row-count thresholds. Thus they remain satisfied after a genuine addition. A failed negative-clause or positive-coefficient upper-bound test remains failed after later additions, so one pass gives inclusion-maximality relative to these base constraints. This is not a maximum-score claim. The final canonical check suffices for certificate soundness; the worker does not regenerate and check all gates after every attempted addition.

If \(A'\ge A\) is the completed matrix, then

\[
z^{\mathsf T}A'z\ge z^{\mathsf T}Az\qquad(z\ge0).
\]

Every strict witness of the raw anchor therefore survives. If the completed anchor is certified non-improving, its downward cone contains the entire raw anchor's cone. Only the final actual primary link and its independently checked support evidence authorize a cut; no maximality proof is a premise. The saved record includes the initial and final primary vectors, all attempted pairs and decisions, accepted additions, row matrices, and unit scores.

The [worker](row-completion-worker.py) uses the completed canonical assignment for a positive template conversion. It checks that a certified cone clause removes both raw and completed anchors. The [controller](row-completion-run.py) checks the initial and final CNFs, exact accepted-addition replay, structural attempt provenance, count monotonicity, and every final independent certificate. It does not rerun greedy completion or independently certify every rejected-addition reason; neither is needed for cone validity. Clean counters include started and completed completion calls, native solve calls, and cut additions.

## Delta preflight

The prescribed [delta preflight](row-completion-preflight.py) depends on the frozen passing base preflight and its source identities. It does not repeat the preceding 83-primary, 110-raw-count, or four-call backend calibration.

Five actual completion controls are assigned: the empty link, complete crossing links on rows \(0/2\) and \(1/3\), and the first and last primary links from the prior 128-profile stream. The final historical input carries its 127 preceding cone clauses. Each control checks containment and addition provenance, direct row counts and score, full canonical clauses, every omitted final one-pair addition for maximality, and final exact support evidence. A genuine positive support is converted and retained as an actual candidate, never rejected merely because a control was expected to be safe.

Small new-helper controls cover individual accepted and forbidden additions, the score-79/80 boundary, the nine covering triples, and the new triangle threshold clauses at their boundary. No native SAT call is needed for these delta controls. All mathematical execution is performed once by the lead after source review; the analytic and source reviewers do not independently rerun the program.

## Execution allocation

Before mathematical execution, Lacia assigns this changed representation forty aggregate CPU seconds, 200,000,000 bytes, and one execution worker. The existing `.venv-row-cone` environment is reused with its recorded Python 3.14.6, `python-sat==1.9.dev15`, `six==1.17.0`, native extension, and solver-interface hashes. No package installation is needed.

The delta preflight has controller limits of four CPU seconds soft and five hard. The pilot controller has six soft and forty hard; its worker has fifteen CPU seconds and sixteen wall seconds, with a between-operation boundary at thirteen process CPU seconds. The profile limit remains 128 returned SAT results. Positive primary phases are a solver heuristic, not a constraint. The bounded pilot starts from the strengthened base formula, with no imported historical cuts; the historical prefix appears only in its designated preflight control.

A clean incremental UNSAT answer is provisional. The controller must reconstruct exactly the base formula plus independently verified cone clauses before any final proof run. The retained native proof contract permits one six-CPU-second CaDiCaL call while pilot consumption is at most fourteen seconds, followed by one eight-CPU-second DRAT check while consumption is at most twenty-two seconds. The aggregate pilot watchdog is 30.5 CPU seconds. The file limit is 20,000,000 bytes; memory guards sample live children and check sum-of-peak bounds at boundaries. They are not instantaneous aggregate operating-system limits.

This allocation specifies one delta preflight and one changed-representation pilot. A failed control, resource interruption, or profile-limit exit is retained with its actual status. It does not establish the original conjecture or justify an automatic retry. A successful counterexample still requires the full literal receiver, a strict exact numerator, and an independent construction review.

## Reproduction

Run from the repository root in an isolated unit copy with the named outputs absent and the pinned environment available. Output handling is exclusive; the source manifest is checked before either stage.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-completion-run.py preflight > research/weighted-template-counterexample/work/row-completion-preflight-command.log 2> research/weighted-template-counterexample/work/row-completion-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-completion-run.py pilot > research/weighted-template-counterexample/work/row-completion-pilot-command.log 2> research/weighted-template-counterexample/work/row-completion-pilot.time
```

## Current status

The [static source review](row-completion-source-review.md) checks the completion helper, worker, controller, and prescribed delta controls. The new covering inequality has a separate [hand review](row-triple-cover-review.md). These reviews use source inspection and hand reasoning, with syntax parsing only; they do not execute the mathematical program. A missing parenthesis was corrected before any mathematical preflight.

The delta preflight passed and the single pilot completed its prescribed 128 profiles. No counterexample was obtained. The best actual verified limiting density remains exactly \(5/9\); the full ordinary counterexample objective is still open.

## Retained execution

The preflight checked the unchanged 3,963-clause prefix and the 45 new clauses, all nine covering triples and their 27-pair partition, 180 new-clause truth values, five hand addition controls, and the two score-boundary controls. It made five completion calls, with 107 independent accepted-step/endpoint canonical checks and 218 final omitted-addition checks. All five final links were independently certified non-improving. No old arithmetic suite or native backend calibration was rerun; there was no historical cone-certificate replay or literal-receiver invocation.

| Preflight link | Initial unit score | Completed unit score | Added pair |
| --- | ---: | ---: | ---: |
| Empty | 0 | 77 | 41 |
| Crossing rows 0/2 | 18 | 54 | 18 |
| Crossing rows 1/3 | 18 | 66 | 25 |
| First prior profile | 55 | 73 | 9 |
| Last prior profile, with 127 prior clauses | 53 | 61 | 4 |

The pilot returned 128 SAT assignments. All 128 completed anchors were legal and passed the independent exact cone checker; the controller rechecked their certificates and monotone provenance. It accepted 593 pair additions, and 126 anchors had strictly larger unit score after completion. Raw scores ranged from 45 to 71, completed scores from 59 to 77. Their score sums were 7,561 and 8,661, a gain of 1,100. This is direct evidence that completion enlarges the certified region for most sampled raw anchors. It does not estimate the complete feasible frontier or guarantee a shorter complete search.

All 128 SAT calls finished before their corresponding cuts were added. After the final cut, the profile cap stopped the worker without another solve. The final CNF has 1,188 variables and 4,136 clauses, exactly the 4,008 base clauses followed by 128 independently certified cone clauses. It has no terminal SAT or UNSAT answer. No final CaDiCaL call, proof trace, proof checker, or positive candidate export was produced. The worker exited normally with code zero and no censor reason; all started/completed solve, completion, and cut counters reconcile.

| Complete mathematical command | CPU second | Overlapping body CPU second |
| --- | ---: | ---: |
| Delta preflight | 0.45 | 0.404699 |
| Completion pilot, including controller audit | 3.67 | 3.627075 |
| Total | **4.12** | **4.031774** |

The intervals overlap and are not added. The recorded invocation-body combined peak-RSS upper bound is 76,939,264 bytes. Adding the external timer's 39,174,144-byte process peak to the recorded 37,928,960-byte child peak gives the conservative complete-command upper bound 77,103,104 bytes. Both are below the allocation. No environment setup was needed. There was one MiniSat instance and 128 solver calls in the pilot, zero in the preflight, one external worker process, three full formula generations across the two stages, and no retry. The independent static and execution reviewers did not rerun the mathematics.

The preceding pilot's complete command cost 1.50 CPU seconds for its 128 raw-anchor profiles, compared with 3.67 here. The anchors and clause sequences differ, so these are observed costs of the two retained campaigns, not a controlled measure of total-search speed. The five fixed preflight inputs and the 128 within-profile comparisons demonstrate the enlargement effect directly. A global efficiency claim remains unproved.

The [execution audit](row-completion-execution-review.md) checks source identities, counters, provenance, resources, and exact CNF assembly from the retained records. The [ledger](row-completion-ledger.json) pins the artifact set. Sources did not change between preflight and pilot.

## Next decision

The new [pair and saturated-star constraints](row-count-geometry.md) expose specific incompatibilities between row-count entries that the current aggregate cuts omit. They follow from original legality and are already proved; adding them to a subsequent encoding would preserve all strict candidates. This is a concrete further representation change to assess before extending the profile campaign. Their effect on SAT propagation or on the number of independently certified anchors has not been measured.

This batch establishes neither that the full count target is empty nor that the collected structural inequalities suffice for copositivity. The original exact five-support criterion remains the complete constructive test for the unresolved family. No second native campaign or larger profile cap is part of this recorded execution.
