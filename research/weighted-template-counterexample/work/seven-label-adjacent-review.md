# Independent seven-label adjacent-pair review

## Result

**Theorem.** Every admissible seven-label template whose missing pairs are exactly two adjacent pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one.

The full independent audit passes. It regenerates all 31,340 maximal distinct-edge isomorphism classes, checks every legal repeated-edge extension and every survivor, and verifies all continuous certificates. The classes are covered by 4,644 extensions to the [arbitrary-support matching theorem](matching-theorem.md), 432 convex merges, and 26,264 ray certificates using the [complete six-label theorem](six-label-complete.md) on the boundary.

Together with the matching theorem, this excludes every seven-label template with at most two missing pairs. A counterexample with exactly seven positive-weight labels therefore needs at least three missing pairs. The unrestricted counterexample objective remains open.

The new [review program](seven-label-adjacent-review.py) and [review record](seven-label-adjacent-review.json) are standalone artifacts. The program imports neither the producer nor any earlier classification or arithmetic helper. Earlier files remain unchanged.

## Symmetry and completeness

Fix the missing pairs to be \(01,02\). Their graph has automorphism group \(S_2\times S_4\), of order 48. Its action fixes label zero, exchanges labels one and two, and permutes tail labels \(3,4,5,6\). There are 19 nonmissing pairs and \(2^{19}=524,288\) labeled orientations.

The exchange of labels one and two permits fixing \(1\to2\). Once that orientation is fixed, the exchange cannot stabilize it, so only the tail permutations remain. The review independently enumerates all 64 tail tournaments and partitions them under all 24 tail permutations. The four types have score sequences \((0,1,2,3)\), \((0,2,2,2)\), \((1,1,2,2)\), and \((1,1,1,3)\), with automorphism orders \(1,3,1,3\).

Each tail representative leaves twelve core-to-tail orientation bits. The two asymmetric tail types each contribute 4,096 orientation classes. Each cyclic tail automorphism group contributes

\[
\frac{4096+2\cdot64}{3}=1408,
\]

because a nonidentity rotation has six orbits on the twelve cross bits. Thus there are exactly 11,008 complete orientation classes. In the full order-48 group, 10,880 have size 48 and 128 have size 16; their sizes sum to 524,288.

For each selected complete orientation, the distinct-edge quotient uses that orientation's stabilizer. It does not use tail symmetries already broken by the cross bits. The review reproduces the producer's explicit staged convention: fix \(1\to2\), minimize the tail code, minimize the cross code under the remaining tail automorphisms, and minimize the distinct-edge mask under the complete orientation's stabilizer. A staged representative need not be the smallest full template mask under all 48 permutations. Its recorded orbit size nevertheless refers to that full group.

The 77 permitted template positions are the nonconstant members of `combinations_with_replacement(range(7), 3)`. The review constructs all 161 literal four-label-multiset conditions directly. Distinct-triple eligibility comes from those conditions, independently of the producer's outgoing-fan routine.

The review enumerates maximal eligible distinct-edge sets by generic tetrahedron deletion. Whenever an eligible tetrahedron remains, it recursively deletes each possible face and retains inclusion-maximal admissible leaves. Every tetrahedron-free target omits some face of each encountered tetrahedron, so this recursion reaches every maximal target. The review directly verifies the legality of each resulting set and that adding any omitted eligible triple completes a tetrahedron. Ineligible triples already violate their literal eligibility conditions.

This enumeration does not use the specialized shared-face formula to construct its candidates. That formula supplies an additional count check. If all four faces of a quartet are eligible, each label has internal outdegree at most one, so the quartet has at most four arcs. It must therefore contain both missing pairs and has the form \(012d\). With \(1\to2\), the unique conflicting incidence pattern is

\[
0\to d,\qquad 2\to d,\qquad d\to1.
\]

Every conflict shares face \(012\), while its other three faces are private to its tail label. For \(c\ge1\), the minimal deletion covers are \(\{012\}\) and the \(3^c\) choices of one private face per conflict. For \(c=0\), only the empty cover is minimal. The generic enumeration agrees with these counts on every examined orientation.

| Conflict count | Labeled orientation | Maximal distinct-edge set per orientation |
| ---: | ---: | ---: |
| 0 | 307,328 | 1 |
| 1 | 175,616 | 4 |
| 2 | 37,632 | 10 |
| 3 | 3,584 | 28 |
| 4 | 128 | 82 |

The orientation histogram independently equals \(128\binom4c7^{4-c}\). Multiplying by the last column and summing gives 1,496,960 labeled maximal distinct-edge templates.

| Tail code | Orientation class | Maximal distinct-edge class | Extension | Fully maximal survivor |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4,096 | 11,695 | 1,713 | 9,982 |
| 2 | 1,408 | 3,975 | 609 | 3,366 |
| 4 | 4,096 | 11,695 | 1,713 | 9,982 |
| 5 | 1,408 | 3,975 | 609 | 3,366 |
| Total | 11,008 | 31,340 | 4,644 | 26,696 |

Every staged mask, full orbit size, extension witness, family count, and record hash agrees exactly with the [primary classification](seven-label-adjacent-class.json). The independent record digest is `2dfb3aed8c7789aaad6894c4054627b032c9eaa6f1f7f5b9b8ab2c4b8f9f84ed`.

## Extension and boundary

All four possible arcs on the two missing pairs are independently tested by literal addition. Every recorded extension is legal. Every null extension record has no legal missing arc, so its already maximal distinct-edge set defines a fully edge-maximal template.

Adding a legal repeated edge \(iij\) leaves exactly one missing pair. At the same weights, density increases by \(3w_i^2w_j\ge0\). The resulting template is covered by the matching theorem, proving the bound for each of the 4,644 extension classes. Every nonmaximal distinct-edge template is dominated by a maximal one with the same arcs, so the finite classification also covers all nonmaximal inputs.

For each of the 432 merge certificates, the review verifies that both repeated edges on the chosen pair are absent. Direct evaluations of the cubic density show that the cubic coefficient along the coordinate-transfer direction is zero and that each other label's contribution to its quadratic coefficient is nonnegative. Density is convex along the allowed transfer segment. An endpoint has at least the original density and at most six positive labels, where the boundary theorem applies.

For a stored nonzero nonnegative direction \(v\), define

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad r=\min_{i:v_i>0}\frac{w_i}{v_i},
\qquad x=w-rv.
\]

Then \(x\ge0\) and some minimizing coordinate \(x_k\) is zero. The complete six-label theorem gives \(D_E(x)\ge0\). For every possible minimizing label, the review independently constructs the seven-dimensional symmetric integer matrix \(M\) satisfying

\[
D_E(x+rv)-D_E(x)=\frac r2z^{\mathsf T}Mz,
\qquad z=(r,(x_i)_{i\ne k})\ge0.
\]

The construction expands the cubic directly, rather than differentiating it. The contribution from \(5((\sum_i v_i)r+\sum_{i\ne k}x_i)^3\) uses its exact binomial coefficients. Each actual template monomial is expanded as a product of linear forms, and all terms containing \(r\) are retained. No input matrix table is trusted or required. The review also checks 588 direct evaluations of the resulting cubic identity at integer tuples.

Every possible minimizing label is checked for every ray. There are 25,631 zero-one directions and 633 directions whose maximum coordinate is two. Their support sizes range from two to seven. The proof therefore includes unequal subtraction rates and all zero-weight boundaries.

## Independent integer arithmetic

All 91,145 regenerated remainder occurrences pass. Complete integer-entry encodings deduplicate them into 47,103 distinct matrices across the entire family.

The new arithmetic implementation first accepts entrywise nonnegative matrices. It next tests positive semidefiniteness by exact successive Schur complements. A negative diagonal pivot rejects the test; a zero pivot requires the entire corresponding row to vanish; a positive pivot reduces to the positively scaled Schur complement. Dividing the remaining matrix by the gcd of its entries only removes a positive common scale. The same test on the matrix obtained by replacing positive off-diagonal entries by zero supplies a certificate of a positive-semidefinite matrix plus an entrywise nonnegative matrix.

Matrices not covered by these sufficient conditions receive the complete principal-system copositivity test. For every nonempty principal face with nonsingular matrix \(A\), Cramer's rule checks whether \(Ay=-\mathbf1\) has a strictly positive solution. Such a solution gives \(y^{\mathsf T}Ay=-\sum_i y_i<0\), so it is rejected.

Conversely, any negative minimum of a symmetric quadratic form on the nonnegative simplex can be chosen with smallest support. On that support, \(Ax=\lambda\mathbf1\) with \(\lambda<0\). If \(A\) were singular, a nonzero kernel vector would have coordinate sum zero and would permit moving to the boundary without changing the objective, contradicting the support choice. Thus a negative obstruction has a nonsingular principal face and yields a strictly positive solution of \(Ay=-\mathbf1\) after rescaling. Singular faces cannot be the only obstruction.

The determinant implementation is separate from the producer's Bareiss routine. At a nonzero pivot \(p\), a lower entry \(a\) is eliminated by replacing its row with

\[
\frac{p}{g}\,\text{row}_{\mathrm{lower}}
-\frac{a}{g}\,\text{row}_{\mathrm{pivot}},
\qquad g=\gcd(p,a).
\]

It records the exact determinant multiplier \(p/g\), tracks row-swap signs, and divides the final triangular determinant by the accumulated multipliers. All divisions are asserted exact. This uses neither Bareiss's previous-pivot division nor the producer's arithmetic source. Eighty-four deterministic random matrices of orders one through seven agree with a separately implemented `Fraction` Gaussian determinant. Positive and negative copositivity fixtures also pass.

| Independent certificate | Distinct matrix |
| --- | ---: |
| Entrywise nonnegative | 1,082 |
| Positive semidefinite | 38 |
| Positive semidefinite plus nonnegative | 29,960 |
| Complete principal-system test | 16,023 |
| Total | 47,103 |

The 16,023 principal-system cases account for all \(127\times16,023=2,034,921\) nonempty faces: 422,141 singular and 1,612,780 nonsingular. No negative witness occurs. These face counts apply to the principal-system cases; the other matrices have the independent sufficient certificates listed above.

## Coverage and resource

The extension masks and survivor masks are disjoint and exhaust the 31,340 independently reconstructed classes. Within the survivor set, the bound proof keys, genuinely unresolved masks, and unexamined masks form the exact required partition. Both residual lists are empty. All 26,696 survivor proofs are independently audited, and there is no unaudited proof.

The final reconciliation rechecks the class-file hash, bound-file hash, and both recorded producer dependency hashes. It also records the final producer and standalone reviewer source hashes. The class SHA-256 is `ec608f270edc7095009dc2141ac6e1ffc3e951563b78b0b671fcc7be4b84ae41`; the bound SHA-256 is `d810705b9ba872a10a82f16bb0760c4092f01fdbad92a164c18670efe43dd8bf`.

Reproduce the whole independent audit from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven-label-adjacent-review.py --phase all --cpu-limit 120 --output <fresh-review-json>
```

The `classification` phase writes the exact classification review; `certificate` consumes that review, checks the class input hash, and audits the bound file. Only Python's standard library is required.

The actual classification-only run used 1.066850 CPU seconds. The subsequent complete certificate phase used 20.453810, giving 21.520660 seconds in the two main phase timers. Including arithmetic fixtures, final reconciliation, and small report I/O, observed process timers total about 21.58 CPU seconds. There was no extra mathematical pilot, failed audit run, or fresh full replay. Peak resident memory was 104,595,456 bytes. One review process ran at a time, within the authorized 120 CPU seconds and 400 MB.
