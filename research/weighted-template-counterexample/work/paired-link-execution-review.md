# Paired link execution review

## Verdict and scope

**PASS for the retained execution evidence and its balanced-boundary interpretation.** Lacia read the paired frontier, strengthening review, launcher, native-monitor source, and execution records without importing mathematical modules, enumerating templates, invoking a native solver, or replaying a proof. This review distinguishes the retained proof check from a fresh independent replay.

The strengthened instance excludes the fixed red/blue/red/blue twelve-label seed with all old edges and unit old weights retained, two links satisfying \(W_x=W_y=80\), and \(B=D_x+D_y+2E\ge27\), while omitting \(xxx,xxy,xyy,yyy\). Consequently this boundary class cannot improve density at equal positive new weights. The transfer from the strengthened CNF uses the necessary cuts and exchange of the two new labels established in [the analytic source review](paired-link-strengthening-review.md), including the retained ordinary finite bounds and [original single-link proof](row-link-ledger.json). The native proof alone does not certify those external premises. Unequal weights and other extension classes are not conclusions of this execution review.

## Artifact inspection

All recorded source-archive, dependency, analytic-premise, result, CNF, and trace hashes in the four launch records match their retained files: 40 references covering 23 distinct files. Current model and runner sources equal both corresponding preflight and pilot archives byte for byte. Python sources parse as AST and JSON records parse. The installed solver and checker binary hashes also match their execution records; neither binary was run for this audit.

The initial CNF has 2,056 variables and 17,558 clauses. The strengthened CNF has 3,918 variables and 23,135 clauses. Their headers, clause counts, terminating zeros, and literal ranges are consistent. Direct comparison of retained CNF text confirms that every original clause survives, in order, as the initial strengthened clause block. Both records use the same 192 primary-edge map; the new selector is variable 2,057. This is an artifact comparison, not CNF regeneration or a mathematical replay.

The strengthened preflight records 96 guarded-cardinality controls, zero receiver objects, zero old-model receiver replays, and zero native calls. Its result matches the launcher hash and the reviewed adapter source. The strengthened solver returned 20 with `s UNSATISFIABLE`; its complete 7,582,445-byte DRAT trace has the recorded hash. The checker returned zero with `s VERIFIED`, parsed the matching 3,918-variable, 23,135-clause instance, and read that trace size. The retained status `UNSAT_VERIFIED` is supported.

The initial pilot remains `UNKNOWN`: return code −25 (`SIGXFSZ`), a 20,000,000-byte incomplete trace, and no proof-checker call. Its `censor_reason: null` is the monitor's untriggered censor field, not evidence of normal completion. The later strengthened result does not change this earlier status.

The requested seeds are 2026091204 and 2026091205, but both native logs display `--seed=2000000000`. The run records preserve the commands as issued. They must not be interpreted as two distinct effective random seeds; the second run used the changed, reviewed formula.

## Resource and service record

The complete-command time records give the following CPU usage, including startup and child work at their recorded precision.

| Command | User plus system CPU seconds |
| --- | ---: |
| Original preflight | 0.15 |
| Original pilot | 6.16 |
| Strengthened preflight | 0.11 |
| Strengthened pilot and checker | 7.26 |
| Total | 13.68 |

This is within the 20-second route allowance. There were two preflight commands, two native solver calls, and one native proof-checker call. The model's preflight interval, launchers' intervals before export, native intervals, and external command intervals overlap and must not be added together. In particular, the strengthened pilot's 7.220209 seconds before export is included in its 7.26-second complete-command measurement. The maximum recorded combined producer/child RSS upper bound is 110,051,328 bytes, below the 200,000,000-byte allowance; it is a sum of measured maxima, not an exact simultaneous peak. Native CPU limits were enforced separately from CaDiCaL's displayed real-time `-t` limit.

The research lead reported that another reviewer launch failed at the thread limit and that previous reviewers subsequently encountered usage limits after delivering the retained static PASS. Those service events were not mathematical invocations. This review independently inspects the execution evidence; it does not claim that the unavailable reviewers completed another response or that an additional proof replay occurred.

## Pin

The following SHA-256 values freeze the central evidence inspected here. The two launch records also pin their archived model and runner sources, dependencies, and analytic premises.

| File | SHA-256 |
| --- | --- |
| [Original preflight record](paired-link-preflight-run.json) | `0d86804589df9fecf5da7e2b5641c175ba4c91f79f7bd0d3dd7e57656c8685fe` |
| [Original pilot record](paired-link-pilot-run.json) | `4899d7dfc74d6f7355f7462c56f1105fbcbd30efdcf280c863f73ae4b8999225` |
| [Strengthened preflight record](paired-link-strengthened-preflight-run.json) | `68a4bcfb5acfe705a27356b0cf8e7428d90d75defe6b5662a8b63e12d932ad9c` |
| [Strengthened preflight result](paired-link-strengthened-preflight-result.json) | `4ef882103b472eb94e218681dbbc51ec8cea00af467208eb4e0862a1b5b59974` |
| [Strengthened pilot record](paired-link-strengthened-pilot-run.json) | `a37d42005af47f26ad2f5f50b4a4b7d4e68f0ac106659e041ef9fbe8cd377abb` |
| [Strengthened CNF](paired-link-strengthened-pilot.cnf) | `8071779563f5fb2519080f72c3318e09baa9971d4bce438d620b8407af5d6a98` |
| [Complete strengthened trace](paired-link-strengthened-pilot.drat) | `a57392a803e096f2ce99d6c7f489b2c01f3b5ec6658bb041b914cf50ff5fb03a` |
| [Strengthened native log](paired-link-strengthened-pilot.log) | `8e78ecca70d92969d594098722749bd07ebc72e1e699640bf76473b25ad4f43e` |
| [Strengthened checker log](paired-link-strengthened-pilot-check.log) | `2fe932ff23f7189ba5c0b282a3e2407792d92021fcde884bc8659f64f57ae5f6` |
| [Strengthened preflight time](paired-link-strengthened-preflight.time) | `e5fc3fd1f7ebd6e7edb1247746c5a3b493c36c52702ffd71fdee35b25ac6bdd1` |
| [Strengthened pilot time](paired-link-strengthened-pilot.time) | `f8b9f41a13c6ca1fca36161eb6e4a1ec76045fef441025721360c5b4060ab980` |

No scoped execution-evidence issue remains. The ordinary Turán counterexample goal remains open.
