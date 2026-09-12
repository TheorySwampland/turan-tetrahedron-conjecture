# Exceptional seed cooperation review

## Verdict

Status: **PASS** for the complete [primary note](exceptional-seed-cooperation.md), SHA-256 `eeda2d244db8ecc33eae49c4b7ef9fbf51172b987777d1c16e338de38eee2eff`.

The two-label theorem, the exact repeated-label closure, the concrete incoming exchange, and both weight-transfer arguments are valid with their stated scopes. The first theorem is strictly below `5/9` whenever the total added mass is positive. The incoming-family conclusions are necessary restrictions; they do not settle the remaining unequal-weight optimization or the broader repeated-edge family.

One wording correction was made during review: the marginal-profit interpretation outside the outgoing row now explicitly requires a positive-weight old label. At zero old weight its marginal is zero, even if `s>q_a`. The exact optimizing formula and the zero-weight reductions were already correct. The final pinned source includes this qualification and the companion-review link; no mathematical correction remains outstanding.

## Review record and retained premise

Lacia read the complete [entry](../ENTRY.md), the [template statement](../input/statement.md), the accepted literature note, both direct six-label theorem documents, and the entire final primary source. Every new legality implication, coefficient identity, inequality, equality case, and case division was checked by hand. A separate hand analyst also read the entire final source and independently checked the repeated-label closure, attainable incoming maximum, both transfers, and equal-weight calculation.

The direct source identities checked are:

| Source | SHA-256 |
| --- | --- |
| [Template statement](../input/statement.md) | `c2d59f4d2d32cca435925e6ccfe3e737ed813a3625a881d6905b4ac2faf6a69e` |
| [Complete six-label theorem](six-label-complete.md) | `54fde4b881bf5bc7dd02e80d2110ef11a4dcba489c9514f524bd5f681294d939` |
| [Complete six-label review](six-label-complete-review.md) | `6de89fe2455c266c4c8ce157bba54ba61e565f4843946d8fa97c0cef87430046` |
| [Accepted literature note](construction-literature-continuation.md) | `366ad6769b969b6d67f1cae43082f842d8376322fb3e74cdcd6c2796c709434d` |

The retained six-label theorem covers every legal template with at most six positive labels, including repeated-label permissions and arbitrary nonnegative real weights. Its normalized bound rescales by homogeneity to `K≤5N³/9`. Zero-weight labels may be removed. The result is not restricted to rational weights, cyclic completions, or the exceptional seed's original distinct triples.

The primary uses this premise in two different valid ways. In the two-label argument it bounds only the six-label old template H; the larger extension is then bounded analytically. In the incoming argument it bounds a legal endpoint with at most six positive labels, which may include x and omit an old label. The endpoint need not remain a six-old-label instance of the construction family, because the retained theorem applies to every legal template on its positive support.

The six-label classification and continuous certificates remain accepted computational premises. Their direct theorem and review notes were read in full, but no program or transitive certificate was replayed. This audit used source reading, hashing, and hand derivation only: no mathematical program, enumeration, import, AST processing, compilation, formula generation, solver, proof checker, candidate receiver, or historical replay. Only this new review file is written; the cycle review and other historical files remain unchanged.

## Two-label legality check

The listed permissions specify the entire template, including all omissions. For two new occurrences and distinct old labels, `xxab`, `yyab`, and `xyab` forbid the relevant support from meeting both old rows, because both new links contain every cross-row pair. Thus each of `D_x,D_y,M` must lie in one row. Coincident old labels are blocked by the omitted incoming edges `xaa,yaa`.

For three new occurrences, `xxya` gives the condition that epsilon forbids `D_x∩M`, and `xyya` gives the analogous condition for eta. The multiset `xxyy` forbids both epsilon and eta. A constant triple blocks the remaining cases with three or four equal new labels. With one new occurrence and three distinct old labels, its bipartite link has no triangle; repeated old labels supply an omitted incoming face. The all-old case uses legality of H. This proves sufficiency as well as necessity and does not impose an unstated restriction on H's old repeated edges.

The numerator has the correct ordered multiplicities: coefficient six for each distinct triple and coefficient three for each repeated triple. In particular, both possible new-only contributions are retained before the legality condition removes their simultaneous presence.

## Two-label inequality check

When neither new-only repeated edge is present, replacing the combined quadratic old-new contribution by `3(s+t)²H_0` is valid. The earlier one-label scalar obstruction applies to this upper bound because its proof requires only the old six-label bound and the two row masses, rather than the detailed old cyclic edge set. Its discriminant is strictly negative, so the conclusion remains strict for positive `s+t`, including a zero value of one new mass.

When epsilon is one, `D_x` and M are disjoint. If they occupy different rows, their weighted contribution is bounded by assigning the larger coefficient to `H_0`. If they occupy the same row, their disjoint union has at most that row's mass and can be bounded using the larger coefficient throughout. This proves the displayed joint bound. Combining it with `W(D_y)≤H_0` gives the exact stated loss from the unconstrained upper bound:

\[
3\min(s^2,2st)(H_0-L_0).
\]

Substituting `UV=N²(1−d²)/4`, `H_0=N(1+d)/2`, and `s=rNτ` into the numerator bound gives exactly

\[
\tau(-a+b\tau-C\tau^2),
\qquad
a=\frac32+\frac{27}{2}d^2,
\quad b=-\frac32+\frac{27}{2}(1-2m)d.
\]

The formula for m switches at `r=2/3`: it is `r²` on the first interval and `2r(1−r)` on the second. Thus `m≤4/9`, `k≥1/9`, and the displayed factorization of C gives `C≥1`.

Both discriminant identities check exactly. On the first interval, `r(1−r)≤1/4` gives

\[
8C-27k^2=13-108r^2(1-r)^2\ge\frac{25}{4}.
\]

On the second, `q=1−r` lies in `[0,1/3]`; the function `q²(1−2q)` is increasing there and at most `1/27`. Since `1−q≤1`, this gives the stated lower bound five for `8C−27k²`. Consequently the coefficient of `d²` in the discriminant, namely `(27/4)(27k²−8C)`, is negative. The linear term is nonpositive because `k,d≥0`, and the constant is at most `−15/4`. The discriminant is therefore strictly negative throughout the allowed parameter range.

Because `−C<0`, the resulting quadratic is negative for every real tau. The positive prefactor tau proves strict negative margin. No equality is lost at `r=0,1`, `d=0,1`, or the switch `r=2/3`. A total new mass of zero is excluded from this strict statement, as required.

## Repeated-label closure check

For an old label a in column i, its fixed distinct old link has a complete bipartite part between the successor column and the union of its column mate with the predecessor column, together with the pair inside the predecessor column. The three maximal independent sets are therefore precisely the successor column and the two sets consisting of the mate and one predecessor label.

The complete repeated-label conditions follow from the following multiset types:

| Multiset type | Required condition |
| --- | --- |
| `aabc` | The old outgoing neighborhood of a is independent in its fixed old link |
| `aabb` | No reciprocal old arcs |
| `xaab` | If a is incoming, each old outgoing target of a lies in the same row as a |
| `xxab`, with distinct a,b | O lies in one row |
| `xxaa` | I and O are disjoint |

Four distinct labels containing x are safe because its link is bipartite. The fixed all-old distinct template is the accepted cyclic distinct part, and a constant face blocks the remaining repetitions. These cases establish full sufficiency, not only necessary pairwise tests. In particular, the permitted reverse-repeat example and the all-incoming example with no old or outgoing repeats are valid.

## Exact incoming exchange check

The concrete family starts with the full cyclic repeats, then deletes exactly one opposite-row successor repeat for each incoming source. Every affected source retains only its same-row successor, so the full closure applies for every choice of I and every single-row O disjoint from it. Incoming choices at different sources impose no additional conflict in this family.

Deleting the specified repeat costs `3w_a²q_a`; adding `xaa` gains `3sw_a²`. The distinct cross-row link contributes `6sUV`, and outgoing repeats contribute `3s²W(O)`. Thus the numerator formula is exact, with no missing factor from a repeated label.

At fixed weights and outgoing row R, saturating O to `R\I` is legal and does not lower K. The marginal of adding a to I is exactly the positive-part expression in the primary. Each incoming choice can be made independently, so the displayed maximum is attained. A zero marginal can be omitted without changing the value. For positive old weight, an inside-row benefit requires `w_a(s−q_a)>s²`; maximizing `w_as−s²` gives the necessary condition `q_a<w_a/4`. This describes a marginal benefit only, not a positive density margin.

## Occupied-column transfer check

If a weight is zero, there are already at most six positive labels. Otherwise outgoing saturation and removal of nonpositive incoming alternatives preserve legality and do not decrease K. Removing alternatives can only shrink their occupied-column support. Thus an original support missing a column still misses one after cleanup. Every remaining incoming source satisfies `s>q_a`; if the cleaned support is empty, the accepted scalar obstruction applies.

Any nonempty proper set of occupied cyclic columns has an empty-to-occupied transition. The displayed four-coordinate transfer at such a transition preserves each column total, both row totals, s, and the total mass. Therefore the cyclic old numerator and the complete cross-row link term are constant. Outgoing terms are linear. The empty column has no incoming source, and incoming sources in the third column have fixed weights and varying targets, so they contribute only linearly.

The sources in the occupied successor column have varying squared weights and fixed target masses in the third column. Their exact quadratic coefficient is `3α_j`, with the stated two summands. It is strictly positive because the column is occupied and every retained source has positive `s−q_a`. These target masses stay fixed for the entire interval.

The template is held fixed during this transfer. Its legality does not depend on whether its choices remain optimal at other weights. Convexity gives an endpoint whose numerator is at least the cleaned starting value; the endpoint loses at least one old positive label while preserving total mass. The universal six-label premise then applies. This proves the stated result for the original missing-column support and also justifies the stronger formulation using strictly beneficial alternatives in an optimizing choice. It does not assume that the maximum over templates is one quadratic along the transfer.

## Additional merge and equal-weight check

For `a∉I∪O`, neither repeated edge between a and x is present. Their fixed-sum transfer has no cubic term. Its quadratic contributions are exactly

\[
3A_{i+1},\qquad -6W_{\rm opp(a)},\qquad 3W(O).
\]

The successor-column mass excludes a, the opposite-row mass excludes a, and O excludes a, so all three are fixed during this transfer. Incoming corrections from other sources are linear, including when their target is a. A nonnegative total coefficient makes the transfer convex, including the linear equality case. An endpoint has at most six positive labels, proving the strict necessary inequality for any improvement. The example with `I⊆B`, `O=T` follows directly by substituting `W(O)=U` and the opposite-row mass U.

At unit old weights, the cyclic numerator is 120 and the complete link term is `54s`. For a fixed outgoing row, its three inside-row marginal expressions are `s−1−s²<0`, while the three outside expressions are `s−1`. This gives exactly

\[
K=120+54s+9s^2+9(s-1)_+.
\]

The resulting margin is the displayed expression. It is strictly negative on `0<s≤1`; at one it equals `−68`, and on `s≥1` its derivative `27−18s−15s²` is negative. At zero new mass, equality of the old cyclic template is retained.

## Final scope

The no-incoming two-label theorem permits arbitrary legal old templates on six labels while retaining the specified identical complete cross-row links and all stated omissions. The incoming theorems instead concern one precisely defined deletion-and-addition family inside the larger repeated-label closure. The proof does not replace that family by all legal old-repeat patterns.

All reviewed deductions remain restrictions on the proposed construction mechanisms. Beneficial incoming choices in all three columns, unequal old weights, and the additional merge inequalities are necessary conditions for a surviving incoming candidate, not a construction or a sufficient condition. Incoming two-label cooperation and broader repeated-edge choices remain outside the proved exclusions. The full source passes with these limitations and no new execution claim.
