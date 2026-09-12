# Tail collapse and insertion exclusion

## Status

The strict counterexample objective remains open. The best verified limiting density is still \(5/9\). This continuation closes the full adjacent-pair families \(010/111\) and \(001/100\), bringing the complete two-type count to twenty-two of twenty-eight. It also proves the entire three-type family \(\{001,110,111\}\), with arbitrary finite support, nonnegative real weights, and arbitrary orientations within and between the tail groups.

The new three-type theorem supplies transformations for the general designated-arc model. Combined with incoming variance, they exclude every such template when the outgoing tail mass satisfies \(p\le12s/25\), or the second endpoint weight satisfies \(z\ge s/2\). Further results strengthen incoming-moment bounds and exclude broad repeated and distinct insertion families. An actual \(100/111\) construction shows that several previously promising proof methods still fail, even with the optimal variance coefficient; its density remains below \(5/9\).

The [previous report](optimal-variance-report.md) records the state at commit 27918b0. The [entry](../ENTRY.md) retains the unchanged requirement of a strict ordinary simple-hypergraph improvement. All new results below are exclusions or method diagnostics, and none is presented as that improvement.

## Two complete pair families

The [\(010/111\) theorem](../work/reverse-tail.md), with [independent review](../work/reverse-tail-review.md), uses an actual twin collapse. Write core weights as \((x,y,z)\), with missing pairs \(ab,ac\) and core arc \(b\to c\). Deleting \(b\) and merging \(a,c\) gives a complete tournament \(R\), of mass \(r\), preserving every tail arc. Legal eligible saturation has numerator

\[
F_{\rm sat}=F_R+3y(y+2x)(r-x).
\]

The exact deficit identity is

\[
\frac59(y+r)^3-F_{\rm sat}
=S_R-\frac49r^3
+6y\left(x-\frac r2+\frac y4\right)^2
+\frac{y}{72}(13y^2+12yr+12r^2).
\]

All terms are nonnegative. The bound is strict whenever \(y>0\), including degenerate remaining masses. At positive total mass, equality requires \(y=0\), a balanced positive directed triangle after the actual merge, and retention of all positive-weight eligible triples. Eleven fixed fixtures check both identities and all positive-total receiver objects; zero-total cases are handled homogeneously.

The [\(001/100\) theorem](../work/complementary-extremizer.md), with [independent review](../work/complementary-extremizer-review.md), completes the earlier extremizer restriction. Suppose a counterexample exists, maximize over a fixed finite support cap, and then minimize positive support. Call the two tail groups \(I=001\), \(P=100\). The old legal comparisons force \(x\le z\) and a transitive \(P\)-tail with superincreasing weights.

A stationary deletion identity now rules out two positive \(P\)-labels: deleting a core label into the last \(P\)-label and deleting the first \(P\)-label into the last yield incompatible strict inequalities. Thus \(P\) is a singleton. Further stationary identities imply that its outgoing \(I\)-mass is below \(x\), while the total \(I\)-mass is below twice an appropriate common outside score.

The proof then compresses actual labels in sequence. First compress the \(I\)-labels pointing to \(P\). Next split the opposite subgroup by its incidence to the surviving label and compress each resulting class. Each step preserves the necessary actual outside incidences and increases the numerator at the selected extremizer. At most three \(I\)-labels remain, along with one \(P\)-label and the three core labels. The established seven-label theorem for two missing pairs gives the contradiction. This is a complete arbitrary-support exclusion; it does not assume that group moments or directed flows can be independently realized.

The previous actual strict interior core maximum remains a valid obstruction to reducing by core weights alone. The new proof uses stationary deletion and actual tail compression to overcome that obstruction. The fixed calibration includes a legal eleven-label example reduced to seven labels by four strict compression steps; seven strict steps occur across the full fixture set.

## Complete mixed endpoint family

In the [three-type endpoint theorem](../work/triple-endpoint.md), collapse the equal-incidence core pair to a tournament vertex \(M\), of weight \(s\), with designated arc \(M\to c\), where \(c\) has weight \(z\). Let \(I=001\) have mass \(u\), and let \(P=110\cup111\) have mass \(p\). Retain both the actual flow \(X=W_{I\to P}\) and the mass \(v\) of type \(110\):

\[
0\le X\le up,\qquad 0\le v\le p.
\]

When \(s>p>0,z>0\), the optimized inverse split has numerator \(N^3-S+3zp^2\). It is enough to show \(S\ge4N^3/9+3zp^2\). Zero and endpoint cases reduce to earlier matching and tournament theorems.

For \(u\le p/2\), a matching-boundary shift has positive derivative. For \(p/2\le u\le2s\), an actual group-energy inequality gives a two-variable atom expression after a threshold correction for an outgoing group with small external mean. The correction proves a lower bound by a feasible rectangle minimum, without asserting that fractional flows between two atoms are realizable.

Every possible minimum is covered. Corners are actual four-label tournaments with five-label inverse splits. One incidence face has a strictly negative inward derivative. The lower flow face has a complete analytic inequality, including its boundary and Taylor extension. The upper flow face has a square plus thirty-one positive coefficients. The alternating face follows from a ternary gap identity and concavity on its full KKT interval. Interior stationary points lie in three exhaustive cones with forty-five, sixty-one, and forty-two positive coefficients, supplemented where needed by nonnegative squares.

For \(u>2s\), the incoming group incurs the explicit stability loss \(u(5u-9s)^2/45\). The earlier incoming-variance bound covers small \(z\). Elsewhere only the entire alternating face or the open upper flow face can minimize the rectangle expression. An earlier dominant-group certificate handles the whole alternating face after the loss, including its corners; a new thirty-five-coefficient certificate handles the upper face.

The [external assembly review](../work/triple-endpoint-external-review.md) checks all reductions, feasible domains, real cone coverage, and large-group boundaries. Eight exact invocations retain every intermediate expansion and the completed identities. Six fixed actual tournaments check conversion and legality on 1,497 multisets. A negative unconstrained minimum has negative flow and is retained only as a diagnostic. An actual mixed-incidence example is worse under either uniform-incidence switch, explaining why merely comparing the two already closed boundaries would not prove this family.

This new family and the earlier \(\{000,110,111\}\) family have all their two-type subsets already counted. Neither adds an extra pair to the total of twenty-two.

## General designated-arc restriction

The [incoming-profile theorem](../work/incoming-profile.md), with [independent review](../work/incoming-profile-review.md), retains actual incoming concentration and outgoing flow. Let incoming groups \(C=001,D=000\) have masses \(q,v\), with \(u=q+v\), and keep outgoing mass \(p\). Define

\[
W=Q_I-2A_{I\to P}-2zv,\qquad h=u+p.
\]

The condition \(W\le h^2/5\) proves strict monotonicity of the target gap as \(s\) increases beyond \(p\). In particular \(Q_I\le h^2/5\) suffices. This excludes the case where the entire incoming group consists of at least five equally weighted atoms, regardless of all other weights and arcs. It also gives the mass-only sufficient condition \(u\le(1+\sqrt5)p/4\). Merely containing five equal atoms along with other heavier incoming atoms does not imply this concentration condition.

The note gives exact necessary and sufficient conditions for two particular fixed-tail shift properties: monotonicity, and domination of the matching boundary. The constant \(1/5\) is optimal for the uniform \(W/h^2\) versions of those properties. Actual rational examples show that domination can hold without monotonicity, and that neither property is universal. These method limitations do not give a negative actual target gap.

The incoming variance now uses two score thresholds. With \(\delta=s-p\), its exact mean-free floor is

\[
V_{\rm in}=
\begin{cases}
\dfrac{su\delta^2+2sv\delta z+v(s+q)z^2}{s+u},& vz\le s\delta,\\[6pt]
\dfrac{sv(\delta+z)^2}{s+v},& vz\ge s\delta.
\end{cases}
\]

The sufficient condition \(\beta_*V_{\rm in}\ge3z\delta^2\) proves the strict target. A displayed actual fixture passes this new two-level estimate while failing the earlier one-level estimate, even at a rational upper bound on \(\beta_*\). The accompanying [subset analysis](../work/incoming-subset.md) gives exact endpoint comparisons and structural restrictions on a minimizing incidence assignment; it does not treat those restrictions as properties of every input.

The new [common incoming flip theorem](../work/common-incoming-flip.md), with [independent review](../work/common-incoming-flip-review.md), uses the complete three-type result to cover another region. For \(D\), let \(J_D\) be its weighted outgoing score inside the tail, excluding \(M,c\). Reversing all \(D\to M\) arcs produces type \(110\), with exact numerator gain

\[
3\{v[s^2-sv-2p(s-z)]+2sJ_D\}.
\]

The transformation keeps the original optimized core weights \((p,s-p,z)\). It applies the full target-family theorem even when the new outgoing mass \(p+v\) reaches or exceeds \(s\). A second exact comparison reverses all \(D\to c\) arcs to produce type \(001\). Both gains retain the actual internal moment and directed flow.

For a mass-only consequence, the first flip covers small \(v\); the floor \(sv(\delta+z)^2/(s+v)\) covers large \(v\). Their exact interval overlap is a rational polynomial condition. At coefficient two, a positive quadratic-discriminant certificate proves overlap for every \(z\) if \(p\le12s/25\). The intervals also overlap for every \(p<s\) if \(z\ge s/2\). Thus a strict designated-arc counterexample must satisfy

\[
\frac{12}{25}s<p<s,\qquad 0<z<\frac s2.
\]

It must have both incoming types \(000,001\) positive, fail both exact flip gains, and fail all earlier applicable bounds. These are necessary restrictions, not an assertion that the remaining conjunction has an actual realization or that the rational constant is optimal.

## Insertion exclusion

The [mixed repeated-insertion theorem](../work/mixed-insertion-frontier.md), with [independent review](../work/mixed-insertion-frontier-review.md), treats arbitrary positive label weights at equal cyclic macroclass totals \(s\). At a center of weight \(x\), a genuinely cheaper spoke repair has target mass \(t<x/2\). Every such modification is nonimproving if all spoke centers satisfy \(t\le x/3\), and strictly losing if a spoke is present. This continuous theorem subsumes the old strict-spoke check at macro totals \((4,4,4)\).

A separate bound uses the incoming reverse mass \(U_C\) from common centers. If each spoke satisfies \(U_C\le s-x/2\), the move is again strictly losing when a spoke is present. A positive balanced mixed move therefore needs a spoke with

\[
x/3<t<x/2
\]

and a spoke receiving \(U_C>s-x/2\ge s/2\). These may be different spokes. A complete three-common-center chain with one spoke is also excluded. A retained actual template passes these two new scalar screens but belongs to the excluded chain family; its numerator change is negative. It shows why a common-center subtotal cannot always be assumed nonpositive in a mixed repair.

The [distinct-insertion theorem](../work/distinct-insertion-frontier.md), with [independent review and replay](../work/distinct-insertion-frontier-review.md), proves two further conclusions.

* At equal macroclass totals, every coalition of new edges lying wholly within individual macroclasses strictly loses density if its inserted numerator is positive, allowing both repeated and distinct inserted edges and every deletion repair that retains them. A weighted pair-cover charge has strict slack after zero-weight labels are removed.
* At arbitrary macroclass totals and arbitrary nonnegative real weights, every coalition of missing distinct triples sharing one fixed pair leaves density at most \(5/9\), under every repair. Same-class fixed pairs reduce by an exact seven-group formula and a legal transfer to six groups, or to a dominating repeated-center construction. Cross-class fixed pairs have a direct six-group reduction.

The repeated-center dominator is a different legal construction, not a literal quotient of the original fan. The six-label theorem applies to each actual reduced construction. Five fixed unbalanced fans have positive numerator change relative to their own baseline but still stay below \(5/9\); this distinguishes local improvement from the required absolute density improvement.

Nine prescribed repaired instances and their group maps are retained. A separate verifier reconstructs the edge sets, exact charges, transfers, and all 817 nonconstant fine-label positions. It checks 31 receiver occurrences on 8,604 multisets without importing the producer. The finite hitting-set optimization in the producer is not independently replayed; its source is reviewed, while the verifier independently checks the actual repairs and quantitative bounds.

## Actual obstruction to completion methods

The full \(100/111\) family remains open. The [majority-tail construction](../work/majority-tail.md), with [independent audit](../work/majority-tail-review.md), gives an actual arbitrary-support family on which several proposed proof routes fail simultaneously.

The core weights are \((2,2,1)\). Type \(100\) is one atom of weight two; type \(111\) is any finite tournament of total mass two, with all its labels pointing to the \(100\)-atom. An exact completed square proves that the prescribed core is the unique global maximum at fixed core total five, for every such internal tournament. Thus every different core distribution, including every core boundary, lowers the numerator.

Elementary bounds on the actual internal moments give

\[
F\le390,\qquad N=9,\qquad
\frac{F}{N^3}\le\frac{130}{243}
=\frac59-\frac5{243}.
\]

All four direct one-pair completions have fixed positive payments. Even using their exact actual variances and the optimal coefficient \(\beta_*\), the joint moment-and-variance lower estimate is uniformly below the required payment in each case. This is a limitation of that estimate; the actual completion deficits are larger than the payments.

Eight individually specified transformations into already closed families also strictly lower the numerator, including their exact repair costs when needed. The record does not rule out other transformations, sequences with intermediate loss, or stronger estimates. Five fixed internal tournaments yield 65 complete receiver objects and 13,858 multiset checks. An independent all-four symbolic verifier and a separate full fixture replay both pass, with every original record preserved.

## Resource and assembly

The eight work groups use small exact checks and analytic proofs. No prior search campaign was resumed. No broad parameter scan, heuristic optimization, native solver, or package installation ran in this continuation. The distinct-insertion producer solves only the nine named finite repair instances; its bounded hitting-set work is included in that producer's resource reading.

| Work group | Recorded process CPU seconds | Peak RSS bytes | Mathematical invocation |
| --- | ---: | ---: | --- |
| Complete \(010/111\) | 0.028630 | 23,265,280 | One producer; independent analytic and source review. |
| Incoming profile and subset | 0.038170 | 26,394,624 | One producer; independent analytic and source review. |
| Complete \(001/100\) | 0.064288 | 27,328,512 | One producer; independent analytic and source review. |
| Balanced mixed insertion | 0.161286 | 37,109,760 | One producer; independent analytic and source review. |
| Internal and common-pair insertion | 0.092045 | 28,459,008 | One producer and one independent verifier. |
| Majority-tail method obstruction | 0.101904 | 23,871,488 | Producer, independent all-four algebra, and separate fixture replay. |
| Complete three-type endpoint | 0.203610 | 22,691,840 | Eight exact invocations; independent analytic and source assembly review. |
| Common incoming flip | 0.044352 | 27,230,208 | One producer; independent analytic and source review. |

The eight groups total 0.734285 recorded process CPU seconds across eighteen mathematical invocations. These are snapshots before export and teardown, not precise totals of all tool or investigation time. Calibration intervals are included rather than added again. External whole-process readings for the distinct-insertion checks are separately retained in that route's ledger. The flip checker verifies eight polynomial identities and thirty actual inverse-template objects on 7,563 multisets.

Each route stayed within its declared five-CPU-second mathematical allowance and approximately 200 MB measured resident memory, with one worker per invocation. The complementary route specifies 200 MiB; other exact caps and wrapper placements are stated in the respective notes. No mathematical invocation failed. Preliminary negative polynomial coefficients and infeasible scalar minima are retained as diagnostics, not erased as failed searches. The common-incoming checker had a six-variable helper mismatch corrected during source review before its first execution.

Natural commits name the frozen paths explicitly and exclude concurrent work. The root entry and project instruction files remain unchanged. The [independent assembly audit](../work/tail-collapse-assembly-review.md) checks this report and README against the final sources and records without rerunning mathematical producers.

## Remaining task

The six unexcluded two-type pairs are

\[
011/100,\quad011/101,\quad011/110,\quad
011/111,\quad100/111,\quad101/110.
\]

Both full three-type families \(\{000,110,111\}\) and \(\{001,110,111\}\) are excluded. Other multiple-type families, more general overlapping missing graphs, balanced mixed repairs outside the new conditions, and unbalanced or mixed repeated/distinct insertion patterns remain open.

The global necessary conditions are unchanged: at least seven positive labels; at least four missing pairs on exactly seven positive labels; and primitive rational denominator at least twelve under the previously recorded finite-bound premises. A designated-arc counterexample, which inverse-splits to exactly two adjacent missing pairs, needs at least eight positive labels in that inverse template.

Future residual analysis should incorporate the new incoming moment, two-level variance, both common-incoming flips, and the complete three-type theorem. A positive scalar relaxation still requires an actual common realization of its weights, moments, and flows. A successful outcome remains a complete legal construction with density strictly greater than \(5/9\) and its ordinary simple-hypergraph blow-up argument.
