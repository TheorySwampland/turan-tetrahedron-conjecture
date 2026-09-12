# Row geometry execution review

## Decision

**PASS** for the retained execution and its reported scope. Lacia independently audited the frozen source identities, stage metadata, certificate and completion provenance, textual CNF assembly, counters, and external timing records. Exactly one prescribed delta preflight passed and one pilot ended cleanly at `PROFILE_LIMIT`. The pilot retained 128 new verified cones in addition to 128 cached cones. It produced neither a counterexample nor a final UNSAT result.

This review used file reads, hashes, JSON metadata comparisons, and textual comparisons only. It did not import a mathematical module, generate a formula, repeat completion or support arithmetic, replay a certificate checker, or execute a native solver or proof checker. The later execution ledger is outside this review's frozen scope.

## Frozen identity

The execution source commit is `9fa80af`. All 51 entries in the manifest's source and dependency map match the retained files. All ten timed source archives, comprising the five geometry sources for each stage, match their frozen originals. The recorded Python 3.14.6, python-sat 1.9.dev15, and six 1.17.0 runtime identities agree. The pinned PySAT extension, `pysat/solvers.py`, CaDiCaL, and DRAT checker files also match; matching an unused binary does not imply that it ran.

| Artifact | SHA-256 |
| :--- | :--- |
| [Source manifest](row-geometry-source.json) | `99dcee6e1f026d169ec1a53aa41a1a2adc4354c26277be56206f2fb36bcf326f` |
| [Source review](row-geometry-source-review.md) | `5c8f16ba7e0c02dd5bb6ef555b02bf6cdc527457f2b5ded8772f28ec148b95b8` |
| [Preflight result](row-geometry-preflight-result.json) | `e6c6ccb9aa50f58b81b49eebd57fd9f4f7e0de239cba36604a8e476cba33aa1d` |
| [Preflight run](row-geometry-preflight-run.json) | `9508a2d88c358285990c7f39e9fb9131bb2f7e2737ecf9a0f00392ffc91671e4` |
| [Pilot run](row-geometry-pilot-run.json) | `3a651012451a12a95cdd52814b92775ead71e3eaeab852d7ce82ace7f17c265d` |
| [Pilot state](row-geometry-pilot-state.json) | `a8ef5ff89d34d7008f7ce967fc8c65f4b5b7f9f3169e1d4635ad94400519b455` |
| [Pilot profile stream](row-geometry-pilot-profiles.jsonl) | `543319a870c611e91e26918dc8887110adcd925037009651f8a42054060ea9b2` |
| [Base CNF](row-geometry-pilot-base.cnf) | `995ec36109c63916ef5227c8e401f80b19490f390af589a0e6b8777ce9bead46` |
| [Initial CNF](row-geometry-pilot-initial.cnf) | `9d506e4ea3fc53a04a8c10cb40cb1253221a3a74f3101d11eee2d61068b1d35c` |
| [Replay CNF](row-geometry-pilot-replay.cnf) | `0af434936f8ac78f6d224ba579278a4f0083798f67c0cb264e73a8e30e8e3dec` |

## Preflight

The retained preflight reports `PASS` for a formula with 1188 variables and 4075 clauses. Its 4008-clause inherited prefix is unchanged; the delta is 66 pair clauses and one fixed row-012 star clause, with no added variables. The prescribed 198 pair controls and seven star controls total 205 synthetic controls, 13,735 clause truth checks, and 205 direct structural predicate checks.

The history loader checked the identities and mappings for 128 cached cone premises, including the old 4136-clause replay. The preflight recorded the 4203-clause warm-start count; the worker subsequently exported the initial CNF. The history summary agrees exactly across preflight, worker, and controller records. The loader did not replay old support arithmetic. Seven retained actual completion controls passed: five completed links stayed unchanged, and two historical raw links reproduced their retained completions. The preflight records 14 independent endpoint canonical checks; the helper's own two checks per completion are separate and must not be mistaken for additional independent controls.

There were zero old preflight reruns, zero old support or certificate arithmetic replays, zero omitted-addition or maximality campaigns, zero native instances or calls, and zero positive decoders or literal receiver calls. The earlier completion preflight is a pinned premise rather than a repeated run.

## Pilot and artifact relationship

The worker exited with code zero, `censor_reason: null`, `native_solver_closed: true`, and `last_solve_result: true`. Its terminal status is `PROFILE_LIMIT`. Exactly one MiniSat instance started and closed. All of the following new-profile counters equal 128: solve calls started and completed, completion calls started and completed, returned and checked profiles, verified cone profiles, logged cuts, cut additions started, and cuts added. Cached seeds are explicitly excluded from these counters. The controller separately records 128 audited completions and 128 audited cones.

The stream is 1,718,239 bytes and contains 128 complete, consecutively numbered lines. Every line is a `verified_cone` with `CONE_VERIFIED` status. Metadata comparisons establish the following relationships without recalculating certificate mathematics:

* Each certificate contains 78 actual Boolean primary values and five rejected support records. Its matrix, score, and support evidence agree with the retained verifier result; verifier records report five support checks and 184 checked old edges.
* The completion endpoint primary, matrix, and score agree with the certificate. The exact set of changed primary bits agrees with the accepted additions, and no true bit is removed. Attempt indices list the initially false bits in order, with the accepted subsequence matching the additions.
* Each cut specification agrees with the verifier's specification. The recorded prior extra-clause count is the profile number plus 127, covering prefixes of 128 through 255 cones. Each completion retains two canonical audits and zero per-addition canonical audits.
* Controller completion metrics and the histogram equal the values extracted from the stream. The saved worker state equals the state embedded in the controller record. The 128 new matrices and cuts are distinct; the combined old and new collection has 256 distinct matrices and 256 distinct clauses.

The exact retained clause text establishes all assembly steps. The geometry base retains the original 4008-clause prefix. The initial file is exactly the 4075-clause base followed by the 128 old recorded clauses. The replay file is exactly the initial file followed by the 128 new recorded clauses, in stream order. All three headers use 1188 variables:

| CNF | Clauses | Bytes |
| :--- | ---: | ---: |
| Base | 4075 | 56,796 |
| Initial | 4203 | 63,830 |
| Replay | 4331 | 71,391 |

The source and retained flags support 128 new certificate checks in the worker and 128 independent checks in the controller. This audit did not repeat them. There were seven preflight completion calls and 128 worker completion calls; the controller audited completion provenance without rerunning greedy completion. Formula construction occurred once in the preflight, once in the worker, and once in the controller.

All 128 solve results were SAT. The worker added the last cone and stopped at its profile cap, without solving the resulting 4331-clause formula. There is no final CNF proof export, DRAT trace, native proof call, candidate artifact, or positive decoder call. The empty worker log and absent abandoned state temporary files are consistent with a clean terminal run. Proof recovery is inapplicable because no final UNSAT proof was produced.

## Sample and resource result

Completion accepted 390 additions and strictly increased the score of 123 profiles; five scores stayed unchanged. Raw scores range from 50 to 68, with sum 7463. Completed scores range from 57 to 74, with sum 8157, giving total gain 694. These are properties of the 128 returned profiles and impose no bound on the remaining formula.

| Stage | Complete command CPU | Body CPU | Complete wall |
| :--- | ---: | ---: | ---: |
| Preflight | 0.21 user + 0.02 system = 0.23 s | 0.177195 s | 0.29 s |
| Pilot | 3.48 user + 0.40 system = 3.88 s | 3.832671 s | 3.91 s |
| Sum | **4.11 s** | **4.009866 s** | 4.20 s |

Body intervals are nested inside complete command intervals and must not be added to them. The pilot body CPU consists of 1.261847 producer seconds and 2.570824 reaped-child seconds; the worker's own 2.476099 seconds is nested again. Recorded body wall intervals are 0.211198625 seconds for the preflight and 3.854235542 seconds for the pilot.

The preflight recorded and external peak RSS are both 52,920,320 bytes. The pilot's recorded body aggregate RSS upper bound is **77,561,856 bytes**. Separately, the external pilot process peak of 39,288,832 bytes plus the recorded child peak of 38,420,480 bytes gives a **derived conservative complete-command upper bound of 77,709,312 bytes**. The latter is an arithmetic upper bound from two peaks, not a directly measured simultaneous peak.

These records satisfy the 40-second aggregate CPU and 200,000,000-byte allocation. The single worker stayed within its CPU and wall limits, and the final resource guards passed. This stop was a profile cap, not a timeout, resource censor, or trace-file cap. No installation, new setup, retry, CaDiCaL call, or proof-checker call occurred in this batch.

## Scope

The executed delta contains the pair inequalities and the fixed row-012 star inequality. It does not encode the later universal star theorem or the diagonal-sum-at-most-16 consequence, even though their proof identity is retained among dependencies. The existing target still includes its earlier score and diagonal cuts. The result establishes a reproducible, verified set of 256 safe downward cones for this target and leaves its remaining satisfiability unresolved. It establishes no counterexample and no exclusion of the whole weighted row-mass route.
