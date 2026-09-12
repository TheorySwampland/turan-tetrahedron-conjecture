# Finite repeat-state reduction review

## Verdict

**PASS.** The complete [primary note](exceptional-repeat-state-reduction.md), SHA-256 `95636791ba35c10eebdcd85f7164e4387d8e408d17fe2752e441e642e4e59cec`, correctly replaces the weight-dependent permission optimizer by 84 distinct fixed labeled templates. The six invariant members are bounded by $5/9$ for arbitrary nonnegative weights, strictly below it when all seven weights are positive. The remaining 78 members form exactly 26 orbits under simultaneous cyclic column rotation.

This is an exact reduction for the stated fixed distinct seed, complete bottom incoming support, and complete top outgoing support. It supplies neither an improving member nor a continuous bound on the remaining 26 representatives. No correction to the primary is required.

## Source and method

Lacia read the complete [entry](../ENTRY.md), final primary source, the accepted exact-optimizer primary and review, and the complete canonical incoming proof and review. Both direct six-label theorem documents had already been read fully for the preceding audit; their unchanged identities were checked here. The direct source identities are:

| Source | SHA-256 |
| --- | --- |
| [Exact optimizer](exceptional-complete-row-incoming.md) | `8984e30ce4613212bd3374178737cf2f4329bee929b85c8c831633e43f48be25` |
| [Exact optimizer review](exceptional-complete-row-incoming-review.md) | `70a1b7e158be83d05e9fed61df894c8ece20a669d88ae6cf14d396c1ed351193` |
| [Canonical incoming proof](exceptional-three-column-incoming.md) | `2eebbec291d6074f1f48fc1ac9cf9773bd4692bfe808a44790911b3ba3ec476e` |
| [Canonical incoming review](exceptional-three-column-incoming-review.md) | `cb77cb74e748bc0758cd01ba368c13a3e4860598573c754567f2275f521202e8` |
| [Six-label theorem](six-label-complete.md) | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| [Six-label review](six-label-complete-review.md) | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |

The six-label result remains an accepted computational premise for arbitrary legal repeated-label templates with at most six positive labels and arbitrary nonnegative real weights. This audit checks its use as a boundary theorem, not its historical classification or certificates.

The argument, counts, polynomial identities, and all boundary cases were checked by hand. A separate hand reviewer independently checked the finite family, zero-weight and tie rules, labeled distinctness, orbit count, and rotation of weights, also returning PASS. No mathematical program, enumeration program, import, AST processing, compilation, formula generation, native solver, proof checker, candidate receiver, or historical replay was used. Only this new review is written; prior reviews, historical records, and handoff files are unchanged, and no commit is made.

## Fixed family and exact attainment

The four states are actual neighborhoods allowed by the retained full multiset closure. State $F$ uses the whole successor column; $R$ uses the predecessor top and the source's bottom mate; $Z$ uses the bottom mate and predecessor bottom; $f$ uses the successor bottom singleton. Each neighborhood is independent in its source's fixed old distinct link.

Only $F$ and $R$ create top-to-top arcs. Such arcs are reciprocal precisely when an $F$ is followed cyclically by an $R$. Both bottom cycles target only bottom labels, so they cannot reverse a top-to-bottom permission. Their own directed three-cycles have no reciprocal pair. The incoming restriction on each bottom source, the single-row outgoing support, and incoming/outgoing disjointness are unchanged. Consequently every listed profile and either bottom direction satisfy all repeated-label conditions, including the $aabc$, $aabb$, $xaab$, $xxab$, and $xxaa$ cases checked in the exact optimizer. A locally suboptimal state remains a legal template.

For any fixed nonnegative weights, the previous zero-state value is

\[
c_i=\max\{b_i+b_{i-1},b_{i+1}\}
=\max\{V-b_{i+1},b_{i+1}\}.
\]

Choosing $Z$ on a tie means that $f$ is used only when $b_{i+1}>V/2$. Two different bottom labels cannot both satisfy that strict inequality. If $V=0$, every alternative ties and $Z$ is available everywhere; if two labels each have mass $V/2$, the same tie rule again needs no singleton at those positions. A vanishing top source weight does not prevent choosing the stated target-mass maximizer, because this choice remains feasible and attaining even when its contribution is zero.

Take an attaining three-state top profile in the exact optimizer and realize its zero states by this rule. Its top arcs and hence all reciprocity conditions are unchanged, while it has at most one $f$. Pair it with an attaining bottom cycle. The resulting object belongs to the proposed fixed family and attains the arbitrary-old-repeat optimum at the original weights.

Conversely, every member of the fixed family is a legal object in that same arbitrary-old-repeat family. Its value cannot exceed the exact optimum. These two directions prove equality of the maxima. The claim concerns an attaining family for the optimum; it does not assert that all legal old-repeat objects themselves belong to the family. In particular, bottom stars and partially saturated neighborhoods are covered by the prior domination arguments, not by falsely identifying them with listed permission sets.

## Count and cyclic orbit

Without $f$, identifying $F,R,Z$ with the previous plus, minus, and zero states gives eighteen profiles. The direct partition by the number of $R$ states has counts $8,6,3,1$.

With a prescribed singleton position, the other two positions have nine ordered state assignments from $\{F,R,Z\}$. Of the three cyclic adjacency tests, the two touching $f$ are harmless. The sole adjacency between the other two positions forbids exactly the assignment $(F,R)$ in its cyclic order. Thus eight choices remain at each of three singleton positions, for 24 profiles. The two classes are disjoint, giving 42 top profiles and 84 templates after the independent bottom choice.

These templates are distinct as labeled permission sets. The four states have different outgoing neighborhoods at each particular top source, so any changed state changes an old repeated triple. The two bottom directions have different old arcs. This remains a statement about fixed labeled objects even at weights where some altered edge has zero contribution. It is not a count of distinct score polynomials evaluated at one weight vector or a count modulo general isomorphism.

Simultaneous cyclic column rotation preserves the fixed seed, all required new-label permissions, the successor prohibition, and the at-most-one-singleton condition. It leaves each bottom direction unchanged. A top profile fixed by this rotation is constant, and the only constant profiles in the listed family are $FFF$, $RRR$, and $ZZZ$. The constant singleton profile is outside the family. There are therefore exactly six fixed templates.

The acting group has prime order three, so every other orbit has size three. This gives $84-6=78$ remaining labeled members and $78/3=26$ nontrivial orbits. No reflection, row exchange, or larger isomorphism group is used or claimed. Choosing an orbit representative requires simultaneously rotating the weights; the primary correctly distinguishes this from the preceding domination step, which occurs at the original weights.

## Averaging lemma and boundary transfer

The accepted averaging lemma applies separately to each of the six invariant templates. Each has a fixed cubic numerator invariant under simultaneous cyclic column rotation. For fixed $U,V>0$ and $s>0$, its domain is the compact product of the two row simplices, and total mass $Q=U+V+s$ is constant there. Thus maximizing the numerator is equivalent to maximizing density on that domain.

The proof of the lemma is sound. The rotations of an interior local maximum have negative semidefinite Hessians on the same affine tangent space. A cubic has an affine Hessian, so averaging those Hessians gives the Hessian at their average, the row-uniform point. It is negative semidefinite on the tangent space. Invariance makes the gradient at that fixed point constant within each row, so its tangent derivative vanishes.

Along the line to the local maximum, the polynomial therefore has the form $F(\mu)+q\lambda^2+c\lambda^3$, with $q\leq0$. Stationarity and the local second-derivative condition at $\lambda=1$ give $2q+3c=0$ and $2q+6c\leq0$. Hence $q\geq0$, so $q=c=0$. The local maximum has exactly the row-uniform value. This argument does not assume global concavity, and it remains valid if the rotated points coincide or the line direction is zero.

A boundary point of either row simplex has at least one zero old weight. Including $x$, at most six labels remain positive, so the universal six-label premise applies to the same legal template. It does not matter whether the resulting restriction belongs to a more specialized cyclic family. Compactness therefore bounds a global maximum by either a boundary value or the row-uniform value.

The full canonical incoming proof and review supply a strict row-uniform inequality for the canonical numerator on all $t,b\geq0$, $s>0$. Their proof uses the same averaging domain without imposing profitable-incoming constraints. This is the precise scalar premise needed below; the new invariant templates are not assumed to be members of the original cyclic deletion family at nonuniform weights.

## Four invariant templates of type F or R

At row-uniform weights $t_i=t$, $b_i=b$, both top states $F$ and $R$ have target mass $t+b$. Either bottom direction has score $3b^3$ before the repeated-edge coefficient three. The distinct old terms are $6(t+b)^3+18tb(t+b)$. Adding the old repeated contributions gives

\[
6(t+b)^3+18tb(t+b)+9t^2(t+b)+9b^3
=15(t+b)^3-9tb^2.
\]

The fixed new permissions add $54stb+9sb^2+9s^2t$. This yields equation (2) exactly for all four choices of constant top state and bottom direction. Each has the same strict uniform deficit as the canonical template, although their full polynomials at unequal weights need not be equal.

The retained uniform scalar calculation also checks directly. For $r=t/s$ and $v=b/s$, the quadratic $((5/9)Q^3-K_F)/s^3$ has coefficients $6+9r$, $5-24r$, and $15r^2-4r+5/9$. The constant is $15(r-2/15)^2+13/45>0$. For $r\leq5/24$ the other coefficients are nonnegative. For $r\geq5/24$, the discriminant is $-(1620r^3-1080r^2+492r-35)/3$; the cubic's derivative is $4860(r-2/9)^2+252>0$ and its value at $5/24$ is $4515/128>0$. This proves the strict bound used here with no restriction to positive $t,b$.

The averaging and boundary arguments therefore close all four fixed templates. Equality cannot hold with seven positive labels: after the global upper bound is known, such an equality point would itself be an interior global maximum at fixed $U,V,s$, hence have the strictly smaller uniform value.

## Two invariant templates of type Z

At uniform weights, replacing $F$ by $Z$ changes each top target mass from $t+b$ to $2b$. The total repeated-edge change is consequently $9t^2(b-t)$, exactly equation (3). All other terms remain unchanged. This difference can be positive; the separate inequality for $Z$ is necessary.

Subtracting this change from the canonical deficit gives

\[
\frac{5Q^3-9K_Z}{9s^3}
=(6+9r)v^2+(5-24r-9r^2)v
+9r^3+15r^2-4r+\frac59.
\]

Both the denominator nine and every new cubic term agree with equation (4). The constant coefficient equals $9r^3+15(r-2/15)^2+13/45$ and is strictly positive for $r\geq0$. On $0\leq r\leq1/6$, the decreasing linear coefficient is at least its endpoint value $3/4$. The leading coefficient is positive, so the whole quadratic is positive on $v\geq0$ in this range.

For the other range, expanding the discriminant gives

\[
-243r^4-324r^3+270r^2-164r+\frac{35}{3}
=-\frac{P_Z(r)}{3},
\]

with exactly the quartic in equation (5). Its derivative is

\[
2916r^3+2916r^2-1620r+492
=2916r^3+2916\left(r-\frac5{18}\right)^2+267,
\]

which is strictly positive for $r\geq0$. Direct substitution at $r=1/6$ gives $9/16+9/2-45/2+82-35=473/16>0$. Thus $P_Z$ stays positive on $r\geq1/6$, the discriminant is strictly negative, and the positive-leading quadratic is strictly positive for every real $v$, in particular for nonnegative $v$.

The two ranges cover all $r\geq0$, including their shared endpoint. Hence both $Z$ templates have the strict uniform deficit for all $t,b\geq0$, $s>0$. Applying the fixed-polynomial averaging lemma to each bottom direction and the universal boundary bound proves their global non-strict inequality. The same interior equality argument proves strictness on seven positive labels.

If $s=0$ or an old row total vanishes, the positive support already has at most six labels and the retained boundary theorem applies directly. An individual zero old weight likewise needs no division or averaging at that point. Density is interpreted only at positive total mass. No complete classification of boundary equality cases is asserted.

## Residual scope

If the original arbitrary-old-repeat family had an improving instance, an attaining member of the fixed 84-template family would dominate it at the same weights and total mass. The six proven invariant templates cannot be that member. The remaining instance can be transferred to a representative of one of the 26 nontrivial rotation orbits by rotating its weights with its permissions. This proves the claimed complete residual representation.

The symmetry of the maximum over many fixed polynomials does not make that maximum a single cubic. The primary correctly declines to average its active permission sets or apply the affine-Hessian argument to the piecewise maximum. No exclusion of the 26 remaining continuous problems follows from the six invariant exclusions. Other incoming supports, altered distinct links, and the full ordinary counterexample problem remain outside the proved reduction.
