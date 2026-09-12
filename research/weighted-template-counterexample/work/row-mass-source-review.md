# Row mass source review

## Verdict and scope

**Static source PASS.** Lacia read the complete [model](row-mass-model.py) and [launcher](row-mass-run.py), checked their frozen helper interfaces, and parsed both new files as Python AST. No mathematical module was imported or executed, no assignment was enumerated, and no native solver or proof checker was run. The prescribed preflight and pilot have no execution outcome asserted by this review. The [analytic preflight](row-mass-preflight.md) remains unchanged.

The source models exactly the old twelve-label red/blue/red/blue seed's complete single-link legality, \(W(\mathbf1)\ge80\), and at least one row coefficient \(h_r\ge21\). It adds no ordinary finite-count cut or unproved row symmetry. The retained checked link maximum supplies \(W(\mathbf1)=80\) for the analytic interpretation and decoder. A verified UNSAT result would exclude this first-derivative target; it would not settle every weighted deformation or every lower-score link.

## Encoding and reception

The primary variables retain the original 78 unordered old pairs. `row_matrix` counts a selected loop once, a within-row nonloop pair twice on the diagonal, and a cross-row pair once in each symmetric entry. `row_coefficients` gives precisely the corresponding row-sum coefficients. Each row's coefficients sum to 36, and their four-way sum is the original unit link-score coefficient list.

`formula` starts from the frozen original formula at threshold 80. It then reserves four fresh selectors, adds their positive disjunction, and guards one row threshold by each selector. At least one selector must be true; requiring exactly one is unnecessary for the existential disjunction. No arbitrary permutation of the differently positioned rows is assumed.

For each row, the helper encodes missing weight at most \(36-21=15\), which is equivalent to selected weight at least 21. Its zero-weight leaves are omitted from the totalizer tree while all 78 original IDs remain reserved. The adapter preserves these primary IDs and maps every auxiliary to a fresh ID after all four selectors and all previously added auxiliaries. Every clause, including the totalizer's final threshold clause, receives the negative selector guard. Inactive branches impose no CNF restriction. The recorded merges serve canonical preflight assignments and do not add unguarded constraints to the formula.

The SAT path requires exactly one signed truth value for every declared variable, then checks every emitted clause. It extracts all 78 primary values only after that full check. The decoder independently checks the retained legality clauses, derives the row matrix and unit score, and selects an actual row whose coefficient is at least 21. It constructs old row masses five and four, verifies the exact weighted link gap, scales old weights by ten, and passes the explicit template to the literal receiver. The receiver must confirm legality, \(Q=511\), the exact numerator identity, and margin at least 445 before the status becomes `EXACT_STRICT_CANDIDATE`. No floating-point optimization or partial SAT assignment is accepted.

## Prescribed preflight

The source specifies the following distinct checks; these counts are derived by reading its loops, not by running them.

| Check | Planned count and interpretation |
| --- | --- |
| Clone row matrix | Four clones, one old vertex in each row, each required to have matrix \(5J\) and score 80 |
| Clone selector threshold | 32 full-formula checks: four clones, four active row choices, and strict 21 versus relaxed 20 |
| Synthetic guard threshold | 24 local checks: four row coefficient lists, scores 20/21/22, and inactive/active guard |
| Weighted literal receiver | One actual thirteen-label clone extension, covering 1,820 four-label multisets |

The synthetic controls are isolated cardinality assignments; their legality as templates is neither tested nor claimed. They exercise zero coefficients and the threshold boundary. The clone checks compare the direct matrix row sum with the coefficient sum and verify the original link constraint inside the full formula.

The weighted received clone fixture has link score 1445, \(Q=511\), \(K=74128500\), and margin \(-7655\). These are the correct non-improving controls for the intended strict conversion. The preflight invokes no native solver or proof checker and does not call the old model's full preflight again.

## Launcher and resource

The launcher reserves its stage record and both source archives exclusively. It records the model, dependencies, analytic premise, and prior link ledger hashes. A pilot requires a PASS preflight with the same model hash and the same three mathematical dependency hashes. The native runner is separately pinned. Before a native call it records the CNF identity, primary pair map, target thresholds, selectors, and retained original-formula sizes, together with the relevant native binary hash.

The new route allocation is sixteen complete-command CPU seconds, one worker, and 200,000,000 bytes. The preflight producer has one-second soft and two-second hard CPU limits. The pilot producer has two-second soft and sixteen-second hard limits. Native calls are sequential: solver CPU limit seven seconds and checker CPU limit six seconds, with outer wall limits eight and seven seconds respectively. The frozen native limiter retains its 20,000,000-byte file-size limit and polls combined producer/native RSS. CaDiCaL's `-t 7` is separate from the process CPU limit. The requested seed is 6091206; its displayed native value remains to be checked if a run occurs.

Adding five seconds to the frozen runner's baseline changes its 9.5-second body watchdog to 14.5 seconds, including reaped monitor work and sampled live native CPU. A proof check is permitted only after a solver return of 20 and a measured body cost at most eight seconds. The lead's stated workflow must inspect complete external preflight time before the sole pilot, retaining the 1.5-second allowance for preflight and startup; the launcher does not itself enforce a cumulative external timer across commands. Actual complete-command timings must decide the eventual resource claim.

The frozen native runner kills and reaps a live child on caught exits. A solver outcome other than SAT or UNSAT remains UNKNOWN unless an exception records FAILED. UNSAT without a completed successful check remains `UNSAT_UNCHECKED`. Promotion to `UNSAT_VERIFIED` requires checker return zero and `s VERIFIED` in its retained log. The finalizer hashes and measures any trace even on a failed or censored run, and marks it complete only after solver return 20. It records producer and reaped-child CPU, wall time, and the sum of RSS maxima before final export. Those intervals overlap the complete external timing and must not be added to it. There is no automatic retry path.

No launch-blocking source issue was found. Execution readiness remains conditional on the prescribed preflight passing and the stated external resource check.

## Reviewed source pin

| File | SHA-256 |
| --- | --- |
| [Row mass model](row-mass-model.py) | `5c77794de7914c5166e3d619fafd216996cb2c12f893c255af24718b6e7ff86a` |
| [Row mass launcher](row-mass-run.py) | `8e7aef5783c07ad4cb64f27ba6caf99d48530943acb8e352aa84d85851ab36bd` |
| [Frozen analytic preflight](row-mass-preflight.md) | `05a049854d16997aa4c617f323132c936c42d82ea716c07d3690d60c151196e4` |
| [Original link model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Frozen totalizer and limiter](constructive-cayley.py) | `732e6bf0bd50854cced715d27d53d469a646d0d54335084f98f725affd62a03b` |
| [Literal template receiver](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| [Native monitor and cleanup](row-link-run.py) | `f478da284d2ee060045f8903b81479af51a0dd2cb8442e34587009dc52752ebe` |
| [Prior checked link ledger](row-link-ledger.json) | `e0a51333745e91c1d9dd9ce8607533544fdefd265f71284b16006eea9436dcc7` |
