# Row mass report review

## Verdict and scope

**PASS.** Lacia read the complete [row mass report](../output/row-mass-report.md), the changes to [README.md](../README.md) and [the strategy reassessment](strategy-reassessment.md) against `8698bb6`, and the final [artifact ledger](row-mass-ledger.json). The analytic batch is `8698bb6`; the computational batch is `cde9b5e`. This review checks the final assembly without revisiting unchanged historical documentation or modifying earlier reviews. No mathematical module import, assignment enumeration, model generation, solver call, or proof replay was performed.

The final theorem matches the frozen execution and mechanism reviews. Its boundary condition is the legal link's score \(W(\mathbf1)=80\) at unit old row masses. The old red/blue/red/blue edge relation remains fixed; each of its four row masses may be any positive value, shared equally by that row's three cells. One new label may have any positive weight, with every outgoing repeated edge \(xxi\) omitted. The resulting extension has density strictly below \(5/9\).

The checked gradient exclusion and direct row-pair/positive-semidefinite argument support that global row-mass conclusion. No external ordinary thirteen-vertex bound is needed for it. The report correctly identifies the finite bound's separate use in an optional refinement of the historical preflight, which was not added to the CNF and is unnecessary for the final matrix proof. More general old mass patterns, outgoing repeated additions, and changed old edges remain outside the theorem.

## Remaining construction criterion

The five principal-support cofactor conditions are correctly described as a proved representation of the remaining weighted link problem. They comprise the four three-row supports and the full four-row support, with nonzero determinant and a componentwise negative inverse row-sum vector. The reviewed proof handles singular possibilities through a minimum-support argument and supplies exact integer masses, including a positive fourth-row lift when needed.

After the boundary closure and retained unit score bound, the remaining link score is at most 79. The report, README, strategy, and ledger do not assert an implementation, satisfying link, or counterexample for this criterion. The illustrative score-78 matrix is explicitly an invalid aggregate profile rejected by a covering cut. The strict conversion values \(Q=511\), \(K\ge74129400\), and margin at least 445 remain conditional values for the excluded gradient target. The complete counterexample objective remains unresolved, with best actual verified limiting density \(5/9\).

## Evidence and resource

All thirty ledger artifact sizes and SHA-256 values match their files, including the unchanged execution review. Its four source-dependency hashes also match. The ledger's status, native counts, internal and external timing totals, and RSS maximum agree with the retained records.

The report preserves the complete 1,581-variable, 10,586-clause instance and 13,278,986-byte trace, the first checker's SIGXCPU termination and empty log, and the original pilot's `UNSAT_UNCHECKED` status. The separate recovery verified the same CNF and trace. There was one prescribed preflight, one solver call, and two checker calls. The controls are correctly separated into four clone matrices, 32 clone-selector checks, 24 synthetic guarded-row checks, and one actual receiver fixture with 1,820 multiset checks.

The external command totals are 0.15, 12.47, and 6.72 CPU seconds, summing to 19.34. This includes the censored check, exceeds the initial sixteen-second allowance, and is within the explicitly revised twenty-six-second allowance. The revision was made solely for checker-only verification before that recovery. The maximum combined producer/child RSS upper bound is 123,305,984 bytes. Internal body intervals are not added to their enclosing external intervals, and the requested/displayed seed is consistently 6091206.

Two wording clarifications were applied before the final pin: the introductions now state that score-80 links are nonimproving, preserving the existence of legal boundary links; and the ledger explicitly records `mathematical_model_replays: 0` alongside its two checker calls. The latter field clarification leaves all thirty artifact pins unchanged. No scoped assembly issue remains.

## Approved pin

The lead froze the report, orientation updates, and clarified ledger after recording the computational commit. These independently checked SHA-256 values identify that final assembly and its unchanged evidence reviews.

| File | SHA-256 |
| --- | --- |
| [Row mass report](../output/row-mass-report.md) | `85e5c0245ac665548868f4607729a02af30b538f8944382dba8edf1f1eff89bd` |
| [README.md](../README.md) | `8697a61639a8fb161a42372719a8f960ef6576ec394949eac46f5c2ce413029e` |
| [Strategy reassessment](strategy-reassessment.md) | `37cfb08e0c0d070384397e5344f4acc8ac6c9182f0586c1859b20a023a49256d` |
| [Clarified artifact ledger](row-mass-ledger.json) | `18f189c3351934be9ae0ff6c0c98207a646b8f9c37142d7c8b85d527e3aeb2cb` |
| [Execution and recovery review](row-mass-execution-review.md) | `cd0655d77a0aa061730fd286df49a0801d11c9398f6ab4b60403d9281b9faa52` |
| [Independent mechanism review](row-mass-mechanism-review.md) | `e4855845ad92210198289427a3d03f4b81136053f61c00fa078fba2c536f8eed` |
