# Independent sink-template review

## Result

Independent review passed the [marked-sink theorem](sink-template.md): every legal weighted base on at most five labels, with any designated set \(I\) of labels having no outgoing repeated edge, satisfies

\[
F(E,w)+\frac59\sum_{i\in I}w_i^3\le\frac59,
\qquad w_i\ge0,\quad\sum_iw_i=1.
\]

The [persistent independent checker](sink-template-review.py) reproduced all 10,631 maximal labeled bases and all 658 marked isomorphism classes. It verified every continuous certificate by a different polynomial calculation and independent principal-face arithmetic. Its [result](sink-template-review.json) stores the regenerated classes, transfer coefficients, all remainder matrices, occurrence references, arithmetic counts, and source hashes. No class remains unresolved or unaudited.

Together with the substitution lemma, this excludes every finite hierarchy built from these bases by filling only designated sink classes, provided its terminal constructions have density at most \(5/9\). Bases and weights may vary between nodes, and there is no bound on the hierarchy's final support. This is a restricted construction theorem, not a resolution of the unrestricted counterexample task.

## Independent classification

The producer chooses a repeated-edge orientation first. The review reverses that order: it considers every distinct-edge subset, then enumerates its maximal compatible repeated-edge sets, with all marked-sourced arcs forbidden.

The forbidden clauses are derived from actual four-vertex sets on two copies of every base label. Their pullbacks recover every relevant multiset obstruction: reciprocal repeated edges, a pair of outgoing arcs together with its distinct triple, and an ordinary tetrahedron. Patterns needing three or four copies of one label already have an absent constant triple. Clauses containing a forbidden marked-sourced edge cannot be violated and are removed from the compatibility calculation.

After a legal distinct-edge subset is fixed, each active clause forbids exactly a pair of allowed repeated edges. The maximal compatible arc sets are therefore the maximal cliques of the complementary conflict graph, enumerated by a pivoted Bron–Kerbosch recursion. The reviewer then rejects candidates permitting any further distinct edge. Every remaining missing permitted edge is checked directly to create a forbidden clause when added.

This enumeration is complete. A maximal legal marked template supplies one of the enumerated distinct-edge sets; its repeated edges must be maximal compatible with that set, or an allowed repeated edge could be added. The subsequent distinct-edge test keeps exactly the templates maximal under both kinds of allowed additions. Every legal marked template is contained in a maximal one from the same family, and adding edges cannot decrease the augmented objective at nonnegative weights.

Canonicalization uses every permutation preserving the marked set. It transports the full repeated-and-distinct edge mask. The independently obtained canonical masks and their orbit sizes agree exactly with the producer:

| Base label count | Marked count | Maximal labeled base | Marked class |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 |
| 2 | 2 | 1 | 1 |
| 3 | 1 | 5 | 3 |
| 3 | 2 | 3 | 2 |
| 3 | 3 | 1 | 1 |
| 4 | 1 | 83 | 18 |
| 4 | 2 | 31 | 10 |
| 4 | 3 | 10 | 4 |
| 4 | 4 | 4 | 1 |
| 5 | 1 | 7,741 | 351 |
| 5 | 2 | 2,067 | 192 |
| 5 | 3 | 518 | 59 |
| 5 | 4 | 130 | 12 |
| 5 | 5 | 35 | 2 |
| Total | | 10,631 | 658 |

The source, classification, and bound hashes agree with the frozen producer records. The review imports no producer classification, differentiation, or quadratic-certificate routine.

## Augmented certificate

The correct homogeneous objective and deficit are

\[
G(w)=9F(E,w)+5\sum_{i\in I}w_i^3,
\qquad D(w)=5\left(\sum_iw_i\right)^3-G(w).
\]

The reviewer builds this cubic directly by expanding \(5(\sum_iw_i)^3\), subtracting the repeated-edge coefficients 27 and distinct-edge coefficients 54, and subtracting the marked cubes with coefficient five. Thus the pure-cube coefficient is zero at a marked label and five at an unmarked label. No derivative formula from the producer is reused.

All 96 convex-transfer certificates passed. For a proposed direction \(q=e_i-e_j\), the reviewer calculates

\[
G(e_k+q)+G(e_k-q)-2G(e_k)
\]

for every coordinate basis vector \(e_k\). A cubic's centered second difference equals its directional second derivative at the center. These are therefore exactly the coefficients of the linear polynomial \(G''[q,q]\); every coefficient is nonnegative. This proves convexity on every nonnegative fixed-sum transfer segment, including the added marked-cube terms. Signed vectors used in these polynomial evaluations are formal evaluation points, not proposed template weights.

For all 562 ray certificates, the reviewer expands the entire substitution \(w=x+rv\) monomial by monomial for every possible minimizing label \(k\), with \(x_k=0\). Terms containing no \(r\) are checked against the restricted boundary cubic. Dividing the remaining cubic terms by \(r\) produces independently the symmetric integer matrix in

\[
D(x+rv)-D(x)=\frac r2z^{\mathsf T}Mz.
\]

All 1,898 remainder occurrences passed. There are 1,579 distinct matrices across the complete audit; the result retains their exact entries and links every occurrence to its matrix. The independent checker examined 3,331 singular and 44,316 nonsingular principal faces, finding no negative witness.

The arithmetic helper is the previously independent [sparse-family reviewer](six-label-sparse-review.py), used read-only and identified by its hash. Its criterion rejects a symmetric matrix if a nonsingular principal matrix \(A\) has \(A^{-1}(-\mathbf1)>0\) coordinatewise. Such a vector is a negative quadratic witness. Conversely, a negative minimum on the probability simplex with minimal positive support has a nonsingular principal matrix: a kernel vector would have coordinate sum zero by stationarity, and shifting along it to a smaller face preserves the negative value, contradicting minimal support. Scaling the stationary minimizer then gives the stated positive solution. This justifies skipping singular principal matrices. Bareiss determinants and Cramer's-rule signs are exact; no eigenvalue tolerance or numerical optimizer is used.

## Induction and substitution

Deleting a zero-weight label preserves legality and the sink property of every remaining marked label. The remaining marked set can be relabeled to an initial segment. If a marked label disappears, its cubic bonus is zero; if the marked set becomes empty, the established ordinary support theorem supplies the boundary bound. For a one-label template whose sole label is marked, \(D\) is identically zero, which the reviewer checks directly. Ray endpoints with positive total mass are handled by normalization and cubic homogeneity; the all-zero endpoint has \(D(0)=0\).

Thus both reduction methods lower the base dimension. A boundary template need not be maximal: its augmented objective is dominated by a maximal template in its smaller marked family. There is no induction at the same dimension. The reviewer additionally checked all 3,235 single-label structural restrictions of the classified representatives. A separate analytic audit passed the induction and the finite-hierarchy statement after the base-case wording and homogeneity clarification were made explicit in the primary note.

The substitution lemma exhausts the multiplicities of four vertices among base classes. Four in one class are governed by that class's internal legality. For a \(3+1\) pattern, an unfilled class has no internal edge, while a filled sink has no repeated edge directed toward the outside label. Every other pattern uses only external triples and would give a forbidden configuration in the original base. Incoming repeated edges cause no additional obstruction. Zero-weight classes do not affect the density identity.

The concrete calibration replaces each marked label by a balanced cyclic three-label template. In integer arithmetic, its three new weights equal the original integer weight, while each unmarked weight is multiplied by three. Consequently the expanded numerator and total mass obey

\[
K_{\mathrm{expanded}}=27K_{\mathrm{base}}+15\sum_{i\in I}z_i^3,
\qquad Q_{\mathrm{expanded}}=3Q_{\mathrm{base}}.
\]

The reviewer built two seeded expansions for every representative, one with positive weights and one allowing zeros. All 1,316 expansions had exactly the predicted score and label count, and passed 533,726 four-label-multiset checks through the independent full receiver. As a negative control, filling a class with an outgoing repeated edge creates a mixed tetrahedron and is rejected.

For repeated use of one normalized base, put \(s=\sum_{i\in I}w_i^3\). The recurrence is \(d_{n+1}=F+s d_n\). When \(s<1\), its limit is \(F/(1-s)\), with the same strict-improvement condition as one balanced three-class substitution. When \(s=1\), one marked class has all the weight and \(F=0\); the quotient is undefined and recursion merely retains its child's density. For arbitrary finite hierarchies, induction from the terminal constructions bounds every child by \(5/9\), then the augmented theorem bounds its parent. Limits of these bounded finite densities remain at most \(5/9\).

## Reproduction and resource

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-template-review.py --cpu-limit 30
```

The complete recorded calculation used 1.365 CPU seconds and 42,057,728 bytes of peak resident memory, below the 30-second and 300-MB review limits. The process uses exact Python integers and the existing independent arithmetic helper. No dependency was installed, no native solver or weight optimizer was run, and all producer sources and records were read without modification.

The input hashes are `d98e722dde638a513c8ea3da2e88d040946035ba83fa5de58bfaae79ac564534` for the classification and `0feb8b8535922f77fd6a4924f64ecd667f488d7a7dcc8c20be5e3e4b5884752e` for the compact bound record. The producer source hash is `daa63870546c1cc6ab713511cc41915ae71435e109ada75d8e06884380d9ab98`. Full reviewer, helper, receiver, and input hashes are retained in the result JSON.
