# Row cofactor execution review

## Review status

**Execution audit PASS; the native pilot result is UNKNOWN at the 20,000,000-byte trace limit.** The prescribed preflight passed, but no satisfying template or completed UNSAT proof was produced. Lacia inspected the frozen sources, retained records, logs, timings, hashes, and file sizes without importing a model, generating a formula, running a mathematical program, or launching a solver or proof checker. This result does not exclude the complete weighted target.

The reviewed identities are:

| Source | SHA256 |
| --- | --- |
| `row-cofactor-run.py` | `5b9cf49e71ba9e3a686c091b392d21ff94bd11641dfeb8c91dbcf33f892f9069` |
| `row-cofactor-model.py` | `c30bc3327fb9ed40c36bae8c44e0301703415d900e0d3350b7a1e822b5074656` |
| `row-cofactor-circuit.py` | `1b10d12a63e9c04e07444a20349887555608d08085f596f0412971512bb7c91a` |

The launcher and model identities were independently read from the current files. The circuit identity is the frozen dependency already inspected in the preceding source audit. All six archived preflight and pilot sources match these reviewed identities. Direct hashes of the old model, resource helper, literal receiver, native wrapper, algebraic preflight, and prior row-mass ledger also match the dependency and analytic pins in both invocation records.

## Final source change

The mathematical source changes after the earlier focused decoder audit are limited to extracting the existing three-clause unsigned score cutoff into `score_upper_clauses()`, adding checks of all 256 eight-bit cutoff inputs within the prescribed operand assignments, and adding the ninth symmetric arithmetic control. The cutoff still accepts exactly scores zero through 79.

The new control matrix has determinant \(-4\) and adjugate row sums \((4,4,4,0)\). Its inverse image of the all-one vector is \((-1,-1,-1,0)\), which can be checked directly from its four rows. It must reject because its fourth coordinate is zero; its sign bit alone would otherwise be opposite that of the negative determinant. The exact integer decoder, triple lift, selected-support mapping, and complete receiver conversion are unchanged from the focused source audit.

## Launcher scope

The [allocation note](row-cofactor.md) authorizes one fixed mathematical preflight and one native pilot for this complete weighted target, under thirty aggregate CPU seconds, 200,000,000 bytes, and one worker. It does not authorize a retry after a censored run.

Each stage reserves its record exclusively and archives the model, circuit, and launcher before model import. The launcher rejects existing stage outputs, changed dependency hashes, changed analytic premise hashes, optimized Python, and a non-macOS runtime. The pilot requires a passing preflight result, a complete matching preflight record, and the same launcher identity as that preflight. The selected-score cutoff relies on the pinned prior row-mass ledger; no ordinary finite-count frontier is added.

The parent CPU limits are four seconds soft and five hard for the preflight, and five soft and thirty hard for the pilot. The pilot's inherited hard limit permits its native child limits. The solver receives fifteen CPU seconds and sixteen wall seconds. A complete UNSAT trace is eligible for one checker invocation, at eight CPU seconds and nine wall seconds, only while consumed pilot CPU is at most 15.5 seconds; eligibility is checked again immediately before launch.

The frozen native wrapper has a 9.5-second aggregate watchdog relative to its supplied baseline. Adding fifteen seconds to that baseline implements the intended 24.5-second pilot-body watchdog, including the live native child's sampled CPU and reaped monitor subprocess CPU. Resource checks at boundaries also enforce this pilot-body threshold. The finalizer records the combined preflight and pilot body CPU, and changes status to `RESOURCE_LIMIT` if its final recorded resource conditions fail.

Native and parent output files have a 20,000,000-byte size limit. Combined RSS is sampled while a native process is live and checked at boundaries; it is not an instantaneous operating-system memory limit. The native wrapper kills and reaps a live child on caught exits. The outer finalizer retains complete or partial trace bytes, trace identity, native logs, child counters, and measurements.

## Status interpretation

Only a clean solver exit 20 with an existing trace sets `trace_complete=true`. A capped, timed-out, or otherwise incomplete trace does not establish UNSAT and must remain `UNKNOWN` unless another failure or resource status applies. A complete but unchecked trace supports only `UNSAT_UNCHECKED`.

The launcher sets `UNSAT_VERIFIED` only after a checker exits zero without a recorded censor reason and its log contains the exact line `s VERIFIED`. Successful SAT output must provide one consistent value for every CNF variable, satisfy every clause, and select exactly one support. The decoder then reconstructs the arithmetic with unbounded integers and verifies the complete literal template before reporting `EXACT_STRICT_CANDIDATE`.

Internal body measurements overlap the complete-command external timing interval. They must not be added to the external timing. Actual route CPU compliance must be computed from the two complete-command user-plus-system CPU totals; internal measurements explain the guards and provide a separate cross-check.

## Prescribed preflight evidence

The retained [preflight result](row-cofactor-preflight-result.json) and [invocation record](row-cofactor-preflight-run.json) both report `PASS`. Direct read-only hashes of the three archived preflight sources match the reviewed identities above. The result hash is `8ff3922c33fb3d9afd663e353a7511cd7b5357934b70d1da8dc1088a609047ec`, matching the invocation record. The invocation record's own hash is `60430268f58fd28b6dc85f4f4696024429029f1e0ea50295f3b3e08e980aa9ee`.

The retained result reports all 48 signed-literal primitive gate cases; 256 signed multiplications, modular additions, modular subtractions, and eight-bit score-cut cases; 4,096 unsigned comparisons; all nine prescribed symmetric matrices; twenty synthetic selector cases; and twenty-five primary selector cases. Its nine exact matrix values agree with the hand-derived expectations, including both determinant signs and the strict-zero controls.

The one actual receiver fixture has thirteen unit weights and the nine crossing pairs between rows zero and two. Its reported inspection is valid over all 1,820 four-label multisets, with no violation, \(Q=13\), \(K=1014\), and margin \(-1859\). This is a non-improving control. The clone link is separately checked through its flat row matrix and all five selectors; no second literal receiver object is claimed.

The generated model reports 12,478 variables, 42,117 clauses, and 12,394 circuit gates, retaining 78 primary variables and 184 legality clauses. No native solver or proof checker ran in the preflight.

The [external time report](row-cofactor-preflight.time) gives 0.55 user plus 0.01 system CPU seconds, or **0.56 complete-command CPU seconds** at displayed precision, and 0.59 wall seconds. The invocation body consumed 0.520837 CPU seconds; the model's narrower prescribed-check interval is 0.50569 seconds. These intervals overlap and are not added. The peak RSS is 48,922,624 bytes, and the final resource guard passed. The command log repeats the recorded `PASS`, body CPU, and RSS values.

## Native evidence

The retained [pilot record](row-cofactor-pilot-run.json) reports `UNKNOWN`, one solver invocation, and zero proof-checker invocations. Its independently read SHA256 is `bed1004b1ec9393a93bf92dc073af424d83ae7294f6912a107a31f3e4bbe646d`. Its recorded preflight result and invocation hashes match the independently inspected files above. The model dimensions, five support mappings, and selectors agree with the prescribed preflight.

The [solver log](row-cofactor-pilot.log) identifies CaDiCaL 3.0.1 and effective seed 6091207, matching the command. It reports the 12,478-variable, 42,117-clause input and parses all 42,117 clauses. Direct inspection of the [CNF](row-cofactor-pilot.cnf) header agrees. The solver binary's independently read hash matches the record: `601c9fa8ba5d09fd81bb00c89b3e54832f138bccc3422bd8652e8cda4d74d1fa`.

The retained solver return code is `-25`, corresponding to `SIGXFSZ` on the checked macOS runtime. The [binary trace](row-cofactor-pilot.drat) is exactly 20,000,000 bytes, equal to the inherited file-size limit. The log ends during search, without a SAT/UNSAT status line or completed-proof message. These observations support the recorded `trace_complete=false` and `UNKNOWN` classification.

The wrapper's `censor_reason` is null because its sampled CPU, wall, and RSS conditions did not trigger this termination. The file-size signal came from the child's operating-system limit. The null field does not make the trace complete. The native call's recorded wall duration is 11.965885 seconds, below its sixteen-second outer wall limit; the solver stopped before its fifteen-second CPU allowance was exhausted.

Independent read-only hashes and sizes match the retained record:

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| `row-cofactor-pilot.cnf` | 705070 | `d6b8d627b0d09fc2c823f2f97688a4b7cb98e93262f9eddb45d193aafd2baa2a` |
| `row-cofactor-pilot.drat` | 20000000 | `ac9e8965cbde50579388e8afac020a7a0b9799e7efb9462f199ee5b5f1a805e4` |
| `row-cofactor-pilot.log` | 19786 | `aec3e66861c236c6703166d6979007f9eed8efb2d307876f4a98e533e580f88d` |

This is not an unverified completed proof awaiting a longer checker allowance. The earlier checker-only recovery procedure is inapplicable because this run never supplied a recorded complete UNSAT proof. No checker was launched, and none is needed to establish that the retained execution remains unresolved.

## Complete resource account

The [pilot external time report](row-cofactor-pilot.time) records 12.03 user plus 0.49 system CPU seconds, giving 12.52 complete-command CPU seconds, and 12.07 wall seconds. The command log agrees with the retained `UNKNOWN`, body CPU, and combined RSS fields.

| Invocation | External user CPU second | External system CPU second | Complete-command CPU second | Invocation-body CPU second |
| --- | ---: | ---: | ---: | ---: |
| Prescribed preflight | 0.55 | 0.01 | 0.56 | 0.520837 |
| One native pilot | 12.03 | 0.49 | 12.52 | 12.473180 |
| Total | 12.58 | 0.50 | **13.08** | **12.994017** |

The complete-command CPU total is below the thirty-second route allocation at the timers' displayed precision. The body total is a separate overlapping interval and is not added to 13.08 seconds. Both final resource guards passed. The native pilot used one worker and no checker; there was no retry or mathematical preflight replay. A separate metadata reviewer independently confirmed the CPU sums, combined RSS bound, capped-trace status, and absence of a complete proof suitable for checker-only recovery.

The largest combined peak-RSS upper bound is 80,166,912 bytes, obtained from the pilot's producer peak of 39,649,280 plus child peak of 40,517,632. It is below 200,000,000 bytes. The external pilot report's 40,517,632-byte maximum is a different process-level statistic and must not replace the conservative combined bound. The trace cap was reached and enforced as described above.

The external time file hashes are `2b3b137a76cfc650d7c92572643a39d9543e6c5ef31b47147ca59bc1d72c2ddc` for the preflight and `ee3b7a4f25c8f67e8813722e8c0b703b6b8577d82ea28cce7a1e1de1dfdd08e0` for the pilot. Their command-log hashes are respectively `ac2343aab169e2f66332b7072ad55f07fc293dd2c65631710065df2252767b22` and `f6440544a046980e4b4c8df88de4f342bb7164b5e15b2f17363d99b1aa923d1c`.

## Supported conclusion

The reviewed finite encoding and its prescribed controls cover the complete omitted-\(xxi\), arbitrary-positive-row-mass first-order target for the fixed RBRB seed, conditional on the retained analytic and checked boundary premises. This single native run did not decide that encoding. It provides neither a counterexample nor a new weighted exclusion.

The previous score-80 weighted closure remains intact, and the lower-score cofactor criterion remains unresolved. All capped artifacts are retained. The original allocation does not authorize an automatic solver rerun, larger trace limit, or repeated mathematical preflight. This execution review is complete without any additional mathematical or native invocation.

## Unexecuted representation

A subsequent analytic handoff proposes a different exact representation: keep the original 78 legality variables, their ten row counts, score at most 79, and the justified unconditional count cuts in SAT, while moving the determinant criterion to the independent integer oracle. For each returned count matrix \(A^*\), check all five supports exactly. A passing support gives the already reviewed witness conversion. If none passes, the complete criterion and the one- and two-row bounds certify that \(C^*=5J-A^*\) is copositive.

Such a rejection can safely exclude the entire set of entrywise smaller count matrices. For \(A\le A^*\) entrywise and \(z\ge0\),

\[
z^{\mathsf T}(5J-A)z
\ge z^{\mathsf T}(5J-A^*)z\ge0.
\]

Therefore the clause

\[
\bigvee_{r\le s}\bigl(A_{rs}>A^*_{rs}\bigr)
\]

preserves every potentially improving matrix and removes the returned non-improving matrix together with all matrices below it. With legal diagonal counts zero through five and cross counts zero through nine, at most \(4\cdot5+6\cdot9=74\) shared strict-threshold literals are needed; each rejection clause has at most ten literals. Thresholds above the maximum count are false and may be omitted.

The raw count domain has at most \(6^4\cdot10^6=1296000000\) profiles. This proves finiteness, not a practical runtime bound; the collection of maximal rejected profiles may be large. Every added rejection needs a retained, independently checkable integer copositivity certificate, and a complete exclusion would additionally need a verified final UNSAT proof with those certified cuts as premises. The handoff and the monotonicity deduction have been independently checked by hand. No implementation, mathematical invocation, solver call, performance promise, or new allocation accompanies this possible continuation.
