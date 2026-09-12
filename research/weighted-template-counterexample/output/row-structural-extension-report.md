# Structural extension report

## Result

Every improving candidate in the fixed one-label RBRB route must now have a **connected negative-entry graph containing a cycle**, and must retain a quantitatively significant ordinary internal-pair contribution. The complete forest exclusion and a uniform loop-only deficit are hand results, with independent full reviews. Separate arguments close three deleted links of one specified clone, up to six links retaining the row-pair intersection property, and two specified distinct top-clone links with arbitrary outgoing edges.

The ordinary strict-density counterexample objective remains unresolved. The best actual verified limiting density remains `5/9`; no new improving template was received. The [preceding boundary report](row-crossing-34-report.md) retains `B≤33`, unit score at most 77, and at most two saturated crossing triangles for improvement. This continuation adds structural restrictions without changing those numerical upper bounds.

The fixed route retains all old edges of the twelve-label ordered RBRB seed, gives the three cells in row i equal mass `z_i`, and adds one label through an old-pair link while omitting every `xxi`. Write `S=∑z_i`, `A=(a_i,b_ij)` for its row-count matrix, `W_L=zᵀAz`, `C=5J−A`, and `B=∑_{i<j}b_ij`. Ordinary internal pairs contribute twice and selected old-label loops contribute once to each diagonal count. The earlier proper-support result forces all four row masses positive under improvement.

## Negative graph must contain a cycle

Join rows i and j in the negative graph precisely when `C_ij<0`, equivalently `b_ij≥6`. Under the retained improving conditions, the edge magnitude `b_ij−5` is one or two. The [complete forest reduction](../work/row-negative-forest.md), with [full independent review](../work/row-negative-forest-review.md), first excludes disconnected graphs: each component is a proper principal support with a nonnegative form, and coefficients between components are nonnegative.

A connected forest on four rows is a path or a star. For paths consisting of crossing-six edges, explicit square decompositions close every positive integral diagonal case. Two centered literal implications supply positive distance-two coefficients in the exceptional low-diagonal cases. A comparison on the nonnegative orthant is not identified with positive semidefiniteness of the actual matrix.

Every forest containing seven also closes. A seven edge has endpoint deficits five and at least three. Eliminating the two endpoint coordinates of a weighted path gives residual diagonal products at least `22/3>4` when its middle edge is seven, or `11/10>1` when an outer edge is seven and its middle edge is six. In a weighted star containing seven, the total leaf Schur cost is strictly less than the hub deficit. These ideal lower tree matrices are positive definite; restoring nonnegative nonedge coefficients proves copositivity on the orthant.

For a star with all three hub crossings six, reciprocal leaf capacities and the same centered implications leave exactly three formal negative matrices:

\[
C_t=\begin{pmatrix}
1&-1&-1&-1\\
-1&2&0&0\\
-1&0&3&0\\
-1&0&0&t
\end{pmatrix},\qquad t=3,4,5.
\]

Their hub internal count is four, their leaf counts are `(3,2,2)`, `(3,2,1)`, or `(3,2,0)`, and every leaf crossing is five. They have `B=33`. Positive integer directions `(6,3,2,2)`, `(12,6,4,3)`, and `(30,15,10,6)` give `C_tw=−e_H`; all proper principals are positive definite. They are valid formal negative targets. Any positive leaf coefficient makes the form copositive, so this list exhausts the forest remainder under the stated filters.

The separate [literal star theorem](../work/row-star-six-boundary.md), with [full review](../work/row-star-six-boundary-review.md), excludes every placement of that remainder. Its stronger unconditional implication is

\[
a_H=4,\quad a_Q=3,\quad a_O=2,\quad
b_{HQ}=b_{HO}=b_{HX}=6
\quad\Longrightarrow\quad
\min(b_{QO},b_{QX},b_{OX})\le4.
\]

The fourth row X has unrestricted internal choices. Complete necessary masks for the two count-four center types and the count-three leaf types reduce the proof to literal old triples forcing five distinct missing pairs in a leaf block. The two cases with only four initial zeros are closed using the actual fourth row. Every physical center position, repeated-label clause, and final color deletion is retained; no row permutation symmetry or actual fixture is presumed.

Together these two proofs exclude the entire negative-forest improving family. Hence the negative graph of any remaining improving candidate is connected and contains a cycle, so at least four crossing counts are at least six. A negative triangle must have all three crossings exactly six, since a seven with two further negative edges would violate the unconditional triangle-sum bound eighteen. Thus a remaining graph contains an all-six triangle, or is the chordless four-cycle with edge counts six or seven. This is a necessary structural division, not a closure of either cyclic family.

The forest note also supplies a general weighted-star criterion retaining singular proper faces. If the leaf block H is positive semidefinite and entrywise nonnegative, the negative hub-edge vector is `−γ` with `γ>0`, and every proper support is nonnegative, noncopositivity is equivalent to `H≻0`, `H⁻¹γ>0`, and `γᵀH⁻¹γ>p`, where p is the hub deficit. A constrained simplex minimum proves the singular and boundary cases explicitly.

## Internal-pair mass and exact completion

The [new internal-completion proof](../work/row-lower-crossing-mechanism.md), with [full review](../work/row-lower-crossing-mechanism-review.md), works independently of the improvement-only diagonal and crossing-sum restrictions. A selected loop forces a missing crossing at each other row. The upper and lower endpoint loop requirements lie in disjoint cyclic-offset permutations, including the exceptional physical color order. Thus every actual link satisfies `b_ij≤9−ℓ_i−ℓ_j`, where `ℓ_i` is its selected loop count.

If the internal selections consist only of loops, `a_i=ℓ_i∈{0,1,2,3}`. This tradeoff and the four unconditional triangle covers give

\[
z^{\mathsf T}Cz\ge\frac{S^2}{32}
\qquad(z_i\ge0).
\]

The proof first establishes the three-row bound `zᵀCz≥∑z_i²`. Scaled diagonal dominance handles crossings at most six, while endpoint contraction handles larger counts. On four rows, maximum crossing seven strengthens the gap to `S²/11`; a crossing eight or nine gives `S²/5`. The constants are sufficient bounds and are not claimed optimal.

For an arbitrary actual link, delete its ordinary internal pairs and retain its loops and crossings. Deletion preserves legality. If `m_i` ordinary pairs were selected in row i, the ordered score decreases by exactly `2m_i z_i²`, giving the universal necessary tradeoff

\[
W_L(z)-5S^2
\le2\sum_i m_i z_i^2-\frac{S^2}{32}.
\]

An improving link therefore requires `∑m_i z_i²>S²/64`; with maximum crossing seven the necessary threshold is `S²/22`. These conditions measure the ordinary-pair contribution at the actual old row masses. A count-two diagonal obtained from two loops cannot be substituted for a count-two diagonal obtained from one ordinary pair in this proof.

The same note solves each local internal completion directly. Fix all 54 exact crossing indicators and check the full three-distinct-row old-edge clauses. An internal bit is available when no two-row clause forbids it. In one row let ℓ count available loops, p count available ordinary pairs, and q count available ordinary pairs whose uniquely conflicting loop is unavailable. The exact maximum is

\[
a^{\max}=\ell+\min(2,p)+\min(2,q).
\]

The within-row constraints are three disjoint loop/pair exclusions and the prohibition on selecting all three ordinary pairs. Selecting an available ordinary pair gains two if its paired loop is unavailable, and one otherwise. Taking the best two gains proves the formula. A fixed signed mask-change ordering gives the retained smallest-integer canonical maximum. The earlier factorization theorem ensures that all four row maxima coexist legally and dominate every completion at every row-mass vector. This is a representation theorem; no crossing classifier was executed.

## Cooperation between clone links

The [three-deleted-clone proof](../work/row-three-label-deleted-clone.md), with [full review](../work/row-three-label-deleted-clone-review.md), excludes three arbitrary sublinks of the same specified top-red clone when all outgoing repeated-new-label/old-label edges are omitted. It permits arbitrary legal mixed and new-only edges and all positive homogeneous old masses and positive new masses.

Let the new mass ratios be α, β, γ, with largest ratio M, and let U be the old mass common to all three mixed supports. Every containing-graph pair inside that support must be deleted from at least two links, yielding weighted deficit `Δ≥(1−M)(U−S)_+²`. The exact margin has the form `t[−27Δ+Ht−G_Nt²]`. Positive interaction requires `U>S` and `M<5/8`. It also forces omission of the distinct new-only triple, whose remaining transitive score bound gives `G_N>1/2`. Consequently `H²<54Δ<108ΔG_N`, ruling out improvement at every positive total new mass. The abstract relaxation explicitly retains the mixed legality implication that a present distinct new-only triple forces empty common mixed support.

A separate corollary in that note covers up to six new labels whenever every old-pair link selects two ordinary pairs per old row and has nonnegative individual deficit at the chosen masses, with outgoing repeated edges omitted. Pairwise row intersection gives every mixed mass at most `2S`. The interaction coefficient is at most `[54(1−1/k)−45]S`, nonpositive for `k≤6`. The accepted arbitrary-weight six-label theorem bounds the induced new-only numerator. The complete extension is strictly below threshold for `k≤5` and nonimproving for `k=6`; equality at six is not classified. Full clone links of arbitrary, possibly different, images satisfy the premises. This corollary uses a retained computational theorem, separately from the elementary three-deleted-clone proof, and no historical certificate was replayed.

The [distinct top-clone theorem](../work/row-distinct-clone-outgoing.md), with [review](../work/row-distinct-clone-outgoing-review.md), addresses two sublinks with images `(0,0)` and `(0,1)`, now allowing arbitrary legal outgoing, mixed, and new-only edges. Their containing-link intersection is the complete bipartite graph between columns zero and two, with column one isolated. A literal pullback control achieves free mixed mass `2S` at zero link deficits, exceeding the common-clone free mixed mass S. It remains strictly nonimproving.

The full family closes through the necessary bounds

\[
\delta_x\ge(D_x-S)_+^2,\qquad
\delta_y\ge(D_y-S)_+^2,\qquad
\delta_x+\delta_y\ge2S(T-2S)_+,
\]

together with outgoing/mixed disjointness when `xxy` or `xyy` is present. A complete coefficient proof treats every positive mass ratio and total mass; an initially limited small-total-mass argument was replaced before acceptance. The proof does not infer realizability of arbitrary coefficient vectors. Other clone-image pairs, links outside these containing graphs, and three deleted links with outgoing edges remain outside the stated closures.

## Construction beyond the fixed row seed

The [bounded literature note](../work/construction-literature-continuation.md), with [source and hand review](../work/construction-literature-continuation-review.md), checked four primary paper versions. It separates ordinary limiting density from uniform density and distinguishes source statements from new deductions.

For a finite family of minimal recursive patterns, mixing within the precise recursive construction definition has value equal to the largest individual recursive Lagrangian. Each individual value already includes recursion. Thus mixing such already bounded patterns supplies no gain; descendant-dependent cross-cell permissions remain outside that application. [Liu–Pikhurko, Lemma 15](https://arxiv.org/html/2212.08636v3).

Frohmader's exceptional seven-vertex seed supplies a concrete construction outside his ordered-row family, without proving that it lies outside every Fon-der-Flaass representation. Its two all-red rows have a new vertex linked to all nine cross-row pairs. [Frohmader, Section 4](https://arxiv.org/html/0806.4208v1). The note completes the old rows by the full cyclic Turán multiset template, omits every old-loop/new-label edge, and allows outgoing edges into one row. Full multiset legality is equivalent to that outgoing-row restriction.

For arbitrary old label weights with row totals U,V and new mass s, the completed template obeys `K≤5(U+V)³/9+6sUV+3s²U`. With `u=U/(U+V)` and `τ=s/(U+V)`, its normalized margin is at most `τ[A+Bτ−5τ²]`, where `A=54u(1−u)−15` and `B=27u−15`. The discriminant is

\[
B^2+20A=-351\left(u-\frac5{13}\right)^2-\frac{300}{13}<0.
\]

This particular completion is strictly below `5/9` whenever the new mass is positive. Its repeated-label permissions and this weighted obstruction are new hand deductions. Changing the old permissions or adding cooperating new labels remains a separate mechanism. The literature note also records the exact complete-multipartite Fon-der-Flaass hypothesis and a deterministic ordinary-density bound of one half for the specified binary palette rule, even with correlated pair colors; neither is asserted to settle the ordinary tetrahedron problem.

## Work record and remaining question

This continuation used hand derivation, bounded primary-source browsing, source inspection, metadata checks, and independent full reviews. **No new mathematical execution was allocated or performed:** no enumeration, model import, AST processing, compilation, formula generation, solver, proof checker, candidate receiver, or historical replay. There is consequently no new mathematical CPU/RSS interval, runtime archive, native status, or unused execution allowance to carry forward. Ordinary preparation and review costs are not described as zero. Earlier finite premises retain their committed evidence and exact scope.

The [ledger](../work/row-structural-extension-ledger.json) pins the new proofs, reviews, report, and directly retained premises; the [assembly review](../work/row-structural-extension-report-review.md) checks their combined deductions. The root commits explicit frozen file lists confined to this research unit while accounting for concurrent writers.

The remaining one-label mechanism must combine a cyclic negative graph, ordinary internal-pair mass above the proved threshold, actual crossing/internal coexistence, and a negative full-support direction, still with `B≤33` and unit score at most 77. Neither the local maximum formula nor these necessary conditions supplies a legal improving example or an exclusion of the cyclic cases. Different clone images and larger or outgoing multi-label mechanisms, altered old repeated-edge permissions, and other seed families also remain open. The full ordinary asymptotic counterexample objective is unchanged.
