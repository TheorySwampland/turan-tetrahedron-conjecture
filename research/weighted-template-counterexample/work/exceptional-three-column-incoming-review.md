# Cyclic incoming deletion family review

## Decision and source

**PASS.** Lacia independently read and checked the complete [primary proof](exceptional-three-column-incoming.md), SHA-256 `2eebbec291d6074f1f48fc1ac9cf9773bd4692bfe808a44790911b3ba3ec476e`. Its literal family, attained permission maximum, profitable-pattern reduction, cubic averaging lemma, scalar inequality, and boundary argument prove the stated complete family exclusion. The inequality is strict when all seven labels have positive weight. No mathematical correction remains outstanding.

The complete exploration [entry](../ENTRY.md), retained exceptional-seed primary and review, and both direct six-label theorem documents were read. Their four stated hashes match:

| Retained source | SHA-256 |
| --- | --- |
| [Exceptional-seed primary](exceptional-seed-cooperation.md) | `eeda2d244db8ecc33eae49c4b7ef9fbf51172b987777d1c16e338de38eee2eff` |
| [Exceptional-seed review](exceptional-seed-cooperation-review.md) | `e208fab575c062593dcf7e625a4630b3749c4114205b4dcc44379e3d51e42bc0` |
| [Six-label theorem](six-label-complete.md) | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| [Six-label review](six-label-complete-review.md) | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |

The six-label result remains an accepted computational premise covering arbitrary nonnegative real weights and repeated-label permissions on at most six positive labels. This audit did not replay its programs or transitive certificates. The review used hand reasoning, source reads, and metadata hashes only: no mathematical execution, import, enumeration, formula generation, compilation, native solver, proof checker, or historical replay. A bounded independent hand analyst separately checked the averaging and scalar argument. Only this new review file is written; no historical file, handoff, or commit is changed.

## Literal family and exact envelope

The allowed triples specify the full family, including every omission. The old part is a deletion from the legal cyclic template. With one new label and three distinct old labels, its complete bipartite distinct-pair link has no triangle. For a multiset `xaab` with incoming `xaa`, the only retained outgoing old repeat from a points to its same-row successor, where `xab` is absent. If `xaa` is absent, that face already blocks the multiset. The constant-old cases are blocked by their absent constant face.

For `xxab` with distinct old labels, the single-row outgoing support makes `xab` absent whenever both outgoing faces are selected. For `xxaa`, disjointness of incoming and outgoing supports supplies a missing face. All remaining new-label repetitions have an absent constant-new face. Thus legality holds for every incoming set and every specified outgoing subset, including incoming labels in both old rows. No additional coexistence assumption on the choices is needed.

The numerator has the correct ordered coefficients. Deleting the specified old repeat costs `3w_a²q_a`, inserting its incoming repeat gains `3sw_a²`, and the outgoing repeat contributes `3s²w_a`. The complete distinct cross-row link contributes `6sUV`; aggregating the unchanged cyclic old numerator by column gives the displayed `K_cyc`.

At fixed weights and outgoing row R, saturation to `R\I` preserves legality and cannot lower the score. Each incoming choice then has precisely the displayed independent marginal, including the loss of its outgoing edge when a lies in R. Selecting every positive marginal and omitting every nonpositive one attains the positive-part envelope. This is an exact permission maximum, rather than an upper estimate over unrelated scalar quantities.

## Profitable-pattern reduction and strict cleanup

Zero-weight cases already have at most six positive labels. In the seven-positive regime, the cleanup of nonpositive incoming marginals preserves legality and does not decrease the numerator. For a nonempty cleaned support missing a column, the retained transfer has strictly positive quadratic coefficient. Its original point is strictly inside a nondegenerate interval because all four transferred weights are positive. Consequently one endpoint has strictly greater numerator, with the same total mass and at most six positive labels. The six-label bound therefore makes the original value strictly below threshold. If the cleaned support is empty, the retained one-label scalar obstruction is strict for positive inserted mass.

It remains to analyze cleaned support meeting every column. After choosing outgoing row T, a selected beneficial `T_i` satisfies `t_i(s−b_(i+1))>s²`, hence `t_i>s`. This makes `B_(i−1)` nonbeneficial. Coverage of that preceding column therefore forces `T_(i−1)` selected. Repeating around the three-cycle forces all three T labels and excludes all three B labels from the cleaned incoming set. If no T label is selected, coverage instead forces all three B labels.

In the all-T case, outgoing saturation within T is empty. Adding every B outgoing edge is legal, since the incoming set is T, and strictly raises the numerator by `3s²V`. Swapping the row names yields exactly the canonical `I=B,O=T` template. The row exchange preserves columns, cyclic successor direction, and the specified cross-row link. Thus every remaining permission choice is dominated by a canonical instance at the same total mass. The canonical bound is correctly proved on its entire weight domain, without imposing the profitable inequalities used to obtain this reduction.

## Cubic averaging lemma

The lemma is valid for the stated degree-at-most-three polynomial on the product of fixed-row-sum simplices. A cyclic rotation preserves the domain and its affine tangent space. The orbit of an interior local maximum therefore consists of interior local maxima, each with negative semidefinite restricted Hessian.

The Hessian of a cubic polynomial is affine in the coordinates. Its average over the three orbit points is consequently the Hessian at their average, the row-uniform point. Restricted to the common tangent space, that average remains negative semidefinite. At the uniform point, cyclic invariance makes the gradient constant within each row, so it annihilates every tangent direction. These facts do not assume global concavity or compare the objective to an average of its orbit values.

For the line from the uniform point to the given local maximum, the constant-free part is `qλ²+cλ³`, with `q≤0`. Stationarity and the second-derivative condition at the interior point `λ=1` give `2q+3c=0` and `2q+6c≤0`. Substitution forces `q≥0`, hence `q=c=0`. The two points have equal values. Compactness then proves that a global maximum is on the boundary or has the row-uniform value. The case of an already uniform maximum is immediate.

Application to the fixed canonical template is legitimate: its numerator is a cubic invariant under simultaneous column rotation, and total mass remains constant when U,V,s are fixed. The proof does not average the piecewise permission envelope or restrict the domain by marginal-profit conditions. A boundary point remains the same legal template with fewer positive labels, so the universal six-label premise applies even when x survives and an old label vanishes.

## Uniform inequality and boundary

At uniform old rows, direct substitution gives exactly

\[
K_*=15(t+b)^3+54stb+9b^2(s-t)+9s^2t.
\]

With `r=t/s`, `v=b/s` and `s>0`, the deficit divided by `s³` is the quadratic printed in equation (2). Its constant term is

\[
15(r-2/15)^2+13/45>0.
\]

For `0≤r≤5/24`, the remaining coefficients are nonnegative on `v≥0`. For `r≥5/24`, its discriminant is exactly `−P(r)/3`, with

\[
P(r)=1620r^3-1080r^2+492r-35,
\quad P'(r)=4860(r-2/9)^2+252>0,
\quad P(5/24)=4515/128>0.
\]

Thus the discriminant is strictly negative and the positive-leading-coefficient quadratic is strictly positive. The two ranges include their common endpoint, and no limiting or numerical estimate is used.

If s, U, or V vanishes, the positive support has at most six labels. Otherwise the averaging lemma and the six-label boundary bound establish the canonical global bound. A seven-positive equality point would be an interior global maximum on its fixed-U,V,s domain, so the lemma would give the same value at the uniform point, contradicting its strict deficit. This proves strictness without assuming the boundary inequality is itself strict.

Combining this canonical result with the permission reduction and strict missing-column argument proves the entire family bound. The homogeneous inequality also holds trivially at total mass zero; a density ratio is only interpreted at positive total mass. Boundary attainment follows by taking no incoming deletion, zero new mass, and the balanced old cyclic construction. No classification of all boundary equality cases is claimed.

## Scope

The accepted conclusion covers every incoming set, both old rows, every legal outgoing subset in the defined family, and arbitrary nonnegative real weights. It closes the previously remaining three-column unequal-weight part of that family. It retains the fixed old distinct triples and exactly the specified opposite-row successor deletion for each incoming source.

The theorem does not cover arbitrary alternative old-repeat permissions, changed distinct triples or cross-row links, or two-new-label cooperation with incoming repeats. The six-label computational premise remains explicit, and no actual strict-density construction is supplied. The broader ordinary counterexample objective is still open.
