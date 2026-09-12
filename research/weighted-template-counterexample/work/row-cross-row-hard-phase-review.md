# Review of the hard cross-row clone phase

## Result and reviewed scope

**PASS.** Lacia independently read and hand-checked the complete final [primary note](row-cross-row-hard-phase.md), SHA-256 `d0cc2d972e3a96a23c2f81bdc7da5671fa5409528f53eeb5913f42a6350336e2`. The coupled private-loss inequality is valid for every actual mixed support. When the mixed support contains all twelve old labels, the proof gives a strictly negative exact density margin for every positive pair of new masses, including unequal masses and either legal new-only edge.

This conclusion retains the fixed ordered RBRB seed, all old edges, positive homogeneous cell masses within each physical row, and old-pair sublinks of the two specified containing clones at `(0,0)` and `(1,2)`. It does not exclude every proper mixed support, other clone-image pairs, or more general extensions. It produces no actual counterexample above `5/9`.

The audit read the full [entry](../ENTRY.md), the full [retained cross-row note](row-cross-row-clone.md) and its [independent review](row-cross-row-clone-review.md), the complete [top-clone graph proof](row-two-label-outgoing.md), [distinct-clone coefficient proof](row-distinct-clone-outgoing.md), and [exact two-label criterion](row-two-label-low-score.md). The literal `present()` definition in [row-link-model.py](row-link-model.py) was read as source text. The new proof does not depend on a native exclusion or an unexecuted numerical result.

## Literal graph and completion check

The top clone has all `02` and `12` cross-column pairs, no `01` pairs, the upper-blue relation within column zero, and the upper-red relation within column one. Rotating the retained lower-blue graph by two columns gives the stated second clone without permuting physical rows. Their intersection consists exactly of the two bipartite components in the primary, with no loops. Thus its full ordered score is

\[
\kappa(V)=2H^2+2AS=2S^2-2AH\ge\frac32S^2.
\]

Subtracting this intersection from the two containing graphs gives every within-row entry and all three physical cross-row matrix cases in the primary. In particular, the private graph `Q` has all `01` pairs, the column-zero star at the top cell including its loop, the upper-blue relation in column one, and the column-two row pairs `01,02,03,22,23`. No physical row interchange is used.

The exact completion formula includes all four-label multiset shapes. A single new label uses a sublink of a legal clone. Two equal new labels force deletion of the containing graph on the corresponding outgoing square, including loops. Two different new labels force at least one deletion of each common pair inside the mixed square, including repeated old endpoints. Three new labels impose the outgoing/mixed disjointness when the relevant new-only edge is present. Four new labels forbid both new-only edges together; the remaining shapes have an absent pure-new face.

After the outgoing deletions, the unrepaired common pairs can be assigned independently to the cheaper containing link. The intersection of two outgoing squares is the square of the intersection of their supports, so the inclusion-exclusion bracket in equation (3) is exact. Deleting an additional pair cannot improve the objective. Therefore equation (4) is the maximum actual margin for those fixed supports and masses, and bounds on it cover arbitrary extra deletions. Expanding `g=\pi+\kappa` and `j=\theta+\kappa` gives equation (5), whose residual terms are all nonnegative.

The coefficients `27`, `54`, `45`, and `5` in the margin agree with the exact repeated-label numerator convention. In particular, an old loop has ordered pair coefficient one, and an ordinary pair has coefficient two.

## Coupled and individual private loss

For a row with four selected cells across the two private layers, a `2+2` split pays at least one because one layer is an ordinary edge disjoint from its loop. A `3+1` or `1+3` split pays at least three. Five selected cells pay at least three, and six pay six. These give the required within-row bounds against `(2/3)e_r^2`.

For a top/lower row pair the two layers contain six disjoint matching edges in total. For a lower/lower pair they contain five. There are respectively at most `12-n_r-n_s` unselected layer vertices, each incident to at most one chosen matching edge. This proves the two matching lower bounds. The five heavy count pairs other than `(6,6)` give `1,2,3,3,4`, which dominate `(2/3)e_re_s`; the fully selected case uses the actual six or eight matrix entries. The ordinary cross-pair coefficient is two, so summing produces the square claimed in equation (6). Discarding light rows is valid because all pair weights are nonnegative. The full-support control gives the ratio tending to `2/3` as `A/S` tends to zero, proving sharpness over positive row masses.

The containing-link induced-square estimates have their stated literal hypotheses. Combining them with the exact decomposition proves equation (8) for arbitrary actual `C`; no scalar feasibility assumption enters this implication.

Both partitions used for equation (9) consist of actual complete joins and actual looped cliques. For `P`, their thresholds sum to `B+2\max(A,R)`. For `Q`, the sum is `R+2\max(A,B)`. The complete-join inequality holds in all four mass cases, and combining two nonnegative squared excesses supplies the factor `1/2`. Normalizing `S=1` gives `\kappa(V)=3/2+2v^2`; minimizing the remaining two-square expression gives the factor `2/5` in equation (10). The two final numerical graph controls correctly refute the stronger factor one and are not candidate templates.

## Full-support coefficient check

Without a new-only edge, ordering the new mass fractions does not exchange physical rows. The support caps and coupled loss give equations (11) and (12). For `0<a\le1/6`, the estimate `\mathcal H\le18y` and `r\ge(2/3)y^2` give the strict discriminant comparison when `\mathcal H>0`. For `1/6\le a\le1/2`, the weighted Cauchy coefficients and the quartic identity are correct. A possibly negative `H_0` causes no problem: the upper numerator is positive whenever `\mathcal H>0`, and Cauchy applies to its signed constant coordinate. At `a=1/2`, the zero weighted coordinate is omitted. The two shifted-polynomial bounds are respectively `-19/16` and `-17/48`, both strictly negative.

With full mixed support, a legal `xxy` edge forces the entire `x`-outgoing support to be empty. Equation (3) then reduces to

\[
E=m\{\kappa(V)+\theta(V')\}+(\beta-m)j(V'),
\]

and also satisfies `E\ge\beta j(V')`. These are precisely the two simultaneous lower bounds in (13). For `xyy`, the exchanged statement uses the already proved estimate for `\pi`; no row symmetry is needed. The cubic coefficient `5-27a^2b` is at least one.

For the heavy repeated-label case, the support cap closes `a\ge2/3`. On `[1/2,2/3)`, both branches at `D=2` are valid. In the `D\le2` chain, equality cannot persist: at `a=1/2` the cubic coefficient is `13/8>1`, while at larger `a` the comparison `1>2b` is strict. For `D\ge2`, the `c\le0` estimate is strictly below `108\mathcal G`, and the expanded polynomial in the `c>0` branch has the positive lower bound stated in the primary.

For the light repeated-label case, equation (15) is continuous and follows from taking the stronger applicable lower bound in (13). The final primary correctly states

\[
by^2-R_{\mathrm{middle}}(y)=\frac a5(3y-4)(y+2),
\]

and gives the consistently normalized derivative numerator at `y=4/3` as `[4aL+(7a-4)c]/3`. The derivative is positive throughout both initial pieces, including their endpoints. On the last piece, its sign is determined by `-c`. Hence only `y=4/3` for `c\ge0` and `y=2` for `c<0` need be tested. When the ratio is used to bound a positive `\mathcal H`, its upper numerator is positive, so squaring preserves the comparison.

The quartic at `y=4/3`, its expansion about `a=2/5`, and the reductions of its cubic and quartic terms give the uniform positive lower bound `12/25`. For `c<0`, concavity of `c` on `[1/4,1/2]` correctly forces `a<1/4`; the endpoint expansion and `a^2(1-4a)\le1/108` give `50895/256>0`. These hand bounds cover all mass fractions in the stated domains without sampling.

In every branch with positive quadratic coefficient, the discriminant is strictly negative. With nonpositive quadratic coefficient, the negative cubic coefficient already gives a strictly negative margin at every positive total new mass. Empty outgoing supports, equal new masses, the piece boundaries, and either permitted new-only edge are therefore covered. Zero or negative new masses are not part of the theorem; no such cases are needed for its conclusion.

## Correction and provenance

The two precision defects in the first circulated draft were corrected before this final audit pin: the subtraction order after equation (15), and the factor in its endpoint derivative numerator. They did not alter the proof's inequalities or scope. The entire corrected primary was read again. A separate findings-only hand audit of every scalar branch also returned PASS against the corrected primary. No unresolved mathematical issue remains in the stated result.

| Read source | SHA-256 |
| --- | --- |
| [Entry](../ENTRY.md) | `12827446f6d9bb6c137a4ce3d6745de11111122b5f2830bd7a99eb9c100aebd1` |
| [Reviewed primary](row-cross-row-hard-phase.md) | `d0cc2d972e3a96a23c2f81bdc7da5671fa5409528f53eeb5913f42a6350336e2` |
| [Retained cross-row proof](row-cross-row-clone.md) | `caeb76758b18659b8a5667126c428b7f900715ef19ca9eb572aa397def61d723` |
| [Retained cross-row review](row-cross-row-clone-review.md) | `849d372df0b6b850a9e1cb2adb89b06bbc3663b5812f67489fa24ae9a508224f` |
| [Top-clone graph proof](row-two-label-outgoing.md) | `d9fb594270a9c04027b42550002f659e640d6e0845114be75ae35e15c687a198` |
| [Distinct-clone scalar proof](row-distinct-clone-outgoing.md) | `b30b87d9016f4ebcbef4a580991a2a6c71dd12d2faa85ad5fc5c6571fa028e0f` |
| [Exact two-label criterion](row-two-label-low-score.md) | `f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf` |
| [Literal old predicate](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |

This audit used hand reasoning, source reads, and metadata hashes only. No mathematical program, import, enumeration, compilation, solver, proof checker, or historical replay was run. Only this new review was written; historical files and commits were unchanged.
