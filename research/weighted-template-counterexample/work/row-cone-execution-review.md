# Row cone execution review

Lacia records an **execution artifact audit PASS** on 2026-09-12. The prescribed preflight passed and the sole pilot stopped cleanly at `PROFILE_LIMIT`. Its 128 independently certified cone records are valid retained progress within the frozen target; no strict candidate, terminal UNSAT answer, or final proof was produced. This audit used read-only JSON inspection, text comparison, source review, and file hashes. It did not import a model, generate a formula, replay a certificate checker, recompute determinants, or execute a native solver or proof checker.

## Source and artifact

The source batch is commit `5e61060`. The manifest, all eighteen listed source/dependency files, both optional native binaries, and the installed native extension and solver interface source match their frozen hashes. Both stages archive the five source files pinned in the [static review](row-cone-source-review.md). The pilot correctly identifies the same manifest, completed preflight record, result hash, and runtime as the preflight.

| Artifact | SHA-256 |
| --- | --- |
| `row-cone-source.json` | `72494b93af964d9dc65721edef5cb7532db3e278efa720d8767a532a29c96959` |
| `row-cone-preflight-result.json` | `e04e052cc96501dc3b9faa19c64b20cd4e0559d51035b511b3bc4643146a7e10` |
| `row-cone-preflight-run.json` | `4ca38800bf42588d7062650a9499970708cfacd7e61f67dd4ff0b475a5fac029` |
| `row-cone-pilot-run.json` | `5cc00fa1386cd9b5a0ab040ba35e7639e894a030638e496446bb0e42a834d68b` |
| `row-cone-pilot-state.json` | `081f96009ba0c9bda07bca500bd5aa9ece983ad77fc916d1f4ddfe99d1b43299` |
| `row-cone-pilot-profiles.jsonl` | `bf599efb4167837a4149ac71b060318a02dc809e9239b6851b970c9e5210f16d` |
| `row-cone-pilot-base.cnf` | `ba0a8fcb58fc497ddc6a2ef14d1f5b1ca7e9c356e825199df3a7e81a845b81b8` |
| `row-cone-pilot-replay.cnf` | `26b7bf62d13ed62252073cbac2e96293735684d8ef20b33040ce9a2ca34b4d3d` |

## Preflight

The generated compact formula has 1,188 variables, 3,963 clauses, 1,109 gates, 78 primary variables, 184 legality clauses, and 74 threshold literals. The recorded checks agree with the prescribed source: 364 old-edge comparisons, one illegal-link rejection, 83 primary controls with 6,142 threshold checks, 80 valid canonical assignments, 110 raw-count controls with 8,140 threshold checks, three cone anchors, nine dominance controls, four assignment rejections, five certificate corruption rejections, two score-80 scope rejections, and three Gaussian controls.

The Gaussian records agree with the independently established values for the identity, `2I-J`, and singular `J-4I`; the last retains its nonzero adjugate while correctly rejecting a zero determinant. Both crossing-link certificates have the expected support positions and exact values. An independent second reader found no inconsistency in these retained records.

Exactly one tiny in-process MiniSat instance made four calibration calls, returning `true, true, false, false`. The preflight made zero SAT calls on the row-count formula, zero literal receiver calls, zero positive decoder calls, and zero proof checker calls. Its `native_process_launches: 0` counts external launches and is consistent with this in-process calibration.

## Pilot

The worker exited with code 0 and no censor reason. Its one MiniSat instance was closed cleanly. Solve calls started and completed, returned and checked profiles, verified cones, logged cuts, cut additions started, and completed additions are all exactly 128. The controller's embedded worker state equals the retained state file.

The 298,546-byte profile stream has 128 complete newline-terminated records, numbered consecutively from 1 through 128, with no partial tail. Every record has 78 actual Boolean primary values, five rejecting support records, kind `verified_cone`, and verifier status `CONE_VERIFIED`. Producer and checker matrix, score, and support fields agree, as do the retained cut specifications. There are 128 distinct row matrices and 128 distinct clauses; clause lengths range from seven to ten literals.

The frozen controller's successful audit boundary and `audited_cone_profiles: 128` establish that it replayed the independent checker for every retained cone and checked each anchor against all earlier clauses. This reviewer did not repeat that mathematical replay. A direct textual comparison confirms that the 61,856-byte replay CNF consists of the unchanged 3,963 base clauses followed, in order, by exactly the 128 clauses stored in the profile stream. Its header is `p cnf 1188 4091`; the base file is 55,018 bytes. The recorded sizes and hashes agree with the retained files.

All 128 solve calls returned SAT before their respective rejection clauses were added. The final clause was then added and the profile limit stopped the worker, so the final replay CNF has no terminal SAT or UNSAT result. There is no final worker UNSAT CNF, native proof trace, proof-check log, candidate export, or controller candidate export. There was one external worker-process launch, no CaDiCaL launch, and no DRAT-check launch. Combined with preflight, the actual native SAT activity is two MiniSat instances and 132 calls with the separate scopes described above.

## Resource and scope

| Stage | External complete CPU seconds | Overlapping body CPU seconds | Recorded aggregate peak RSS upper bound, bytes |
| --- | ---: | ---: | ---: |
| Preflight | 0.73 | 0.615454 | 56,049,664 |
| Pilot | 1.50 | 1.440098 | 71,434,240 |
| Total CPU | 2.23 | 2.055552 | — |

The pilot body comprises 0.548799 controller CPU seconds plus 0.891299 reaped-child CPU seconds, including monitoring. Its worker reports 0.848749 process CPU seconds, already contained in that interval. External command times include startup and final export and overlap the body times; none of these nested measurements is added again. The external timer's process peak RSS is 56,131,584 bytes for preflight and 37,142,528 bytes for pilot; the controller's larger 71,434,240-byte pilot value is the sum-of-peaks aggregate upper bound. The memory guards are sampled checks, not instantaneous aggregate operating-system limits. Both final resource guards passed, all files are below the 20,000,000-byte cap, and the separately retained environment setup consumed 0.28 CPU second outside the mathematical route.

The pilot stopped at the assigned profile cap, with no timeout or file-cap censoring. This does not authorize a second campaign merely because CPU allocation remains unused. Its observed unit scores range from 45 through 65; scores 53, 54, and 55 account for 60 of the 128 profiles. This describes the heuristic's sampled anchors and is not a score bound on the unresolved domain. Any proposed greedy legal upward completion would be a new representation choice requiring its own fixed source and coordinated execution, with score-80 handling made explicit.

The strongest supported mathematical result here is the retained set of 128 certified downward cones and its auditable replay CNF. The remaining fixed-seed row-weight link problem, and hence the original counterexample objective, remain open.
