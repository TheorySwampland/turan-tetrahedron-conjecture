# Row outgoing-edge obstruction review

Status: **PASS.** Conditional on the accepted ordinary bound \(\operatorname{ex}_3(13,K_4^{(3)})\le174\), every legal one-new-label extension of the fixed twelve-label row seed has density strictly below \(5/9\) when the old labels retain equal weights and the new label has any positive weight. Both \(ijx\) and \(xxi\) edges may be chosen arbitrarily subject to legality. This closes the feasibility gap recorded in the earlier [second-order preflight](row-second-order-review.md), which remains unchanged as a historical record.

Lacia independently read the complete [finite-bound transfer note](finite-bound-transfer.md), checked the row-link source and accepted proof scope, and audited the counting inequality and all algebra below. A separate analyst independently checked the source-derived outgoing degrees and every claimed disjointness. This review involved no mathematical execution, solver, proof-checker invocation, or parameter search. Only this new review file was written.

The complete current primary note [row-outgoing.md](row-outgoing.md) was subsequently read and compared against this independent derivation. Its degree table, bounds, integrality step, discriminants, strictness, and scope agree. The reviewed primary-note SHA-256 is `c5332d98efd86a46729b505a2be6e878fe400f8c4fba87d9c3d3643ef0b41fcd`. This identity was obtained by a metadata-only file hash; no mathematical computation was invoked.

## Source premise and fixed scope

The finite-bound transfer note explicitly takes \(b_{13}=174\) as an ordinary simple-hypergraph bound reported in Frohmader's arXiv:0806.4208v1 introduction. It records the further source trail through Sidorenko's survey to Radziszowski and Zou, cited there as a personal communication. The bound is an accepted literature premise, not a newly checked local thirteen-vertex certificate. The present conclusion has that same dependency.

The fixed old seed has twelve unit-weight labels, four rows with colors red/blue/red/blue, 136 distinct-label edges, 48 repeated-label edges, and \(K_0=960\). The checked row-link proof gives \(W\le80\) under every old-edge link clause. Allowing \(xxi\) adds legality conditions but does not remove those old-edge clauses, so the verified bound still applies.

Let \(L_{ij}\) select \(ijx\), including \(i=j\), and let \(R_i\) select \(xxi\). Define

\[
W=\sum_iL_{ii}+2\sum_{i<j}L_{ij},\qquad
\ell=\sum_iL_{ii},\qquad D=\sum_iR_i.
\]

No old edge is deleted, and \(xxx\) is absent. The full necessary-and-sufficient legality conditions remain those proved in the earlier preflight.

## Outgoing degree and missing weight

Every old label has exactly four outgoing repeated edges \(iij\). In the same column, \(j\) must be above \(i\) and have the opposite color, giving counts \(0,1,1,2\) by row. Exactly one neighboring column direction is permitted by the color of \(i\). Among its four labels, only opposite-colored labels above \(i\) are further excluded, giving counts \(4,3,3,2\). Each row therefore has total outgoing degree four.

Let \(S=\{i:R_i=1\}\) and \(T=\{i:L_{ii}=1\}\). Legality of \(xxii\) makes these sets disjoint. Legality of \(xxij\) forces all link pairs inside \(S\) absent, contributing missing weight \(D^2\), including their loops.

There are also \(12-D-\ell\) absent loops outside \(S\). For each \(i\in T\), every one of its four old outgoing arcs \(iij\) forces \(L_{ij}=0\) through the old repeated-edge clause. The resulting \(4\ell\) unordered off-diagonal pairs are all distinct: a duplicate from two centers would require opposite old arcs \(iij\) and \(ijj\), forbidden by the old four-multiset \(iijj\). Each pair meets \(T\), so none lies inside \(S\times S\). None is a loop.

The three missing-weight sets are therefore disjoint. Since the total available link weight is 144,

\[
\boxed{144-W\ge D^2+(12-D-\ell)+8\ell
=D^2+12-D+7\ell.}
\]

In particular,

\[
W\le132-D^2+D-7\ell\le132-D^2+D.
\]

## Ordinary thirteen-vertex transfer

Take one ordinary vertex per template label. The repeated-label edges do not appear, and the ordinary edge count is exactly

\[
136+\frac{W-\ell}{2}.
\]

Full template legality implies legality of this ordinary hypergraph, irrespective of the positive weight assigned to \(x\). The accepted bound of 174 therefore gives

\[
\ell\ge W-76.
\]

Substitution into the missing-weight inequality yields

\[
\boxed{W\le\frac{664-D^2+D}{8}.}
\]

At \(W=80\), one has \(\ell\ge4\) and

\[
64\ge D^2+12-D+28,
\qquad D^2-D\le24.
\]

Thus \(D\le5\). The previously proposed \(W=80,D=7\) target is impossible. The earlier one-copy count alone left a loop-count possibility; the disjoint outgoing-edge count removes it.

## Every positive new-label weight

For new-label weight \(\varepsilon>0\),

\[
9K_\varepsilon-5Q_\varepsilon^3
=\varepsilon\bigl[(27W-2160)+(27D-180)\varepsilon-5\varepsilon^2\bigr].
\]

Write the bracket as \(f(\varepsilon)\). There are only thirteen possible integers \(0\le D\le12\).

* If \(D\le6\), the checked bound \(W\le80\) makes the constant term nonpositive, while \(27D-180\le-18\). Hence \(f(\varepsilon)<0\) for every positive \(\varepsilon\).
* If \(D=7\), the new bound gives \(W\le622/8\), hence \(W\le77\) by integrality. Thus \(f(\varepsilon)\le-81+9\varepsilon-5\varepsilon^2\), whose discriminant is \(81-1620=-1539<0\).
* If \(D=8\), the new bound gives \(W\le76\). Thus \(f(\varepsilon)\le-108+36\varepsilon-5\varepsilon^2\), whose discriminant is \(1296-2160=-864<0\).
* If \(9\le D\le12\), use \(W\le132-D^2+D\). The discriminant of the resulting upper quadratic is

    \[
    (27D-180)^2+20\bigl[27(132-D^2+D)-2160\bigr]
    =189D^2-9180D+60480.
    \]

    It equals \(-6831\) at \(D=9\) and strictly decreases through \(D=12\), since its derivative \(378D-9180\) is negative throughout this interval. Thus the upper quadratic is strictly negative everywhere.

Every quadratic in the last three cases has negative leading coefficient and negative discriminant, so these cases also give \(f(\varepsilon)<0\). Consequently

\[
9K_\varepsilon-5Q_\varepsilon^3<0
\qquad\text{for every }\varepsilon>0.
\]

The conclusion holds for all real positive relative weights of the one new label, and hence for all rational choices and their integer rescalings. It does not cover changing the old relative weights, deleting old edges, changing the seed, or adding more than one new label. No further native pilot is needed to exclude the stated fixed-seed family. This independent review is complete and frozen.
