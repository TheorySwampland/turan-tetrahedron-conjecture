# Weighted matching-template theorem

## Theorem

Every admissible finite weighted template whose missing-pair graph is a matching has limiting density at most \(5/9\). The weights may be arbitrary nonnegative real numbers, and there is no bound on support size or rational denominator.

After zero-weight labels are removed, equality holds exactly when all of the following conditions hold:

* There are three singleton or missing-pair parts, each of total weight \(1/3\).
* Every label has weighted outgoing score \(1/3\).
* The saturation consisting of every eligible distinct triple is legal, and every such triple is retained.

In particular, equality within this class has at most six positive labels. The usual balanced three-class template, including splits of a class into two identical labels, attains the bound.

The theorem is self-contained through the elementary arguments linked below. It uses neither a published extremal-number premise nor a finite weight search. It closes the arbitrary-support matching gap left open by [the earlier score-bound note](matching-bound.md). It does not settle the full counterexample problem: the missing graph of a possible counterexample must contain two adjacent edges.

## Template reduction

An arc \(i\to j\) denotes a repeated-label edge \(iij\). Full multiset legality forbids opposite arcs on one pair. A missing pair has neither arc, and an eligible distinct triple has no vertex sending arcs to both other labels. Every legal distinct-edge set is contained in the eligible set.

When missing pairs form a matching, they and the unmatched singleton labels partition the support into parts. Write \(s_P\) for a part's weight and

\[
d_i=\sum_{i\to j}w_j,
\qquad q=\sum_Ps_P^2,
\qquad r=\sum_Ps_P^3.
\]

The exact saturation identity and score mean are

\[
F_{\mathcal B}=1-r-3\sum_iw_id_i^2,
\qquad
\sum_iw_id_i=\frac{1-q}{2}.
\]

An eligible tetrahedron is precisely a directed four-cycle between two missing-pair parts. Distinct such tetrahedra share at most two vertices, so their possible deleted faces are disjoint. The exact least repair cost is therefore

\[
P_4=6\sum_{C}\min_{v\in C}\prod_{u\in C\setminus\{v\}}w_u.
\]

Every legal template satisfies \(F\le F_{\mathcal B}-P_4\). These combinatorial identities, including all repeated-label cases, are proved in [missing-pair.md](missing-pair.md). They remain valid at zero weights.

## Part-moment case

If \(q\le1/3\), weighted Cauchy and the score mean give

\[
r+3\sum_iw_id_i^2
\ge q^2+\frac34(1-q)^2\ge\frac49.
\]

If \(q>1/3\) and at most one part is heavier than \(1/3\), the elementary capped-mass lemma gives \(q-r\le2/9\), and hence

\[
r+3\sum_iw_id_i^2-\frac49
\ge r-q+\frac29+\frac34\left(q-\frac13\right)^2>0.
\]

The capped-mass lemma follows by convexly concentrating the smaller masses under their \(1/3\) cap; its full argument is in [structure.md](structure.md), and its part-mass application is in the part-moment section of the missing-pair note. Thus these cases already imply \(F\le5/9\), strictly in the second case.

## Two heavy parts

The remaining case has two parts of masses \(a,b>1/3\). Put \(c=1-a-b\) and \(\mu=ab+c(a+b)\). There can be at most two such parts. Each contains at most two labels; a singleton may be padded by a zero-weight endpoint for the following orientation classification.

For a heavy endpoint \(i\), let \(\ell_i\) be its outgoing mass among the heavy endpoints. Its score lies in \([\ell_i,\ell_i+c]\). Define

\[
E_0=\min\left\{\sum_{i\in A\cup B}w_i d_i^2+ct^2:
\ell_i\le d_i\le\ell_i+c,\quad
0\le t\le a+b,\quad
\sum_{i\in A\cup B}w_i d_i+ct=\mu\right\}.
\]

The [tail-concentration lemma](matching-bound.md) proves

\[
F\le1-a^3-b^3-c^3-3E_0-P_4.
\]

Its proof keeps the original cycle-repair cost and uses a convex relaxation of score energy. It does not require a physical merge of tail labels. The zero-tail case follows directly by omitting the tail coordinate.

Permuting the two endpoints within either part and exchanging parts divides the sixteen cross-orientations into four types. Their orbit sizes are \(2,8,4,2\). Exchanging parts acts by complemented transpose, preserving the oriented graph; no unproved symmetry under reversing all arcs is used.

| Cross-orientation type | Proven inequality | Complete proof |
| --- | --- | --- |
| All arcs in one direction | \(F_{\mathcal B}<5/9\) | [Part-moment argument](missing-pair.md) |
| One exceptional arc | \(a^3+b^3+c^3+3E_0>4/9\) | [Noncyclic case](matching-cross-case.md) |
| Two arcs in one row or column | \(a^3+b^3+c^3+3E_0>4/9\) | [Noncyclic case](matching-cross-case.md) |
| Directed four-cycle | \(a^3+b^3+c^3+3E_0+P_{AB}>4/9\) | [Directed-cycle case](matching-cycle-bound.md) |

Here \(P_{AB}\le P_4\) is the repair cost of the heavy cycle alone. The noncyclic proofs force score variance through upper interval bounds. The directed-cycle proof combines such variance with the exact heavy-cycle repair, obtaining the explicit strict margin

\[
F\le\frac59-\min\left\{\frac{(ab-c^2)^2}{40},\frac{3(ab-c^2)^3}{8}\right\}.
\]

Each of the four types is therefore strictly below \(5/9\). Extra cycles elsewhere can only lower the upper bound. This covers every two-heavy-part template, including padding by zero-weight endpoints, and completes the density proof.

## Equality

Every case with \(q>1/3\) is strict, and the two-heavy-part cases are strict regardless of \(q\). Equality must therefore occur in the \(q\le1/3\) moment chain. The function \(q^2+3(1-q)^2/4\) is strictly decreasing on \([0,1/3]\), so equality forces \(q=1/3\).

Equality in \(r\ge q^2\), applied with the part masses themselves as probability weights, forces every positive part mass to equal \(q=1/3\). There are exactly three such parts. Equality in score Jensen forces every positive label's outgoing score to equal \((1-q)/2=1/3\).

Finally, after zero weights are removed, omitting any eligible distinct triple has a strictly positive density cost. Thus equality also forces every eligible triple to be retained, and admissibility forces that saturation to be legal. Conversely, these conditions give \(r=1/9\) and \(\sum_iw_id_i^2=1/9\), hence \(F=5/9\) by the exact identity. Each part has at most two labels, proving the support bound.

## Verification and consequence

The saturation and repair identities, the part-moment argument, the tail-concentration lemma, and all three newly resolved cross-orientations passed independent analytic review. The assembled dependency chain and equality conditions were [separately audited](matching-cycle-review.md). The two new algebraic checkers compare polynomial coefficients exactly; the noncyclic checker additionally verifies all sixteen cross matrices and their four orbits. They do not replace the analytic domain and completeness arguments.

The theorem excludes all missing matchings with arbitrary support and real weights. Thus every weighted-template counterexample must have two missing pairs sharing a positive-weight label. Separately, the [new six-label theorem](six-label-three-missing.md) requires at least four missing pairs on exactly six positive labels. The already established minimum support six and rational primitive denominator twelve remain unchanged. None of these conclusions asserts a bound for arbitrary missing graphs.
