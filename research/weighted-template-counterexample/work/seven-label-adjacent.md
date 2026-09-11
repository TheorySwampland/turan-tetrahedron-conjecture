# Seven-label exclusion for adjacent missing pairs

## Status

**Theorem.** Every admissible seven-label template with exactly two adjacent missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one. The complete classification and every certificate have passed [independent review](seven-label-adjacent-review.md).

The classification contains 1,496,960 labeled maximal distinct-edge templates and 31,340 isomorphism classes. A legal repeated-edge addition reduces 4,644 classes to the established [arbitrary-support matching theorem](matching-theorem.md). The remaining 26,696 classes have 432 convex-merge and 26,264 exact ray certificates, using the [complete six-label theorem](six-label-complete.md) on the boundary. No class is unresolved or unexamined.

Together with the matching theorem, this excludes every seven-label template with at most two missing pairs. A counterexample with exactly seven positive-weight labels therefore needs at least three missing pairs. The unrestricted counterexample objective remains open.

## Complete orientation quotient

Fix the missing pairs to be \(01\) and \(02\), with tail labels \(3,4,5,6\). The fixed missing graph has automorphism group \(S_2\times S_4\), of order 48: label zero is fixed, labels one and two may be exchanged, and the four tail labels may be permuted.

Admissibility permits exactly one repeated-edge orientation on each nonmissing pair. Thus there are \(2^{19}=524,288\) labeled orientations. Exchanging one and two lets every orbit be represented with the arc \(1\to2\). Once this is fixed, the leaf exchange cannot stabilize an orientation, leaving precisely the tail permutations.

The program independently enumerates all 64 tournaments on the four tail labels under all 24 permutations. It finds four types, with automorphism orders \(1,3,1,3\). After choosing each canonical tail tournament, there are \(2^{12}=4096\) core-to-tail orientation patterns. These patterns are then quotiented by that tail tournament's automorphisms.

The result has exactly 11,008 orientation orbits: 10,880 of size 48 and 128 of size 16. Their orbit sizes sum to 524,288. Burnside also gives this count directly. Each trivial tail automorphism group contributes 4,096 orbits. Each group of order three contributes

\[
\frac{4096+2\cdot64}{3}=1408,
\]

because either nonidentity rotation has six orbits on the twelve core-to-tail bits.

The final distinct-edge quotient uses the stabilizer of the chosen complete orientation. It does not reuse the entire tail automorphism group after the core-to-tail bits have broken some of that symmetry.

## Exact shared-face repair

A distinct triple is eligible precisely when it contains no vertex with two outgoing arcs inside it. An eligible tetrahedron therefore has at most four arcs, since every one of its vertices has outdegree at most one within that tetrahedron. A quartet with at most one missing pair has at least five arcs, so every eligible tetrahedron must contain both missing pairs. Consequently it is exactly \(012d\) for a tail label \(d\).

With \(1\to2\) fixed, the unique conflicting core-to-tail orientation is

\[
0\to d,\qquad 2\to d,\qquad d\to1.
\]

All conflicts share the face \(012\). Their other three faces are private to the relevant tail label. If there are \(c\ge1\) conflicts, every inclusion-minimal cover is therefore either the singleton \(\{012\}\), or a choice of exactly one of the three private faces from each conflict. These give exactly \(1+3^c\) covers. If \(c=0\), the unique minimal cover is empty.

This enumerates every maximal admissible distinct-edge set for the fixed orientation. It retains all minimal covers, including those that are never cheapest for a particular selected weight vector. No choice of weights is used in the classification.

| Conflict count | Labeled orientation count | Minimal cover count per orientation |
| ---: | ---: | ---: |
| 0 | 307,328 | 1 |
| 1 | 175,616 | 4 |
| 2 | 37,632 | 10 |
| 3 | 3,584 | 28 |
| 4 | 128 | 82 |

The histogram also follows from \(128\binom4c7^{4-c}\): each tail label has one conflicting incidence pattern among eight, the tail tournament has 64 choices, and the orientation of pair \(12\) has two choices. Summing the last two columns' products gives 1,496,960 labeled maximal distinct-edge templates.

Every representative is checked against all literal four-label-multiset constraints. Adding any absent distinct triple must fail those constraints. Every admissible nonmaximal distinct-edge set is contained in a maximal one with the same repeated arcs, and adding distinct edges cannot decrease density at nonnegative weights.

| Tail tournament code | Tail type | Tail automorphism order | Orientation class | Maximal distinct-edge class | Legal extension | Fully maximal survivor |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 0 | Transitive | 1 | 4,096 | 11,695 | 1,713 | 9,982 |
| 2 | Directed triangle pointing to a sink | 3 | 1,408 | 3,975 | 609 | 3,366 |
| 4 | Strong tournament with scores \((1,1,2,2)\) | 1 | 4,096 | 11,695 | 1,713 | 9,982 |
| 5 | Source pointing to a directed triangle | 3 | 1,408 | 3,975 | 609 | 3,366 |
| Total | | | 11,008 | 31,340 | 4,644 | 26,696 |

Tail codes use the six pairs of labels \(3,4,5,6\) in combination order, with bit zero for the increasing orientation. The class record supplies the actual tail arcs, so the encoding is unambiguous.

## Matching domination

**Lemma.** If an admissible template with exactly two adjacent missing pairs permits a repeated-edge addition on either missing pair, its density is at most \(5/9\).

**Proof.** The checker requires both repeated edges on the pair to be absent and verifies legality after adding one. The expanded template has exactly one missing pair, so the arbitrary-support matching theorem applies. At the same weights, adding \(iij\) changes density by \(3w_i^2w_j\ge0\). Thus the original density has the same upper bound. ∎

Each of the 4,644 extension records gives the source and singleton of the added edge. All four possible missing arcs are tested before a class is recorded as a survivor. The 26,696 survivors are fully edge-maximal: their distinct-edge sets are maximal already, no missing arc is addable, and opposite arcs on present pairs are forbidden.

The extension classes remain in the complete class record with explicit witnesses. Their removal from the continuous certificate campaign does not remove them from the theorem's coverage.

## Continuous certificate

A convex merge is the previously established transfer argument on a missing pair. The exact quadratic coefficient of the density along the transfer is nonnegative for every nonnegative choice of the other weights. An endpoint has at least the original density and at most six positive labels, where the boundary theorem applies. This handles 432 survivor classes.

For each of the other 26,264 classes, the certificate records a nonzero nonnegative integer direction \(v\). Set

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),\qquad
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\) and some minimizing coordinate \(x_k\) vanishes. The complete six-label theorem gives \(D_E(x)\ge0\). For every possible minimizing label, expansion of the cubic yields

\[
D_E(x+rv)-D_E(x)=\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

where the seven-dimensional integer matrix is

\[
M_{v,k}=
\begin{pmatrix}
2D_E(v)&(\nabla D_E(v))_{i\ne k}^{\mathsf T}\\
(\nabla D_E(v))_{i\ne k}&(\nabla^2D_E(v))_{i,j\ne k}
\end{pmatrix}.
\]

Its quadratic form must be nonnegative on the nonnegative orthant. The exact copositivity test is the already reviewed, dimension-independent principal-face criterion from [the sparse-family review](six-label-sparse-review.md). It checks for a strictly positive solution of \(Ay=-\mathbf1\) on each nonsingular principal face using integer Bareiss determinants and Cramer's-rule signs. A smallest-support negative minimizer proves that singular principal faces cannot be the sole obstruction. Entrywise nonnegativity and the earlier exact positive-semidefinite tests provide sufficient shortcuts before that exhaustive criterion.

The primary search additionally uses a necessary diagonal screen to avoid constructing obviously failing matrices. For the present unaugmented deficit,

\[
(\nabla^2D_E(v))_{ii}
=30\sum_jv_j-54\sum_{i\to j}v_j.
\]

If at least two coordinates of \(v\) are positive, every label occurs in the remainder's coordinate list for some minimizing label. Hence all these diagonal entries must be nonnegative. If only one coordinate is positive, this requirement applies to the other labels. The bitmask screen implements exactly these necessary conditions. It only rejects attempted directions; every accepted direction still receives all required matrix checks.

Among 854,604 considered directions, 770,835 fail this inexpensive screen. The accepted certificates use 25,631 zero-one directions and 633 directions with a coordinate equal to two. They give 91,145 quadratic remainder occurrences. Thus the final proof genuinely uses some unequal subtraction rates. A failed all-one direction is not treated as a failed continuous bound.

All 26,696 survivors have certificates. No search exhausts the 2,059 selected binary and ternary directions, and no class is interrupted by the time limit. Ten CPU seconds were reserved for exact positive-weight candidate searches on genuinely exhausted classes; that branch was not invoked. These certificates bound arbitrary real weights, not a finite denominator grid.

## Compact artifact and resource

The [producer](seven_label_adjacent.py) writes a compact [class record](seven-label-adjacent-class.json) and [bound record](seven-label-adjacent-bound.json). A class is `[template_mask, full_fixed_missing_graph_orbit_size, extension_or_null]`; its extension is `['extend', i, j]`. The bound file maps each survivor mask to `['merge', i, j]` or `['ray', v0, ..., v6]`. Its proof, genuinely unresolved, and unexamined sets partition exactly the survivor set. The two residual sets are empty.

Template masks use the 77 nonconstant triples in `combinations_with_replacement(range(7), 3)` order. The staged canonical convention is explicit: fix \(1\to2\), choose the canonical tail tournament, minimize the cross-bit orientation under its automorphisms, then minimize the distinct-edge mask under the stabilizer of that complete orientation. These representatives need not be the numerically smallest masks under the entire 48-element group, but each full isomorphism class appears exactly once. Their stored orbit sizes refer to that full group.

The two primary data files together occupy 2,393,068 bytes. They contain no serialized matrix tables or duplicated edge lists. Every matrix can be reconstructed from the exact template mask and direction. The bound record includes the class-file hash and the hashes of both arithmetic dependencies.

From the repository root, reproduce the two phases with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_adjacent.py --phase classify --cpu-limit 20 --output <fresh-class-json>
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_adjacent.py --phase certify --cpu-limit 180 --input <fresh-class-json> --output <fresh-bound-json>
```

Classification used 3.770830 CPU seconds and 33,652,736 resident bytes. Four bounded pilots used 5.593058 CPU seconds in total. The optimized full certificate campaign used 28.148736 CPU seconds and peaked at 169,213,952 resident bytes, within the authorized 180-second and 400 MB limits. No native solver was used.

The four preserved pilot pairs are `seven-label-adjacent-probe`, `seven-label-adjacent-ray-probe`, `seven-label-adjacent-fast-probe`, and `seven-label-adjacent-integer-probe`, each with a Python source and JSON record. The first all-one pilot certified only nine of 256 samples. Searching the full direction pool and adding a diagonal screen certified every sampled class. Replacing the old rational bordered solves with the reviewed integer principal-face routine reproduced the same 256 directions and reduced the timed pilot from 4.512617 to 0.556679 CPU seconds. These are preliminary timing records; whole-family coverage comes from the final compact bound file.

## Independent review

The [standalone review program](seven-label-adjacent-review.py) regenerated all classes with literal eligibility and a separate generic tetrahedron-deletion enumeration. Every staged representative, full orbit size, family count, extension proof, and claimed absence of an extension agrees exactly with the primary record. The extension and survivor sets are disjoint and exhaust all 31,340 classes; the proof keys exhaust the survivor set, and both residual lists are empty.

The reviewer reconstructed all 91,145 remainders by direct cubic expansion and checked 47,103 globally distinct matrices. It imports neither the producer nor any shared arithmetic implementation. Its independent integer determinant uses Gaussian elimination with gcd row multipliers, and its positive-semidefinite test uses exact Schur complements with explicit zero-pivot handling. Eighty-four deterministic random determinant fixtures of orders one through seven agree with a separate rational calculation; positive and negative copositivity fixtures also pass.

The matrix certificates consist of 1,082 entrywise nonnegative cases, 38 positive-semidefinite cases, 29,960 positive-semidefinite-plus-nonnegative cases, and 16,023 complete principal-system checks. The last group accounts for 2,034,921 principal faces: 422,141 singular and 1,612,780 nonsingular, with no negative witness. The matrix counts are globally deduplicated; no principal-face claim is made for matrices already covered by a sufficient decomposition.

All 633 directions containing a two and all 25,631 zero-one directions passed. The final source and data hashes and complete coverage reconciliation agree. The recorded complete classification and certificate audit used 21.520660 CPU seconds; including arithmetic fixtures and final reconciliation, the full review task used about 22 seconds. Peak resident memory was 104,595,456 bytes, within the separate 120-second and 400 MB allocation. The [review note](seven-label-adjacent-review.md) records the exact independent method, full resource accounting, result, and reproduction command.
