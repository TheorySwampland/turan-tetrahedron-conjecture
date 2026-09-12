# Row frontier assembly review

Status: **PASS**. Lacia independently read the final [report](../output/row-frontier-report.md), [README](../README.md), [strategy](strategy-reassessment.md), [experiment note](row-frontier.md), three analytic proof/review pairs, and [execution review](row-frontier-execution-review.md), and compared their claims with retained records. Source commit `7b3f8f8` and evidence commit `0cc12bb` remain distinct from analytic commits `3824937`, `e09f92f`, and `a6286c6`. This audit performed only source/record reading and metadata checks, with no model import, mathematical replay, completion, certificate verification, solver, or receiver execution.

The fixed RBRB scope is preserved: positive masses equal within each row, fixed old edges, one old-pair link, omitted outgoing `xxi`, and unit score at most 79 after the closed score-80 boundary. The encoded global diagonal bound is fifteen; selected-support bounds remain conditional. The separate `(3,4,4,4)` exclusion explicitly uses the retained unit maximum 80 and parity, and is not added to the frozen model. Its selected four-row bound fourteen and the two remaining sum-fifteen multisets are necessary reductions, not candidates. The fifth-row diagonal exclusion and bound 21 explicitly concern the fifteen-label RBRBR seed, separately from the broader homogeneous-seed legality/equality identity. Lower strata and the ordinary strict-density counterexample remain unresolved.

The sole preflight passed, including one new independently checked final. The sole pilot stopped cleanly at 384 new SAT profiles after its final cut. Its 384 new verified cones supplement 256 cached premises; the 4,761-clause replay received no subsequent solve. The reported 1,459 additions, 368 score increases, gain 2,699, 385 producer calls and 769 independent certificate calls agree with retained records. Six history-loader invocations are correctly split into three outer and three inherited calls, with no cached support arithmetic. No terminal proof, positive candidate, decoder, receiver, setup or retry is claimed. Distinct cones do not establish irredundancy, exhaustion or a complete-search runtime improvement.

Complete-command CPU is 0.24 + 11.40 = 11.64 seconds within forty. The corrected conservative bound for the mathematical controller, worker and one concurrent monitor is 125,435,904 bytes within 200,000,000. The 86,425,600-byte controller/one-child subtotal and exported 86,327,296-byte body figure retain their narrower scopes. These peak sums do not measure simultaneous aggregate usage or every outer launcher. The overlapping body CPU total, 11.551147 seconds, is not added again. All scoped seed-wording and monitor-accounting corrections are reflected in the final files.

Metadata checks passed all 38 ledger artifact hashes, 72 source/dependency pins, ten source archives and both manifest links, five artifact JSON parses, and 384 complete JSONL records. Twelve scoped Markdown files passed control-character, display-math-spacing and local-link checks: 388 links, with this review's pending link resolved on creation. The following pins approve this assembly; earlier frozen review pins remain historical.

| File | SHA-256 |
| --- | --- |
| [Report](../output/row-frontier-report.md) | `c7cdf362cc0f13b0162cc4ad6d956676717e55509e8060a624886da6652b667e` |
| [README](../README.md) | `d373915caf85df63dbe4d4d168b949084613aeb2b7d63f73640e5498b09b63d2` |
| [Strategy](strategy-reassessment.md) | `e6da0083c9f4569db41fc06f758181abc04b9748c19444585af54b820a16135a` |
| [Experiment note](row-frontier.md) | `baee2aaeca6ba5b208696d8fc509ff7a57cd9b7778445cbb1d2f78f0d7d165df` |
| [Ledger](row-frontier-ledger.json) | `ed555c0051a0d6acc271ffc8fa14256598901a4a96293fcb8837250d16635424` |
| [Execution review](row-frontier-execution-review.md) | `7786c22230b8f5ff62da38d6d81f3ac0c1eede38dbdc389947df24904e22e0e0` |
