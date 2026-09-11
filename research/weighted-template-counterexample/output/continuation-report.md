# Weighted-template continuation report

## Status

The strict counterexample objective remains unresolved on 2026-09-11. The best fully checked limiting density remains \(5/9\), attained by the [three-class baseline](turan-three-class.json). No retained object satisfies \(9K>5Q^3\). This continuation establishes new support and denominator exclusions, gives exact formulas for several remaining classes, and records searches that did not produce an improvement.

The task in [ENTRY.md](../ENTRY.md) concerns ordinary simple tetrahedron-free three-uniform hypergraphs and their asymptotic density. Every proposed finite template still requires the complete four-label-multiset check, exact integer score, and the [ordinary blow-up argument](../work/foundation.md). The unrestricted finite-template representation remains sufficient for a strict refutation: a sufficiently large finite member of any supercritical ordinary family gives an equal-weight, distinct-edge-only template with \(6|E|/n^3>5/9\).

The [first campaign report](report.md) records the foundation, four-label exclusion, original weighted search and baseline repair obstruction. Its numerical scope is historical; the results below extend it.

## Arbitrary-weight support exclusion

**Every admissible template on at most five positive-weight labels has density at most \(5/9\), for arbitrary real weights.**

The proof covers all 27,589 maximal labeled five-label templates, forming 254 isomorphism classes. The [classification](../work/five-label-classification.md) enumerates partial pair orientations first and maximal compatible distinct-edge sets second. An [independent implementation](../work/five-label-review.md) reverses that order and obtains the same complete family and permutation orbits. Monotonicity in the edge set reduces every legal template to one of those classes.

The [weight certificate](../work/five-label-bound.md) uses convex merging in 45 classes, the weighted tournament theorem in 12, and minimum-weight subtraction in 197. In the subtraction argument, the resulting boundary template has support at most four and its remaining deficit is a quadratic in nonnegative variables. All 761 integer quadratic matrices are certified exactly. Independent review regenerates the matrices by differentiation and verifies copositivity by a different principal-system criterion, including singular cases. This is a proof over the real simplex; a finite weight grid is not its basis.

Separately, the complete five-positive-label grid at totals \(5\le Q\le30\) examined 36,196,524 representative/weight pairs. Every exact maximum agrees with balanced cyclic macro weights. The [grid record](../work/five-label-grid.json) supplies attaining templates and exact margins. This denominator-specific optimum statement is limited to that positive-support grid.

## Exact finite certificate

The [SAT route](../work/exact-solver.md) optimizes all allowed edges at fixed integer weights. It encodes the full multiset condition directly and the integer objective with a weighted unary totalizer. Equal-weight symmetry comparisons preserve an orbit representative. Its optional distinct-only and prescribed-outdegree modes have separate, explicit scopes.

Nine retained compressed DRAT proofs have been independently replayed against regenerated CNFs. The [review](../work/exact-solver-review.md) also checks the weighted encoding and symmetry against exhaustive small-instance enumeration, and verifies the degree restrictions. Together with counting reductions, these establish:

| Uniform labels | Exact maximum \(K\) | Exact limiting density |
| ---: | ---: | --- |
| 7 | 186 | \(186/343\) |
| 8 | 279 | \(279/512\) |
| 9 | 405 | \(5/9\) |

The seven-label optimum has a direct certificate. The eight-label proof combines induced-subtemplate averaging and the distinct-edge bound with a single certified degree branch. The nine-label bound then follows by averaging. The [cloning argument](../work/exact-solver-review.md) replaces an integer weight by that many unit labels and preserves both multiset legality and \(K\). Thus these results, with the earlier finite exclusions, rule out every primitive denominator \(Q\le9\), irrespective of the original number of zero-weight labels.

Five selected nonuniform weight vectors also have exact certified optima, at totals 9, 10 and 11. They do not constitute a complete search of those weight totals. The [manifest](../work/exact-solver-result.json) preserves every run's scope, source version, hashes, timing and status.

Four native solver attempts ended UNKNOWN. These include the direct eight-label threshold attempt, subsequently resolved by the counting decomposition, and both distinct-only ten-label attempts. A timeout supplies no upper bound. The published result used next resolves the denominator-ten question through a separate dependency, while the native solver statuses remain unchanged.

## Published finite bound and transfer

The ordinary extremal number on ten vertices is 75. This follows from the finite formula and the explicit statement of verification through thirteen vertices in [Frohmader, *More Constructions for Turán's (3,4)-Conjecture*, arXiv:0806.4208v1, §1](https://arxiv.org/html/0806.4208v1). Sidorenko's survey independently attributes the ten-vertex case to Stanton and Bate; the [transfer note](../work/finite-bound-transfer.md) records this source trail. The original finite search is a literature dependency and has not been independently reproduced here.

For a full uniform ten-label template, let \(A\) count repeated edges, \(T\) count distinct edges, and \(W=A+2T=K/3\). Its distinct-edge part is an ordinary tetrahedron-free hypergraph, so \(T\le75\). Let \(d_i^+\) be the repeated-edge outdegrees. Each outgoing two-star forces a different triple absent, and the integer inequality \(\binom d2\ge3d-6\) gives

\[
S=\sum_i\binom{d_i^+}{2}\ge3A-60,
\qquad W\le A+2(120-S)\le360-5A.
\]

Also \(W\le A+150\). Adding the former inequality to five copies of the latter yields \(6W\le1110\), hence

\[
K\le555,\qquad F\le\frac{111}{200}<\frac59.
\]

Independent review confirmed the transfer. Cloning therefore extends the exclusion to every primitive denominator \(Q\le10\). This is an upper bound, not a claim that a ten-label template attains \(K=555\). Combined with the other results, a counterexample must have **at least six positive-weight labels, at least two missing pairs, and primitive denominator at least eleven**.

The same integer relaxation, using published ordinary bounds through thirteen vertices and induced-subgraph averaging thereafter, does not exclude any size from eleven through twenty. At eleven labels it leaves only \(A=43,T=102\) above the density threshold. This forces ten outdegrees equal to four and one equal to three, with every absent distinct triple arising from an outgoing two-star. The [exact scan](../work/finite-bound-transfer-result.json) records this next finite branch. No native solver was run on that branch.

## Missing-pair structure

Orient \(i\to j\) when the repeated edge \(iij\) is present. A missing pair has neither orientation. The existing tournament theorem excludes complete orientations at every support size. The [one-missing-pair extension](../work/missing-pair.md) uses the complete multipartite case of Razborov's Fon-der-Flaass theorem, with an explicit transfer covering repeated labels and real-weight limits. Consequently any strict counterexample needs at least two missing pairs among its positive-weight labels.

For a missing matching, the conflicting eligible tetrahedra are precisely directed four-cycles on two missing pairs. Their possible deleted triples are disjoint between conflicts. Writing \(s_P\) for the singleton or pair part masses and \(d_i=\sum_{i\to j}w_j\), the optimal density at fixed orientation and weights is exactly

\[
F_{\max}=1-\sum_Ps_P^3-3\sum_iw_id_i^2
-6\sum_{C}\min_{v\in C}\prod_{u\in C\setminus\{v\}}w_u.
\]

Part-moment inequalities exclude all cases with at most one part of mass greater than \(1/3\). They also exclude two heavy parts when one part's weighted mean outscore is at least the other part's mass. A possible matching counterexample therefore requires two heavy parts, both mean scores below the other mass, and a directed four-cycle.

With exactly two adjacent missing pairs \(ab,ac\), all conflict clauses share \(abc\), and their other triples are disjoint. The optimal repair has a two-branch formula, also proved in the missing-pair note. The eligible triple \(abc\) has an isolated source vertex, so this class can use triples absent from the Fon-der-Flaass complement. This is a concrete additional degree of freedom, but the accompanying exact deletion cost may consume its gain.

These covering formulas have independent combinatorial review and persistent exhaustive checks on small orientations. They optimize the distinct-edge set exactly at fixed orientation and weights. Their subsequent weight searches remain heuristic.

## Search finding and obstacle

Four six-label runs over all orientations with a perfect missing matching or two adjacent missing pairs examined 24,576 orientation cases, with local weight ascent and exact cover repair. None exceeded \(5/9\). Exhausting orientations does not exhaust their real weights.

The [matching-remainder campaign](../work/matching_survivor.md) then targeted the necessary conditions above at 6, 8 and 10 positive labels, using \(Q=3600\). It evaluated 11,486,442 states; every objective evaluation could update the incumbent, including rejected moves. All six saved incumbents passed independent reconstruction and full reception. No candidate exceeded \(5/9\).

The best state under the basic screen has a twin pair and merges to five labels, where the new theorem already applies. A separate incumbent escapes the stronger Jensen bound even after paying its exact cycle-deletion cost. It has no twin pair, weights \((1197,26,1203,1,1172,1)\), and

\[
F=\frac{959994661}{1728000000}
=\frac59-\frac{5339}{1728000000}.
\]

The upper bound from the part moments and deletion cost exceeds \(5/9\) by approximately \(1.75\times10^{-9}\), while three times the weighted outscore variance is approximately \(3.09\times10^{-6}\). The variance accounts exactly for the gap between that relaxation and the actual density. Thus the simplest moment bound leaves a real gap, but this candidate does not supply a supercritical mechanism; even its saturation density is below \(5/9\).

The [oriented-graph campaign](../work/fdf-search.md) separately checked the full Fon-der-Flaass translation and ran 108 seeded searches on 9, 12 and 15 labels. Its best exact density is \(551101/995328\), below the threshold. The source is nonmultipartite and passes the induced directed-four-cycle condition. Razborov's separate high-density obstruction has an unspecified positive \(\varepsilon\), so the numerical source-density caps do not certify that every sampled source escapes it.

Exact pair-change formulas also prove that any single source-pair addition, deletion or reversal at a balanced outregular tripartite seed strictly lowers density at fixed positive weights. This includes the symmetric Kostochka seeds tested here. Together with the earlier single-hyperedge repair obstruction, it explains why immediate local departures from equality are unproductive in these neighborhoods.

## Continuation priority

The most useful next structural target is the interaction between outscore variance and the exact cycle-deletion penalty in the matching remainder. The saved six-label state shows where the Jensen relaxation stops proving the bound, and supplies exact data for a stronger inequality. A proof covering this remainder would exclude an arbitrary-size class; increasing the same local-search budget has lower evident value.

A complementary target is the adjacent-missing-pair formula, where the shared isolated-source triple supplies a different mechanism. Analyze its two repair branches with exact weight inequalities, or optimize their full cubic with certified bounds. Neither class is known to contain a counterexample.

For unrestricted templates, the exact all-edge encoder can test proposals without relying on deletion-only repair. Future use should combine a concrete structural decomposition or a new candidate with bounded native runs. The eleven-label degree branch above is one such concrete target. The ten-label timeouts, resolved through literature and counting instead, show that blindly increasing label count is already expensive for this encoding.

The support-six classification is another possible route: the five-label proof suggests searching for subtraction directions and exact quadratic certificates, but exhaustive classification is substantially larger. A targeted certificate search on promising maximal six-label classes would provide information before committing to full enumeration. No six-label arbitrary-weight exclusion is currently claimed.

## Resource and provenance

All work and commits remain inside this research unit. Commits stage explicit completed paths and preserve concurrent work. Inputs and repository instruction files are unchanged. Standard-library Python runs through `uv`; exact SAT work additionally uses native CaDiCaL 3.0.1 and DRAT-trim at the source revision recorded in its manifest. No paid compute was used.

Every native solve was limited to at most 120 wall seconds. The solver route used 479.06 solver CPU seconds and 54.82 CPU seconds for its original checks and local retained-proof replays, totaling 533.88; independent review and Python overhead are separately excluded from that total. The retained compressed proofs occupy 5,929,370 bytes. The positive five-label grid used 16.32 CPU seconds, the oriented-graph suite 57.54, and the sequential matching-remainder suite 138.64. Additional small classification, pilot and independent review runs are described in their notes. All recorded searches are terminal.

These are bounded, reproducible advances toward the original objective. They neither furnish a strict counterexample nor prove the unrestricted tetrahedron density conjecture.
