# Row completion source review

**PASS — static source review only.** Lacia read the completion helper, worker, controller, delta preflight, and prelaunch [route note](row-completion.md), together with the [new covering proof](row-triple-cover.md) and its [independent hand review](row-triple-cover-review.md). No model import, mathematical preflight, receiver, native solver, or proof checker was executed for this review. The lead separately read the prescribed controls and performed syntax-only parsing. A missing helper parenthesis and an exact-integer provenance check were corrected before execution; no source blocker remains at the pins below.

## Model and completion

The [helper](row-completion.py) retains the frozen row-cone formula and appends precisely the 45 threshold clauses for the newly proved bound on rows 0, 2, and 3. It adds no variables: the prescribed formula has 1,188 variables and 4,008 clauses. All original legality and integer upper constraints remain, including unit score at most 79. The broader pair and star constraints in the separate geometry investigation are not encoded.

Each attempted addition changes exactly its old-pair bit and the corresponding row counts. The direct guards enforce the 184 negative legality clauses, score and diagonal bounds, ordered row-pair bounds, and all four triangle bounds of 18. Initial and final canonical audits check the count words, score, 74 thresholds, and every current clause. Existing certified cone clauses are upward monotone, so accepted additions preserve them. Violations of the negative legality clauses or nonnegative upper bounds persist under later additions, which justifies the single ordered pass. Entrywise increase preserves every positive weighted direction of the raw anchor. Soundness of a final cone requires its actual legal final anchor and independent certificate; maximality and the truth of historical rejection reasons are not premises.

## Delta control

The [preflight](row-completion-preflight.py) pins the preceding PASS and source records without rerunning them. It generates one strengthened formula, compares its retained clause prefix with the archived base CNF, checks the nine explicit old edges and exact 27-pair partition, and checks the 45 new clauses on four prescribed count boundaries. Five hand addition controls and the score-79/80 guard controls exercise the new helper. Synthetic count controls make no legal-candidate claim.

The five completion inputs are empty, crossing rows 0/2, crossing rows 1/3, and the first and last historical primaries; only the last carries its 127 preceding cuts. Independent recounting and canonical checks validate accepted additions, containment, scores, final clauses, and every omitted final addition. Final support evidence uses the frozen independent checker. A positive control is sent to the exact decoder and retained in `strict_candidates`; correctness status remains PASS, while the controller promotes the outcome and prevents the pilot. No unchanged backend calibration or old arithmetic control suite is repeated. Positive decoding remains unexecuted at this source freeze.

## Worker and controller

The [worker](row-completion-worker.py) checks the full native assignment before completion, uses the completed canonical assignment for candidate conversion, and permits a cut only after the final independent certificate. The new cut must remove both raw and final anchors and is durably recorded before insertion.

The [controller](row-completion-run.py) checks sequential profile identifiers, actual Boolean primaries, exact integer addition and attempt indices, replayed additions, matrices, scores, counters, and both current canonical CNFs. It independently verifies the final certificate and exact cone literals. It does not rerun completion or claim an independent proof of each rejected attempt. Source manifests, stage archives, exclusive outputs, cleanup, and final artifact hashing retain their intended roles.

The pilot starts from the strengthened base without historical cuts. A profile-limit exit after adding the last cut leaves the final CNF unresolved. Incremental UNSAT alone remains provisional; verified exclusion requires the reconstructed formula, the bounded final proof run, and a successful proof check. The stated allocation is 40 aggregate CPU seconds and 200,000,000 bytes, with one prescribed delta preflight and one pilot, the documented stage limits and admission gates, and no automatic retry. Resource guards are sampled and boundary checks rather than instantaneous aggregate operating-system limits.

## Source pin

| File | SHA-256 |
| --- | --- |
| [Completion helper](row-completion.py) | `fdabfff206255abdc083bbae369390f2a708c3526261bf7221adcc210014996c` |
| [Delta preflight](row-completion-preflight.py) | `87bf82c3022009868236bc88e1f278b2de28a87910e9fe245afa2b513ed7dc75` |
| [Worker](row-completion-worker.py) | `cfecf5dfa4e4d83ec1ed1e325ce3038ab6c36ab04041cffaccd1552bb71a481d` |
| [Controller](row-completion-run.py) | `063d58e11af5474ceed6bc37761745dae846069a82e6362b7d6b316027b39edb` |
| [Cover proof](row-triple-cover.md) | `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` |
| [Cover review](row-triple-cover-review.md) | `516305fff24ca480c3b470a4eb3f411695076bbdaf16494411a054187af8b7eb` |
| [Source manifest](row-completion-source.json) | `8c3f8967e9bafd00bc5e219ed27a6b3d8b2d3e984193165681f2c2c9e82b65df` |

The manifest was read in full: it records 31 source and dependency pins and four stage source archives, with unchanged runtime and native identities. The unchanged model and independent checker pins are respectively `88cf97410882c9b0b1ffb5b5a217b63884c4a8074d429ad27f38c46b142653d9` and `211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702`. The prelaunch route-note hash `609e4e89578b55aa9c6cc7d52c13a85dbe66f2c5d29ca8089613395eee95b5bb` is historical: later execution appendices require their own final pin.

The reviewed target remains one old-pair link on the fixed RBRB seed, arbitrary positive old masses equal within each row, omitted outgoing repeated edges, and unit score at most 79. Source approval is not a feasibility or density result. The ordinary counterexample objective remains open.
