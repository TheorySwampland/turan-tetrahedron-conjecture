# Fon-der-Flaass construction

This route searches a structured subclass of the unit's legal weighted templates. It found no counterexample. The accompanying [program](fdf_search.py) provides the exact translation, a seeded search, and checks against the full multiset receiver. The [result](fdf-result.json) records every completed run and the [best candidate](fdf-candidate.json) is an ordinary unit-format template.

## Source

The construction was checked directly against Razborov, *On the Fon-der-Flaass Interpretation of Extremal Examples for Turán's (3,4)-problem*, [arXiv:1008.4707v1](https://arxiv.org/html/1008.4707v1), §2, Fact 2, opened 2026-09-11. Its convention is complementary to this unit: an FDF triple has an isolated vertex or a vertex of outdegree two. Complementing gives the edges used below. The source requires exclusion of **induced** directed four-cycles.

Theorem 2.3 excludes a strict gain for complete multipartite underlying graphs and for weighted underlying density at least \(2/3-\varepsilon\), for some positive absolute \(\varepsilon\). The numerical value of that constant is not supplied by the theorem statement. Thus nonmultipartite support with density below \(2/3\) is a necessary search direction, but a numerical cap below \(2/3\) alone does not certify that every tested point is outside the theorem's density hypothesis.

## Exact translation

Let \(D\) be an oriented graph on the labels: no loops and no opposite arcs. Give label \(i\) positive integer weight \(z_i\), with \(Q=\sum_i z_i\). Include the repeated edge \(aab\) exactly when \(a\to b\). Include a distinct-label triple exactly when its restriction in \(D\) has neither an isolated vertex nor a vertex of outdegree two. The possible included types are a directed path with two arcs, an inward two-arc star, and a directed triangle.

**Proposition.** This template satisfies the full four-label multiset condition if and only if \(D\) contains no induced directed four-cycle.

**Proof.** For a four-set of distinct labels to have all four triples included, every vertex must have outdegree at most one. Otherwise its two outneighbors give an excluded source triple. Every vertex must have underlying degree at least two. Otherwise its two nonneighbors give an excluded isolated-vertex triple. These conditions bound the number of arcs above and below by four, respectively. Equality forces every vertex to have indegree and outdegree one. An oriented graph on four vertices with these degrees is precisely a directed four-cycle. Conversely, every triple of an induced directed four-cycle is a directed two-arc path and is included.

For repeated labels, \(aaaa\) and \(aaab\) have an absent \(aaa\) face. A violation on \(aabb\) would require both opposite arcs. A violation on \(aabc\) would require \(a\to b\), \(a\to c\), and \(abc\), but the first two arcs exclude the third edge. These cases exhaust the full condition. ∎

The translation matches the oriented blowup into independent vertex classes. For two actual vertices of label \(a\) and one of label \(b\), an arc \(a\to b\) gives an inward star and hence an included triple; the reverse arc gives an excluded source. Three vertices in one class are isolated and excluded. Consequently the unit's ordinary simple hypergraph blowups are precisely the complements of these oriented blowups' FDF images. The proposition and the [existing exact receiver](template.py) establish their \(K_4^{(3)}\)-freeness, including repeated labels. Their limiting density is the unit's \(K/Q^3\), not the finite density on the labels.

## Score identity

Define integer weighted degrees

\[
g_i=\sum_{j:\,ij\in E(D^{\mathrm{und}})}z_j,
\qquad d_i=\sum_{i\to j}z_j,
\qquad h_i=g_i-d_i,
\]

and let \(T\) be the sum of \(z_az_bz_c\) over underlying triangles. Then

\[
K=3\sum_i z_i(g_i^2-d_i^2)-12T.
\]

**Proof.** Terms supported on two labels give \(3z_a^2z_b\) for each arc \(a\to b\). For three distinct labels, divide the coefficient by \(6z_az_bz_c\). The result is the number of underlying two-edge wedges, minus the number of outgoing two-edge wedges, minus twice the indicator of an underlying triangle. Its value is one precisely for the three included orientation types, and zero otherwise. This is exactly the unit's density polynomial. ∎

The underlying graph's limiting density is

\[
\rho=\frac{\sum_i z_i g_i}{Q^2}.
\]

The program also records the limiting density \(p_1\) of triples spanning exactly one underlying edge. The underlying support is complete multipartite exactly when \(p_1=0\): absence of an induced single-edge triple says that nonadjacency, together with equality, is an equivalence relation. Since every searched weight is positive, \(p_1>0\) witnesses that the entire oriented blowup lies outside the complete multipartite hypothesis.

## Pair change

Let \(c_{ab}\) be the total weight of common underlying neighbors of \(a,b\), with every quantity evaluated before a proposed change. Direct subtraction of the score identity gives the following exact numerator changes:

| Change | \(\Delta K/(3z_az_b)\) |
| --- | --- |
| Add \(a\to b\) at a missing pair | \(2h_a+2g_b+z_a-4c_{ab}\) |
| Delete \(a\to b\) | \(-2h_a-2g_b+z_a+4c_{ab}\) |
| Reverse \(a\to b\) | \(2(d_a-d_b)-z_a-z_b\) |

For example, deletion reduces the neighbor masses at both endpoints, reduces only \(d_a\), and removes exactly the underlying triangles with common-neighbor mass \(c_{ab}\). These are polynomial identities even when the modified orientation acquires an induced directed four-cycle; legality must still be checked separately.

**Corollary.** Suppose an oriented complete tripartite source has three part masses \(Q/3\) and every vertex has outgoing mass \(Q/3\). Every change to the state of one pair strictly decreases its FDF-complement density at fixed positive weights.

**Proof.** For an existing cross-part arc, \(g_b=2Q/3\), \(h_a=Q/3\), and \(c_{ab}=Q/3\). Deleting it changes \(K\) by \(3z_az_b(z_a-2Q/3)<0\). A missing pair lies within one part, so \(c_{ab}=2Q/3\); adding either orientation has the same negative form, with the chosen tail's weight. Reversing an arc changes \(K\) by \(-3z_az_b(z_a+z_b)<0\). Each label weighs at most its part mass \(Q/3\), which makes the first two inequalities strict. ∎

This includes all symmetric finite Kostochka threshold seeds used here. Assign label \(v\) color \(v\bmod3\), coordinate \(x_v=(-1)^{\lfloor v/3\rfloor+1}(\lfloor v/3\rfloor+1)\), and orient a cross-color pair cyclically or anticyclically according to the sign of \(x_a+x_b\). Negative coordinates are odd and positive coordinates are even, so no sum is zero. Equal coordinate-weight distributions in all three colors give each vertex exactly one outgoing neighbor of each coordinate among the two other colors, hence outgoing mass \(Q/3\). The score identity gives exact density \(5/9\).

The corollary gives a mechanism-level obstacle to merely changing the equality seed: every such seed has a strict loss for every individual pair mutation. A successful escape within this construction class requires coordinated changes, weight changes, or an annealing path through lower-density states. The result is restricted to this FDF source class and these moves; it does not exclude arbitrary nearby templates or a global counterexample.

## Campaign

The deterministic campaign uses \(9,12,15\) labels, two seeds per setting, three initializations, two weight regimes, and three density caps, giving 108 runs of 8,000 proposal iterations each. The caps are \(16/25=0.64\), \(1307/2000=0.6535\), and \(133/200=0.665\). Each run starts with integer weights 12 at every label. Uniform runs keep those weights fixed; weighted runs transfer one, two, or three units while keeping every weight between 4 and 28 and total weight \(Q=12m\).

The initializations are cyclic tripartite, acyclic random-order, and Kostochka threshold orientations. Edges are removed as needed to satisfy the density cap. Every removal is checked for induced directed four-cycles, since removal of a chord can create an induced forbidden cycle in a general threshold orientation. Subsequent proposals change one pair state or transfer weight. The temperature schedule repeats after \(\lfloor8000/3\rfloor=2666\) iterations, giving three full cooling cycles and two terminal iterations at high temperature. Scoring and density-cap tests use exact integers; floating arithmetic is used only for annealing acceptance probabilities. Every feasible nonmultipartite proposal can update the saved candidate, including one subsequently rejected by annealing.

All saved candidates satisfy \(p_1>0\), all labels have positive mass, and the full multiset receiver is run on every run's saved best. The source theorem's unknown \(\varepsilon\) prevents identifying a numerical interval guaranteed to escape its second hypothesis. The campaign therefore records actual \(\rho\) and \(p_1\), rather than claiming that each tested template is outside every known bound. This is a bounded heuristic search, with neither exhaustive graph coverage nor global weight optimization.

Reproduce the recorded campaign from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run python research/weighted-template-counterexample/work/fdf_search.py --sizes 9 12 15 --seeds 0 1 --steps 8000 --caps 16/25 1307/2000 133/200 --output research/weighted-template-counterexample/work/fdf-result.json
```

The result stores source SHA-256, interpreter/platform, CPU time, all seeds, proposal counts and rejection counts, and each saved orientation and weight vector. Every orientation reconstructs its template through the explicit translation. The full best template is also stored separately for reception with `template.py`. Preliminary runs and an interrupted larger draft campaign are not additional completed evidence and are not included in the 108-run count.

The recorded run used 57.54 CPU seconds and accepted 151,606 proposals. No saved candidate has positive exact margin. Each cap's best arose from a Kostochka initialization with weight moves:

| Cap | Label count | Exact density | Actual \(\rho\) | \(p_1\) | \(9K-5Q^3\) |
| --- | --- | --- | --- | --- | --- |
| \(16/25\) | 12 | \(547315/995328\) | \(6619/10368\) | \(47/31104\) | \(-152415\) |
| \(1307/2000\) | 15 | \(357863/648000\) | \(3521/5400\) | \(49/24300\) | \(-173097\) |
| \(133/200\) | 12 | \(551101/995328\) | \(2297/3456\) | \(11/7776\) | \(-50193\) |

The best has \(Q=144\), \(K=1653303\), and passes all 1,365 four-label multisets. Its exact deficit below \(5/9\) is \(1859/995328\). This is an exploratory candidate, not an improvement over the retained \(5/9\) construction.

## Check

Calibration enumerates all 760 oriented graphs through four labels. The legal counts are 1 of 1, 3 of 3, 27 of 27, and 723 of 729, respectively. Every translation's complete multiset legality agrees with induced directed-four-cycle exclusion, and its score agrees with the polynomial identity. Exact pair-change identities are checked for every pair and both replacement states throughout the same enumeration, for 8,916 checks. Balanced Kostochka seeds on 6, 9, 12, and 15 labels additionally return exact density \(5/9\).

An independent review derived the legality equivalence, the score identity, and the threshold initializer argument without relying on search output. It also checked the pair-change table and strict-loss corollary algebraically. It identified a candidate-recording gap in a draft: rejected feasible nonmultipartite proposals were not saved when the current state was multipartite. The final code saves such proposals before rollback and also records an eligible initial state; the reviewer confirmed both changes. All reported campaign data uses this corrected behavior.

## Remaining direction

The route preserves ordinary tetrahedron legality through a tractable induced-cycle predicate and allows source graphs beyond complete multipartite support. Its main restriction is that every eligible FDF triple is prescribed by the orientation. General legal templates can also include certain triples with an isolated source-graph vertex, subject to the ordinary four-set covering problem. Using the recorded nonmultipartite orientations as seeds for that broader covering problem, or proposing coordinated orientation changes guided by the exact pair deltas, would test freedoms not resolved by this campaign.
