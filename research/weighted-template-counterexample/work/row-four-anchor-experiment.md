# Four-row anchor experiment allocation

## Final decision

**NOT RUN: the exact target was excluded by a complete hand proof before either execution stage.** The independently reviewed [count-three centered equality obstruction](row-low-centered-equality.md) proves that a count-three row joined by two count-six blocks to count-four rows forces their mutual count at most four. Every one of the twelve prescribed targets instead has mutual count five. All twelve are therefore unrealizable on the fixed seed.

The root read the complete proof and its [full independent review](row-low-centered-equality-review.md), then retired this particular realization attempt. The source-preparation batch remains frozen in commit `4fde1bb`, with static source-readiness PASS. No mathematical preflight, model generation, source import, native solver, proof checker, candidate decoder, or literal receiver was invoked. There is no generated CNF, runtime source archive, command timer, or execution result for this attempt. Expected formula dimensions below describe reviewed source, not generated evidence. No execution review or runtime PASS is claimed.

The sixteen-second allocation was unused and is not automatically reassigned. The historical decision and commands below are retained to explain the prepared artifact; they are not an instruction to rerun an analytically closed target. This outcome excludes the twelve profiles by literal geometry, rather than by a native UNSAT proof. The full four-row route and original counterexample objective remain open.

## Decision before execution

The preceding batch closes every proper support by hand and produces a formal four-row negative matrix that survives the resulting necessary filters. Lacia allocates one small realization attempt for that exact matrix. The decision is to test twelve exact target placements, not to continue cone sampling or to run the now-closed three-row mass tests. At this allocation point no new mathematical program, model import, preflight, solver, or proof checker has run in this batch. Source preparation and proof review used reading, hand reasoning, text editing, and metadata inspection only.

The formal target is

\[
A=\begin{pmatrix}2&6&6&4\\6&4&5&6\\6&5&4&6\\4&6&6&3\end{pmatrix},
\quad C=5J-A,
\quad\det C=-1,
\quad\operatorname{adj}(C)\mathbf1=(3,8,8,6)^{\mathsf T}.
\]

Its row sum of masses is 25, link numerator 3150, and exact link excess 25. Simultaneously permuting rows and columns gives twelve distinct matrices. A legal realization of any target would give a thirteen-label template with old cell masses obtained from `(6,16,16,12)`, new mass one, total mass 151, numerator 1912800, and strict margin `9K−5Q³=445`. These are formal controls until an actual assignment passes literal legality and the full retained template verifier.

## Fixed computation

The new model wraps the frozen frontier model, retaining its 1188-variable, 4121-clause base. It adds twelve selectors and one disjunction; each selector implies twenty threshold bounds encoding all ten exact counts. The expected final CNF has 1200 variables and 4362 clauses. No cached cone arithmetic is replayed.

Only the root controller may execute mathematical code. Source files, the manifest, this allocation, and independent static review must be frozen before the one prescribed preflight. That preflight checks the pinned old PASS and saved base CNF, the twelve target placements and exact extension arithmetic, and synthetic positive and negative controls of the new selector suffix. It does not claim the synthetic assignments satisfy original legality. It does not rerun prior arithmetic suites or calibrate a native tool. Only a complete PASS with no strict candidate permits the single pilot.

The pilot generates and retains the exact CNF, invokes CaDiCaL once, and conditionally invokes DRAT-trim once after clean UNSAT with a complete proof. A native satisfying assignment must satisfy the full extended CNF, the canonical base assignment, the reconstructed exact profile, and the full literal template verifier. An actual strict candidate is retained and requires independent candidate review. Complete verified UNSAT excludes only these twelve exact profiles. Timeout, interrupted proof, or failed reception is unresolved. There is no retry or automatic source revision after execution starts.

## Resource limit

The whole new mathematical attempt receives **16 aggregate CPU seconds** and **200000000 bytes** of memory, shared across the sequential preflight, controller, solver, and conditional checker. Each output file is capped at 20000000 bytes. There is no dependency setup or new environment. Python execution uses `uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python`, preserving the existing Python 3.14.6 environment. The native binaries and all imported source dependencies are pinned by the new source manifest.

The preflight controller has CPU soft/hard limits of 2/3 seconds. The pilot controller has limits 2/16 seconds. CaDiCaL has CPU limit five seconds, wall limit six seconds, and native `-t 5`; DRAT-trim has CPU limit five seconds and wall limit six seconds. Solver launch requires preflight-body plus pilot CPU at most four seconds. Checker launch additionally requires that sum at most nine seconds. The retained native wrapper's 9.5-second watchdog is offset to a whole mathematical-body limit of 14.5 seconds including the preflight, leaving headroom below the total allocation.

The final CPU guard includes preflight body plus controller and reaped children. External `/usr/bin/time -lp` records the complete commands; its CPU measurement overlaps the body and is not added to it. The conservative memory check is controller peak plus twice the maximum reaped-child peak, covering a worker and its one synchronous `ps` monitor. It is an upper-bound accounting rule, not a simultaneous OS measurement; outer command launchers are reported separately and are outside that mathematical-process bound. All result and source-archive files use exclusive creation. A failed control or exhausted bound stops the attempt and is retained without a retry.

## Prepared command, not executed

These were the prepared repository-root commands. They were not executed because the final hand proof closed the target. In the original allocation, shell noclobber would preserve command logs and timers, and the pilot would require root inspection of a complete passing preflight record.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-four-anchor-run.py preflight > research/weighted-template-counterexample/work/row-four-anchor-preflight-command.log 2> research/weighted-template-counterexample/work/row-four-anchor-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-four-anchor-run.py pilot > research/weighted-template-counterexample/work/row-four-anchor-pilot-command.log 2> research/weighted-template-counterexample/work/row-four-anchor-pilot.time
```

## Outcome record

No mathematical execution occurred. The final result is the reviewed analytic exclusion stated above, with no measured mathematical CPU/RSS interval or native result. Normal source preparation, reading, text editing, metadata hashing, and commits are not described as cost-free tool activity. The [canonical report](../output/row-support-report.md) and its ledger record this distinction and the remaining full-support boundary.
