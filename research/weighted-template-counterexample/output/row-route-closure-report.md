# Fixed row-route closure report

## Result

The fixed one-label homogeneous-row route is completely nonimproving. Retain every old edge of the ordered twelve-label RBRB seed, give the three cells in row i equal nonnegative mass `z_i`, put `S=∑z_i`, and add one label x through any legal old-pair link L. When every outgoing repeated-new-label edge `xxi` is omitted,

\[
W_L(z)\le5S^2
\qquad\text{for every actual legal }L\text{ and every }z_i\ge0.
\tag{1}
\]

The bound is exact: the retained top-red clone link has score `5S²`. This proves the maximum link value, without classifying every equality link. If x has positive mass t, its complete extension margin satisfies

\[
9K-5Q^3
=27t(W_L-5S^2)-45St^2-5t^3
\le-45St^2-5t^3<0.
\tag{2}
\]

The old seed has total mass `3S` and numerator `15S³`; these identities and the clone score are retained in the [old mass mechanism](../work/row-mass-mechanism.md) and [clone proof](../work/row-two-label-outgoing.md). Zero row masses follow from the accepted proper-support closure or continuity, and the all-zero old vector also satisfies (1)–(2).

This closes the precise route that remained open in the [structural extension report](row-structural-extension-report.md). It does **not** exclude arbitrary outgoing edges, unequal cell masses within an old row, changes to old permissions, or general cooperative extensions. The ordinary asymptotic counterexample objective remains unresolved, and the best actual verified limiting density remains `5/9`.

All new derivations in this continuation were done by hand and independently reviewed. The assembled theorem retains earlier finite computational premises, especially the complete crossing-sum-thirty-four exclusion giving `B≤33`; the full route theorem is not presented as independent of that evidence. No new mathematical execution or historical certificate replay occurred.

## Complete structural assembly

Suppose an actual L violated (1). The accepted [proper-support theorem](../work/row-triple-closure.md) forces a negative direction with all four row masses positive. The retained [full-support reduction](../work/row-four-support.md) and [boundary report](row-crossing-34-report.md) give positive integral deficits `d_i=5-a_i∈{1,…,5}`, positive semidefinite proper principal matrices of `C=5J-A`, strict pair determinants, crossing counts at most seven, and `B≤33`. Every crossing triangle has sum at most eighteen. A seven edge has endpoint deficits five and at least three. These are improving-candidate conditions, not universal legality bounds.

The negative-entry graph joins row pairs with `C_ij<0`, equivalently `b_ij≥6`. Every four-vertex graph falls into the following complete division.

| Negative graph | Accepted exclusion |
| --- | --- |
| Disconnected | Proper-support forms and nonnegative cross-component coefficients |
| Connected forest | Complete path and weighted-star reduction, followed by the literal all-six star theorem |
| Connected with a cycle and no triangle | Complete chordless four-cycle theorem, including every placement of sixes and sevens |
| Contains a triangle | Complete all-six triangle attachment reduction, followed by the new literal target exclusion |

The first two rows are the [preceding forest proof](../work/row-negative-forest.md) and [literal star theorem](../work/row-star-six-boundary.md), both already independently reviewed. A connected cyclic graph on four vertices with no triangle is exactly a chordless four-cycle. A negative triangle must have all three crossings six by the triangle-sum bound. Thus there is no graph type outside the division.

### Chordless four-cycle

The [new cycle proof](../work/row-negative-cycle.md), with [full independent review](../work/row-negative-cycle-review.md), closes the entire third row. For k seven edges and nonnegative C-chords u,v, the crossing sum is `34+k-u-v`, so `u+v≥k+1`. In the all-six case, a positive chord either merges a deficit-one part into a proper support or supplies an explicit sum-of-squares correction. The one low-centered literal implication is used only at its exact deficit pattern.

For cycles containing seven, the incidence cases are one, two adjacent, two disjoint, three, or four seven edges. Endpoint deficits and triangle-forced positive chords give explicit positive semidefinite lower forms in every case. Singular equality cases are retained. Increasing a nonnegative coefficient is used as an orthant comparison, not as a claim that positive semidefiniteness of the actual matrix is preserved.

The same note supplies the exact two-part criterion for the all-six cycle: if `m(a,b,c)` is the minimum quadratic value at unit total mass in a two-coordinate part, then the full form is copositive exactly when the product of its two part minima is at least one. Endpoint minima are included explicitly. No old `B=34` zero-chord target list or new enumeration is needed for the positive-chord closure.

### All-six triangle and fourth row

The [complete attachment proof](../work/row-triangle-attachment.md), with [full review](../work/row-triangle-attachment-review.md), first retains the precise literal exclusions of the singular 043, 224, and 333 faces. Every actual all-six face then has positive definite deficit matrix and, after sorting, dominates `(1,3,4)` or `(2,2,3)`.

If `(c_1,c_2,c_3)` is the fourth row's C-coupling, `∑c_i=33-B≥0` and every pair sum is at least minus two. The complete connected attachment division is `(-1,-1,v≥2)`, `(-1,u,v)` with nonnegative u,v of sum at least one, or `(-2,u,v)` with their sum at least two. Positive-pair mass merging closes the first case. Explicit Schur bounds close every seven attachment. Completing squares in the one-six case leaves exactly

\[
C_*=\begin{pmatrix}
1&-1&-1&-1\\
-1&4&-1&1\\
-1&-1&3&0\\
-1&1&0&2
\end{pmatrix}
\tag{3}
\]

in role order `(H,X,O,Q)`. Its internal counts are `(4,1,2,3)`, crossing sum 33, and unit score 76. Every proper principal is positive definite, its full determinant is minus one, and `C_*(8,2,3,3)ᵀ=(0,0,-1,0)ᵀ`. Thus it is a real formal obstruction to an aggregate copositivity proof; no literal realization is inferred from those data. Its distinct deficits give 24 labeled placements.

The independent [four-row literal theorem](../work/row-four-two-three-extension.md), with [full review](../work/row-four-two-three-extension-review.md), proves

\[
a_H=4,\quad a_Q=3,\quad a_O=2,\quad
b_{HQ}=b_{HO}=b_{HX}=b_{OX}=6
\quad\Longrightarrow\quad b_{QO}\le4.
\tag{4}
\]

X's interior and QX are unrestricted. Matrix (3) has QO equal to five, so (4) excludes every placement. The complete proof retains a local phase with a two-loop O that supplies only four QO zeros; the actual fourth row forces four OX zeros and closes that exception. It does not assume a false stronger three-row implication. The other P/E and ordinary/three-loop cases are covered with complete literal witnesses and final-deletion checks.

All four graph classes are therefore incompatible with a negative nonnegative-mass direction. This proves (1), and the exact polynomial proves (2). The final [assembly review](../work/row-route-closure-report-review.md) checks this implication separately from the constituent reviews.

## Independent ordinary-pair capacity

The [availability theorem](../work/row-cycle-pair-tradeoff.md), with [full review](../work/row-cycle-pair-tradeoff-review.md), gives a separate unconditional description of an actual all-six row triangle. Let `p_i` count individually available ordinary internal bits after fixing its exact crossings. Its integral capacity is bounded by a permutation of `(2,0,0)` or by `(1,1,1)`. The proof first excludes availability of all three ordinary bits through exact cover equality, then uses a strengthened E-center witness with unrestricted third-row interior.

For selected ordinary-pair counts `m_i` and arbitrary nonnegative weights `w_i`,

\[
\sum_{i\in T}m_iw_i
\le\max\left(2\max_{i\in T}w_i,\ \sum_{i\in T}w_i\right).
\tag{5}
\]

An explicit weighted edge-cover certificate proves this exact support value of the capacity relaxation. Taking `w_i=z_i²` bounds ordinary internal mass. Several triangles can share such certificates; no capacity premise is assigned to an edge outside those triangles.

The same note proves the actual diagonal envelopes `(4,2,1)` or `(3,3,2)` directly from literal rules and the retained face exclusions, without assuming proper-principal copositivity. Hence `∑1/(6-a_i)≤19/20`, giving

\[
z_T^{\mathsf T}C_Tz_T\ge\frac{S_T^2}{19},
\qquad S_T=\sum_{i\in T}z_i.
\tag{6}
\]

Its internal sum is at most eight and uniform ordered score at most 44. The constant is sharp for the stated aggregate envelope; optimality over actual links is not asserted. Two actual isolated row-pair controls show why these triangle restrictions cannot be transferred to a single six edge or a five chord.

The new full-route bound also removes one separate premise from the [earlier up-to-six cooperation corollary](../work/row-three-label-deleted-clone.md). Suppose `S>0`, each of at most six legal old-pair links retains two ordinary pairs per old row, and every outgoing repeated-new-label/old-label edge is omitted. Its individual deficit is now automatically nonnegative by (1). Pairwise row intersection still bounds each mixed support by `2S`; the accepted six-label theorem still bounds the induced new-only template. Such extensions are strictly below threshold for at most five positive inserted masses and nonimproving at six. The row-pair premise and the omitted outgoing edges remain essential; equality at six is not classified. When `S=0`, only the retained new-only nonimprovement conclusion is asserted.

## Construction beyond the closed route

### Cross-row clone pair

The [cross-row clone note](../work/row-cross-row-clone.md), with [full review](../work/row-cross-row-clone-review.md), compares the top-red image `(0,0)` with the three blue images `(1,c)` in the next physical row. The exact lower-blue containing graph has five selected pairs in each row block and satisfies the induced bound `j_c(U)≥(w(U)-S)_+²`.

For `c=0,1`, its common-link score has the `2S` excess-mass lower bound required by the accepted distinct-clone scalar theorem. Thus arbitrary deleted sublinks with all legal outgoing, mixed, and new-only interactions are strictly below threshold for those two specified image pairs, at positive homogeneous old row masses and positive new masses. This is a checked transfer of literal hypotheses, not a permutation of physical rows.

The pair with `c=2` has a different intersection. Put `A=z_0`, `H=S-A`. It is the disjoint union of bipartite components with side masses `(H,H)` and `(S,A)`, plus an isolated top cell. Its sharp universal bound is only `κ(U)≥2H(w(U)-2S)_+`. A positive rational coefficient point satisfies the separate scalar inequalities but fails an actual private-graph independence constraint. The note explicitly rejects it as a template.

For any two fixed clone containing links and prescribed actual outgoing supports `R_x,R_y`, mixed support C, and legal new-only indicators p,q, the note gives the exact optimal deletion rule: delete each outgoing square, then delete each remaining common pair inside C from the cheaper new label. The exact weighted cost is

\[
\begin{aligned}
E={}&\alpha g_x(R_x)+\beta g_y(R_y)\\
&+\min(\alpha,\beta)\bigl[\kappa(C)-\kappa(C\cap R_x)
-\kappa(C\cap R_y)+\kappa(C\cap R_x\cap R_y)\bigr].
\end{aligned}
\tag{7}
\]

Full four-multiset legality and optimality are proved, including loops. This reduces the remaining hard pair to three actual supports and their masses, with an exact numerator and no independent pair-deletion optimization. No positive actual instance has been found.

### Exceptional seed with incoming repeats

The [exceptional-seed note](../work/exceptional-seed-cooperation.md), with [full review](../work/exceptional-seed-cooperation-review.md), proves that two inserted labels with identical complete cross-row links and omitted incoming repeats `xaa,yaa` are strictly below `5/9`, allowing every legal outgoing, mixed, and new-only choice and any legal old six-label template. The accepted arbitrary-weight six-label theorem supplies the old numerator bound; the proof does not require the old cyclic completion. An exact legality classification and a strictly negative scalar discriminant close the whole specified family.

Allowing incoming repeats creates a different actual construction. Starting from the cyclic old completion, each incoming edge `xaa` is paired with deletion of the old repeat from a to its opposite-row successor. Outgoing edges may saturate one row outside the incoming set. The complete repeated-label classification proves legality, and the note gives an exact attained maximum over these permissions at fixed weights.

A convex weight transfer proves that any improving choice in this family must have a strictly beneficial incoming alternative in each of the three old columns. If a column is missing, an endpoint has at least the numerator and at most six positive labels, where the retained theorem applies. A further exact merge condition and the equal-old-weight case are also closed. Beneficial support in all three columns with unequal old weights remains open, as do broader old-repeat choices and two-label mechanisms with incoming edges.

### Exact remaining one-label test

For a general outgoing support R on the same old seed, retain an actual legal link L and include `xxi` exactly for `i∈R`. The complete extension is legal precisely when L has no selected pair inside `R²`, including loops, with `xxx` omitted. The one-new-label clauses are already those of L; the two-new-label clauses give exactly that independent-support condition.

Put `D=w(R)`, `δ=5S²-W_L≥0`, and `H_1=27D-45S`. The exact margin is

\[
F(t)=t[-27\delta+H_1t-5t^2].
\tag{8}
\]

For fixed actual supports and old masses, some positive inserted mass improves if and only if

\[
D>\frac{5S}{3},\qquad (27D-45S)^2>540\delta.
\tag{9}
\]

The full-route theorem supplies `δ≥0`, so a nonpositive linear interaction cannot improve. Otherwise the positive concave quadratic has a positive value exactly under the strict discriminant condition. This is a remaining exact construction test, not an exclusion of arbitrary outgoing supports. No actual pair L,R meeting (9) has been obtained here.

## Evidence, cost, and next direction

The six new primary notes have complete independent hand reviews; the literal attachment additionally received a second full audit. The report's graph assembly, density conversion, corollary, and remaining outgoing test receive their own final review. The [ledger](../work/row-route-closure-ledger.json) pins the new source/review pairs, direct retained premises, and this report without cyclic self-pins.

This continuation used hand derivation, direct source reading, metadata checks, and scoped Git commits. It opened no mathematical execution allocation and performed no mathematical program invocation, formula generation, model import, AST processing, compilation, solver, proof checker, candidate receiver, or historical replay. No new mathematical CPU/RSS interval or runtime archive is claimed. Preparation and review costs are not described as zero. Earlier finite results remain at their committed evidence and original scope; their runtime is not counted again.

Each commit uses explicit frozen paths inside this research unit and preserves concurrent writes. The completed fixed-route exclusion changes the next action: another search over arbitrary row weights for a single link without outgoing repeats cannot produce a counterexample. Concrete remaining mechanisms are the actual outgoing-support test (9), the distinct cross-row clone pair with its exact support completion (7), and the exceptional seed's three-column incoming family. Unequal within-row masses, modified old permissions, larger cooperation, and other seed families remain within the full exploration objective. The ordinary strict-density counterexample has not been constructed or ruled out.
