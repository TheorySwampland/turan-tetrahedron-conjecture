# Partial-saturation anchor execution review

## Decision and scope

**PASS.** The retained prescribed preflight is PASS and the sole pilot is **UNSAT_VERIFIED**, with a complete, independently checked proof for the union of 48 exact placements: twelve A0, twelve A1, and twenty-four B. There is no remaining execution, provenance, or resource-accounting issue in the scoped records.

Lacia read the full [ENTRY.md](../ENTRY.md), the three source programs, [static source review](row-partial-anchor-source-review.md), [allocation and outcome](row-partial-anchor-experiment.md), retained JSON records, command logs, timers, and native logs. This review used only source reading and metadata inspection, including byte hashes, stored-record comparisons, CNF syntax and saved-prefix comparison. It did not import a mathematical model, generate a formula, recompute the formal arithmetic, enumerate candidate links, invoke a solver or receiver, or replay a proof. A separate reviewer independently checked the actual terminal-status and resource records and returned PASS without execution or edits.

The exclusion concerns these exact row-count matrices in the fixed physical RBRB seed and original new-label link model, with outgoing repeated-new-label edges omitted. It does not exclude arbitrary links with the same diagonal types, all partial-saturation patterns, or the complete four-row weighted target. The separate hand classification of seven all-six diagonal types and eighty-eight placements was not encoded or executed by this attempt. No actual template of density above `5/9` was obtained; the counterexample objective remains open.

## Provenance and retained control

Source commit `a8bf093` contains the three programs, manifest, complete static PASS, and pre-execution allocation. The programs, manifest, and static review remain byte-identical to that commit. The allocation's launch specification is unchanged; its historical SHA-256 is `05f916365f054ec89d958262108484a95b3cd0c38fa23c03b9227681d5027147`, and only the outcome section was updated.

All **142 manifest source/dependency hashes** and the three Python/CaDiCaL/DRAT-trim binary hashes match current bytes and the retained runtime records. All **eight archives** match their originals: six program copies and two manifest copies. All thirteen controller-retained output size/hash records match. Together with two run records, two command logs, and two external timers, these give exactly **nineteen runtime artifacts**. No candidate or failure artifact is present.

The preflight result, launcher record, pilot admission hash, source archives, and manifest form a consistent chain. The actual retained frontier preflight PASS and saved frontier base are the historical prerequisites; earlier anchor architecture is not substituted for a passing prerequisite. The saved CNF has header `p cnf 1236 5070`, exactly 5070 terminated clauses, and allocated variable range through 1236. Its first 4121 clauses are byte-equivalent as lines to the pinned frontier base. The remaining 949 clauses comprise one 48-selector disjunction and 948 guarded count bounds, consistent with the reviewed source and recorded dimensions.

The actual control report contains 48 positive suffix controls, 48 all-false controls, 2256 wrong-selector controls, 948 one-count shifts, and 48 formal arithmetic records. All stored profile indices, tags, permutations, matrices, masses, and prescribed constants agree between preflight and pilot. The shift records cover their 948 recorded clause indices once each, with nineteen per A0 profile and twenty per A1 or B profile. The 24 A0/A1 diagonal adjacencies are retained within those controls, twelve in each direction. The old legal profile comparison is explicitly metadata-only. These synthetic suffix controls and formal arithmetic records are not legal primary assignments or runtime tests of the positive SAT decoder.

## Native result and invocation

The solver log reports CaDiCaL 3.0.1, requested and displayed seed **6091301**, the expected CNF header, closure of the 453049-byte binary DRAT trace, `s UNSATISFIABLE`, and exit 20. The run record reports exit 20 with no censor or exception and `trace_complete=true`.

The one checker reads the same CNF and proof paths, reports 1236 variables, 5070 clauses and 453049 proof bytes, and returns the exact line `s VERIFIED`. Its recorded exit is zero, without censor or exception. Current CNF and proof hashes match both the pre-check input pins and final retained-output pins. Both final resource guards are true, with no finalization error.

The records support one prescribed preflight controller command and one pilot controller command, **two formula generations**, **one solver**, and **one proof checker**. Decoder, literal receiver, old preflight replay, and historical certificate replay counts are zero. No setup, failed mathematical invocation, retry, or source revision occurred during this attempt. The positive SAT reception path remains statically reviewed and unexecuted. Raw native formatting, including solver comment-line trailing spaces and checker carriage returns, is preserved unchanged.

## Resource account

| Stage | Complete command CPU | Stage body CPU | Complete command wall |
| --- | ---: | ---: | ---: |
| Preflight | 0.76 | 0.711720 | 0.92 |
| Pilot, including solver and checker | 0.27 | 0.227953 | 0.28 |
| Total | **1.03** | **0.939673** | **1.20** |

Complete CPU totals use the external timers' displayed user and system values: `(0.72+0.04)+(0.23+0.04)=1.03`, within the separately allocated sixteen seconds. Body and native intervals overlap those complete measurements and are not added again. Pilot body CPU is `0.040223+0.187730=0.227953`, including reaped children. The preflight control-only sample, 0.680260, is a narrower overlapping interval.

The maximum retained mathematical-process RSS bound is **136249344 bytes**, computed as controller peak `31227904` plus twice the maximum reaped-child peak `52510720`, below 200000000. It conservatively covers the controller, one native child, and one synchronous `ps` monitor. This sum of peaks is not a simultaneous whole-launcher measurement; outer shell/time/uv processes are outside its stated scope. Preflight's corresponding bound is 34390016 bytes.

Body CPU excludes initial interpreter/import work and final JSON export/teardown, which the external command timers cover. The final memory and resource samples precede final JSON export. All retained outputs are below the 20000000-byte file cap. The preserved uv notice about `--no-sync` alongside `--no-project` is informational and does not indicate dependency setup or execution failure. Review, metadata, and Git work are outside the mathematical command intervals and are not claimed to cost zero.

## Final pin

| Artifact | SHA-256 |
| --- | --- |
| [Final allocation](row-partial-anchor-experiment.md) | 184ed83097770311859f5fd5c3cece7c8078992dc5dcadd2ea25ccdd2aed240b |
| [Source manifest](row-partial-anchor-source.json) | af42f1aa5deba8dd94a511fc8a5c3c5b838864465a6a4c5ca497e8dd4f3ba4ee |
| [Static source review](row-partial-anchor-source-review.md) | a30cf70d80748e69b3f4f27dc6f85d7e57ea46f6cef68fd7976b80f03d21de4f |
| [Preflight result](row-partial-anchor-preflight-result.json) | 0a7cb545d4783e36516c87f98a92f7f83f37e1e06ef08b720f06d27bce7c4304 |
| [Preflight run](row-partial-anchor-preflight-run.json) | 4efae5e4463c1caa98b6716073a931eb8cc226c9eb3ef2ec6878abe27bab9907 |
| [Pilot run](row-partial-anchor-pilot-run.json) | 751b8892d30994b86f0a174cc7c4623acc4bd14c81ca9d7c8e73bd8b6a2c49d9 |
| [CNF](row-partial-anchor-pilot.cnf) | 1ee7033e680ff5d161ce96e83e75d203da299aa4d4808f0e6a3708bf35bac8f9 |
| [Complete proof](row-partial-anchor-pilot.drat) | 104a5fd715b3c233f1edfd1598d6d0ab201c8d22c48cf790c2ed7bf661ad87d0 |
| [Solver log](row-partial-anchor-pilot.log) | c98a0b88231f7b5322e26ce0a0cc995ebd335473330d311d31d046a57b6ec33f |
| [Checker log](row-partial-anchor-pilot-check.log) | 6695d7ed82677f06e5a786d0217850f26f1ef13e656fef38512fad36c46389b0 |
| [Preflight timer](row-partial-anchor-preflight.time) | 924a1cd26683ee8cda788f03e5c2fc344c7894f1c9eb707900eaed109e220ea3 |
| [Pilot timer](row-partial-anchor-pilot.time) | 0166fe8b94d027ba90f6eeca01df4816ad1851ec8b29ed9ebc8ce56e96d2bacd |
