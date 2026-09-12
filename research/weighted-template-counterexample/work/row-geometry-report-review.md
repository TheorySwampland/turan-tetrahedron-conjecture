# Row geometry assembly review

Status: **PASS**. Lacia independently reviewed the final [report](../output/row-geometry-report.md), [catalog](../README.md), [strategy](strategy-reassessment.md), [experiment note](row-geometry.md), retained execution records, and [star theorem and review](row-star-frontier-review.md). This audit read records and checked metadata; it performed no mathematical replay, model import, solver call, or receiver execution. Source, analytic, and evidence commits are `9fa80af`, `100d589`, and `47c34c9`.

The scope is the fixed RBRB seed with positive row masses equal within each row, one old-pair link, and no outgoing repeated `xxi`. The unchanged unit cutoff is W ≤ 79; score 80 was previously closed. The ordinary strict-density counterexample remains unresolved. The extension from the encoded fixed 012 star to all 12 stars, and the global improvement-necessary diagonal bound 16, are proved but unencoded. Bounds 11 and 15 are correctly conditional on a negative three-row support and a minimal negative four-row support, respectively. Encoding 16 requires updating the completion guard.

The records support 128 cached cone theorems plus 128 new independently checked safe profiles. The pilot made 128 SAT calls, accepted 390 pair additions, and increased 123 scores, with total score gain 694. Its last cut followed its last SAT call: the final 4,331-clause CNF remains unsolved. Cached premises were checked by provenance and literal mapping without replaying their support arithmetic. No positive decoder, receiver, terminal proof, retry, or resource censor is claimed. The comparison with the earlier pilot does not establish an isolated or global runtime improvement.

Complete-command CPU is 0.23 + 3.88 = 4.11 seconds within the allocation of 40; the overlapping body total is 4.009866 seconds. The conservative complete-command RSS upper bound is 77,709,312 bytes, distinguished from the recorded body upper bound of 77,561,856 bytes. Counts and the exact `native_solver_closed` field agree with the [execution review](row-geometry-execution-review.md).

Metadata checks passed all 34 ledger artifact hashes and sizes, 51 source/dependency pins, ten retained source archives, both run-to-manifest links, five artifact JSON parses, and 128 complete JSONL records. Local links, display-math spacing, and control characters passed across eight assembly/proof/review Markdown files, with this review's link resolved on creation. The inherited extra blank line at EOF in two byte-identical worker archives remains preserved; it does not affect the source identity. All scoped wording corrections are reflected in the final files.

The following SHA-256 pins approve this assembly; earlier review pins remain historical at their recorded versions.

| File | SHA-256 |
| --- | --- |
| [Report](../output/row-geometry-report.md) | `1a6bcaabb12af94b0cc86c20008d8b06b75a1cb77e27c649d02e1de2a2679da2` |
| [README](../README.md) | `c4287e422bac99cf664c1fcb613ba39a2b2ca06091fd00a344d16a3f258e579c` |
| [Strategy](strategy-reassessment.md) | `0f05cf00a25652d25052f1c008046b9d813d2c65b9eb117f859c694dec696751` |
| [Experiment note](row-geometry.md) | `c457124536e117581395c5090b00a9b53f3468684db96dd9954a9ce2ecbec79a` |
| [Ledger](row-geometry-ledger.json) | `1a60d417ae66152ab65215833f2bff12f93fb8f2a10c5cb3659d6756a358f8a0` |
| [Execution review](row-geometry-execution-review.md) | `cad8c0dff5ddb794fa810793f7b488e7897579e1387c6dc1aba205cf3d6a651d` |
