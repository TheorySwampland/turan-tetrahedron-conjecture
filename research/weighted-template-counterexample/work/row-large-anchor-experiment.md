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

The six-file source preparation was committed in `789b118` after full independent static PASS. The root then ran the prescribed preflight once, inspected its complete passing run record and retained result, and ran the pilot once. No source or manifest changed between these stages. The pre-execution version of this allocation remains in that source commit with SHA-256 `8b82b3741c24e2323b2fdaa400c35e26def284d01e287e483cf9d1e58521afcb`.

The [preflight result](row-large-anchor-preflight-result.json) is **PASS**. It records 24 positive suffix controls, 24 all-false controls, 552 wrong-selector controls, 456 one-count shifts, and 24 formal arithmetic controls. The complete 4121-clause base prefix was unchanged. There was one formula generation, with no native call, candidate decoder, literal receiver, old preflight replay, or historical certificate replay.

The [pilot record](row-large-anchor-pilot-run.json) is **UNSAT_VERIFIED**. The sole CaDiCaL call returned clean exit 20 and a complete 161489-byte trace. The sole conditional DRAT-trim call returned clean exit zero and the exact line `s VERIFIED`; its 1212-variable, 4578-clause CNF and trace hashes remained unchanged. Neither native call was censored. This excludes all twenty-four exact target placements in the fixed seed. It does not exclude every count-seven link, the remaining full four-row route, or the ordinary counterexample objective. No actual candidate, candidate decoder, or literal receiver was invoked.

| Evidence | SHA-256 |
| --- | --- |
| [Source manifest](row-large-anchor-source.json) | 208a1f00081762dd515aa0bef82400fca0a4c9c47ff4639f9cf5c77330c65ae5 |
| [Preflight result](row-large-anchor-preflight-result.json) | b1d55704ff51550cff7171e88366d6915e6455497529cc0d012f3a9965e650e9 |
| [Preflight run](row-large-anchor-preflight-run.json) | 0172e04f888a67e0a2c37cf8283b0b985dc528473e3c7d1d3e61b376fb43bc96 |
| [Pilot CNF](row-large-anchor-pilot.cnf) | cb9251a759c87f5b2499011f4f496e9474e288120f9c923297f29c28f4692edc |
| [Complete proof](row-large-anchor-pilot.drat) | 972413a124bfcb2f4c545e7b3cc8f3001cd5f2d8039494429cb318b8bc2356c9 |
| [Checker log](row-large-anchor-pilot-check.log) | 6f0f017343c31e88bc2b9674ce5c77db332bff7ce8d6f03e88ec60956f27d9b8 |

The external complete-command timers record **0.18 CPU second** for preflight and **0.17 CPU second** for the pilot including proof checking, for **0.35 CPU second** within sixteen. Their respective wall times are 0.29 and 0.19 seconds. The narrower preflight body is 0.138501 CPU second; the pilot body including reaped children is 0.131560, for combined body 0.270061. These overlapping samples are not added to external time. The preflight's formal-control body alone is 0.113591 and also overlaps both wider records.

The largest conservative mathematical-process memory bound is **133758976 bytes**, computed in the pilot record as controller peak 30998528 plus twice maximum reaped-child peak 51380224. The preflight bound is 33374208. Complete-command maximum single-process RSS figures are separately 33439744 and 51380224; they are not combined-process peaks. Both final resource guards passed, every output stayed below the per-file limit, and all source/runtime archives are retained.

There were two mathematical controller commands, two formula generations in total, one solver, and one proof checker. There was no environment setup, failed mathematical invocation, retry, source revision, or additional mathematical replay. Hand proofs, static review, and the [independent execution audit](row-large-anchor-execution-review.md) use no mathematical execution. Ordinary preparation and metadata costs are outside the recorded mathematical command intervals and are not described as zero. The exact-target allocation is terminal; its unused balance does not authorize a repeated or expanded campaign.
