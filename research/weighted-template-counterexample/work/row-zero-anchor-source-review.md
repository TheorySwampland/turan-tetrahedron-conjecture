# Zero-endpoint anchor source review

## Decision and method

**PASS for full static readiness of the prescribed preflight and pilot.** The three complete programs, final manifest, pre-execution allocation, target arithmetic, prerequisite linkage, candidate reception, and resource/status paths have no remaining blocker in this review.

Lacia read the full [entry](../ENTRY.md), all three new source files, their changes from the frozen partial-anchor sources, the complete [allocation](row-zero-anchor-experiment.md), [manifest](row-zero-anchor-source.json), and [formal target note](row-zero-endpoint-anchor.md) with its [independent review](row-zero-endpoint-anchor-review.md). A separate reviewer independently read both complete model and preflight files and confirmed their profile construction, arithmetic, singular face, controls, and decoder by hand. Source reading, hand reasoning, byte hashes, and JSON metadata inspection were the methods used. No reviewed program was executed or imported; no AST processing, compilation, formula generation, preflight, solver, proof checker, mathematical enumeration, candidate reception, or historical arithmetic replay was performed.

This is a source readiness verdict, not a runtime PASS, feasibility result, or verified exclusion. Root remains the sole executor. The separately proposed C2 literal-face proof is not assumed accepted. The fixed union remains C1 and C2, with twenty-four placements each. A broader boundary conclusion would require its separately reviewed analytic premises as well as the actual native outcome.

## Frozen source

| File | SHA-256 |
| --- | --- |
| [Model](row-zero-anchor-model.py) | 3bc4556645fe1f66111a2effc5e8dbe71089a28fc612e19b681f3e031f266e3a |
| [Preflight](row-zero-anchor-preflight.py) | 32e01400663032d8939ebae40409aeffa6d00e1b10178bd3e3d0a7851d2b327d |
| [Runner](row-zero-anchor-run.py) | 739647a32114ec25b68cec0a3b26b2a455b23a9b8ad47437f15c9ead362f57ed |
| [Manifest](row-zero-anchor-source.json) | 22e711ccf83c99b393824ae3d016e456f835ecf3299c2a7c7511a163fff071e3 |
| [Allocation before execution](row-zero-anchor-experiment.md) | f8c78d73b075ac1f7c62717675704b22c4f45a001d72bf23c23066e57b1dfb3b |

The allocation pin is historical once its outcome is appended. All **170 manifest file hashes** match current bytes, including all 142 unchanged prior pins and 28 additions. Direct model/preflight dependencies are covered with the prescribed hashes, as are the frozen frontier, geometry, completion, cone, cofactor/circuit, link, template, native wrapper, and limits-helper dependencies. The archive list is exactly the three new programs in model/preflight/runner order. New hand records guide target selection and are not inserted into the CNF as additional clauses.

The Python executable hash is `58eea46bd68c84e30980ca1133d1b0efb139c878a4934a519dba0846b74069ef`; its pinned resolved path and complete 3.14.6 version string agree with the manifest. CaDiCaL and DRAT-trim hashes are respectively `601c9fa8ba5d09fd81bb00c89b3e54832f138bccc3422bd8652e8cda4d74d1fa` and `f58f63b0f76945d4c4c9ff6e87afaf870f579e67c0f7cca589492df8fc7ebd47`. All three binaries were hashed without launching them. Source admission checks every manifest pin, exact runtime identity, both native binaries, and archive byte identity; each native binary is rehashed immediately before its possible launch.

The actual historical prerequisite is the retained frontier preflight. Its PASS/result/source/manifest linkage and final resource guard were checked as metadata. The source repeats these checks before generating its one prescribed formula. Earlier partial-anchor architecture and outcome do not replace this prerequisite or trigger any historical mathematical replay.

## Union and encoding

The canonical matrices have diagonal counts `(2,0,4,h)` for `h=1,2`, and crossing counts `(7,6,6,5,5,6)` in order `01,02,03,12,13,23`. C1 has four distinct diagonals. In C2 the uniquely fixed zero and four rows distinguish the two count-two rows through their seven-versus-five incidence to the zero row. Thus both stabilizers are trivial, and each family has twenty-four distinct placements. Different diagonal multisets make the two families disjoint. The model also rejects duplicate matrices across tags or an automorphism that changes associated masses.

The preflight constructs placements independently through the zero, four, seven-center, and remaining physical row roles. Its sorting agrees with the model's first lexicographic permutation convention. Physical seed rows remain RBRB throughout; simultaneous matrix placement is not treated as a symmetry of seed legality.

The original 1188-variable, 4121-clause instance is retained separately, with unchanged canonical-circuit allocation. Fresh external selectors occupy IDs 1189 through 1236. Each selected profile implies all ten counts exactly. Positive counts use the signed literal for `count>=a` and the negated literal for `count>=a+1`. The unique zero diagonal omits only the tautological unsigned lower bound; its upper condition remains. Every included bound must be a nonconstant allocated base literal.

There are nineteen binary bounds per profile, hence `48·19+1=913` suffix clauses and **1236 variables / 5034 clauses** overall. Distinct exact matrices cannot simultaneously hold, so no extra at-most-one selector condition is required. The unit scores 77 and 78, diagonal totals seven and eight, pair bounds, and crossing triangle sums `(18,18,18,16)` are compatible with the retained base. The target's count-seven block has a zero internal endpoint. No newer hand restriction is silently added by the implementation.

## Prescribed control and arithmetic

The preflight generates the model once and compares the entire saved frontier prefix, independent target list, selector allocation, and independently specified suffix. It prescribes 48 positive semantic suffix controls, 48 all-false controls, 2256 wrong-selector controls, 912 one-count shifts, 48 formal arithmetic controls, and one metadata-only mismatch against the old saved diagonal-sixteen anchor. It does not assert that a synthetic suffix assignment is a legal primary assignment or satisfies the complete CNF.

Each shift retains its original selector and must fail exactly its associated lower or upper boundary. Diagonal updates are not doubled. Zero is shifted upward only. The only cross-target shifts change original row three's diagonal between one and two, retaining the same placement; there are 24 in each direction. The source checks all 48 adjacencies, their tag pair, diagonal location, direction, placement, and per-tag counts. Exchanging the two C2 count-two roles cannot introduce another adjacency because their crossing incidences differ. Signed threshold meanings sharing a variable are checked for consistency.

By hand, both deficit matrices have the form

\[
C(d)=\begin{pmatrix}3&-2&-1&-1\\-2&5&0&0\\-1&0&1&-1\\-1&0&-1&d\end{pmatrix},
\qquad d=4,3.
\]

Eliminating the diagonal-five coordinate gives determinant `6d−26`, hence minus two and minus eight. The exact proper minor lists used by the preflight are correct:

| Tag | Sorted pair minors | Sorted triple minors |
| --- | --- | --- |
| C1 | `(2,3,5,11,11,20)` | `(2,6,15,39)` |
| C2 | `(2,2,5,8,11,15)` | `(0,6,10,28)` |

All singleton and pair minors are positive. C2's exceptional proper triple is `023`, with quadratic form `(x2−x0−x3)²+2(x0−x3)²` and positive null ray `(1,2,1)`. Its determinant zero is explicitly permitted; there is no hidden test requiring every proper triple to be positive definite.

Direct multiplication verifies `Cw=−2·1` for both final mass vectors. The source uses those vectors directly and does not double them again or substitute the larger C2 adjugate vector. With `S=sum(w)`, the identities are `W=5S²+2S`, `Q=3S+1`, `K=15S³+3W`, and `9K−5Q³=9S−5`.

| Tag | Final old row cell masses | S | W | Q | K | Margin |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| C1 | `(56,22,90,36)` | 204 | 208488 | 613 | 127970424 | 1831 |
| C2 | `(11,4,18,9)` | 42 | 8904 | 127 | 1138032 | 373 |

All constants agree between model, independent preflight specification, runner reception table, formal note, and allocation. The source preserves FAIL details and re-raises a preflight error. Only a complete unchanged PASS, empty candidate list, correct scope counters, matching archives, and passing resource guard permits the pilot.

## Complete candidate reception

Only clean native SAT reaches decoding. The runner requires a complete, consistent assignment of all 1236 variables. The model checks every extended clause, recomputes the canonical base circuit from all 78 primary bits, requires precisely the 1188 base variables, compares every supplied base value, and checks the complete base CNF.

It verifies pair ordering and directly reconstructs the symmetric twelve-label link. Diagonal block counts include loops once and ordinary pairs twice; all ten count words, the complete unit-score word, and all 74 signed threshold meanings are compared with direct counts. The selected selectors must identify exactly the unique matching matrix. The corresponding tag, permutation, masses, expected values, and `Cw=−2·1` are checked before construction.

The fixed old seed is rebuilt with the selected final masses, all old edges are retained, and precisely the selected old-pair/new-label triples are added with new mass one and no `xxi` edges. The independent pinned template receiver must establish legality, strict improvement, all 1820 four-label multiset checks, and exact Q/K/margin. The runner separately links this received record to the canonical profile and its own tag-specific constants. A native SAT status or a formal positive margin alone cannot establish an accepted candidate. This positive decoder path is statically reviewed here and remains unexecuted by the prescribed synthetic preflight.

## Resource and terminal record

The complete runner, including finalization and caught-exit paths, was read. Its delta preserves the previously reviewed lifecycle and changes only names, seed, dimensions, profiles, and tag-specific values. The allocation is separate: sixteen aggregate CPU seconds, 200000000 bytes of memory, 20000000 bytes per output file, one preflight controller command, one pilot controller command, one solver, and at most one conditional proof checker. No setup, retry, automatic source revision, or additional target is authorized.

Preflight controller CPU limits are 2/3 seconds and pilot limits 2/16. Each native child has five CPU seconds and six wall seconds, plus its native five-second option. Solver admission requires combined preflight/pilot body CPU at most four seconds; checker admission requires at most nine, checked after hashing and again immediately before launch. The frozen wrapper's offset includes prior preflight body in its sampled 14.5-second combined watchdog. Caught exits kill and reap a live child.

Archives, CNF, initial run record, candidate output, and native-output reservations use exclusive creation; finalization replaces only the runner's own reserved record. The finalizer hashes retained artifacts before its final CPU/RSS samples. A failed resource guard or finalization error overrides a stronger status. Final RSS accounting is controller peak plus twice maximum reaped-child peak, covering one native child and one synchronous `ps` monitor. This is a sum of peaks for the stated mathematical process family, excluding outer launchers; live polling itself covers controller and native RSS. Body CPU excludes interpreter/import startup and final JSON export/teardown, so the prescribed external complete-command timers must be audited after execution and never added to overlapping body samples.

Clean UNSAT requires solver exit 20 without censor or exception. Verified exclusion additionally requires an unchanged complete proof, clean checker exit zero, exact `s VERIFIED`, and unchanged CNF/proof hashes across checking. Timeout, incomplete proof, unchecked UNSAT, or rejected reception retains its actual unresolved or failed status. The reviewed source establishes no runtime result: any eventual verified UNSAT directly excludes only these 48 exact placements, and any received candidate still requires independent review. The ordinary counterexample objective remains unresolved.
