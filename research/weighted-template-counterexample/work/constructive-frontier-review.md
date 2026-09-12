# Constructive-frontier assembly review

**Verdict: PASS.** The final [report](../output/constructive-frontier-report.md), [README](../README.md), appended [strategy reassessment](strategy-reassessment.md), and [quadratic extension preflight](row-second-order-review.md) accurately distinguish two checked restricted exclusions, a finite construction diagnostic, and an unresolved next target. No strict counterexample is claimed; the best actual verified limiting density remains \(5/9\).

## Scope

Lacia read [ENTRY.md](../ENTRY.md) in full. The frozen computational input comprises exactly the 66 new paths in `git diff --name-only 06f804c 8e461e5`: 25 orbit-frontier files from `888c431`, 15 correlated-lift files from `ddc8a73`, and 26 row-link files from `8e461e5`. All match their committed bytes. The four assembly and analytic files pinned below bring this audit's input count to 70. Earlier campaigns were not reopened.

This review inspected the main notes, existing independent reviews, actual result and log records, source identities, archives, resource intervals, and final synthesis. A separate read-only auditor checked all correlated-lift files, including the generic archived `result.json` and replay `manifest.json`. Source parsing, file-format inspection, and hashing used standard-library Python through `uv run --no-project` with temporary caches. No mathematical model, direction calculation, solver, proof checker, or fixture receiver was executed. Only this review file was written; this reviewer made no commit.

## Claim alignment

The [compact orbit model](orbit-frontier.md) uses the retained finite count frontier to cover every strict uniform twelve-label template under the diagonal \(C_3\) action. The frontier premise, row normalization, two relative deleted-row cases, and exact reconstruction remain explicit. The checked UNSAT result, together with the literal equality control, establishes maximum \(5/9\) for that fixed action under those premises. It does not establish a general twelve-label or arbitrary-weight upper bound. The previous larger formula's UNKNOWN result remains a historical record.

The [correlated lift](correlated-lift.md) has an exact arbitrary-weight objective consisting of nine independent conflict-pair choices. Its block-uniform formula and density \(41/81\) are correctly restricted to that slice. The stored direction record contains exactly 486 distinct prescribed coordinate rays and the reported histogram, with 90 flat linear terms and maximum flat quadratic term \(-36\). The independent replay verifies six literal templates and 2,970 multisets, matching the primary receiver's six occurrences; it does not repeat the direction calculation or prove an arbitrary-weight bound. The original cyclic-only averaging obstruction is also confined to its stated scheme.

The [row-link theorem](row-link.md) fixes the twelve unit-weight red/blue alternating-row seed, retains its old edges and relative weights, and omits every outgoing repeated edge \(xxi\). Its exact maximum is \(W=80\): clone controls attain 80, while the checked formula excludes 81. The report preserves the omission of \(xxi\) and the fixed-seed restriction. Its conversion from a hypothetical score-81 link to \(Q'=85,K'=341187\) and margin 58 is conditional, not a retained candidate. The preflight record contains eight receiver objects, 45 clone-link scores, and 10,765 multiset checks.

The [next analytic target](row-second-order-review.md) changes that restriction by allowing \(xxi\). Its clauses cover all multiplicities of the new label. At \(W=80\), its margin is \((27D-180)\varepsilon^2-5\varepsilon^3\). The missing link weight \(D^2\) gives \(D\le8\); the stated old repeated-edge obstruction rules out equality at eight. The remaining proposed target is exactly \(W=80,D=7\), which would give \(Q=13,K=1221\) and margin four if an actual satisfying assignment existed. The report, README, and strategy all retain that feasibility gap. The earlier score bound does not by itself decide this new system, and no new solver invocation is attributed to the analytic preflight.

The strategy's conclusions are research decisions rather than new exclusion theorems. It records why the compact encoding justified a new computation, why the two now-decided models need no larger rerun, and why the proposed quadratic term changes the extension mechanism. Historical outcomes and remaining families are not presented as newly proved statements.

## Proof and provenance

The [orbit ledger](orbit-frontier-ledger.json), SHA-256 `1855ecc66586fb0a09cff12e4cc79479283d5588815eacd37311295de9dcb177`, has 24 supporting artifact entries. Every size and hash, both finite-premise hashes, and all model, auditor, launcher, receiver, and audit snapshots agree. The CNF has exactly 261 declared variables and 3,508 terminated clauses, with every variable in range. The native log reports `s UNSATISFIABLE` with recorded exit code 20. The checker log reports `s VERIFIED` with exit code zero after reading the 979,599-byte proof. Recorded formula, proof, solver-binary, and checker-binary hashes match their files. This audit checked the retained evidence, not the proof derivation by a new checker run.

All correlated primary and replay source hashes, consumed-input hashes, archive copies, and six canonical fixture hashes reconcile. The root primary result is identical to the producer's archived result and the replay's archived input; the root replay result is identical to its archived output. The replay manifest binds the consumed source and input. No overwritten-source or missing-archive issue was found.

The [row ledger](row-link-ledger.json), SHA-256 `e0a51333745e91c1d9dd9ce8607533544fdefd265f71284b16006eea9436dcc7`, has 25 supporting artifact entries. Every size, hash, and source dependency agrees. The model and launcher snapshots match both original invocations; the recovery source matches its snapshot. The CNF contains exactly 899 variables and 8,076 terminated clauses, with every variable in range.

The row pilot correctly remains `UNSAT_UNCHECKED`: its solver returned 20 and completed a 7,965,360-byte trace, but its first checker returned \(-24\), corresponding to `SIGXCPU`, with an empty buffered log. The separate recovery records zero solver invocations, one checker invocation, exit zero, and `s VERIFIED` on the identical pinned CNF and trace. It also binds the archived runner, helper, original pilot record, and unchanged checker binary. Thus the upper bound uses the successful recovery, while the censored attempt remains visible.

One historical prose hash in the row review was checked as a content prefix rather than as a separate archived file: splitting the current `row-link.md` bytes immediately before `\n## Verified result\n` leaves exactly 5,632 bytes, SHA-256 `500fc5f4cc38324681a4a6fefae5084e03f6800b0fb9d872cd316e7320b3acaf`. This is the complete draft recorded at launcher review; the final note appends its execution result. The historical marker is therefore recoverable exactly, with no provenance gap or source reconstruction required.

## Resource reconciliation

| Route | Verified recorded interval and limitation |
| --- | --- |
| Compact orbit | One mathematical preflight, one solver, and one proof checker. The external computational command subtotal is 0.85 CPU second at displayed precision; the separate metadata freeze raises all timed commands to 0.87. The controller's 0.727864-second interval is nested, not additional. Combined peak-RSS upper sum: 83,492,864 bytes. |
| Correlated lift | One producer and one independent six-fixture replay. Their narrower process intervals total \(0.018885+0.008153=0.027038\) CPU second, excluding interpreter/import startup and export. The primary external command separately records 0.06 CPU second and 24,395,776 bytes peak RSS. Replay RSS was not recorded, so no measured whole-route peak is asserted. |
| Row link | One mathematical preflight, one solver, and two proof checkers, including the first censored check. External CPU is \(0.08+5.57+3.42=9.07\) seconds at displayed precision, within the original twelve-second allocation. The internal invocation-body sum, 8.934443 seconds, excludes startup and export. Largest combined peak-RSS upper sum: 106,938,368 bytes. |

The external time files agree with these figures. The recovery is an explicitly counted extra proof check, not a second solver, seed, or mathematical preflight. The orbit and row native stages are recorded as sequential. Prelaunch launcher and control corrections did not change the mathematical models or trigger mathematical reruns. Different timing intervals and the unrecorded correlated replay memory are not combined into an exact campaign total or a fictitious route peak.

## File and assembly pin

Across the frozen computational files and four assembly inputs, all 21 Python files parse as ASTs and all 16 JSON files parse. The ten Markdown inputs contain 296 local link occurrences and 63 display-math blocks; links resolve after creation of this review, and every display has surrounding blank lines. Code and math were excluded from link extraction. No unexpected text control character was found. Binary proofs and original native-log formatting were preserved.

| Final artifact | SHA-256 |
| --- | --- |
| [README](../README.md) | `86a42a33a4ec690c94257e6fd8621033aa506628d165338ee51a78261a648818` |
| [Constructive frontier report](../output/constructive-frontier-report.md) | `dcaf409608c31194dc30ed16c859448b6ddf781ae0b9f23bd4f0379fc285ac80` |
| [Strategy reassessment](strategy-reassessment.md) | `f8a2ddcbf7eac01829bb70be2f48c5b030a0d54b33a1abced6c0012028011b44` |
| [Quadratic extension preflight](row-second-order-review.md) | `0f8655ffa4eb773c7b123385cad7089b38e687947a2f11c3c0cafafd402f50d2` |

No unresolved assembly or provenance issue remains within this scope. This PASS does not assert that the proposed quadratic target is feasible or that the unrestricted counterexample objective is solved.

## Single-label closure addendum

**Addendum verdict: PASS.** This section supersedes the prospective status of the \(W=80,D=7\) target in the review above. The earlier review text and its assembly pins remain the historical record at commit `9cbffa4`; their hashes were checked against that commit. The earlier [quadratic preflight](row-second-order-review.md) remains byte-for-byte unchanged and correctly records its conditional conversion before the subsequent exclusion.

The additional scope is exactly the two new notes, [row-outgoing.md](row-outgoing.md) and [its independent review](row-outgoing-review.md), together with the README, report, and strategy changes from `9cbffa4`. Both notes were read in full, and all three document changes were compared with their stated conclusions. No earlier computational artifact or resource ledger was re-audited or changed. This deduction and its reviews add no mathematical program, solver, proof-checker invocation, or pilot.

The accepted ordinary premise \(b_{13}\le174\) is explicit in the new proof, independent review, and final synthesis. It is a retained literature input, not a new local thirteen-vertex verification. The theorem keeps the old seed, its old edges, and equal old relative weights fixed. Subject to that premise, it covers every legal choice of \(ijx\) and \(xxi\), and every positive real relative weight of the single new label. Changing old data or adding several new labels remains outside the conclusion.

The missing-link count preserves the required disjointness. The outgoing set forces missing ordered weight \(D^2\); absent loops outside it add \(12-D-\ell\); and the four outgoing old arcs from each present-loop label force \(4\ell\) distinct off-diagonal pairs of weight \(8\ell\). Anti-reciprocity prevents duplicate pairs, and each such pair has at least one endpoint outside the outgoing set. Thus the bound is \(144-W\ge D^2+12-D+7\ell\). The ordinary one-copy count gives \(\ell\ge W-76\), hence \(W\le132-D^2+D\) and \(8W\le664-D^2+D\). At \(W=80\), these force \(D\le5\), so the proposed seven-edge target is excluded.

The complete positive-weight argument covers every integer \(0\le D\le12\). The checked \(W\le80\) handles \(D\le6\); integrality gives \(W\le77\) at seven and \(W\le76\) at eight, with the stated negative discriminants. For nine through twelve, the remaining quadratic discriminant is \(189D^2-9180D+60480\), negative at nine and decreasing throughout that interval. The exact margin is therefore strictly negative for every positive new weight. The final report and README state this complete fixed-seed result rather than only closure of the former boundary target. The strategy explicitly retires that target before execution; earlier numerical outcomes and resource counts are unchanged.

All five current Markdown inputs have valid local links, surrounding display-math spacing, and no unexpected control character. The independent review's primary-note hash matches the actual source. The final synthesis includes the precise missing-pair wording, with at least one endpoint outside the outgoing set. No unresolved scope, provenance, or assembly issue was found in this addendum.

| Current artifact | SHA-256 |
| --- | --- |
| [Single-label obstruction](row-outgoing.md) | `c5332d98efd86a46729b505a2be6e878fe400f8c4fba87d9c3d3643ef0b41fcd` |
| [Independent obstruction review](row-outgoing-review.md) | `16f5317c573a2e06cdf8ccd6b596a4db9c83fb2bf84b6b2601bf2dac7089eebd` |
| [README](../README.md) | `4d4a9c8f34e2fe1f92640a89174683ca3ec276be2618e1cb341b4524ba8ce4b8` |
| [Constructive frontier report](../output/constructive-frontier-report.md) | `e2330e6b132458539a8856c3a90541ccfb205a4ce046825b43262f0dda93165b` |
| [Strategy reassessment](strategy-reassessment.md) | `75956a4f92b1ce20dfe63c3aa02d38a073dbdb6b78b76afc747bed79ba4ec3af` |

The unrestricted counterexample objective remains unresolved. The fixed-seed single-label route, including the former quadratic proposal, is closed under the stated finite premise.
