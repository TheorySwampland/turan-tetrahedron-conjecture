# Row completion execution review

Lacia records an **execution artifact audit PASS** on 2026-09-12. The assigned delta preflight passed, and the sole completion pilot stopped cleanly at `PROFILE_LIMIT` after 128 certified cones. There was no strict candidate, terminal UNSAT answer, or final proof. No unresolved artifact inconsistency was found. This review used read-only source inspection, JSON metadata comparisons, file hashes, and textual CNF comparisons; it did not import a model, generate a formula, rerun completion, replay a mathematical certificate checker, recompute support arithmetic, or execute a native solver or proof checker.

## Provenance

The source batch is commit `d8e0639`, following analytic commit `e37fcc0`. The [source manifest](row-completion-source.json) contains 31 source/dependency pins. All match their retained files, including the unchanged independent certificate checker, preceding PASS prerequisites, historical control inputs, and separately reviewed nine-triple proof. The four archived sources in each stage match the final [static review](row-completion-source-review.md). The installed native extension, solver interface source, and both optional proof binaries also match their manifest hashes. The pilot names the same manifest, passing preflight record, result, and runtime.

| Artifact | SHA-256 |
| --- | --- |
| `row-completion-source.json` | `8c3f8967e9bafd00bc5e219ed27a6b3d8b2d3e984193165681f2c2c9e82b65df` |
| `row-completion-source-review.md` | `2a728e7aa79a377cac0fb076d2344fb267d1eef8c269b101591ead0f7573e0c9` |
| `row-completion-preflight-result.json` | `ce3908a9d7ea6cbdf936337249757f025aec696f6d939a2b859291e6e5ab8b82` |
| `row-completion-preflight-run.json` | `7dc89eff299a42822a19b472dded2b425c2b104b2893b592ea5ce87576527be0` |
| `row-completion-pilot-run.json` | `3f7aae7e087faedd9eaf3c65668c7b7a5a874eaa3274eff0fa3e9394cb15f159` |
| `row-completion-pilot-state.json` | `873e43dcf6f5a47ad1ebe6f7b29c50f6b2631bf818b1c8e5de6cdc200fba5c48` |
| `row-completion-pilot-profiles.jsonl` | `e2480669b3d76d0f9b8fb3d845d2a08f3ff974e9798278e38d5b24819e5feecf` |
| `row-completion-pilot-base.cnf` | `b4c921a12bd2ecc7bf57c4710d8ee6ba120fe9b8f510dfeecb4f4186395eeb7d` |
| `row-completion-pilot-replay.cnf` | `a4129e9763a10deb3be2773111b51120eaf6eb1fae4ea71e10cf5816eb9d683c` |

## Delta preflight

The retained result reports one strengthened formula with 1,188 variables and 4,008 clauses. Its new controls checked nine explicit old triples, their 27-pair partition, and 45 added clauses on four prescribed boundaries: cross sums 0 and 18 pass, while 19 and 21 fail. This gives 180 clause-truth checks. Five hand addition controls and the two score-79/80 guard controls have the expected recorded outcomes.

The five actual completion controls are empty, crossing 02, crossing 13, the first historical primary, and the last historical primary. Their initial/final unit scores are respectively `0/77`, `18/54`, `18/66`, `55/73`, and `53/61`. The first and last historical inputs equal their pinned stream primaries; only the last control carries 127 historical clauses. All five final certificates report `CONE_VERIFIED`, with all five support tests rejecting. The 97 accepted control additions plus two endpoint checks per control reconcile with the recorded 107 accepted-step/endpoint canonical checks. There are 218 recorded final omitted-addition checks.

The result explicitly records zero old-preflight replays, zero historical certificate replays, zero native solver instances or calls, zero proof-checker calls, zero positive decoders, and zero literal receivers. The old control suite remains a pinned prerequisite. An independent second reader checked the delta control records and counts without rerunning them and found no inconsistency.

## Pilot and certificate

The worker exited with code 0 and no censor reason. Its single MiniSat instance closed cleanly. Started and completed solve calls, started and completed completion calls, returned and checked profiles, verified cones, logged cuts, cut additions started, and cuts added are all 128. Its embedded controller state equals the separate retained state file.

The 1,891,371-byte JSONL stream contains 128 complete newline-terminated records, numbered consecutively, with no partial tail. Every record has actual Boolean initial and final primaries of length 78, the fixed completion schema and strategy, kind `verified_cone`, and status `CONE_VERIFIED`. Every final matrix and cut is distinct. All five support records reject, in the prescribed support order, and all matrix, score, support, and cut-specification fields agree between the completion, producer certificate, and independent verifier records.

Metadata comparison confirms that the accepted index list is exactly the set of bits changed from false to true, with no selected bit removed. Every attempt list visits precisely the initially absent indices in order, and its accepted subsequence equals the saved additions. The prior-clause count in each completion record is its profile number minus one. All records report two canonical endpoint audits and no per-addition canonical audit, as prescribed for the pilot.

The frozen controller checked both current canonical CNFs, reconstructed initial and final counts and scores, checked the saved addition provenance, and independently verified every final certificate and exact cone clause. Its successful audit boundary and counters record all 128 completion and cone audits. This reviewer did not repeat those mathematical checks. The controller does not rerun the greedy algorithm or independently verify every historical rejection reason; neither maximality nor those reasons are premises of final-cone validity.

The stream, worker, and controller agree on 593 accepted additions and 126 strict score increases. Raw scores range from 45 to 71, and completed scores from 59 to 77. These are observed scores of this campaign's anchors, not bounds on the unresolved domain or evidence of a globally optimal completion. The saved completion metrics and final-score histogram agree exactly with the stream.

## CNF and native status

Direct textual comparison verifies three relationships: the strengthened base retains the previous 3,963-clause prefix unchanged; the replay retains all 4,008 strengthened base clauses unchanged; and its last 128 clauses equal the 128 recorded cone clauses, in order. The base is 55,810 bytes with header `p cnf 1188 4008`; the replay is 62,844 bytes with header `p cnf 1188 4136`. Their line counts and hashes agree with the records. The pilot begins from this strengthened base without imported historical cone clauses.

All 128 native solves returned SAT before their corresponding cuts were added. The worker added the last cut and then stopped at its profile limit. It made no final solve on the resulting replay formula. Consequently, that remainder has neither a terminal SAT nor UNSAT result. There is no final worker UNSAT CNF, native proof trace, proof-check log, candidate export, controller candidate export, or abandoned state temporary file in the retained artifact set. The worker log is empty as recorded.

This batch used one external worker-process launch, one MiniSat instance, and 128 native SAT calls. It used five prescribed preflight completion calls plus 128 pilot completion calls. No CaDiCaL, DRAT, positive decoder, or literal receiver was invoked. A future verified exclusion would still require the final CNF proof together with all separately certified cone premises.

## Resource

| Stage | Complete-command CPU seconds | Overlapping body CPU seconds | Recorded body aggregate peak RSS upper bound, bytes |
| --- | ---: | ---: | ---: |
| Delta preflight | 0.45 | 0.404699 | 38,436,864 |
| Pilot including controller audit | 3.67 | 3.627075 | 76,939,264 |
| CPU total | 4.12 | 4.031774 | — |

The pilot body consists of 1.211399 controller CPU seconds and 2.415676 reaped-child CPU seconds, including monitoring. The worker's 2.321946 process CPU seconds are already included. Complete-command timers include startup and final export and overlap these body measurements; the nested intervals must not be added again. No new installation or environment setup occurred.

The external peak RSS values are 38,502,400 bytes for preflight and 39,174,144 bytes for pilot. The recorded body aggregate upper bound is 76,939,264 bytes. To cover complete-command reporting conservatively, combining the pilot external process peak with its recorded child maximum of 37,928,960 bytes gives a **derived upper bound of 77,103,104 bytes**. This derived value is distinct from the recorded body measurement. All are below the 200,000,000-byte allowance. The guards are sampled or boundary checks, not instantaneous aggregate operating-system caps.

Both final resource guards passed within the 40-CPU-second route allocation and 30.5-second pilot watchdog. Retained outputs are below the 20,000,000-byte file cap. The stop was the assigned profile limit, with no timeout, file-limit censoring, or retry. Unused allocation does not assign another campaign.

## Scope

The strongest supported result is 128 retained, independently checked cones from completed legal anchors, their recorded upward provenance, and an exact replay CNF. The new cross-triangle bound was encoded; the separate pair and star refinements were not. The remaining fixed-seed, arbitrary-positive-row-mass link target and the original ordinary counterexample objective remain unresolved.
