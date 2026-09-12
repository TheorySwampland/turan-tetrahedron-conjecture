# Four-row first diagonal loss

## Result and premise

Let A be the count matrix of a legal old-pair link on the fixed RBRB seed. If its diagonal-count multiset is `(3,4,4,4)` and its unit score satisfies

\[
W(\mathbf1)=\mathbf1^{\mathsf T}A\mathbf1\le79,
\tag{1}
\]

then `C=5J-A` is copositive on all four rows. Thus this complete four-row stratum is excluded from the current lower-score target.

The unit-score premise is essential to the aggregate argument below and is used in exactly one graph case. It follows for every actual legal link in this diagonal stratum if we also invoke the retained, proof-checked [unit-score maximum of 80](row-link.md): the diagonal sum is 15, so the integer score `15+2∑b_rs` is odd and hence at most 79. The unconditional structural portion of the argument and this computationally established premise are kept separate. No previous proof was rerun for this note.

Lacia read the complete entry and the [first low-diagonal theorem](row-low-diagonal.md), and independently checked the proposed graph argument with an analytic subagent. The [separate review](row-first-loss-four-review.md) covers all graph types, every position of the low row, and the score premise. No mathematical program, model import, enumeration program, solver, or proof checker was executed. No frozen implementation or previous proof note was changed.

## Two local implications

Call the count-three row low and the other three rows high. The established pair bounds imply `b_rs≤6` for every pair. Consequently C has diagonal two at the low row, diagonal one elsewhere, and integer off-diagonal entries at least minus one.

The preceding structural theorems give the following implication whenever two count-six cross blocks share a **high** center:

\[
b_{ij}=b_{jk}=6,\quad a_j=4
\quad\Longrightarrow\quad b_{ik}\le4.
\tag{2}
\]

If both leaves are high, this is the universal [saturated-star theorem](row-star-frontier.md). If one leaf is low, it follows from the [exact `(3,4,4)` obstruction](row-low-diagonal.md): the high-high count is six, a low-high count is six, and a remaining count at least five would be noncopositive. The legal triple theorem excludes it. This use of that theorem gives the quantitative conclusion `C_ik≥1`, not merely a qualitative assertion about a triple.

Define a graph G on the four rows by placing an edge exactly when `b_rs=6`, equivalently `C_rs=-1`. Every nonedge has `C_rs≥0`. The graph has no triangle: an all-high triangle contradicts the high-row star theorem; a triangle containing the low row contradicts the `(3,4,4)` theorem. A triangle-free graph on at most four vertices is bipartite, since any odd cycle would have length three.

Between different connected components, C is entrywise nonnegative. It therefore suffices to give nonnegative lower bounds on the component forms. Every comparison below is entrywise, so the discarded terms are nonnegative when the row masses are nonnegative.

## Exhaustive graph classification

A connected triangle-free graph on four vertices is a path `P_4`, a star `K_{1,3}`, or a four-cycle `C_4`. Indeed, a degree-three vertex forces an independent neighborhood and hence exactly the star. With maximum degree at most two, connectivity gives a path or a cycle. Smaller connected components are a vertex, an edge, or `P_3`. This covers the seven possible whole-graph shapes: empty, one edge, two disjoint edges, `P_3` with an isolated vertex, `P_4`, `K_{1,3}`, and `C_4`.

For most components H, every pair of distinct vertices in the same bipartition class has a high common neighbor. By (2), the corresponding C entry is at least one. Let `s_H` have alternating signs plus and minus one on H and be zero elsewhere. Then `C_H` dominates `s_H s_Hᵀ` entrywise: diagonal entries are at least one; same-part entries are at least one; and opposite-part entries are at least minus one. If the low row belongs to H, we can also retain its extra diagonal one.

This comparison covers vertices and edges, `P_3` with a high center, `P_4` with the low row at an endpoint, `K_{1,3}` with a high center, and `C_4`. It also covers a component containing only high rows. For the four-cycle, each same-part pair has two common neighbors; at least one is high, so (2) applies even when the other is low.

For clarity, write x for the low mass. If the path is `x-y-z-w`, the bound is

\[
F\ge(x-y+z-w)^2+x^2.
\]

The same formula works for the four-cycle `x-y-z-w-x`. If the star has high center y and leaves x,z,w, use

\[
F\ge(y-x-z-w)^2+x^2.
\]

The component comparison does not cover a low-centered `P_3`, a path whose low row is internal, or a low-centered `K_{1,3}`. Those cases require the following separate bounds.

## Low-centered path

If the only two edges in the low row's component join x to high masses y,z, the high pair is a nonedge. Therefore

\[
F_H\ge2x^2+y^2+z^2-2x(y+z)
=(x-y)^2+(x-z)^2.
\tag{3}
\]

Any fourth isolated row contributes a nonnegative square, and all cross-component entries are nonnegative.

## Path with an internal low row

Let the four-vertex path be `y-x-z-w`, with x low. The high center z in the wedge `x-z-w` gives `C_xw≥1` by (2). The other two nonedges have nonnegative C entries. Thus

\[
\begin{aligned}
F&\ge2x^2+y^2+z^2+w^2-2xy-2xz-2zw+2xw\\
&=(x-y)^2+(x-z+w)^2\ge0.
\end{aligned}
\tag{4}
\]

This case cannot be subsumed under the preceding signed-component comparison: y and z share only the low center x, so their C entry need not be at least one. Formula (4) supplies the missing case without using a score bound.

## Star with a low center

Let x be the center, with high leaves y,z,w. All three center-leaf counts are six, while the three leaf counts are at most five. Write their sum as T. The score is

\[
W(\mathbf1)=15+2(18+T)=51+2T.
\]

Premise (1) gives `T≤14`. Hence at least one leaf pair has count at most four; rename it y,z. Its C entry is at least one, and the other two leaf entries are nonnegative. Consequently

\[
\begin{aligned}
F&\ge2x^2+y^2+z^2+w^2-2x(y+z+w)+2yz\\
&=(x-y-z)^2+(x-w)^2\ge0.
\end{aligned}
\tag{5}
\]

This is the only step that uses (1). The prior graph and triple constraints alone do not imply it. For example, the **formal aggregate matrix** with diagonal `(3,4,4,4)`, all three low-high counts six, and all three high-high counts five satisfies those local constraints. Its C form is negative at `(1,1,1,1)`, with value minus one, and its unit score is 81. This example is not claimed to be realizable by a legal link; the retained score bound excludes it.

Equations (3)–(5), together with the ordinary component bounds, exhaust all graph types and prove the theorem.

## Remaining diagonal boundary

Under the explicit score premise, a minimal negative four-row support must now have diagonal sum at most 14: the previous star theorem excluded `(4,4,4,4)`, and this note excludes the only sum-15 pattern with all diagonal counts at most four, namely `(3,4,4,4)`. Invoking the retained unit-score theorem extends this conclusion to every actual legal link in this fixed seed.

The existing necessary global bound `∑a_r≤15` does not decrease. A count-five row can be removed from a negative mass vector because its C row is nonnegative. The remaining three-row support can still have diagonal sum ten, with pattern `(2,4,4)` or `(3,3,4)`. Thus, at total diagonal sum 15, the only remaining possible improving diagonal multisets are `(5,4,4,2)` and `(5,4,3,3)`. This is a necessary reduction, not a claim that either pattern is realizable or improving.

No new encoded cut or execution follows from this note. The fixed-seed weighted-link problem and the original ordinary-density counterexample goal remain open outside the excluded strata.
