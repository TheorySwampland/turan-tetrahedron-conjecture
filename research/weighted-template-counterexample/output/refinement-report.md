# Structural refinement report

## Status

The counterexample objective remains open on 2026-09-11. No complete legal template has passed the strict test \(9K>5Q^3\); the best verified limiting density remains exactly \(5/9\). This campaign resolves the eleven-label strict-counterexample branch, proves three arbitrary-weight six-label exclusions, tightens the uniform ten-label bound, and strengthens the remaining matching-template analysis.

The [previous report](continuation-report.md) is a historical checkpoint. The complete problem and acceptance criterion remain those in [ENTRY.md](../ENTRY.md) and [the statement](../input/statement.md): ordinary simple tetrahedron-free three-uniform hypergraphs, with full repeated-label legality and a strict asymptotic density gain. The new finite exclusions do not establish the conjecture at unrestricted support or denominator.

## Eleven-label exclusion

**Every rational template with primitive denominator \(Q\le11\) has limiting density at most \(5/9\).** The new increment uses the reported ordinary eleven-vertex bound \(T\le102\), followed by an independently replayed SAT certificate. The published finite result remains an external premise; it was not reproduced by the solver.

For eleven uniform labels, let \(A\) count repeated-label edges, \(T\) distinct-label edges, and \(W=A+2T=K/3\). The ordinary bound and the outgoing-two-star inequality give

\[
W\le A+204,\qquad W\le462-5A.
\]

The strict target \(W\ge247\) therefore forces \(A=43,T=102,W=247\), with ten outgoing degrees equal to four and one equal to three. Equality also forces every eligible distinct triple to be present. Thus the entire strict-counterexample branch is represented by one saturated orientation problem.

The [new encoder](../work/eleven-label-sat.md) uses arc and outgoing-two-star variables. It fixes the degree profile, forbids reciprocal arcs, and requires an outgoing two-star in every four-set. Every legal orientation would emit a complete counterexample template. Degree-preserving lexicographic symmetry keeps a representative of every possible orbit.

The resulting 2,315-variable, 10,975-clause formula is UNSAT. Its retained compressed DRAT proof was independently replayed against a byte-for-byte regenerated CNF. The [review](../work/eleven-label-review.md) also checks all partial orientations through four labels, 9,848 fixed assignments, 98 native degree-profile cases, and all decoded legal saturations. The certificate covers the whole degree profile; it assumes no particular missing graph or incoming degrees.

Consequently \(W\le246\), or \(K\le738\), for every full uniform eleven-label template. This is an upper bound, not a claim of attainment; the cyclic baseline has \(K=732\). Cloning integer weights into unit labels transfers the result to primitive denominators through eleven.

The first run without symmetry reached its raw-proof cap and ended UNKNOWN. The successful symmetric run used 2.19 solver CPU seconds and 1.82 CPU seconds for its original proof check. The retained proof occupies 1,262,708 compressed bytes. The entire initial solver route, including the censored run and calibrations, used 40.90 native CPU seconds, excluding independent review and Python overhead.

## Missing-graph side result

An independent structural route narrowed the same hypothetical eleven-label branch before the SAT certificate closed it. Deleting a label and using the ordinary ten-vertex bound constrains every incoming degree. Its missing-pair graph must have minimum degree two and twelve edges on eleven vertices. A missing triangle violates the incoming-degree bounds, and a missing four-cycle leaves a quartet with no possible outgoing two-star.

It follows that the missing graph is connected, bicyclic, and has girth at least five. The [complete classification](../work/eleven-label-structure.md) gives two figure-eight shapes, eight theta shapes, and two barbell shapes. Their verified automorphism groups reduce the exceptional label's possible position to 64 cases. The [independent review](../work/eleven-label-structure-review.md) reconstructs the path structure and checks all graphs, automorphisms and orbit coverage.

This result is retained as a structural description, with exact labeled graphs and a reproducible generator. No fixed-shape SAT branch was needed: the successful certificate excluded the complete degree profile directly.

## Six-label weighted exclusion

**Every legal weighted template on six labels has density at most \(5/9\) if its missing-pair graph has at most two edges or is a matching.** This holds for arbitrary nonnegative real weights, including zero weights.

The new [six-label theorem](../work/six-label-sparse.md) covers three complete missing-graph families. The previously proved arbitrary-support bound handles zero or one missing pair.

| Missing graph | Orientations | Maximal compatible distinct-edge templates | Isomorphism classes |
| --- | ---: | ---: | ---: |
| Two adjacent pairs | 8,192 | 18,704 | 1,566 |
| Two disjoint pairs | 8,192 | 11,264 | 772 |
| Perfect matching | 4,096 | 10,648 | 250 |

Every orientation and every maximal legal distinct-edge set is included. The classification therefore covers all weights without selecting a cheapest repair in advance. The proof reduces each of the 2,588 classes to the established five-label boundary theorem by convex merging or subtraction along a nonnegative integer direction.

The remaining homogeneous deficit is quadratic in nonnegative variables. Independent review regenerates all 9,655 remainder matrices by direct cubic expansion and verifies copositivity with a separate exact principal-face criterion. Twenty classes require nonuniform subtraction directions; restricting the direction to an indicator vector would not have completed the proof.

The [independent enumeration](../work/six-label-sparse-review.md) uses generic tetrahedron deletion, with an additional exhaustive check over all eligible submasks, rather than the primary implementation's graph-specific repair formulas. It reproduces every class and orbit. No numerical optimization or finite denominator restriction enters the weighted theorem.

As a consequence, a possible counterexample template needs at least six positive labels; if its weights are rational, its primitive denominator must be at least twelve. On exactly six positive labels, it needs at least three missing pairs, and the missing graph cannot be a matching. The earlier six-label matching incumbents are now excluded by a complete family theorem.

## Matching template beyond six labels

The [heavy-part score bound](../work/matching-bound.md) applies at arbitrary support when the missing graph is a matching. Previous moment arguments already exclude the case with fewer than two parts heavier than \(1/3\). For the remaining two heavy parts, each heavy label's outgoing score lies between its known outgoing mass inside the heavy parts and that mass plus the total tail mass.

Keeping both ends of these intervals gives a convex quadratic problem with at most five score variables. A rational clipping parameter supplies an exact optimum certificate. A reviewed tail-concentration lemma bounds the split tail's moment terms by their collapsed counterpart while retaining the original exact cycle-deletion penalty. This is an inequality for the relaxation; it does not assert that a physical merge preserves the template or its cycle cost.

All six saved matching-search incumbents satisfy the new bound strictly below \(5/9\), including the points that passed the earlier Jensen test. This supplies a stronger exact pointwise criterion for larger matching templates. It does not prove the bound for the whole class. The remaining universal inequality involves four possible orientations between the two heavy parts; three types still lack a proof.

An additional elementary moment argument proves the uniform penalty bound

\[
F\le\frac9{16}-P_4,
\]

where \(P_4\) is the exact total cycle-repair cost. Thus any matching template with \(P_4\ge1/144\) is excluded at arbitrary support. The saturation bound \(9/16\) is sharp for an illegal saturated four-cycle; paying the required repair is essential when applying it to a legal template.

The directed-cycle case is also excluded whenever all four heavy score intervals contain the unconstrained common score. In that region the exact cycle penalty exceeds the possible Jensen gain by a positive quadratic margin in the excess heavy-part mass. This analytic addendum includes equality at an interval endpoint. The remaining directed-cycle case requires at least one score to differ from the common clipping parameter; the other two nonuniform cross-orientation types remain open.

The same investigation identifies an exact obstacle to naive pair merging: a repaired directed four-cycle at weights \((1,3,2,2)/8\) beats either endpoint merge of either missing pair. The note gives its full comparison and polynomial identity. Future reductions must permit more than a fixed-orientation endpoint merge.

## Further finite branch

A separate [ten-label certificate](../work/ten-label-near-threshold.md) tightens the earlier uniform upper bound from \(K\le555\) to \(K\le552\). The external ordinary bound \(T\le75\) and the star inequality force every possible equality case at \(K=555\) to have five outgoing degrees three, five outgoing degrees four, and every eligible distinct triple present. That complete saturated branch is UNSAT. Its retained proof passed a [fresh independent replay](../work/ten-label-near-threshold/review.md). The cyclic lower bound remains \(K=549\); the exact ten-label optimum is unresolved.

The [new finite calculation](../work/next-finite-branch.md) incorporates \(W_{11}\le246\). It leaves three potentially improving twelve-label count pairs:

\[
(A,T,W)=(49,136,321),\quad(50,136,322),\quad(51,135,321).
\]

It also enumerates 40 eleven-label degree profiles whose realization would improve the cyclic finite baseline while still lying below \(5/9\). Eight belong to \(W=246\); the remaining 32 belong to \(W=245\). Each profile records the exact number of additional missing triples beyond those forced by outgoing two-stars.

Excluding all 40 profiles would prove the exact eleven-label optimum \(W=244\). Summing eleven-label restrictions would then exclude every improving twelve-label template. These stronger conclusions require additional certificates; the branch enumeration alone does not establish them. Conversely, a SAT template in one of these subcritical branches would provide a concrete object for weight optimization toward the original strict target.

The [follow-up solver](../work/eleven-label-defect.md) permits a bounded number of additional absent triples and adds inequalities obtained by deleting a single vertex, using the ordinary ten-vertex bound. All 40 profiles were tested with those vertex inequalities: sixteen returned UNSAT proofs that passed fresh independent replay, 24 ended UNKNOWN at their time limits, and none returned SAT. The stronger global eleven-label optimum is therefore still unresolved. Two preliminary runs without the vertex inequalities also timed out. The [case manifest](../work/eleven-label-vertex-result.json) and [independent review](../work/eleven-label-vertex-review.md) record exactly which profiles have been excluded; a timeout contributes no bound.

Deleting pairs of labels gives further exact inequalities, derived in the branch note. These were not used in this solver campaign. They are the next concrete refinement for the 24 censored cases, rather than a reason to treat those cases as excluded.

## Verification and resource

The finite conclusions retain their ordinary extremal-number premises explicitly. Their published source trail is documented in [finite-bound-transfer.md](../work/finite-bound-transfer.md), including Frohmader's reported verification through thirteen vertices. The local SAT proofs verify the template-specific reductions and exclusions; they do not reproduce those historical ordinary-hypergraph computations.

The initial eleven-label route used 40.90 native CPU seconds including its own proof checks. The residual route used 107.10 native CPU seconds including calibrations and initial checks, with 15.79 CPU seconds separately recorded for independent reviews. The ten-label solve and its original check used 2.275 native CPU seconds; its independent retained-proof replay used 0.733 more. Each manifest records per-process limits and actual use. All recorded native searches are terminal, including every censored case.

The six-label classification and primary certificate work, including preliminary probes, used less than 35 CPU seconds; independent verification used 26.99 CPU seconds. The matching relaxation probes used about 5.3 CPU seconds, while its persistent rational checker used about 0.03. The graph and degree-profile generators each used less than 0.1 CPU seconds. These are separate bounded computations, with detailed accounting in the linked notes; exploratory samples establish no exclusions.

All new results, programs, exact certificates, reviews, and unsuccessful finite cases are retained inside this research unit. Commits separate the eleven-label certificate and graph classification, the six-label weighted theorem, the matching analysis, the residual finite campaign, and the ten-label refinement. Concurrent work is preserved by committing explicit unit-scoped paths.

## Continuation

The continuous six-label problem is now narrowed to missing graphs with at least three edges that do not form a matching. The successful nonuniform subtraction directions suggest a broader certificate search, but coverage of every six-label template remains unproved. A complete classification or a reliable candidate from those remaining graphs would materially advance that route.

For arbitrary-support matching templates, the main analytic gap is the universal clipped-score inequality recorded in the heavy-part note. Its domain is finite-dimensional despite the unrestricted support. The proved tail reduction and exact rational certificates provide a concrete starting point for an analytic proof or a counterexample to the relaxation.

The finite solver route should continue to use the recorded degree and additional-deletion structure. The initial eleven-label success came from replacing a large weighted score encoding with its exact forced structural case. The unrestricted counterexample objective remains the acceptance criterion for any candidate produced by these routes.
