# Cross-row clone review

## Decision and scope

**PASS.** The complete [primary note](row-cross-row-clone.md) correctly distinguishes the three specified lower-blue images from the top-red image. For `(0,0)` paired with `(1,0)` or `(1,1)`, the literal graph estimates supply all premises of the retained scalar theorem, which excludes improvement for arbitrary legal deleted sublinks and outgoing, mixed, and new-only choices. For the pair `(0,0),(1,2)`, the stronger mixed estimate fails; the sharp replacement, excluded rational coefficient point, and exact optimal support-completion rule are all correct. That last actual family remains open in this note.

The reviewed primary SHA-256 is `caeb76758b18659b8a5667126c428b7f900715ef19ca9eb572aa397def61d723`.

Lacia read the complete [entry](../ENTRY.md), final primary bytes, literal `present()` source, and retained [top-clone geometry](row-two-label-outgoing.md), [distinct-clone scalar proof](row-distinct-clone-outgoing.md), and [exact two-label criterion](row-two-label-low-score.md). The audit covers the physical graph tables, induced-score estimates, precise scalar transfer, natural pullbacks, sharp intersection bound, rational arithmetic and infeasibility, and all repeated-label completion cases. Separate hand reviewers checked the literal graphs and the completion proof independently, returning PASS. The final primary differs from the initially reviewed version only by the neutral review-link handoff sentence.

No mathematical program, enumeration program, source import, AST processing, compilation, formula generation, solver, proof checker, receiver, or historical replay was used. Only this new review is written by its author. No actual improving template, full-route matrix conclusion, or new mathematical execution allocation follows from this review.

## Literal lower-blue graph

The complete `J^0` table agrees with the actual predicate, including its final color deletion and loops. For a 0/1 pair, the repeated column containing the blue image permits the directional case only when the column-zero old endpoint is below row zero; a column-one endpoint in row zero then triggers the final deletion. Thus both endpoints must have row at least one. For a 0/2 pair, the column-zero endpoint must instead be the top-red cell `(0,0)`. A 1/2 pair uses all three columns and is always present.

Within column zero, the one-column color test gives exactly the row pairs `01,02,03,22,23`. Within column one, the directional rule and final deletion leave only `00,01,02,03`. Within column two, the upper repeated-column position must be blue, giving `11,12,13,33`. Coincident row pairs are retained as loops; they are not treated as ordinary edges.

All three displayed cross-row matrix types follow from this table. Their five ones and row/column degree multiset `{1,2,2}` are correct. The within-row graph in every physical row is a path on three cells with exactly one loop at a leaf. In row zero its two ordinary edges are 0/2 and 1/2, with the loop at column one; in the other rows the ordinary path is 0/1/2, with the loop determined by the displayed within-column relations.

Simultaneous cyclic column rotation gives the other two containing graphs while preserving physical row order. The argument never replaces a lower-blue image by a top-red one through a row permutation.

## Induced square and scalar transfer

For a row with two selected cells, either an ordinary path edge or the loop on one of the two nonadjacent leaves contributes at least one squared row mass. All three selected cells have ordered score five, exceeding the required four. The cross-row matrices have no all-zero two-by-two submatrix, and every two-by-three or three-by-two submatrix has at least three ones. These facts give the claimed `(k−1)(l−1)` cross-pair lower bound for `k,l∈{2,3}`; the full three-by-three case has five ones and also satisfies it.

After rows with at most one selected cell are ignored, the within-row and doubled cross-row contributions sum to at least `d²`, where `d=∑(k_r−1)_+z_r`. Since `(w(U)−S)_+≤d`, equation (1) follows. This argument retains the ordered factor two for ordinary pairs and factor one for loops. The outgoing-square deletion clauses then give equation (2) for arbitrary actual sublinks, not merely for the natural pullbacks.

For phase zero, the intersection is exactly the complete join of `X_2` with `X_1∪{(0,0)}`, plus the column-one star and loop at `(0,1)`. Its other column-zero cells are isolated. In the primary's notation, `(M−h)(M−e)≥0` gives the first product bound. The second follows from `d≤H=2S−M`. This proves the stronger coefficient `2(S+A)` in equation (3), and hence the required coefficient `2S`.

For phase one, every 0/2 pair belongs to both containing graphs because the lower image contributes the third column. The retained complete-bipartite estimate therefore proves equation (4), regardless of any additional intersection edges.

Every full clone has score `5S²` at homogeneous row masses. Thus its sublinks have nonnegative deficits. On an actual mixed support, each common pair, including a common loop, must be deleted from at least one link. This gives the mixed deficit bound. Together with the individual bounds, actual support caps at `3S`, `p+q≤1`, and the relevant outgoing/mixed disjointness when p or q is present, these are exactly the normalized relaxation hypotheses proved sufficient in the retained distinct-clone scalar theorem. That proof does not require the stronger packing inequality or the specific top-row image locations after those hypotheses are established. Its transfer to phases zero and one is therefore valid for all positive homogeneous old masses and all positive new masses.

## Natural pullback and free support

The outgoing and mixed supports in all three rows of the pullback table check directly from the literal triples. The new-only indicators are respectively `(p,q)=(0,1),(0,0),(1,0)`. The top image always has outgoing support `X_2`; the lower image has the stated top cell together with the indicated lower column. Every outgoing mass is S. The mixed masses are exactly `2S−A`, `S+A`, and `2S`.

These are actual legal controls: mapping both new labels to their specified old images sends every four-label multiset to an old multiset having an absent face. This proves the repeated-label cases as well as distinct-label legality.

For phase zero, the intersection loop excludes `(0,1)` from any independent mixed support. Removing that cell leaves a complete bipartite nonisolated graph with side masses S and S, plus isolated mass H. The exact maximum without deletion is therefore `S+H=2S−A`, attained by the displayed support. This maximum is specific to that phase.

## Hard intersection and sharp coefficient

Rotating the lower-blue table and intersecting with the fixed top graph gives precisely the two components and isolated cell stated for phase two. The components have side masses `(H,H)` and `(S,A)`, and the isolated cell has mass A. There are no common loops. The maximum independent mixed mass is `H+S+A=2S`, attained by `X_0∪X_1`. The individual induced-score bounds likewise make S the maximum free outgoing mass, attained by the natural outgoing supports.

The full-set score is `2H²+2AS=2S²−2AH`, strictly below `2S²` because A and H are positive. At unit row masses, it is 26 rather than 32. Thus the failed stronger estimate is disproved by an actual old subset, not by an arbitrary scalar choice.

For equation (6), the intersection score is exactly `2xy+2be`. The elementary inequality `xy≥H(x+y−H)` is valid because x and y are each at most H. If the top column-two cell is absent, the mass bound in the primary immediately gives the required estimate. If it is present, the remaining difference is at least `H²+(A−H)b`. Its minimum on `0≤b≤A+H` is `min(H²,A²)>0`. The nonpositive-excess case is covered by the nonnegative score. This proves the bound for every actual subset.

The subset `V\{(0,2)}` has excess mass H and score `2H²`, so the coefficient `2H` is sharp at each fixed positive homogeneous mass vector. Adding the lower column-two cells to the natural mixed support creates exactly the common lower 0/2 rectangle. Deleting that rectangle from one link repairs the mixed clauses, as stated; the source correctly leaves outgoing and new-only constraints to the separate completion rule.

## Rational point and private obstruction

The proposed coefficient point satisfies the stated separate necessary inequalities: `36/49≤3/4`, the weaker mixed bound, and the exact full-set equality `δ_x+δ_y=3/2`. The example row masses sum to one with `A=H=1/2`; two top-row cells plus all three row-three cells have mass `13/7`. That observation does not assert feasibility of the desired outgoing selections.

At equal new fractions, the coefficients are exactly `r=3/4`, `H_coef=144/7`, and `G_coef=5`. At `t=72/35`, the quadratic bracket equals `891/980`; multiplication gives the displayed positive value `16038/8575`. Each individual one-label coefficient is `36/7`, whose square is strictly below `540·3/4`. Thus the point is cooperative at the coefficient level while both individual global tests remain nonimproving.

Its literal infeasibility proof is sound. Positive old masses and `T=3` force the mixed support to be the full old set. Equality in the total intersection deletion cost then permits neither a private deletion nor a double deletion of a common pair: every ordered pair coefficient is positive. The outgoing support of y must therefore be independent in `J\I`, including its loops.

The private graph description checks against the literal tables. Its complete 0/1 join permits selection from at most one of those two columns. Their exact independent masses are H and `A+R`; the latter excludes the blue loops. Within column two, the red row-two loop is forbidden and the remaining graph is a star with center mass A and leaf mass B, giving maximum `max(A,B)`. There are no private cross-pairs to the selected first column. Hence the exact independence mass is `R+2max(A,B)=S+|A−B|`.

At `A=H=1/2`, positivity of the lower row masses gives `B=1/2−R<A` and `R<1/2`, so this maximum is `1+R<3/2`. It is incompatible with `D_y=13/7`. The argument excludes the formal point for every positive lower-row split, not only the illustrated rational one. The primary correctly rejects its positive margin as a density certificate.

## Exact support completion

The completion rule covers all four-label multisets:

* With no new label, the retained old template supplies legality. With one new label, the old-pair link remains a sublink of its legal full clone link.
* Multisets `xxij` and `yyij`, including `i=j`, are exactly the outgoing-square constraints handled by the first deletion step.
* Multisets `xyij`, including `i=j`, are exactly the common-pair constraints on the mixed square. The second step leaves no common pair retained in both links there.
* Multisets `xxyi` and `xyyi` impose precisely the stated disjointness conditions when p or q is present. The multiset `xxyy` imposes `p+q≤1`.
* All remaining shapes with at least three new labels contain an absent `xxx` or `yyy` face.

Deleting an additional old-pair edge never damages the inherited one-new-label legality. Thus the remaining common-pair deletion decisions are independent once the actual supports and new-only choices are fixed.

The first two terms in equation (11) count the individually forced outgoing deletions, including a common pair twice when both outgoing squares force its deletion. Inclusion–exclusion gives exactly the common pairs in `C²` outside the union of those two squares. For each such unordered pair, its ordered coefficient is `2w_iw_j` if ordinary or `w_i²` if a loop. At least one deletion is required, and its minimum weighted cost is that coefficient times `min(α,β)`. Choosing the cheaper link attains all these minima simultaneously. This proves both legality and optimality, with arbitrary tie breaking.

For completeness, the full-clone score identity applies to any fixed old image: `∂K_0/∂w_v=3W_v`, cyclic column symmetry makes the three cell derivatives in one homogeneous row equal, and their sum is `45S²`. Hence `W_v=5S²`. Substituting the optimal deficit into the retained exact numerator and expanding `Q=3S+α+β` gives equation (12), with every repeated-label coefficient intact.

At fixed actual supports, positive masses, and new-only indicators, conditions (10) are necessary for legality and the construction makes them sufficient within the two containing clone links. Formula (11) minimizes deletion cost and therefore maximizes the numerator at fixed total mass. Consequently a positive value in (12) is equivalent to existence of an improving completion in that prescribed family; if any other completion improves, the optimal one does too. The statement concerns actual subsets rather than arbitrary support-mass vectors. No positive actual instance is supplied.

The final scope is accurate: two specified column phases close, the third retains a different unresolved construction problem, and the exact completion formula provides a legal representation for future analysis without authorizing an execution or claiming a counterexample.
