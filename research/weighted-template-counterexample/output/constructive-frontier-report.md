# Constructive frontier report

The counterexample goal remains unresolved. The best actual verified limiting density remains exactly \(5/9\). This continuation completed the compressed global-action model, derived a different coupled construction, and tested arbitrary new-vertex links of a different equality seed. It produced two checked restricted exclusions, an exact new construction formula, and an analytic exclusion of the entire fixed-seed single-label extension, but no strict counterexample.

The research lead read [ENTRY.md](../ENTRY.md) in full and continued from commit `06f804c`. The [preceding report](constructive-reset-report.md) remains the historical record for the earlier designated-arc proof and constructive pilots. Its global-action timeout is superseded only within the precise scope below. The present work follows the [strategy reassessment](../work/strategy-reassessment.md): a larger timeout alone did not justify continuing an unchanged search.

## Global action

The diagonal \(C_3\) action rotates each of four rows of three labels simultaneously. Under the retained [finite count frontier](../work/next-finite-branch.md), a strict uniform invariant template must have repeated-edge count \(A=51\), distinct-edge count \(T=135\), and numerator \(K=963\). The row outdegrees are \((5,4,4,4)\) up to row permutation. Exactly one additional star-free triple is absent, and invariance forces that triple to be a full row. Its row is either the unique high-degree row or one of the other three rows, modulo row permutation.

This structure gives a complete encoding of that strict frontier with 261 variables and 3,508 clauses, instead of the previous 3,692 variables and 115,030 clauses. The clauses choose repeated-edge arcs, enforce row degrees and opposite-arc exclusion, represent rooted stars exactly, and cover every distinct quartet. A selector handles both possible deleted-row cases in one formula. The [full derivation](../work/orbit-frontier.md) includes decoding and every repeated-label shape; the [independent preflight](../work/orbit-frontier-audit.md) checks the reductions and controls.

One CaDiCaL invocation returned UNSAT, and one DRAT check returned `s VERIFIED`. Hence the strict uniform diagonal-action model is excluded, conditional on the accepted finite count premises. The cyclic construction supplies equality, so its maximum is exactly \(5/9\). This is not an unrestricted twelve-label or arbitrary-weight upper bound. The [ledger](../work/orbit-frontier-ledger.json) pins all 24 supporting artifacts, including the 979,599-byte proof.

## Coupled construction

An initial cyclic-only proposal allowed pair links to depend on the outside color. An analytic averaging argument showed that all those links have the same feasible set once the internal construction is fixed; choosing a common best link loses nothing. The equal-macroclass version also has an explicit negative deletion penalty. This proposal was discarded before execution. Allowing unrestricted internal hypergraphs would include the original problem, so no general exclusion of that larger scheme is claimed.

The replacement [three-block construction](../work/correlated-lift.md) has a cyclic three-color template within each block and permits both directions of cross-block links. Two nontrivial shift choices produce a missing-pair cycle on nine labels. Complete legality reduces the eighteen available three-block triples to nine disjoint conflict pairs. For arbitrary nonnegative weights, the exact optimal contribution of these triples is six times the sum, over those pairs, of the larger of their two weight products. Selecting the maximizing endpoint in each pair gives an actual legal template.

If the colors within each block have equal weights and the block masses are \(a,b,c\), the maximum numerator is

\[
K=\frac59(a+b+c)^3-\frac43abc.
\]

Thus the uniform nine-label value is \(41/81\), below the target. This formula on the block-uniform slice does not bound arbitrary color weights.

One prescribed diagnostic examined 486 coordinate directions leaving balanced two-block equality faces. None had positive linear margin. Ninety had zero linear margin, and all ninety had negative quadratic margin, with maximum \(-36\). These are the two phases, three specified faces, twenty-seven integer splits, and three absent-color directions; they are not all boundary perturbations or a continuous optimization. Six literal templates were checked by the producer and independently replayed: 2,970 four-label multiset checks in each receiver, with exact matching numerators and no tetrahedra. The [review](../work/correlated-lift-preflight.md) distinguishes those six independent receptions from the unrepeated direction calculation.

## New-vertex link

A seed adapted from Frohmader's [ordered colored-row construction, version 1](https://arxiv.org/html/0806.4208v1) gives twelve unit-weight labels in four red/blue alternating rows, with \(Q=12,K=960\). The adaptation retains all row colors when labels are blown up. Both the source construction and the repeated-label transfer were independently reviewed.

Keep this seed fixed and add a label \(x\), initially omitting all \(xxi\) edges. Its arbitrary pair link \(L\), including loops, is legal exactly when each old edge \(abc\) forbids the simultaneous presence of \(L_{ab},L_{ac},L_{bc}\). Its integer score is

\[
W=\sum_iL_{ii}+2\sum_{i<j}L_{ij}.
\]

The [exact reduction](../work/row-link.md) shows that \(W\ge81\) would give a strict rational counterexample: at \(W=81\), scaling all old weights to seven and giving \(x\) weight one would yield \(Q'=85,K'=341187\) and margin \(9K'-5(Q')^3=58\). This is a conditional conversion; no such link was found.

The fixed preflight passed eight literal templates, 45 clone-link scores, and 10,765 four-label multiset checks. One solver returned UNSAT for the 899-variable, 8,076-clause formula targeting \(W\ge81\). Its complete proof was verified after a checker-only recovery. Clone links attain 80, so the exact maximum is \(W=80\). Consequently this fixed seed cannot improve by adding one label while omitting every \(xxi\). The link computation alone leaves old-weight changes, old-edge changes, outgoing edges \(xxi\), and joint insertions open. The final analytic argument below additionally closes outgoing edges while retaining the old seed and weights. The [independent review](../work/row-link-review.md) and [artifact ledger](../work/row-link-ledger.json) retain the complete scope and proof provenance.

## Execution record

| Route | Actual invocation | Recorded CPU second | Scope of time |
| --- | --- | ---: | --- |
| Compressed action | One mathematical preflight, one solver, one proof checker | 0.85 | Complete external command CPU at displayed precision; 0.87 including the separate metadata freeze. |
| Coupled lift | One direction/fixture producer, one independent six-fixture replay | 0.027038 | Process intervals before export; excludes startup and export. The primary whole command separately records 0.06 CPU second. |
| Row link | One mathematical preflight, one solver, two proof checkers | 9.07 | Complete external command CPU at displayed precision, including the censored first checker. |

The row-link pilot's first checker reached its two-second CPU cap. Its original `UNSAT_UNCHECKED` record and empty buffered log remain unchanged. The solver had already closed the complete 7,965,360-byte proof. A separately reviewed recovery spent 3.42 complete-command CPU seconds checking exactly those bytes and returned `s VERIFIED`; the route total stayed below its original twelve-second allocation. This was one extra proof check, not another solver or mathematical preflight. No failed mathematical preflight occurred in any of these three routes. Prelaunch control and launcher corrections are retained in their reviews.

Native work was sequential. The recorded combined peak-RSS upper bounds were 83,492,864 bytes for the compressed action and 106,938,368 bytes for the row-link route, within their 200 MB allowances. The coupled producer's external peak was 24,395,776 bytes; its independent replay did not record memory, so a measured whole-route peak is unavailable. These timing intervals have different boundaries and are not added into a purported exact campaign total. No solver or mathematical calculation was repeated by the final metadata reviewer.

## Boundary proposal and complete extension obstruction

The fixed uniform action and the fixed-seed link problem are now decided and need no larger rerun. The coupled construction has an exact arbitrary-weight formula, but its uniform gap and nonpositive prescribed boundary derivatives do not justify a broader weight scan by themselves. General missing graphs, other group actions, and the six previously open two-type families remain outside the exclusions; listing them does not establish their priority.

A proposed continuation retained the row-link boundary \(W=80\) and permitted outgoing edges \(xxi\). Write \(R_i=1\) when \(xxi\) is present and \(D=\sum_iR_i\). The additional constraints are \(R_iL_{ii}=0\) and \(R_iR_jL_{ij}=0\) for distinct \(i,j\). With the old weights one and the new weight \(\varepsilon\), the exact margin at \(W=80\) becomes

\[
9K-5Q^3=(27D-180)\varepsilon^2-5\varepsilon^3.
\]

Thus a compatible \(D\ge7\) would be constructive evidence: \(D=7,\varepsilon=1\) gives \(Q=13,K=1221\), and strict margin four. This target changes the mechanism by seeking a positive quadratic term after the first derivative has been proved nonpositive. Its [analytic preflight](../work/row-second-order-review.md) correctly establishes this conditional conversion. A later counting argument excludes the target before any additional native pilot.

The preflight further narrows the target to exactly \(D=7\). The outgoing set forces missing link weight \(D^2\), so \(W=80\) gives \(D\le8\). Equality at \(D=8\) would force every complementary loop and pair present, violating an old repeated-edge clause. This narrowing alone does not decide feasibility at \(D=7\).

The subsequent [complete extension obstruction](../work/row-outgoing.md) uses the accepted ordinary bound \(b_{13}\le174\), explicitly retained as an external premise in [finite-bound-transfer.md](../work/finite-bound-transfer.md). Let \(\ell\) count present link loops. Every seed label has repeated outdegree four. Loops at those labels force distinct missing link pairs with at least one endpoint outside the outgoing set, giving

\[
144-W\ge D^2+12-D+7\ell.
\]

The ordinary one-copy extension has \(136+(W-\ell)/2\) edges, so the finite bound gives \(\ell\ge W-76\). At \(W=80\), these inequalities force \(D\le5\), excluding the seven-edge proposal. More generally they give \(W\le132-D^2+D\) and \(8W\le664-D^2+D\). Together with the checked \(W\le80\), a short negative-discriminant argument proves strict density loss for every positive new weight and every possible \(D\). The [independent review](../work/row-outgoing-review.md) verifies the full proof and its external-premise dependence. No new mathematical program or native invocation was used.

Thus the whole fixed-seed single-label route is now closed, even allowing every outgoing repeated edge. The old edge relation and relative old weights remain fixed in this result. Further constructive work must change those data or permit joint insertions, whose mixed terms are outside the single-label proof. No larger rerun of the retired boundary target is warranted. The earlier preflight and first report version remain preserved in commit `9cbffa4`.

The [final assembly review](../work/constructive-frontier-review.md) checks the claims, source identities, archives, and invocation accounting without rerunning mathematical work. Commits use explicitly frozen paths within this unit; concurrent unfinished files are left outside each batch. The strict counterexample objective remains active.
