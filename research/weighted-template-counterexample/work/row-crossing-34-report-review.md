# Crossing-sum-thirty-four assembly review

## Decision and frozen source

**PASS after two scope clarifications in the handoff text.** The complete [report](../output/row-crossing-34-report.md), [ledger](row-crossing-34-ledger.json), and final changed portions of the [README](../README.md) and [strategy](strategy-reassessment.md) accurately assemble the accepted hand proofs and the verified exact 468-matrix exclusion. In the stated fixed one-label route, every improving candidate has crossing sum at most 33 and unit score at most 77. The ordinary strict-density counterexample objective remains unresolved, with best actual verified limiting density `5/9`.

The accepted final identities are:

| Artifact | SHA-256 |
| --- | --- |
| Report | `0dd6d2db3edc8e2987fbb74fe17a56faf999b7a73babbdf55f6df2a84535b5d9` |
| Ledger | `4bba585400be8bf5f88d7534b37c53284672aa0d55b2bbee2c35b3f0738a8a74` |
| README | `8bd144169d7eca7a37da3ef7be8ae4f9457cd91b53e10da1e62454bfa1586a72` |
| Strategy | `a73700e91aed60b450380111ff26e15d97eaef0e3e249b897eb28593d8462163` |
| [Execution review](row-b34-boundary-execution-review.md) | `970c34b50af88c1694701a52b64abb42c16460a0fd1d4c73f985443752a73216` |

Lacia read the complete exploration entry, preceding canonical report, three new classification proofs and their full reviews, the literal 333-face proof and review, crossing geometry and review, outgoing and complete outgoing proofs and reviews, and the three-label proof and review during preparation. Their final frozen identities were checked again without repeating those investigations. This final assembly review additionally reads the complete report, ledger, static source review and execution review, the final handoff diffs, allocation Outcome, and the relevant saved runtime records, controls, logs and timers.

The method was hand reasoning, source and record reading, standard-library JSON and link metadata inspection, SHA-256 checks, and read-only Git comparisons. No mathematical source was imported or executed; no AST processing, formula generation, profile reconstruction, arithmetic replay, native call, proof replay, or candidate reception occurred. The accepted static and execution reviews supply their previously completed encoding and native acceptance audits. Their historical transitive investigations were not reopened. Only this new review file is written, and no commit is made by this reviewer.

## Complete boundary deduction

The preceding accepted report supplies `B≤34`, the proper-support and endpoint conditions, internal counts at most four with total at most eleven, crossing counts at most seven, and at most two saturated triangles for an improving candidate. The ledger preserves the previously accepted exact full-support criterion with its actual-legality and proper-support premises. These are retained improving-candidate conditions, not universal conditions on all legal links.

The [seven-containing classification](row-crossing-34-seven.md) and [single-seven proof](row-crossing-34-single-seven.md) have the required complementary scopes. At `B=34`, the four triangle deficits sum to four. Their three possible multisets under the retained saturation conditions give exactly twelve aggregate patterns containing seven. Seven multiple-seven patterns have positive definite lower matrices, and the other five are all excluded by the complete Schur analysis. Both locations of the empty internal endpoint remain included. The use of literal 043 and 224 equality-face exclusions in the delicate case is valid; no strict proper-triple condition is substituted for semidefiniteness. Thus a remaining improvement at that sum must have every crossing at most six.

The [low-crossing classification](row-crossing-34-low.md) then exhausts the three possible distributions of total deficiency two. Its exact copositivity tests, equality cases, positive negative-value witnesses, and matrix stabilizers give:

| Pattern | Normalized types | Physical placements | New native placements |
| --- | ---: | ---: | ---: |
| One four | 7 | 108 | 108 |
| Adjacent fives | 13 | 264 | 264 |
| Disjoint fives | 6 | 120 | 96 |
| Total | 26 | 492 | 468 |

The historical A0/A1 result removes exactly the other 24 disjoint-five placements, twelve per type. Its accepted scope concerns exact matrices, so the newer witness convention need not reproduce its historical mass choices. It provides no exclusion merely from sharing an internal multiset. Formal row permutations describe every physical matrix placement while keeping the ordered seed fixed.

The accepted new native result excludes all 468 remaining matrices. Together with the historical 24 placements it therefore covers the complete 492-placement formal list. Combining this with the twelve seven-containing exclusions closes every improving `B=34` case. The preceding bound and integrality now give

\[
B\le33,
\qquad
\mathbf1^{\mathsf T}A\mathbf1
=\sum_i a_i+2B\le11+66=77.
\]

The saturated-triangle maximum two is independently retained. Neither it nor the new crossing and score bounds is claimed to exclude all legal `B=34` links or crossing skeletons. Lower crossing sums and the full fixed-row route remain open.

## Literal face and geometry

The corrected [333-face proof](row-333-face-extension.md) excludes the face itself on every physical three-row support, independently of improvement, row weights, or fourth-row data. The report correctly preserves the distinction between a formal singular nonnegative proper face and an actual legal face. The accepted correction changes the block attribution of the second zero in exceptional cover `011` from AC to BC; the final source and review have matching accepted identities.

Exactly three one-four types and three adjacent-five types contain the forbidden face. Each has twelve placements, so the theorem excludes six types and 72 placements, disjoint from the historical A0/A1 types. Hence the analytically unclosed list after both hand and historical exclusions has eighteen types and 396 placements. The actual native union was deliberately unchanged at 24 types and 468 placements. Its tags `F05,F06,F07,A01,A02,A03` retain all 72 singular placements, and their proper-triple determinants may be zero. The report and ledger neither subtract those placements from the executed target nor add a new face clause to the base.

The separately reviewed [geometry](row-crossing-34-geometry.md) proves that every all-six cover assignment has three pair-disjoint old-edge violations. Two additional missing pairs therefore cannot repair such an assignment. Its perfect-matching extraction shows that an actual low-crossing `B=34` realization must contain a nonmatching cover component. For the one-four pattern, the proof also closes component sizes `(8,6,6)`. The two `(7,7,6)` surplus regimes and the other nonmatching skeleton regimes remain outside that geometric exclusion.

The final report keeps these crossing-only statements separate from the complete improving-matrix exclusion. The exact sixty-clause crossing formulation supplies no asserted legal fixture. The corrected README now explicitly retains the all-six premise in its two-pair repair statement.

## Encoding, execution and conditional construction

The complete [static PASS](row-b34-boundary-source-review.md) and accepted execution PASS agree on the exact target and admission chain. The unchanged frontier base has 1188 variables and 4121 clauses. There are 468 new selectors. Twenty possible exact bounds per target, less 168 tautological zero lower bounds, give

\[
20\cdot468-168=9192
\]

nonconstant binary bounds. Adding their selector disjunction gives 13314 total clauses and 1656 variables. Every upper bound remains present. The report's formula dimensions and the ledger's per-tag and per-family counts match the saved control records and accepted execution audit.

The preflight records PASS with 468 positive controls, 468 all-false selector controls, 218556 ordered wrong-selector controls, 9192 count shifts, 468 arithmetic checks and 72 singular-profile checks. Its whole-suffix topology check justifies inspecting active consequents and exhibiting one false consequent for each wrong selector; these are complete prescribed semantic controls. They do not represent legal SAT fixtures. The saved result retains 24 normalized arithmetic records rather than claiming 468 separately serialized arithmetic records. The shared saved profile fingerprint is `dadafcbb2dccde7ce83000568e1fe51c31d54cbad0ac23507708bd1c13b7c85d`.

The conditional witness paragraph is sound. With positive integer direction w, `d=−wᵀCw>0`, and `S=sum(w)`, the stated scale satisfies `27Ld>45S+5`. Consequently the proposed literal extension would have margin

\[
27L^2d-45LS-5>5L-5\ge0.
\]

This derivation does not require `Cw` to be constant. It remains conditional on actual literal realization. Thirteen positive labels would require all 1820 four-label-multiset checks, together with the full assignment, counts, masses and exact numerator reception. No such reception occurred in this UNSAT attempt.

The actual pilot records one clean solver exit 20, one clean checker exit 0, no censor, a complete trace, and `UNSAT_VERIFIED`. The preserved checker log contains `s VERIFIED` and reports reading all 2996724 proof bytes. Independent hashing matches the ledger's 184269-byte CNF and 2996724-byte proof to the runtime records and execution review. Their hashes are respectively `4106bd38d24cb016427f3dba75dda9aad4ff0262bff527ffe284a413ffdd76cb` and `c17f83a2541d258f8832f291c032cad36f99296468ed319687785118c3965de7`.

The source batch was frozen in `2d3ac8e`, and evidence with accepted execution review was committed in `18f30c1`. Reading the committed allocation through the ledger's resolver produces exactly historical hash `bf9ecf093ea8fbb4d2db28afb0a37d5a83315c8bb953d158d48769cbe1573643`. A direct Git comparison confirms that only its Outcome section changed afterward. The report does not confuse this historical allocation identity with the final Outcome file's different hash.

## Resource and evidence identity

The terminal allocation permits twenty aggregate CPU seconds, 200000000 memory bytes, and 20000000 bytes per output file. The actual preserved external timers give:

| Stage | User CPU | System CPU | Complete CPU | Wall |
| --- | ---: | ---: | ---: | ---: |
| Preflight | 0.31 | 0.01 | 0.32 | 0.34 |
| Pilot | 0.78 | 0.05 | 0.83 | 0.83 |
| Total | 1.09 | 0.06 | 1.15 | 1.17 |

The body samples are 0.282015 and 0.792508 seconds, totaling 1.074523. They overlap the external command intervals and are correctly not added. The wall sum excludes the interstage root inspection. These command intervals do not measure all preparation and review work, and the ledger does not assert those costs zero.

The stated conservative memory calculation is exactly

\[
34455552+2\cdot57950208=150355968\text{ bytes}.
\]

Its scope is the controller, one native child, and one synchronous monitor; outer shell, time and uv processes remain excluded. The report preserves this scope and the sampled nature of the watchdog. Both runtime records have passing final guards, and every retained artifact is below the file cap.

There are nineteen runtime artifacts, comprising six program archives, two manifest archives, the preflight result and two run records, CNF and proof, solver and checker logs, two command logs and two timers. Their direct ledger hashes all match current bytes. The archive hashes match their frozen sources. The source manifest's 63 work-file and four document pins retain the full accepted static and execution audits; this assembly does not repeat that manifest's historical transitive crawl.

The new execution count is exactly two controller commands, two formula generations, one solver and one checker. Runtime records and the accepted audit report no setup, failed mathematical invocation, retry, source revision after execution began, historical replay, candidate decoder or literal receiver. The routine uv option warning is not a failed mathematical stage. No unused allowance carries forward.

Every one of the ledger's **49 direct SHA-256 pins** was independently checked against its actual file, with zero mismatches. The declared pin count is correct. README and strategy are mutable handoff documents and are excluded from the ledger pins; this review binds their final bytes above. The ledger excludes itself and this final review, preserving the stated noncyclic hash policy. All direct Markdown links in the report and changed README/strategy portions resolve once this review is written; the report's link to this authorized new review was the only initially pending target.

## Other construction and final handoff

The [complete outgoing proof](row-two-label-outgoing-relaxation.md) removes the earlier `D_x,D_y≤S` restriction for two arbitrary sublinks of the same specified top-red clone. Its necessary coefficient relaxation covers arbitrary legal outgoing, mixed and new-only edges, all positive new masses, and positive homogeneous old row masses. The report correctly presents a strict family exclusion from necessary inequalities, without presuming that arbitrary coefficient vectors are realizable. Different clone images and links outside this containing graph remain outside the theorem.

The [three-label proof](row-three-label-cooperation.md) has the different premises of omitted outgoing edges and pointwise nonnegative individual deficits. It closes full clones of arbitrary images and the wider two-ordinary-pairs-per-row family. Polynomial identity equality implies that row structure; isolated equality at one mass vector does not. Under the stated deficit premise, an improving pattern must omit `xyz`, have common mixed mass greater than S, and have at least two mixed masses greater than `2S`. The tests still require an actual compatible pattern. Arbitrary deleted clones can lose the intersection premise and remain outside the full-clone exclusion.

The final strategy now repeats the nonnegative-individual-deficit premise and defines S before using those necessary three-label conditions. The README's geometry bullet now specifies all-six cover assignments. Both accepted scope clarifications were checked in the final bytes. The root also updated a historical navigation sentence to identify the current `B≤33` remainder. No change to the report or ledger was needed.

The final documents preserve the ordinary objective and distinguish formal matrices, literal faces, crossing skeletons, complete legal links, and actual strict-density certificates. Lower crossing sums, broader two-label and three-label constructions, changes to the old seed, and unequal within-row masses remain open. No unresolved assembly correction remains in the pinned final documents.
