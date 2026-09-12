# Row geometry source review

**PASS — static source review only.** Lacia read all five new programs, the [source manifest](row-geometry-source.json), and the pre-execution [allocation note](row-geometry.md), and compared the worker and controller with their frozen predecessors. The model and prescribed control oracles also received independent source reviews. No mathematical import, formula generation, preflight, completion, support check, receiver, solver, or proof checker was executed for this review. Syntax-only parsing passes for all five programs, and all 51 manifest source/dependency hashes match. No source blocker remains at the pins below.

## Geometry and completion

The 66 pair clauses encode all minimal violations of the three proved joint-pair bounds, including splits with one diagonal threshold zero. Negating the stored signed threshold literal is correct; a zero threshold contributes no literal. The final clause forbids the six monotone premises for the fixed 012 star. Retained ordered pair bounds force its first five premises to equality, so the reviewed fixed-star theorem applies. The model adds precisely 67 clauses, retaining the old 4,008-clause prefix, 1,188 variables, and 74 threshold meanings.

Every new clause follows from original legality. Consequently, on actual primaries, passing the frozen direct completion guards implies the new clauses, while failing those guards already falsifies the old base. This preserves the helper's initial/final equivalence audit and its accepted additions. The geometry wrapper independently recounts the final matrix and checks its new predicates and signed clause truth without adding canonical circuit evaluations or changing the completion record. Unit score at most 79 remains enforced. The separately proved universal-star and diagonal-sum-16 refinements are not encoded here.

## Prescribed control and cached premise

The preflight generates one new formula and checks the retained prefix and independently specified suffix. For each of 66 pair clauses, three synthetic controls isolate its minimal violation, lower its cross threshold, or lower one positive diagonal threshold: 198 controls. Seven star controls isolate its forbidden conjunction and each individual premise boundary. The same 205 controls check the direct structural predicate. They assign the previously validated threshold meanings and make no legal-link claim.

Seven actual compatibility calls use five retained maximal finals and two historical raw links. The finals must remain unchanged; the raw links must reproduce their entire recorded completions. Their designated historical prefixes are preserved. Independent endpoint canonical checks, direct recounts, addition provenance, and cached certificate identity checks validate these controls without rerunning old support arithmetic or omitted-bit maximality checks.

The history loader reuses 128 previously verified cone theorems through immutable source, run, state, stream, ledger, and review identities. It checks the exact old base/replay text and every current threshold mapping. It does not infer fresh arithmetic certification from a status string. The preflight checks those mappings and replay assembly without invoking the old checker.

## Worker and controller

The worker retains a 4,075-clause structural base and a separate 4,203-clause initial CNF containing the cached cones. New counters start at zero. Native assignment checks, greedy completion, final canonical checks, and positive conversion all receive cached plus newly certified cuts. Each new cut is independently certified, checked to remove both raw and final anchors, and durably logged before insertion. Positive conversion uses the completed assignment.

The controller independently reconstructs the initial CNF and cached provenance, validates both endpoints and completion provenance, and rechecks every new certificate. It includes cached cuts in replay export, candidate reconstruction, and the final proof path. Its new-profile and new-cut counters remain separate from the 128 cached premises. A full 128-profile cap would leave 4,331 replay clauses without a final solve; that count is prospective, not an executed result.

The inherited exclusive outputs, source archives, cleanup, artifact hashing, resource boundaries, and proof admission gates remain consistent with the forty-CPU-second, 200,000,000-byte allocation. Incremental UNSAT alone is provisional; a verified exclusion requires exact replay equality, the bounded native proof, and successful independent proof checking. Candidate acceptance still requires the exact receiver. No automatic retry is introduced.

## Frozen source

| File | SHA-256 |
| --- | --- |
| [Model](row-geometry-model.py) | `1d7ad19fe17ec0bb27bd2c12205d4625a7bdfc0cb99bcb725a6941c0b1bf9a60` |
| [History loader](row-geometry-history.py) | `8e00c42a9bc6a1286a43ee98406526b2f1f83cb4122913e1ebaa5ca2877ef0eb` |
| [Delta preflight](row-geometry-preflight.py) | `c5b96246aa3bef140392953f03c807f03d85a56fb9bb3e14edec79184046b6cb` |
| [Worker](row-geometry-worker.py) | `fd18dd3ce6336908e838808a588a0c6fff771ff105e7921ff8f8f3ee6f5daae9` |
| [Controller](row-geometry-run.py) | `a0f7001bfd304180a34332cb7c92dc0d6215ac27ce5681a1cedac29e2d76a17f` |
| [Manifest](row-geometry-source.json) | `99dcee6e1f026d169ec1a53aa41a1a2adc4354c26277be56206f2fb36bcf326f` |

The allocation note will retain subsequent outcomes separately. This source approval establishes no new feasibility or density result. The fixed-seed weighted-link target and the ordinary counterexample objective remain open at this source freeze.
