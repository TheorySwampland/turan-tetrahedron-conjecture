# Row cofactor report review

**Assembly audit PASS.** Lacia read the [report](../output/row-cofactor-report.md), [model and run note](row-cofactor.md), [execution review](row-cofactor-execution-review.md), and [ledger](row-cofactor-ledger.json), together with the current README changes and final strategy section. This audit used read-only file, JSON, timing, hash, and link checks. It did not import a mathematical model, generate a formula, repeat a preflight, execute a receiver, or run a solver or proof checker.

All 23 ledger artifact hashes and sizes match the current files. All six archived model, circuit, and launcher files match their frozen sources; the three sources also match commit `c868adc`. Dependency and analytic-premise hashes, preflight-to-pilot record identities, the native binary identity, and CNF/trace/log identities match. The retained evidence is committed at `fe9e30f`.

The report correctly distinguishes complete encoding from unresolved feasibility. Its target retains the fixed twelve-label RBRB old edges, equal cell weights within each row, arbitrary positive old row masses, one old-pair link, and omitted outgoing repeated edges \(xxi\). The lower-score cutoff uses the preceding checked unit maximum and weighted score-80 closure; no external ordinary finite-count frontier is added. The positive SAT decoder path has static review only because no satisfying assignment was obtained. The downward-cone alternative is an unimplemented, analytically reviewed proposal with explicit certification and frontier-size obstacles.

The retained preflight reports the specified arithmetic controls, nine matrix controls, forty-five support-mapping controls, and one non-improving literal receiver with 1,820 multiset checks. Its dimensions agree with the pilot and CNF header: 12,478 variables and 42,117 clauses. The native return code is minus 25, the incomplete trace is exactly 20,000,000 bytes, and status remains UNKNOWN. There was one preflight, one solver, zero proof checkers, and no retry. Formula generation occurred in each prescribed stage. No complete proof exists for checker-only recovery.

Complete-command CPU is \(0.56+12.52=13.08\) seconds, within the thirty-second allocation. The overlapping body total is 12.994017 seconds and is not added. The maximum combined peak-RSS upper bound is 80,166,912 bytes, within 200,000,000 bytes. Seven scoped Markdown files passed checks for 300 local links, display-math blank lines, and control characters. No scoped issue remains; no counterexample or new exclusion is claimed, and the ordinary density objective remains open.

| Frozen assembly or evidence file | SHA-256 |
| --- | --- |
| [Report](../output/row-cofactor-report.md) | `55b03c5a03d7bac7825c6abc2849b6d0b2bce182c6cc3ca989f3428f474c2a14` |
| [README](../README.md) | `92ced266a637868fe708968a6b50e335ef89a68af174165f1d5132889c235d31` |
| [Strategy](strategy-reassessment.md) | `cd37849b689ed610b8fb57a0cfd075e4930c1b71d49795c78c52eb1f8e349298` |
| [Model and run note](row-cofactor.md) | `f82560edbf59c79517fa81835b6898f6c35f97d4d65f1342b38874b555296ba5` |
| [Ledger](row-cofactor-ledger.json) | `7354fa88534c1692c04d699414fcc92bdd177af6f022b67d32a5dd6340e63365` |
| [Execution review](row-cofactor-execution-review.md) | `f35f4b72eafd7e805ed1f3f8261310c4327b8a73daf7edee99bfc415329377e0` |
