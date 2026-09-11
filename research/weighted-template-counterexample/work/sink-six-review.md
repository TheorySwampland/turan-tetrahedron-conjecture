# Six-label marked-sink review

## Verdict

PASS. The [assembled review record](sink-six-review.json) certifies every one of the 90,078 marked classes and every individual orbit size in the [producer classification](sink-six-class.json). Independent exact arithmetic accepts all 4,893 convex transfers and all 474,096 quadratic remainder occurrences from the 85,185 ray certificates in the [bound record](sink-six-bound.json). Thirteen ray directions are nonuniform; each uses coordinates zero, one, and two.

The [six-label theorem](sink-six.md) consequently holds for every nonempty designated sink set, at arbitrary nonnegative real weights. Together with its cited ordinary theorem for the empty marked set, it excludes the stated finite sink-substitution hierarchies. This does not bound arbitrary larger bases or solve the unrestricted counterexample problem.

## Classification

The [independent reviewer](sink-six-review.py) does not import the producer's classification or derivative routines. It reverses the producer's enumeration order. Among all \(2^{20}\) distinct-edge subsets, it removes those containing a tetrahedron, obtains 477,965 legal labeled hypergraphs, and forms their 964 orbits under \(S_6\). For each representative, nonempty marked sets are quotiented by its automorphism group and then relabeled with marked labels first. This produces 48,278 colored distinct-edge classes.

For a fixed colored distinct-edge set, allowed repeated edges are vertices of a compatibility graph. Two are incompatible precisely when they are opposite arcs or an outgoing pair whose underlying distinct triple is present. Pivoted Bron–Kerbosch enumeration finds every maximal compatible arc set. A final test rejects any set for which a missing distinct triple can still be added. An absent distinct triple is blocked exactly by an existing outgoing pair or by completing a distinct tetrahedron. Thus the procedure retains exactly the maximal templates in the permitted marked alphabet.

This compatibility condition accounts for the \(2+2\) and \(2+1+1\) multiplicities. Constant triples exclude the remaining \(4\) and \(3+1\) cases, and the distinct-edge enumeration excludes \(1+1+1+1\). In addition, every representative whose certificate is checked is tested against the 90 nontrivial clauses independently obtained from ordinary four-vertex sets on two copies per label.

Repeated-edge sets are quotiented by the marked hypergraph stabilizer. Their stabilizer-orbit sizes multiply by the orbit size of the colored hypergraph. The resulting full template is then put in minimum-mask form under \(S_k\times S_{6-k}\). All 90,078 canonical masks and orbit sizes match the producer exactly; agreement of totals alone was not used as the comparison.

| Marked count | Colored distinct-edge class | Maximal labeled template | Full marked class |
| ---: | ---: | ---: | ---: |
| 1 | 4,822 | 6,295,963 | 53,330 |
| 2 | 11,366 | 1,301,831 | 27,767 |
| 3 | 14,938 | 258,534 | 7,628 |
| 4 | 11,366 | 50,612 | 1,225 |
| 5 | 4,822 | 9,890 | 119 |
| 6 | 964 | 1,896 | 9 |
| Total | 48,278 | 7,918,726 | 90,078 |

The independent search generated 6,086,195 maximal compatible arc candidates before the final distinct-edge maximality test. Its complete representatives are retained in [sink-six-review-class.json](sink-six-review-class.json).

The producer's alternative symmetry order is also sound: quotient unmarked orientations first, then links into marked labels by the remaining stabilizer, then distinct edges by the full orientation stabilizer. An unmarked vertex of full outdegree zero has a missing marked neighbor. Adding its first outgoing arc to that neighbor creates neither a reciprocal pair nor an outgoing pair, so this orientation cannot occur in a maximal permitted template. The pruning concerns full outdegree, including marked links.

## Polynomial and arithmetic

The reviewer independently expands

\[
D(w)=5\left(\sum_iw_i\right)^3-9F(E,w)-5\sum_{i\in I}w_i^3
\]

from ordered monomials and edge coefficients. Transfer coefficients are checked by exact finite differences of the augmented objective at every coordinate vector. The recorded pair gives a convex augmented objective along the fixed-sum segment, so its maximum occurs at a boundary endpoint.

For a ray \(v\), the optimized reviewer expands each cubic monomial in \(x+tv\) once. The seven terms containing \(t\) produce a \(7\times7\) symmetric matrix for twice \((D(x+tv)-D(x))/t\). Deleting row and column \(k+1\) imposes \(x_k=0\) and yields the required \(6\times6\) remainder. This uses monomial slots, rather than the producer's explicit derivative formulas. A retained set of 630 binary and ternary comparisons agrees exactly with the earlier full literal substitution routine.

Every reconstructed remainder is checked by one of the following independent arithmetic routes:

* Entrywise nonnegative coefficients.
* An exact integer Schur-complement test for positive semidefiniteness, either of the matrix or of its part retaining the diagonal and negative off-diagonal entries. The omitted entries are nonnegative. A zero pivot is permitted only when its remaining row vanishes; positive gcd rescaling preserves the test.
* An exact principal-face test using a newly written fraction-free solve of \(Az=-\mathbf1\), followed by integer-scaled back substitution. This does not call the producer's repeated-column Cramer verdict. It rejects a strictly positive solution on any nonsingular principal face.

The final test is complete for copositivity. If the quadratic form had a negative minimum on the simplex, choose such a minimizer with least support. Its principal matrix satisfies \(Ax=\lambda\mathbf1\) with \(\lambda<0\). If that matrix were singular, a null vector would have coordinate sum zero, and moving along it would preserve both the simplex sum and the quadratic value until a coordinate vanished. This contradicts least support. The matrix is therefore nonsingular, and \(z=x/(-\lambda)>0\) solves the rejected system. Singular principal faces cannot conceal a negative minimum.

The new Schur test and the new augmented-system solver each pass 180 comparisons against the earlier independent determinant arithmetic. Positive and negative copositivity fixtures are also retained. These fixtures calibrate the implementations; the certificate replay itself covers every emitted remainder.

| Arithmetic route | Matrix record |
| --- | ---: |
| Negative-part positive semidefinite | 319,303 |
| Principal-face test | 76,147 |
| Positive semidefinite | 715 |
| Entrywise nonnegative | 37,180 |
| Total | 433,345 |

These records are deduplicated **within each of the two successful review segments**. They are not claimed to be globally distinct. The principal-face route checked 4,797,261 faces in total. All 474,096 remainder occurrences are covered.

## Boundary and substitution

Every transfer or ray leaves at most five positive labels on its boundary. Deleting a marked label shrinks the marked set; deleting an unmarked label preserves it. The resulting template need not be maximal, because the earlier marked theorem covers all legal templates by monotonic extension. If no marked labels remain, the ordinary five-label theorem applies. Homogeneity handles a boundary sum other than one, and \(D(0)=0\) handles the zero vector. The nonempty marked six-label proof has no dependency on the concurrent ordinary six-label theorem.

The sink-substitution legality argument from the [earlier independent review](sink-template-review.md) remains valid without a label-count restriction. Four vertices inside one filled sink are covered by its internal construction. In a \(3+1\) split, the three cross faces would require an outgoing repeated edge at the filled sink, which is absent. Every other split retains the base template's obstruction. Twelve exact integer-weight fixtures at six labels, including every marked count, verify the explicit balanced-three-class expansion against 29,302 four-label multisets and the exact identity

\[
K_{\mathrm{expanded}}=27K_{\mathrm{base}}+15\sum_{i\in I}z_i^3,
\qquad Q_{\mathrm{expanded}}=3Q.
\]

Bottom-up application proves the finite hierarchy consequence even when bases and weights vary between nodes. Limits of these bounded finite hierarchies remain bounded. For repeated self-substitution, the quotient \(F/(1-s)\) is used only for \(s=\sum_{i\in I}w_i^3<1\). If \(s=1\), one marked label carries all mass and \(F=0\); the quotient is undefined and provides no amplification.

## Reproduction and resource

From the repository root, a fresh complete replay can use:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-six-review.py --mode classify --cpu-limit 65 --output research/weighted-template-counterexample/work/sink-six-review-class.json
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-six-review.py --mode certificate --cpu-limit 90 --output research/weighted-template-counterexample/work/sink-six-review.json
```

The retained review used bounded stages. The independent classification completed in 22.602822 CPU seconds with 95,354,880 bytes of peak resident memory. A separate full representative comparison used 0.057419 CPU seconds. Before that full allocation, the [feasibility probe](sink-six-review-probe.json) used 7.500434 CPU seconds and 53,608,448 bytes.

The first certificate attempt repeated each literal expansion for every pivot. It passed the one-marked family in 94.409964 CPU seconds and then reached its 95-second process cap, exiting with status 152. The [capped record](sink-six-review-capped.json) retains its source hash and completed family; that attempt alone was not a full review.

An additional 60 CPU seconds were authorized for the optimized expansion. That run completed marked counts one and two in 57.511667 CPU seconds, then reached the new cap with exit status 152. The [saved checkpoint](sink-six-review-optimized-capped.json) retains these 81,097 completed classes, 424,266 remainder occurrences, and source/data hashes. Its observed peak at that completed checkpoint was 315,162,624 bytes. The final whole-process peaks of the capped attempts were not returned, so this checkpoint value is not reported as their final peak. No memory overrun was observed; the allocation was 400 MB.

A final authorized 15-second resume checked only marked counts three through six. It completed in 4.222415 CPU seconds with 160,284,672 bytes of peak resident memory, passing the remaining 8,981 classes and 49,830 remainder occurrences. Its exact command was:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/sink-six-review.py --mode certificate --minimum-marked 3 --cpu-limit 15 --output research/weighted-template-counterexample/work/sink-six-review-resume.json
```

The [assembly program](sink-six-review-assemble.py) verifies unchanged producer hashes, disjoint completed family sets, complete class coverage, and the summed method and remainder counts before writing the final record. It performs no certificate replay. Successful certificate segments used 61.734082 CPU seconds. Including both capped attempts, the classification, the separate comparison, and the final resume, review expenditure was approximately 181.9 CPU seconds, plus the earlier 7.5-second feasibility probe; the cap-based total is approximate because final CPU readings for the terminated processes were unavailable. No native solver or numerical weight search was run.
