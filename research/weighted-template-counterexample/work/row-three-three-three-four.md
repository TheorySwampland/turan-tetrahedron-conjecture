# Last diagonal-thirteen stratum

## Result and premise

Every actual legal old-pair link on the fixed RBRB seed with internal-count multiset `(3,3,3,4)` has copositive deficit matrix `C=5J−A`. Together with the [previous diagonal-loss results](row-third-loss-four.md), this closes the entire total-internal-count-thirteen boundary. Every improving link in the retained route therefore satisfies

\[
\sum_{r=0}^3a_r\le12.
\tag{1}
\]

This proof uses the completed [proper-support closure](row-triple-closure.md), the [checked unit maximum eighty](row-link.md), the [pair geometry](row-count-geometry.md), and the newly reviewed [high-centered equality obstruction](row-high-centered-equality.md). In the latter theorem, two count-three rows joined by count-six blocks to a count-four row have mutual count at most four. That is a literal legality theorem, not an inference from three-row copositivity. The proof and its [independent review](row-high-centered-equality-review.md) are frozen before this assembly. A separate [full review](row-three-three-three-four-review.md) audits the argument below.

Lacia read the complete entry. This is hand reasoning and source reading, with no mathematical program, model import, enumeration, native solver, or proof checker. It changes no earlier proof or frozen implementation.

## Negative graph

Write x for the count-four mass and y,z,w for the count-three masses. The diagonal deficits are `1,2,2,2`. Every cross count is at most six: the endpoint bound supplies this when the count-four row is incident, and the joint bound supplies it between two count-three rows because their internal-count sum six is incompatible with cross count at least seven.

Every off-diagonal deficit is consequently at least minus one. Define G to have an edge exactly at each negative entry; each edge coefficient is precisely minus one. Entries on nonedges are nonnegative. Let h be the degree in G of the count-four vertex x.

If two neighbors of x are y,z, the high-centered literal theorem gives

\[
C_{yz}\ge1.
\tag{2}
\]

In particular there is no negative triangle containing x. Components of size at most three are copositive by proper-support closure, and terms between components are nonnegative. We may therefore discard disconnected cases and analyze a connected G. If `h=0`, the matrix is already copositive by dropping the nonnegative x-incident terms.

## At least two high-row neighbors

If `h=2`, name the neighbors y,z. We have `C_xw≥0`, `C_yz≥1`, and the two remaining low-to-low coefficients are at least minus one. Hence

\[
\begin{aligned}
F&\ge x^2+2y^2+2z^2+2w^2-2x(y+z)-2w(y+z)+2yz\\
&=(x-y-z)^2+(y-w)^2+(z-w)^2\ge0.
\end{aligned}
\tag{3}
\]

This covers both a path and a four-cycle, and also any case in which one of the discarded negative lower coefficients is not actually present. It requires no score bound.

If `h=3`, equation (2) applies to every pair of low rows. Therefore

\[
\begin{aligned}
F&\ge x^2+2(y^2+z^2+w^2)-2x(y+z+w)+2(yz+yw+zw)\\
&=(x-y-z-w)^2+y^2+z^2+w^2\ge0.
\end{aligned}
\tag{4}
\]

## One high-row neighbor

Let y be the unique neighbor of x. In a connected graph the low rows contain at least two negative edges. With exactly two such edges, G is a three-leaf star centered at y or a path having x as an endpoint. The respective lower forms are

\[
\begin{aligned}
F&\ge x^2+2y^2+2z^2+2w^2-2xy-2yz-2yw\\
&=(x-y)^2+2(z-y/2)^2+2(w-y/2)^2\ge0,
\end{aligned}
\tag{5}
\]

and, naming the path `x−y−z−w`,

\[
\begin{aligned}
F&\ge x^2+2y^2+2z^2+2w^2-2xy-2yz-2zw\\
&=(x-y)^2+(y-z)^2+(z-w)^2+w^2\ge0.
\end{aligned}
\tag{6}
\]

The only remaining graph is a negative triangle on y,z,w with x attached to y. Its four edges contribute minus four to the sum of the six off-diagonal coefficients. Put `u=C_xz≥0` and `v=C_xw≥0`. The unit value is

\[
\mathbf1^{\mathsf T}C\mathbf1=7-8+2(u+v)=-1+2(u+v).
\tag{7}
\]

The internal-count sum thirteen makes the unit link score odd. The retained maximum eighty therefore gives `W(1)≤79`, so (7) is at least one. Thus `u+v≥1`. Integrality forces at least one of u,v to be at least one; interchange z,w if needed to take u at least one. We obtain

\[
\begin{aligned}
F&\ge x^2+2y^2+2z^2+2w^2-2xy-2yz-2yw-2zw+2xz\\
&=(x-y+z)^2+(y-w)^2+(z-w)^2\ge0.
\end{aligned}
\tag{8}
\]

This is the only graph case needing the unit-score premise. The score-80 copositivity theorem is unnecessary for this odd-score stratum; the checked unit maximum and parity suffice.

## Global consequence and limit

The four possible degrees h and the component reduction exhaust all negative graphs. Equations (3)–(8) therefore close `(3,3,3,4)` in every physical row placement. The graph relabelings compare quadratic forms; they do not assume a physical row-permutation symmetry. The literal theorem already covers every placement needed for (2).

The established necessary bound was total internal count at most thirteen, with each count at most four. Its three boundary multisets were `1444`, `2344`, and `3334`; the [third-loss proof](row-third-loss-four.md) closes the first two, and the present proof closes the last. This establishes (1) under the explicitly retained earlier premises. It is an improvement-only bound, not a universal legal-link cutoff. The selected triple inequalities remain unconditional by their separate proper-support theorem.

Smaller internal-count sums, including the [formal count-seven matrix](row-large-cross-four.md), remain outside this exclusion. The complete full-support determinant/cofactor criterion and the original ordinary-density counterexample objective remain in force. No candidate, mathematical run, or encoded cutoff is supplied by this proof.
