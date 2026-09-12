# Repeated-new-label boundary extension review

Status: **analytic preflight PASS; feasibility is unresolved**. The proposed Boolean conditions are necessary and sufficient for a legal extension of the fixed twelve-label seed, and the exact positive-margin conversion is correct. The checked first-order link bound does not exclude this boundary target. Lacia read `ENTRY.md` in full, [row-link.md](row-link.md), [row-link-model.py](row-link-model.py), the retained [row-link review](row-link-review.md), and the [proof recovery result](row-link-proof-recovery-result.json). A separate analyst independently checked all multiset shapes, arithmetic, and the elementary target narrowing below. Neither reviewer built or ran a mathematical program, search, or solver.

## Complete Boolean model

Fix the legal old seed with twelve unit-weight labels, colors red/blue/red/blue by row, numerator \(K_0=960\), and mass \(Q_0=12\). Keep every old edge. Add one new label \(x\). For unordered old-label pairs, including loops, let \(L_{ij}=L_{ji}\) select \(ijx\). Let \(R_i\) select \(xxi\). The edge \(xxx\) is absent.

The full multiset predicate is equivalent to these clauses:

\[
\neg L_{ab}\lor\neg L_{ac}\lor\neg L_{bc}
\qquad(abc\text{ an old edge}),
\]

\[
\neg R_i\lor\neg L_{ii}\qquad(i\text{ old}),
\]

\[
\neg R_i\lor\neg R_j\lor\neg L_{ij}
\qquad(i<j\text{ old}).
\]

Duplicate literals in the old-edge clause are removed. Thus an old repeated edge \(aab\) gives \(\neg L_{aa}\lor\neg L_{ab}\).

For necessity and sufficiency, partition a four-label multiset by its number of copies of \(x\). With zero copies, old legality applies. With exactly one copy, the other three labels form precisely the old-edge clause, including repeated old labels. For \(xxii\), the distinct face types are \(xxi\) and \(xii\), giving the second clause. For \(xxij\) with \(i\ne j\), the distinct face types are \(xxi,xxj,xij\), giving the third. Three or four copies of \(x\) leave the absent face \(xxx\). These cases exhaust the full predicate.

There are 78 link variables and twelve new repeated-edge variables. The retained seed has 184 old-edge link clauses; the extra shape conditions add twelve binary clauses and 66 ternary clauses, before any objective encoding. This is a description of the exact finite model, not an assertion that a satisfying assignment exists.

## Exact numerator and target

Put

\[
W=\sum_iL_{ii}+2\sum_{i<j}L_{ij},\qquad D=\sum_iR_i.
\]

Give each old label weight one and \(x\) weight \(\varepsilon\ge0\). A loop link \(iix\) contributes \(3\varepsilon\), a distinct link \(ijx\) contributes \(6\varepsilon\), and \(xxi\) contributes \(3\varepsilon^2\). Therefore

\[
K_\varepsilon=960+3W\varepsilon+3D\varepsilon^2,
\qquad Q_\varepsilon=12+\varepsilon,
\]

\[
9K_\varepsilon-5Q_\varepsilon^3
=(27W-2160)\varepsilon+(27D-180)\varepsilon^2-5\varepsilon^3.
\]

At \(W=80\), this becomes

\[
\varepsilon^2(27D-180-5\varepsilon).
\]

It is positive at some positive rational \(\varepsilon\) exactly when \(D\ge7\). In the first possible case \(D=7\), every \(0<\varepsilon<9/5\) works. In particular, \(\varepsilon=1\) would give the complete integer-weight certificate

\[
Q=13,\qquad K=960+240+21=1221,
\qquad 9K-5Q^3=10989-10985=4.
\]

This remains conditional on an actual satisfying \((L,R)\). A positive rational \(\varepsilon\) can also be cleared to integer weights without changing density. The full multiset predicate above then guarantees tetrahedron-free ordinary blowups, with asymptotic density \(K_\varepsilon/Q_\varepsilon^3\).

## A useful exact narrowing

Let \(S=\{i:R_i=1\}\), with \(|S|=D\). The additional clauses force every loop and pair inside \(S\) to be absent from \(L\). Their total missing weight is

\[
D+2\binom D2=D^2.
\]

The total available link weight is \(12+2\binom{12}{2}=144\), so \(W\le144-D^2\). Hence \(W=80\) implies \(D\le8\).

If \(D=8\), the 64 forced missing weight already exhausts \(144-80\). Every other loop and pair must then be present. Choose any label \(i\) outside \(S\). This seed has a repeated old edge \(iij\) to an appropriate neighboring column in its own row: all cells of that row have the same color, and one cyclic neighboring direction is permitted by `present()`. But then both \(L_{ii}\) and \(L_{ij}\) are present, contradicting its old-edge clause. Thus \(D=8\) is impossible.

Consequently the proposed improving boundary target is exactly

\[
W=80,\qquad D=7,
\]

together with all clauses above. Satisfiability of this explicit finite system is equivalent to a legal thirteen-label extension with these statistics; any satisfying assignment would have the positive margin just computed.

## Existing bound and count scope

The checked proof excludes \(W\ge81\) under the old-edge link clauses. Those clauses still apply here, so the proof continues to imply \(W\le80\). It says nothing about the maximum possible \(D\) among links attaining \(W=80\). The proof therefore supplies the boundary on which this model operates; it does not certify that the new target is unsatisfiable.

The accepted counts of 136 distinct and 48 repeated old edges describe the fixed seed. They are not an upper bound on arbitrary thirteen-label templates. To distinguish the ordinary one-copy count from the density numerator, write \(\ell=\sum_iL_{ii}\). At \(W=80,D=7\), the one-copy ordinary hypergraph would have

\[
136+\frac{80-\ell}{2}=176-\frac\ell2
\]

edges. Its repeated template edges do not appear as ordinary edges when every label has only one physical vertex. The total repeated-template-edge count would be \(48+\ell+7\), and indeed

\[
6\left(176-\frac\ell2\right)+3(55+\ell)=1221.
\]

Here \(\ell\) is even and at most five because all seven \(R\)-labels have absent loops, so \(\ell\in\{0,2,4\}\). Even a separately established ordinary thirteen-vertex upper bound of 174 would only remove the first two possibilities through this count; it would not itself remove \(\ell=4\). No such additional bound is asserted or invoked in this review. The accepted six-label bound also has no immediate scope over this thirteen-label extension.

The earlier checked link bound and retained construction counts therefore do not immediately rule out the specified target. No assignment, infeasibility proof, new computation, or counterexample is claimed. This review is complete and frozen; it authorizes no further native pilot in the current batch.
