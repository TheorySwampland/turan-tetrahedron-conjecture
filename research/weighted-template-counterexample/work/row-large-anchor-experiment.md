# Large-cross anchor allocation

## Decision before execution

The previous batch's twelve exact targets were excluded by hand and never executed. Their sixteen-second allocation was retired. This is a new, separately allocated realization question, based on the independently reviewed [large-cross theorem and obstruction](row-large-cross-four.md). The new formal matrix has strictly positive definite proper principals and internal counts `(3,0,3,1)`, so the previous count-four equality obstructions do not address it.

The target and its canonical exact witness are

\[
A=\begin{pmatrix}3&7&5&6\\7&0&6&5\\5&6&3&7\\6&5&7&1\end{pmatrix},
\quad C=5J-A,
\quad\det C=-1,
\quad\operatorname{adj}(C)\mathbf1=(57,35,62,45)^{\mathsf T}.
\]

Its unit score is 79, all four crossing-triple sums are eighteen, and every proper principal is positive definite. The sum of witness masses is 199; the exact link numerator is 198204 and excess 199. A legal realization would produce old cell masses `(114,70,124,90)`, new mass one, total mass 1195, numerator 948050328, and strict margin `9K−5Q³=3577`. These are formal controls until a complete legal assignment is actually received.

All twenty-four simultaneous row/column placements are distinct: the uniquely counted zero and one rows are fixed by any automorphism, and their unequal incidences distinguish the two count-three rows. The old seed's physical row order remains fixed. This exact question tests realizability rather than extending the old cone sample or repeating the closed target.

At allocation time no mathematical program, source import, model generation, preflight, solver, or proof checker has run in this new batch. Source preparation, hand proofs, and independent static review use reading, writing, and metadata operations only. The root alone may execute the prescribed mathematical stages after source freeze and full independent review.

## Encoding and reception

The new model retains the frozen frontier's separate 1188-variable, 4121-clause base, admitted through its actually executed and passing frontier preflight and saved CNF. The previous unexecuted anchor preflight is not a prerequisite. Twenty-four new selectors choose exact counts. Each selector requires all ten counts by lower and upper thresholds; the zero diagonal has a tautologically true lower bound, which is omitted while its upper bound is retained. Thus nineteen nonconstant bounds per selector and one disjunction give expected dimensions **1212 variables and 4578 clauses**, with 457 new clauses.

The one focused preflight checks the unchanged base prefix and the new suffix only, with independently reconstructed placements, zero-bound handling, synthetic positive and negative count controls, and exact formal arithmetic. Synthetic threshold assignments are not legal primary assignments. No old arithmetic suite, cone certificate, or native calibration is replayed. Only a complete passing preflight with no candidate permits the pilot.

The pilot generates and retains the exact CNF and makes one CaDiCaL call. Clean UNSAT with a complete trace permits at most one DRAT-trim check; only complete independent verification of the unchanged inputs establishes a finite exclusion. SAT requires the full native CNF assignment, canonical base agreement, direct reconstruction of every count and selector, and the full retained template receiver, including all 1820 four-label multisets and the exact Q/K/margin above. An accepted candidate is retained and requires a separate independent candidate review before any counterexample claim.

## Resource and stop

This new attempt receives **16 aggregate CPU seconds**, **200000000 bytes** of memory, and **20000000 bytes per output file**, without borrowing the retired allocation. It permits one preflight, one solver call, and one conditional proof-checker call, sequentially. There is no dependency setup, retry, repeated mathematical control, or automatic source revision after execution begins. Any failed control, censored solver, incomplete proof, or failed candidate reception is preserved with its actual status.

The existing unit `.venv-row-cone` Python 3.14.6 runtime and native binaries are pinned by the new source manifest. Preflight controller CPU limits are 2/3 seconds; pilot controller limits are 2/16. CaDiCaL receives five CPU seconds, six wall seconds, native `-t 5`, and seed 6091213. DRAT-trim receives five CPU seconds and six wall seconds. Solver launch requires combined preflight-body and pilot CPU at most four seconds; checker launch requires that sum at most nine seconds.

The retained wrapper's offset makes its sampled watchdog a 14.5-second combined mathematical-body limit, leaving headroom below sixteen. The final CPU guard includes controller and reaped children plus the preceding preflight body. External `/usr/bin/time -lp` records complete commands and overlaps body samples; those times are not added. The conservative memory check is controller peak plus twice the maximum reaped-child peak, covering one native child and one synchronous `ps` monitor. This is a sum-of-peaks bound on that explicit process family, not a simultaneous OS peak; outer launchers are outside that mathematical-process memory scope. Output and runtime-archive creation is exclusive.

## Prescribed command

Use the repository-root commands sequentially. The root must inspect the complete passing preflight record before the pilot. Existing output files prevent an in-place replay.

```sh
set -C
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-large-anchor-run.py preflight > research/weighted-template-counterexample/work/row-large-anchor-preflight-command.log 2> research/weighted-template-counterexample/work/row-large-anchor-preflight.time
/usr/bin/time -lp env UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project --no-sync --python research/weighted-template-counterexample/.venv-row-cone/bin/python research/weighted-template-counterexample/work/row-large-anchor-run.py pilot > research/weighted-template-counterexample/work/row-large-anchor-pilot-command.log 2> research/weighted-template-counterexample/work/row-large-anchor-pilot.time
```

## Outcome

Execution has not started. Final resource measurements, hashes, invocation counts, and independently audited outcome will be added from retained evidence. No actual counterexample or native exclusion is claimed at allocation.
