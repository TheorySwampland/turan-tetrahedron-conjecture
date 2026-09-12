# Frontier execution review

## Verdict

**PASS for the retained execution and its accounting.** The sole prescribed delta preflight passed without a positive candidate. The sole pilot completed cleanly at its preset **384-new-profile limit**, with all 384 new cone certificates independently checked in the worker and again in the controller. Together with 256 cached premises, the replay contains 640 cones and 4,761 clauses.

The terminal status is **PROFILE_LIMIT**, not UNSAT. No solve occurred after the last cut. No final native proof run or proof-checker invocation occurred. The run supplied neither a strict counterexample nor an exclusion of the remaining frontier.

Lacia inspected the allocation and source review, relevant frozen source, retained metadata, logs, file hashes, and CNF headers. A separate analytic subagent independently cross-checked metadata, source/archive identities, counters, provenance links, and resource arithmetic. Neither reviewer imported a mathematical model, generated a formula, reran completion, replayed legality or cofactor arithmetic, rechecked an old certificate, or invoked a native solver or proof checker. JSON metadata extraction, file hashing, and textual inspection were the only executed audit operations. Only this new review was written by its author.

## Identity

The [source review](row-frontier-source-review.md) passed before execution. The frozen source belongs to commit 7b3f8f8. All 72 source/dependency hashes in the [manifest](row-frontier-source.json) match the current files. Each stage archived the same five programs, and all ten archive hashes match the manifest and current source.

Both stage records identify the same manifest and the expected Python 3.14.6, python-sat 1.9.dev15, six 1.17.0, native-extension hash, and solver-interface hash. The pilot record's embedded worker state equals the state file exactly. Its preflight, state, stream, initial-CNF, replay, and retained-output hashes match the actual artifacts.

The following evidence identities were independently checked.

| Artifact | SHA-256 |
| --- | --- |
| [Manifest](row-frontier-source.json) | b5078b2fb86ddf8b9369dfbfc017415f50f4bd7a63d0330b009e425cb549060b |
| [Source review](row-frontier-source-review.md) | 95b3e002087612d7fad54037f89ba18d392135954376214bbbf1477ee6a6b2c9 |
| [Preflight result](row-frontier-preflight-result.json) | 6de72bb0f559a7d8b57cbeada2a1a2d344853a1ff93bd28f7a4d1b044e1820b0 |
| [Preflight invocation](row-frontier-preflight-run.json) | b99550202702322a67e588eefadcb116d498def6f19607cb6365173044c00e45 |
| [Preflight time](row-frontier-preflight.time) | 915c9cd6e682c6ceeecd5674a495b4f67ac1c76b97c5c810709f714895382701 |
| [Pilot invocation](row-frontier-pilot-run.json) | 462ae3ae14597bc1c85de6755ac9efed546a1b1f355a9abebe5e1be9b053f07c |
| [Worker state](row-frontier-pilot-state.json) | c71af7cadc24bac1a916930ab27c79740bf8c67012f828f6a886f4f9820520e0 |
| [New profile stream](row-frontier-pilot-profiles.jsonl) | e838b6b357ff3fbdcffc8a031fb11f5e18623678d907652538f3fee6592cd668 |
| [Unseeded base](row-frontier-pilot-base.cnf) | 8021e3ebb2da4691dbca6d5f93b8d78574bce65f3458b37e12c82b259f565d8c |
| [Seeded initial formula](row-frontier-pilot-initial.cnf) | 6a214a92d7204bf4a47f5a77976cb7cf0c7b207b3319482e8ec3a2f0229829e8 |
| [Audited replay](row-frontier-pilot-replay.cnf) | 3aa1529a2e31478badff6bcf3dd1f6149b3e821cf38b7be681e9f3564c933097 |
| [Pilot time](row-frontier-pilot.time) | 49ae072157d5101dc5354cd0dfc8d111bb17713cd1e6dccd961ac624fcf2b085 |

The worker log is empty. Successful completion follows from the zero exit status, uncensored process record, complete state and stream, and controller audit; it is not inferred from the empty log.

## Delta preflight

The result and invocation both report PASS. The result records one formula generation with 1,188 variables and 4,121 clauses: the retained 4,075-clause prefix, 35 new diagonal clauses, and 11 new star clauses. Its 177 diagonal fixtures and 77 star fixtures account for 11,684 suffix-clause truth checks, 177 direct diagonal-guard checks, and 254 structural-predicate checks.

These fixtures test signed threshold semantics and direct structural boundaries. They make no legal-link claim about the synthetic matrices.

The five completion-helper calls have the prescribed separate roles:

| Control | Outcome |
| --- | --- |
| Three cached final links | Unchanged, with zero accepted additions and no old certificate replay |
| Historical diagonal-16 input | Accepted by its old base/prefix, rejected by the new CNF and initial completion guard |
| One new raw input | Completed from score 47 to score 63 with eight additions; new final independently checked |

The actual canonical boundary checks accepted diagonal total 15 at pair index 1, rejected total 17 at index 2, and rejected total 16 at loop index 12. The record contains nine independent endpoint canonical checks and three independent boundary checks.

Only the new score-63 final received a new support record and one independent certificate check. That verification reports CONE_VERIFIED, five support checks, and 184 old-edge checks. The cached no-op controls and negative initial control did not receive new certificate arithmetic. No old preflight, omitted-addition suite, or historical certificate was replayed.

The positive-candidate list is empty. Decoder, literal receiver, native solver instance, native solve, and native proof-checker counts are all zero. The new diagnostic cone is separate from the 256 cached pilot premises and is not counted as a new pilot cut.

## Pilot and certificate count

The worker exited zero with no censor reason. Its final status and the controller status are both PROFILE_LIMIT. All the following new-profile counters equal 384:

* Native solve calls started and completed.
* Returned and checked profiles.
* Completion calls started and completed.
* Verified cone profiles and cuts logged.
* Cut additions started and cuts added.
* Controller-audited completion profiles and cone profiles.

One MiniSat instance was constructed and closed normally. The last solve result was true. The outer launcher records one worker-process launch; no final CaDiCaL process or DRAT checker was invoked.

The stream has exactly 384 parsed records and 384 newline-terminated lines, with consecutive indices and no incomplete tail. Every record is a verified cone with CONE_VERIFIED status, five support checks, and 184 old-edge checks. No positive-support record appears.

Each completion uses the row-completion-v1 schema, reports two internal canonical audits and zero per-addition canonical audits, and links its final primary to its certificate primary. Retained-clause counts progress from 256 to 639, accounting for cached premises and earlier new cuts. Accepted-addition counts total 1,459; 368 completions strictly increase their recorded scores. The controller's 384 completion-metric objects match the stream exactly, and its score histogram totals 384 with final scores between 58 and 77.

The frozen controller checked raw/final endpoint legality, current-CNF membership, monotone reconstruction, certificate arithmetic, and cut specification before accepting the records. This metadata review checked their recorded provenance and outputs, without executing those mathematical checks again. Rejection reasons and maximum-score assertions are not cone premises.

The complete campaign's arithmetic-call accounting follows from the observed completed stages and frozen call sites:

| Activity | Delta | Worker | Controller | Total |
| --- | ---: | ---: | ---: | ---: |
| Current-model formula generation | 1 | 1 | 1 | 3 |
| Completion-helper call | 5 | 384 | 0 | 389 |
| New certificate-production call | 1 | 384 | 0 | 385 |
| Independent certificate-verification call | 1 | 384 | 384 | 769 |
| Supports checked by those independent verifications | 5 | 1,920 | 1,920 | 3,845 |
| Historical certificate arithmetic replay | 0 | 0 | 0 | 0 |

Of the 389 completion calls, 388 completed successfully and one was the prescribed rejected initial control. The 385 producer calls contain 1,925 support records. These are invocation and record counts, not a claim that every diagnostic and pilot mathematical object is distinct. The metadata reviewers add no certificate-production or verification call to the table.

## Cached premise and replay

The preflight, worker, and controller history summaries are exactly equal. They identify 256 cached independently verified cones: 128 from the completion pilot and 128 from the geometry pilot. Immutable source/evidence identities, unchanged signed threshold meanings, and prior replay text justify that reuse. Both outer and inherited summaries report zero old support-arithmetic replays and zero old model generations.

Each completed stage calls the outer frontier loader once, and that call contains one inherited loader call. The totals are therefore **three outer calls and three inherited calls**, six across both layers. The preflight field reporting two history-loader calls counts those two layers within one stage.

The actual CNF headers and line counts agree with the planned dimensions:

| Artifact | Variables | Clauses |
| --- | ---: | ---: |
| Unseeded base | 1,188 | 4,121 |
| Initial formula with 256 cached cones | 1,188 | 4,377 |
| Replay with 256 cached and 384 new cones | 1,188 | 4,761 |

The controller constructed its replay from the frozen base, pinned cached premises, and newly checked clauses. The retained hashes match the files. No 385th solve occurred: the replay after the final cut was exported but not solved. The 640 retained cones do not establish exhaustion or unsatisfiability of the residual formula.

## Resource account

The allocation preceded execution: forty aggregate CPU seconds, 200,000,000 bytes, one worker, one delta preflight, and one pilot capped at 384 new profiles. Both invocation records report that their final resource guard passed.

| Measurement | Preflight | Pilot |
| --- | ---: | ---: |
| External user CPU | 0.22 s | 10.42 s |
| External system CPU | 0.02 s | 0.98 s |
| External total CPU | 0.24 s | 11.40 s |
| Controller body including reaped children | 0.190686 s | 11.360461 s |
| External wall time | 0.25 s | 11.44 s |

The external reports give **11.64 CPU seconds** for the campaign at their displayed precision, within the forty-second allocation. The narrower invocation-body total is 11.551147 seconds. These intervals overlap and are not added together.

The pilot body consists of 3.934932 controller CPU seconds and 7.425529 reaped-child CPU seconds. The child total includes monitoring processes. The worker's final state reports 7.211497 process CPU seconds and 7.531548 wall seconds; the wrapper's complete worker interval is 7.578777 wall seconds. These fit the thirteen-second between-operation CPU boundary, fifteen-second CPU limit, and sixteen-second wall limit. Controller consumption is below its six-second soft limit, and the pilot aggregate body is below the 30.5-second watchdog.

The preflight complete-command peak is 62,816,256 bytes. The pilot's before-export combined accounting is 86,327,296 bytes. A controller/worker bound including final controller export uses the external command's 47,415,296-byte peak plus the wrapper's 39,010,304-byte maximum reaped-child RSS:

\[
47{,}415{,}296+39{,}010{,}304
=86{,}425{,}600\text{ bytes}
<200{,}000{,}000.
\]

The wrapper also runs one synchronous RSS-monitor process at a time while the worker is live. The maximum reaped-child RSS bounds either child individually, so allowing both simultaneously gives the more conservative controller/worker/monitor bound

\[
47{,}415{,}296+2\cdot39{,}010{,}304
=125{,}435{,}904\text{ bytes}
<200{,}000{,}000.
\]

This latter bound accounts for the source-visible monitor overlap; the smaller figure is not asserted to bound their simultaneous sum. The worker's retained peak is 38,993,920 bytes. The largest retained pilot artifact is the 5,312,690-byte profile stream, below the 20,000,000-byte file limit.

The live memory guards sample processes and combine peak values; they are not an instantaneous aggregate operating-system memory limit. The retained complete-command bounds nevertheless remain below the allowance. No retry, continuation, second worker, final proof run, or proof check is recorded.

## Scope

The retained result is a finite collection of new copositive cone premises, with legal completed anchors and exact support certificates checked through the frozen worker/controller path. The frontier retains the four-row RBRB seed, masses constant within each row, one old-pair link, omitted \(xxi\), the closed score-80 boundary, and the improvement-necessary diagonal bound fifteen plus the reviewed star clauses.

This audit does not import later analytical results into the frozen formula or extend the campaign to five rows. PROFILE_LIMIT leaves the residual formula and the intended strict-density counterexample unresolved.
