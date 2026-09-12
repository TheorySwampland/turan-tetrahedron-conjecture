# Independent residual-study review

## Verdict

**PASS within the recorded scope.** The successful producer's algebra, saved fixtures, exact bounds, complete template receivers, and retrospective classifications agree with the independent checks. No retained fixture passes the full conjunction, and no counterexample was found. The review does not infer emptiness of the residual region from the finite seed study.

The [independent checker](two-mark-residual-review.py) and [result](two-mark-residual-review.json) cover both frozen producer results and the retrospective record. The [primary note](two-mark-residual.md) separates the unchanged as-run filters from later theorem classifications. No seed generator, producer, bound optimizer, or search routine was imported or rerun by this review. The checker reuses the earlier independent score/receiver helper and the unit's full template receiver.

## Exact scope

| Independently verified quantity | Count |
|---|---:|
| Retained boundary templates | 12 |
| Complete four-label multisets | 11,452 |
| Rational energy-bound values | 108 |
| Direct incidence-switch identities | 24 |
| All-cut KKT certificates | 12 |
| Retrospective records, with every saved field compared | 12 |
| Retrospective predicate evaluations | 108 |
| Retrospective endpoint-transfer identities | 24 |

Each saved tournament was checked for positive integer weights totaling 720, complete orientation, exact outgoing scores and energy, an eligible designated arc, and agreement with its inverse-split template. The independent reconstruction verifies all repeated edges and eligible distinct triples, the exact numerator \(K=N^3-S+3zp^2\), and margin \(9K-5N^3=-H\). Every saved fixture passes the as-run inexpensive prefix and fails the rational energy stage. Its cubic endpoint bound is strictly above the target.

The recorded seed counters were checked for internal consistency: 12,000 completed seeds in each stage, with 305 and 363 inexpensive-prefix survivors respectively and zero full-conjunction survivors. The guided record reports 127,311 energy-decreasing seed-repair flips. Arc counts split exactly into eligible and ineligible arcs; eligible counts split into first inexpensive rejections and prefix survivors; analytic rejections match the dominant-bound counts. These are checks of the retained aggregate accounting, not independent replays of the 24,000 seeds, all 668 prefix-survivor evaluations, or the energy-repair trajectories. No local-stationarity or optimization claim is made for the boundary fixtures.

## Formula review

The optimal inverse split has core weights \((p,s-p,z)\) and tail types inside \(\{000,001,110,111\}\). The implemented completion, all-vertex marked, reversal, part-moment, compression, and alternating predicates have the required hypotheses. Partial compression counts one surviving label for a qualifying type and every original positive label for a nonqualifying type; a resulting tail count at most four invokes the seven-label theorem. It does not assume all types satisfy the compression threshold.

The full incoming bound is used only when the merged part \(s+z\) and remaining singleton parts have at most one mass above \(N/3\). Its stronger exact-cubic variant retains the possibly negative part-cubic term and is valid without that heavy-count restriction. The `two_heavy_singleton_parts` filter has separate provenance in the direct two-outside-heavy proof in [pair-heavy-bound.md](pair-heavy-bound.md). The producer's original dependency list omitted that later written proof; its hash is pinned in the independent result and the retrospective record. The broader heavy-vertex regions remain retrospective.

Both generalized \(c\)-incidence switches preserve \(p\) and the split gain. The reviewer changes the specified arcs and recomputes both full tournament energies directly, rather than trusting the stored scalar bracket. The resulting supports are the established unanimous or no-outgoing-tail families.

The nine rational energy bounds were rebuilt from exact moments, scores, and crossflows. The internal-energy reconstruction uses the same stated rational supporting lines and six rational frontier tangents, without importing their implementation. The all-cut checks verify nonnegative multipliers, primal cut feasibility, total score, stationarity, complementary slackness, and objective value. Thus they certify the saved optimum without executing the producer's QP optimizer. The actual group score vector is feasible for this program, which proves that its energy is at least the saved optimum. This justifies the as-run use of all three actual-group bounds to dominate the corresponding all-cut bounds.

A separate analytic child review confirmed the expanded group formula with an arbitrary pooled complement. For a group of mass \(h\), complement mass \(b\), crossflow \(A\), and respective second moments \(q,q_b\), write \(e_i\) for the internal outgoing score and \(f_i\) for outgoing complement mass. Exact expansion separates internal energy, fixed-offset terms, \(3\sum w_if_i^2\), and \(6\sum w_ie_if_i\). The two required estimates are

\[
\sum w_if_i^2\ge\max\left\{\frac{A^2}{h},\ bA-\frac h2(b^2-q_b)\right\},
\qquad
2\sum w_ie_if_i\ge\max\left\{0,\frac{A^2}{b}-bq\right\}.
\]

The first follows from Jensen and the cut product bound inside the complement. For the second, group incoming neighbors of each complement vertex; internal edges between two such neighbors contribute once, and Jensen over complement vertices gives the displayed term. No uniform cross direction or single-type assumption on the complement is needed. Summing over disjoint groups does not double count the left-hand energy because each summand is indexed by vertices of its own group. Empty complements use the separate exact offset expansion. The child review used no execution or files.

## Retrospective check

The checker reconstructs the arc-transfer polynomial by four direct energy evaluations with fixed combined endpoint mass. It verifies its coefficients, marked endpoint slack, and saved envelope. It separately recomputes the energy after setting the marked weight to \(p\), including the changed total mass, to verify the matching-endpoint gap and exact shift.

Every field of all 12 retrospective records agrees. The nine classifications all evaluate to false: the envelope and uniform envelope condition, full heavy-vertex condition, domination, small-cyclic shift condition, nonnegative actual matching-endpoint shift, alternating sequential compression, and the two uniform \(001/111\) cases. Both transfer gaps are negative on all saved fixtures, while their actual target gaps and cubic endpoint certificates are positive. This compares certificates on these fixtures only; it does not establish containment between their arbitrary-support regions.

## Failure and resource

The first independent replay failed on a reviewer-only ordering error: it ordered groups by outgoing type bits, whereas the endpoint evaluator orders them by incoming bits. Reversing that order and checking the explicit group correspondence corrected the verifier. No producer formula or result changed. The [review failure ledger](two-mark-residual-review-failure.json) records the failed source hash and the reported tool wall duration, 0.083561084 seconds. The failed body CPU timer was not retained; wall time is not substituted for CPU time.

The corrected complete replay succeeded once, using **0.024337 recorded body CPU seconds**. This excludes interpreter/import startup and file inspection. No calibration, seed study, energy descent, or QP optimization was rerun. The successful source is frozen at SHA-256 `f99a24d06a3e8f8b22eb5d86b4a853ed625e1401215f85030111cc194ba4a848`.

The primary producer's two setup failures remain separately disclosed in [its ledger](two-mark-residual-failure.json). The 0.054507-second calibration inside the second failed invocation succeeded; the subsequent seed construction failed. Neither failed producer invocation has a complete retained CPU timer. The three successful producer/check bodies total 5.644158 CPU seconds; adding this successful independent replay gives **5.668495 measured CPU seconds**. Adding the separately measured calibration portion gives 5.723002 seconds. These are measured subtotals, not complete totals: the unmeasured failed bodies, failed reviewer invocation, startup, and inspection remain excluded.

## Frozen input

| Artifact | SHA-256 |
|---|---|
| Producer | `a3f9a67f39776ca446c45f8015b5c40ba36631d24632b42b61664586425395fe` |
| Probe result | `6297c2b9c4d47e8d29de6d1851810b13a3be7defa6249609f02b2e4a6119233b` |
| Guided result | `0fad83db0c439997a4a1f79d571ebe495019d1479052165d38422bac103e6ead` |
| Retrospective source | `c572338114eed7ac18db9573bf563ca6a2001542ceec2e2d8c5fabb5dd8a9b62` |
| Retrospective result | `b397f713195a25c1c952629d87d85389c4a17f4d6aa722adad099a3de5559974` |

Every pinned dependency was compared with the current file. No earlier source, result, or other-unit file was edited by the reviewer. To regenerate the review JSON deliberately from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache uv run --no-project python research/weighted-template-counterexample/work/two-mark-residual-review.py
```

Its runtime and review-result hash can change on replay; the mathematical comparisons and frozen input hashes must remain consistent.
