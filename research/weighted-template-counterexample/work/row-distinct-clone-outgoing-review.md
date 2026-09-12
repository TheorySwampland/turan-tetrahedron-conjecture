# Two distinct top-clone images: independent review

## Decision and frozen input

**PASS.** Lacia independently read the complete [primary proof](row-distinct-clone-outgoing.md) and checked its literal geometry, exact coefficients, and complete scalar argument by hand. Every actual legal extension in the stated family has \(9K-5Q^3<0\) for all positive homogeneous old row masses and all positive new masses. The two old-pair links may be arbitrary sublinks of the specified distinct top-red clone links, and outgoing, mixed, and new-only edges are unrestricted except by full multiset legality.

The final primary SHA-256 is `b30b87d9016f4ebcbef4a580991a2a6c71dd12d2faa85ad5fc5c6571fa028e0f`. Its only change during this review was the author's repair of a missing display-format backslash before `quad`; no mathematical correction was needed. The complete [entry](../ENTRY.md), exact paired criterion, and top-clone geometry were read, with the retained same-clone coefficient proof used as context and the literal definitions in both model sources read as text. Relevant source pins are:

| Source | SHA-256 |
| --- | --- |
| [Exact two-label criterion](row-two-label-low-score.md) | `f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf` |
| [Top-clone geometry and cost](row-two-label-outgoing.md) | `d9fb594270a9c04027b42550002f659e640d6e0845114be75ae35e15c687a198` |
| [Same-clone coefficient proof](row-two-label-outgoing-relaxation.md) | `1e77b12ff797c3d09accde07d687d089f746e56bf170ce60005db736e47b3555` |
| [Literal row model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Literal paired model](paired-link-model.py) | `23a196073166656cb9a578af7dafd2a4577b14f50085b0e0f05865d8c90349ad` |

A separate hand reviewer independently checked the containing graphs, all multiset shapes, packing inequality, exact margin, and pullback control. Another independently checked every scalar subsection, including the rational arithmetic and the scale reduction, with an additional bounded algebra check of its own. All returned PASS without a mathematical issue. No mathematical program, source import, AST processing, enumeration program, compilation, native solver, proof checker, or historical replay was used. Only this new review was written; no older artifact was edited or committed.

## Literal graphs and deletion costs

The containing graph for image \((0,0)\) agrees with the retained literal table, including loops. The graph for \((0,1)\) is its uniform cyclic column rotation: columns 01 and 02 are complete, 12 is absent, and the same-column rules become absent, upper-blue, upper-red on columns 0, 1, 2. Their same-column intersections are empty, and their only common crossing block is 02. Thus the intersection is exactly the loop-free complete bipartite graph between columns zero and two, with column one isolated. No physical row permutation is used.

The retained induced-score proof applies to each graph, rotating the columns for the second. For the first, doubled selected rows in columns zero and one contribute ordered weight \(d^2\), while the complete join to column two contributes \(2\alpha\gamma\). The identity \(\alpha-S=d-n\) gives the printed lower square \((w(U)-S)_+^2\); all cases in that retained deduction remain valid for positive unequal row masses. The complete clone score is \(5S^2\), also directly visible as \(4S^2\) from the complete join and \(S^2\) from the complementary within-column rules.

For the intersection, the exact induced score is \(2c_0c_2\). Since each column has mass \(S\), the product inequality \((S-c_0)(S-c_2)\ge0\), together with \(c_1\le S\), proves \(2c_0c_2\ge2S(w(U)-2S)_+\). This is a necessary subset inequality; the proof never assumes that arbitrary real column-mass triples are actual subsets.

The repeated-label clauses are essential and are correctly included. Multisets \(xxii\) and \(xxik\) force deletion of the whole containing-graph square on \(R_x\), including loops, and likewise for \(R_y\). The \(xyik\) clauses force at least one deletion of every intersection pair in \(C^2\), including \(i=k\). This proves all three cost inequalities with the correct ordered pair weights. Pure-new loops are absent; \(xxyy\) gives \(p+q\le1\), and \(xxyi\) or \(xyyi\) gives the appropriate support disjointness. The other multiset shapes are either the inherited single-clone clauses or have an absent pure-new face. These are consequences of actual legality, not a sufficiency claim about coefficient vectors.

The stronger packing bound also passes independently. Its bracket is exactly the intersection-pair measure of \(C^2\setminus(R_x^2\cup R_y^2)\), by inclusion-exclusion. The leading two terms count forced deletions in their respective links and squares. Every pair in the bracket still requires a deletion outside both already counted squares, costing at least \(\min(\theta,1-\theta)\) times its ordered weight. Counting a deletion in each link on an overlapping pair is legitimate because these are different contributions to the weighted deficit. The bound is nonnegative, avoids double-counting, and is correctly identified as unnecessary for the subsequent closure.

## Exact margin and boundary cases

Independent expansion retains the coefficients three for one repeated label and six for three distinct labels:

\[
K=15S^3+3\alpha W_x+3\beta W_y+3\alpha^2D_x+3\beta^2D_y
  +6\alpha\beta T+3p\alpha^2\beta+3q\alpha\beta^2.
\]

Multiplying this numerator by nine and subtracting \(5(3S+\alpha+\beta)^3\) gives exactly the primary's normalized \(F=t[-27r+Ht-Gt^2]\). In particular, the outgoing and mixed quadratic coefficients are 27 and 54, and the old-mass quadratic subtraction is \(-45t^2\) after normalization. The bound \(1\le G\le5\) follows from \(p+q\le1\) and \(27a^2b,27ab^2\le4\).

If \(H\le0\), the negative cubic term makes the margin strictly negative for every \(t>0\). If \(r=0\), both deficits vanish because \(a,b>0\); then \(D_x,D_y\le1,T\le2\) and \(H\le-18+54ab\le-9/2\). Thus all divisions by \(\sqrt r\) under \(H>0\) are legitimate. In that case the strict inequality \(H^2<108rG\) makes the quadratic bracket's maximum negative and proves the result on the whole positive half-line.

Clipping deficits individually to four preserves the relaxation. The outgoing lower squares are at most four, and the mixed lower bound is at most two; if any clipping changes a coordinate, that coordinate alone is still sufficient for the mixed bound. Clipping lowers \(r\) and raises the exact margin while giving \(r\le4\). Therefore proving negativity for the clipped point also proves it for the original actual deficits. No upper bound on total new mass enters this step.

## No new-only edge

With \(p=q=0\), the necessary inequalities are symmetric in the two new labels, so arranging \(a\ge b\) uses no symmetry of the old seed. Weighted Cauchy gives coefficient norm \(a^3+b^3=1-3ab\), and \(r\ge b(\delta_x+\delta_y)\) gives the stated mixed-support bound. These yield primary inequality (9).

Below \(r=2b\), the bound divided by \(\sqrt r\) is increasing because its reciprocal term has negative coefficient. Above that boundary, its variable part is \((108ab-18)/\sqrt r\). Thus the two signs at \(ab=1/6\) give exactly the claimed maxima at \(r=4\) or \(r=2b\). The first branch's completed square gives \(153/8\) correctly.

For the second branch, put \(x=\sqrt{2b}\). The displayed tangent follows explicitly from

\[
\sqrt z\le\frac{z+s^2}{2s},\qquad s=\frac{27}{50}.
\]

Applying this to \(z=1-3x^2/2+3x^4/4\) gives every coefficient of the printed \(f(x)\). Its second derivative is at most \(-48\) on \((0,1]\), since the convex quadratic part is at most 63 and \(x^{-3}\ge1\). The exact values at \(7/8\), the positive derivative bound, and both rational comparisons were checked independently. They give \(f(x)<4451/192<116/5\).

Finally, the square completion is exact: the coefficient of \(\sqrt r\,t\) is \(116/5\), and \(3364/675+11/675=5\). The remaining term \(-11t^2/675\) is strictly negative for every positive \(t\). This branch therefore proves a global bound, including arbitrarily large total new mass.

## One new-only edge and the larger fraction

It suffices to take \(p=1,q=0\); exchanging the new labels and their masses covers the other case at the level of the symmetric necessary costs. For \(a\ge2/3\), substitution of \(T\le3-D_x\) leaves nonnegative coefficients \(a(3a-2)\) and \(b^2\). Weighted Cauchy gives exactly \(c^2=a(3a-2)^2+b^3\), and \(\sqrt r\le2\) gives the second inequality in (11) with the correct direction for the negative reciprocal term.

The bound \(c\le\max(3a-2,b)\) follows from its weighted-average square. On \([2/3,3/4]\), it gives \(H/\sqrt r\le18-27a^2\le6<\sqrt{108G}\). On \([3/4,1)\), the bound is at most the positive \(N=18-54b\). Direct expansion confirms \(G-N^2/108=1+(1-3b)^3\ge1\). Squaring is legitimate when \(H>0\), and both intervals give the strict required inequality.

## Smaller fraction and scalar reduction

For \(0<a<2/3\), substitution of \(D_x\le3-T\) gives a positive coefficient \(K=a(2-3a)\) on \(T\). Using \(T\le2+v\) and \(D_y\le1+Y\) yields the exact constant \(-A=-18+54ab\) in (12). The denominator bound follows from \(\delta_x\ge(2v-Y^2)_+\), with \(Y^2=\delta_y\). Under \(H>0\), the upper numerator is positive, so replacing the true denominator by its lower bound is valid.

When \(Y^2\le2v\), write \(Y=s\sqrt v\). The denominator is \(\sqrt v\sqrt{2a+(1-2a)s^2}\), whose inner expression is at least \(2\min(a,b)>0\) for \(0\le s^2\le2\). The scale-dependent part \(27K\sqrt v-A/\sqrt v\) is strictly increasing. Raising \(v\) to one keeps \(Y\le\sqrt2\), so the clipping domain is respected. In the other region, increasing \(v\) at fixed \(Y\) up to \(\min(1,Y^2/2)\) raises the numerator without changing the lower denominator. This either reaches the preceding region or directly reaches \(v=1\). The case \(v=0,Y>0\) follows by that same increase; \(v=Y=0\) has \(H\le-A<0\). There is no missing zero-denominator case.

At \(v=1\), differentiating the first scalar expression gives numerator \(54ab^2-(1-2a)CY\). Its sign is positive by the printed identity

\[
27ab^2-(1-2a)C=9(2-3a)(9a^2-5a+1)>0
\]

when the potentially adverse term is positive, using \(Y\le\sqrt2\le2\); the other sign is immediate. The quadratic factor has discriminant \(-11\). The second expression increases or decreases with \(Y\) according to the sign of \(-C\). Thus the choice of \(R_1\) or \(R_2\), including the boundary \(C=0\), is exhaustive.

For \(R_2\), independent expansion confirms both \(R_2=9(4-9a^2)/(2\sqrt b)\) and the quartic \(P(a)\). The shift \(u=a-1/3\) gives exactly the printed coefficients. On the negative interval the discarded terms are nonnegative and the remaining quadratic coefficient is at least 123. On the positive interval the two higher-order terms reduce it to at least 111, yielding \(111(u-6/37)^2+77/37>0\). Hence \(R_2^2<108G\).

For \(R_1\), its bracket is positive because \(C\ge0\). Replacing \(\sqrt2\) by \(10/7\) therefore enlarges its square, in the needed direction. The expansion of \(P_1\), its shift at \(b=3/5\), and every rational coefficient were checked. The identity for \(C\) gives \(|h|<1/6\); the effective quadratic coefficient is at least \(413181/100>4000\). The final lower bound \(11-39|h|+4000h^2\ge11-1521/16000>0\) is strict. This proves \(R_1^2<108G\). Both scalar values are positive whenever used to bound a positive \(H/\sqrt r\), so the square comparisons are valid.

## Actual control and final scope

The full pullback under \(x\mapsto(0,0),y\mapsto(0,1)\) gives exactly \(R_x=\text{column }2\), \(R_y=\text{column }0\), \(C=\text{columns }1\cup2\), \(p=0,q=1\). The intersection has no pair in \(C^2\), and \(R_y\cap C\) is empty. More generally every four-label multiset maps to an old multiset with an absent face, proving actual legality for all repeated-label shapes. This is a nonempty control, not a coefficient-only example.

Its deficits vanish, outgoing masses are \(S\), and mixed mass is \(2S\). Substitution gives the printed exact control margin. The cubic bound follows from \(4(\alpha+\beta)^3-27\alpha\beta^2=(2\alpha-\beta)^2(\alpha+4\beta)\ge0\), and the remaining quadratic is strictly negative for positive masses. Thus the control and its stated free mixed mass are correct.

All normalized cases establish strict negativity for every \(t>0\); restoring the old scale multiplies the margin by \(S^3>0\). The rejected preliminary restriction to \(t\le1\) is not used anywhere in this accepted proof. Outgoing masses are not capped at one column, and the proof covers all actual legal subsequent interactions of arbitrary deleted sublinks of these two specified containing graphs.

No conclusion is drawn about other distinct clone-image pairs, links outside these containing graphs, three or more new labels, or changes to the old seed. The result is a restricted family exclusion and supplies no strict-density counterexample. The ordinary objective remains unresolved, with retained best actual verified density `5/9`.
