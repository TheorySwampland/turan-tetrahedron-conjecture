# Flow realization and optimal tournament stability

## Status

The counterexample objective remains open on 2026-09-12. The best verified limiting density remains exactly \(5/9\). This continuation establishes an exact two-group flow criterion, the optimal universal tournament stability coefficient, an exact high-moment energy frontier, and twelve arbitrary-support two-type exclusions. A bounded measurement of the next seven-label layer gives a concrete reason to prioritize the analytic route before a bulk enumeration.

The [entry](../ENTRY.md) and [statement](../input/statement.md) retain the complete strict-counterexample objective. The [preceding report](three-missing-report.md) remains a historical checkpoint. None of the new aggregate criteria or failed searches is a counterexample certificate.

## Exact two-group feasibility

For two weighted groups with positive masses \(h,H\), second moments \(0<Q_X\le h^2\), \(0<Q_Y\le H^2\), and directed cross flow \(A\in[0,hH]\), the [new theorem](../work/two-type-flow.md) completely characterizes finite real realizability of these five numbers.

If either normalized second moment is at most \(1/2\), every \(A\in[0,hH]\) is realizable. Otherwise set

\[
\alpha=\frac{h+\sqrt{2Q_X-h^2}}2,
\qquad
\beta=\frac{H+\sqrt{2Q_Y-H^2}}2.
\]

The exact allowed set is

\[
A\in[0,hH-\alpha\beta]\ \cup\ [\alpha\beta,hH].
\]

Necessity follows from the unique heavy atom in each group. Sufficiency uses a continuous construction with at most three labels per group in the high-moment case; explicit finite moment splitting handles the other case. A rational quartic test decides the criterion exactly, including its radical boundary. The [independent review](../work/two-type-flow-review.md) verifies the proof, the decision procedure, and the constructions.

This result specifies masses, second moments, and flow. It does not prescribe cubic moments, attain a score-energy bound, or guarantee rational weights at exactly the same data. It removes an aggregate feasibility uncertainty for two types, while leaving their coupled energy problem open.

Pairwise sufficiency fails for three groups. In the [exact obstruction](../work/two-type-flow-joint.md), each group has mass one and second moment \(17/25\). Flows \(A_{12}=A_{23}=16/25\) force all three groups to have atom weights \((4/5,1/5)\). The prescribed \(A_{13}=7/10\) then cannot be a subset sum of the four cross products, even though every pair separately satisfies the complete two-group criterion. Tight flow constraints can therefore force distributions that must be propagated to other pairs.

## Optimal stability and exact frontier

For a weighted tournament, let \(h=\sum_iw_i>0\), \(Q=\sum_iw_i^2\), \(R=\sum_iw_i^3\), and \(d_i\) be each label's outgoing weighted score. The [optimal stability theorem](../work/tournament-moment-frontier.md) is

\[
R+3\sum_iw_id_i^2
\ge\frac49h^3+\frac{5}{4h}\left(Q-\frac{h^2}{3}\right)^2.
\]

The coefficient \(5/4\) is best possible because a singleton attains equality. The only other equality case, after deleting zero weights, is the balanced directed three-cycle. The preceding coefficient was \(3/4\); the new proof strengthens the one-heavy-atom variance estimate and controls large atoms by reversing incoming arcs to make them sources. Its two-heavy case gives the still stronger coefficient \(27/16\).

For normalized weights and \(3/5\le q=Q/h^2\le1\), the exact minimum of the normalized energy is

\[
\Phi(q)=\frac{1+3q-3(1-q)\sqrt{2q-1}}4.
\]

Its optimizer has two positive atoms, with the larger pointing to the smaller; the endpoint \(q=1\) has one atom. The proof makes the largest weight a source and minimizes an explicit derivative bound over its feasible mass interval. At \(q=29/50\), an exact three-atom transitive example beats the proposed two-atom formula, so the frontier cannot simply be extended downward. No exact frontier on the intervening middle-moment interval is claimed.

The implementation returns exact rational lower bounds, using the new stability term and six rational tangents to the high-moment frontier. It also supplies exact algebraic comparison functions. These internal-energy bounds can replace their predecessors in each type or partition while preserving the original core offset. They do not by themselves prove the adjacent-pair density bound.

## Two-type structural exclusion

For exactly two adjacent missing pairs \(ab,ac\), with \(b\to c\), the [new structural theorem](../work/adjacent-two-type.md) excludes twelve of the twenty-eight unordered pairs of positive tail incidence types. The number of labels within either type is unrestricted, and all internal and cross-type orientations are allowed.

Eleven pairs admit a safe missing-arc addition because \(a\) or \(c\) has no positive tail outneighbor. The pair \(000/101\) is also excluded: an exact interchange of the \(a,c\) weights arranges a favorable order, and every optimal shared or private repair then permits a legal arc addition without decreasing density. All resulting templates reduce to the arbitrary-support matching theorem. These are bounds for actual templates; no corresponding exclusion of every formal relaxation point is asserted.

Conditional repair and weight-transfer screens further restrict \(010/101\) and \(001/101\). For \(000/111\), collapsing the core gives a complete tournament plus the exact gain

\[
\max_{x+y+z=s}3yz(2x+y-2v)=\frac49(s-v)_+^3,
\]

where \(v=h_{111}\). Completion arguments exclude \(s\le v\) and \(s\ge7v\).

The remaining collapsed estimate needs more score information. An exact point with \(s=2/5\), \(h_{000}=4/15\), and \(h_{111}=1/3\) gives a weak upper value \(5/9+1/30375\), even with the optimal stability coefficient and an attained cubic moment. The actual legal five-label realization has density \(5/9-239/30375\). The omitted conditional-variance energy is exactly \(16/2025\). The full singleton partition already detects this gap; the example obstructs only the explicitly weaker collapsed estimate.

## Seven-label feasibility and resource

The [four-missing-pair feasibility record](../work/seven-label-four-missing-feasibility.md) completely catalogs ten missing-graph shapes and 159,872 orientation orbits. Producer classification of just the four-leaf star and fork yields 1,090,444 maximal distinct-edge classes and about 40.9 MB of class data. Eight shapes remain unclassified. The [independent review](../work/seven-label-four-missing-review.md) verifies the catalog, streamed class accounting, sampled literal classification, the full algebraic merge scan, and all 256 pilot certificates with 1,078 quadratic remainders. It does not independently regenerate every maximal class or bound either whole family.

The initial exporter created a full temporary serialization and reached 371,146,752 resident bytes, exceeding its 300 MB allocation. A subsequent progress-reporting failure left no complete CPU timer. Both failures and the original source are preserved; the accounting conservatively charges that attempt 25 CPU seconds. The replacement streams records and stays below 48 MB. The total conservative producer charge is 30.223680 CPU seconds, and the independent review used 2.817358 seconds with about 79 MB peak memory. No bulk certificate run followed the failure. Small-sample projections of roughly 195 and 1,447 CPU seconds for the two families alone support the decision to prioritize structural reductions.

The analytic work required small exact checks rather than a new heuristic campaign. The flow theorem, joint obstruction, and their two independent runs used 0.366878 recorded CPU seconds. The optimal-stability producer's two complete runs used 0.785066 seconds. The two-type producer's two complete checks and preliminary diagnostic used 0.537977 seconds. Their linked notes retain independent audit costs, source hashes, exact fixtures, and replay instructions. No native solver or new dependency was used.

## Remaining frontier

The complete support exclusions are unchanged: at most six positive labels are excluded, and a counterexample on exactly seven positive labels needs at least four missing pairs. Rational weights still require primitive denominator at least twelve under the earlier finite-bound premises. The new feasibility batch does not advance the complete seven-label theorem.

Within the exactly-two-adjacent-missing-pair class, a counterexample now needs at least two positive tail types; if it uses exactly two, their pair must be among the sixteen remaining patterns and satisfy the new exact flow criterion. The next analytic priority is compatible score energy on those pairs. The full \(000/111\) exclusion is equivalent to the unproved marked-tournament target

\[
S\ge\frac49N^3+\frac49(s-d_{\rm mark})_+^3,
\]

where \(S=R+3\sum_iw_id_i^2\), a marked vertex has weight \(s\) and outgoing score \(d_{\rm mark}\), and the tournament has total weight \(N\). Exact core optimization proves the equivalence, not the inequality. This gives a concrete next target alongside the private-repair cases of \(001/101\) and \(010/101\). The collapsed obstruction shows why retaining the marked scores matters. For more types, the joint-flow example identifies a separate consistency problem even after every pair has passed its exact criterion.
