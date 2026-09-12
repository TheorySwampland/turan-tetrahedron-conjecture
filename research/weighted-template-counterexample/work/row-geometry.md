# Joint row geometry with retained cone premises

## Target

This continuation adds the [proved joint-pair and fixed saturated-star implications](row-count-geometry.md) to the fixed RBRB row-mass link model. It also imports the 128 independently certified cones from the [preceding completion pilot](row-completion.md), so those already excluded regions stay excluded. The ordinary tetrahedron-free counterexample objective remains open; the best actual verified limiting density remains exactly \(5/9\).

The constructive family is unchanged: fixed old edges on twelve labels, arbitrary positive masses equal within each of four rows, one old-pair link, and no outgoing repeated edges \(xxi\). The previously closed score-80 boundary leaves the unchanged unit-score cutoff \(W\le79\). The exact five-support certificate and positive-integer template conversion remain the final constructive test. No count matrix without a legal primary realization is a candidate.

## Encoding

For each unordered row pair, legality implies

\[
b\ge7\Rightarrow a+c\le4,\qquad
b\ge8\Rightarrow a+c\le1,\qquad
b\ge9\Rightarrow a+c=0.
\]

For each implication, the [model](row-geometry-model.py) forbids every minimal threshold conjunction with diagonal sum one above the bound. A diagonal threshold zero is true, so its negated literal is omitted. This gives 11 clauses per pair and 66 in total. One further clause forbids `a0,a1,a2>=4`, `b01,b02>=6`, and `b12>=5`. The retained ordered pair bounds make the first five premises exact, and the proved fixed 012 star gives the contradiction.

The 67 new clauses use existing thresholds. The 4,008 old clauses, 1,188 variables, and all 74 threshold meanings remain unchanged; the new base has 4,075 clauses. Every new clause follows from original legality. Therefore the frozen completion helper's original direct guards remain sufficient on actual links, and its existing endpoint canonical checks cover the stronger base. The wrapper independently recounts the final matrix and checks the new predicates without adding circuit evaluations or changing the completion record.

The separate [universal star frontier](row-star-frontier.md), committed in `100d589`, closes every diagonal-four support and proves the improvement-necessary total diagonal bound 16. This campaign does not encode that stronger bound or the other eleven star clauses. The bound 16 is a condition for improvement, not a consequence of legality; introducing it would also require changing the frozen completion guards. Keeping that prospective change separate preserves the present source and calibration contract.

## Cached cone premise

The [history loader](row-geometry-history.py) pins the preceding source manifest, source review, successful run, state, 128-record stream, base, replay, ledger, and independent execution review. It checks their identities and linkage, the unchanged base prefix, every retained threshold mapping, and the exact old replay text. It reuses the previously verified cone theorems; it does not claim to recertify their support arithmetic from status fields.

The [worker](row-geometry-worker.py) exports the unseeded 4,075-clause base and a separate 4,203-clause initial formula containing all 128 cached cones. It counts new profiles, completions, certificates, and cuts from zero. Every current-CNF check and completion receives cached plus new cone clauses. The [controller](row-geometry-run.py) independently checks the initial formula and cached provenance, then verifies every new final certificate and its monotone completion provenance. A full 128-profile campaign would retain 256 cones and export 4,331 replay clauses. It does not solve again after a final profile-cap cut.

## Prescribed delta control

The [preflight](row-geometry-preflight.py) generates the new formula once and checks its old prefix and independent new-clause specification. Its 198 pair controls cover the cross threshold, each minimal diagonal split, and the diagonal boundary, including omitted threshold-zero literals. Seven star controls cover the forbidden conjunction and lowering each premise. These are signed threshold-semantic controls, not realizable link assertions. They also check the direct structural predicate against independently specified expected failures.

Seven actual compatibility calls use five previously maximal final links and the first and last raw links of the preceding pilot. The five finals must remain unchanged; the two raw links must reproduce their complete historical records. Each uses its designated historical prefix, because the full 128 cached cuts intentionally exclude prior final anchors. Independent endpoint canonical checks and direct row recounts cover these actual controls. The previous support arithmetic, omitted-bit maximality suite, and native backend calibration are not rerun. Preflight has zero support-checker, positive-decoder, and literal-receiver calls.

## Execution allocation

Before any mathematical execution of these new sources, Lacia assigns forty aggregate CPU seconds, 200,000,000 bytes, one execution worker, one prescribed delta preflight, and one pilot of at most 128 new returned SAT profiles. The unit's existing `.venv-row-cone` environment is reused without installation. Its recorded Python 3.14.6, `python-sat==1.9.dev15`, `six==1.17.0`, native extension, and solver interface remain pinned.

Preflight controller CPU limits are four seconds soft and five hard. Pilot controller limits are six soft and forty hard; its worker receives fifteen CPU seconds and sixteen wall seconds, with a thirteen-process-CPU-second boundary between operations. The pilot aggregate watchdog is 30.5 CPU seconds. Memory guards sample active processes and check sum-of-peak bounds; they are not an instantaneous aggregate operating-system limit. Files have a 20,000,000-byte limit. External command timers include setup and export and overlap, rather than add to, the invocation-body measurements.

Only a clean incremental UNSAT answer with exact audited replay equality admits the inherited final proof path: one six-CPU-second CaDiCaL call while pilot consumption is at most fourteen seconds, followed by one eight-CPU-second DRAT check while consumption is at most twenty-two seconds. A positive support instead requires exact conversion and the full literal receiver. Interruption, failed control, or the profile cap is retained with its actual status. There is no automatic retry or expanded campaign in this allocation.

The five new programs are statically reviewed and archived under both stage prefixes. Old sources and evidence stay immutable. Source preparation, syntax parsing, and record/hash inspection do not execute the mathematical model. Independent reviewers do not rerun the mathematics.

## Reproduction

Use an isolated unit copy with the named outputs absent and the pinned environment available. From the repository root:

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-geometry-run.py preflight > research/weighted-template-counterexample/work/row-geometry-preflight-command.log 2> research/weighted-template-counterexample/work/row-geometry-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-geometry-run.py pilot > research/weighted-template-counterexample/work/row-geometry-pilot-command.log 2> research/weighted-template-counterexample/work/row-geometry-pilot.time
```

## Status

The [source review](row-geometry-source-review.md) passed before source commit `9fa80af`. The single delta preflight passed, and the single pilot exited normally with `PROFILE_LIMIT`. No counterexample was obtained. The final formula remains undecided.

## Retained execution

The preflight checked all 198 pair and seven star controls, including 13,735 synthetic clause truth values and 205 direct-predicate comparisons. It verified all 128 historical mappings and the old replay, then completed the seven actual compatibility calls. All five old maximal finals stayed unchanged. The first and last historical raw links reproduced their complete records, with scores 55 to 73 and 68 to 71 and nine and two additions respectively. No historical support arithmetic, omitted-bit maximality suite, native calibration, positive decoder, or receiver was rerun.

The pilot began from the 4,203-clause initial formula and returned 128 new SAT profiles. All completed anchors passed the exact independent cone checker, and the controller rechecked each new certificate and both endpoint assignments. The run accepted 390 pair additions and strictly increased 123 unit scores. Raw scores ranged from 50 to 68 and final scores from 57 to 74; their sums were 7,463 and 8,157, a gain of 694. These are within-profile completion comparisons, not evidence about the entire remaining frontier.

The 128 new cuts were all logged and added, alongside the 128 cached premises. New and historical cut clauses are distinct; no irredundancy or incomparability claim is made. The final replay contains 1,188 variables and 4,331 clauses: structural base, cached cones, then new cones in exact stream order. The 128th cut followed the 128th SAT result, and the cap stopped execution without another solve. Thus there is no terminal feasibility answer for that replay. No CaDiCaL call, proof trace, DRAT check, positive support, or candidate export occurred.

The worker exited with code zero and no censor reason. Started/completed solve and completion counters and logged/added cut counters all equal 128. It used one MiniSat instance and one external worker process. The two stages generated the formula three times in total; there were seven preflight and 128 worker completion calls, and 128 worker plus 128 controller certificate checks. Cached support arithmetic was not replayed. Source and execution reviewers inspected the evidence without mathematical reruns.

| Complete command | CPU second | Overlapping body CPU second |
| --- | ---: | ---: |
| Geometry delta preflight | 0.23 | 0.177195 |
| Seeded geometry pilot and controller audit | 3.88 | 3.832671 |
| Total | **4.11** | **4.009866** |

The measured intervals overlap and are not added. The invocation-body combined peak-RSS upper bound was 77,561,856 bytes. The external pilot peak of 39,288,832 bytes plus the recorded child peak of 38,420,480 bytes gives a conservative complete-command upper bound of 77,709,312 bytes. Both fit the allocation. No setup, failed preflight, resource interruption, or retry was needed.

The preceding completion pilot cost 3.67 CPU seconds; this pilot cost 3.88. The changed structural clauses and 128 cached premises alter the sampled anchors and subsequent cut sequence. This campaign demonstrates working clause integration and exact reuse of prior work, but does not isolate their effect on propagation or establish a complete-search speedup. The retained 256 cones do not estimate the size of an irredundant frontier.

The [execution review](row-geometry-execution-review.md) checks the retained identities, counts, resources, and CNF assembly. The [ledger](row-geometry-ledger.json) pins the artifacts. Sources remained unchanged between preflight and pilot.

## Next decision

The [new structural frontier](row-star-frontier.md) supplies a further necessary reduction: improving links have total diagonal count at most 16, with selected negative triple sum at most 11 or minimal negative four-support sum at most 15. The latter two bounds depend on the negative support and cannot be imposed on every support as unconditional count cuts. The remaining eleven star clauses also follow from legality. Encoding the global bound 16 requires a deliberate completion-guard update and a focused delta check; it must not be silently appended to the current base while retaining incompatible direct guards.

The smaller-diagonal strata remain the unresolved mathematical obstacle. A larger repeat of this same profile campaign is not justified by unused allocation alone. The new diagonal-loss theorem gives a concrete structural change to assess before another computation. Neither this pilot nor the theorem settles the full ordinary counterexample objective.
