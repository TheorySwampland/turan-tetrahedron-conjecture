# Independent four-missing-pair review

## Status

**Every admissible six-label template with exactly four missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one.** The independent classification and weighted audit pass for all nine missing graphs: 240,830 labeled templates over the nine fixed missing-graph representatives, and 51,757 isomorphism classes. Every class has a verified continuous certificate; none is unresolved or unaudited.

The initial audit passed 29,288 class certificates. Its five-vertex-path and fork records retain their original 7,466 and 15,003 unexamined masks. Separate supplemental audits close exactly those masks, and an exact disjoint-union check establishes complete coverage without changing the initial records. Across the eleven certificate files, the review checked 257,598 quadratic remainder occurrences and 226,660 matrices after deduplication within each file.

Combined with the earlier [at-most-three-missing-pair exclusion](six-label-three-missing.md), a counterexample with exactly six positive-weight labels must have at least five missing pairs. The unrestricted counterexample objective remains open.

The [new review program](six-label-four-missing-review.py) writes [its own result](six-label-four-missing-review.json) and preserves every earlier classification, certificate, and review artifact. It uses the earlier independent reviewer's generic tetrahedron-deletion recursion, direct cubic expansion, and exact principal-matrix arithmetic as read-only helpers. No primary enumeration or certificate-generation implementation is imported.

## Complete graph catalog

There are exactly nine simple four-edge graphs on six labels, up to isomorphism. For a connected graph with four edges, either it is a tree on five vertices, giving the path, star, or fork, or it is unicyclic on four vertices, giving the four-cycle or the paw. A three-edge component plus an edge gives the triangle plus edge, three-leaf star plus edge, or four-vertex path plus edge. Two two-edge components give two three-vertex paths. The remaining edge-component partitions require at least seven vertices.

The independent program starts from all \(\binom{15}{4}=1,365\) labeled four-edge graphs and discovers their permutation orbits before matching them to the named patterns. It obtains exactly nine disjoint orbits. Their full six-label automorphism groups, including permutations of isolated vertices, have the orders below.

| Missing graph | Fixed missing pair | Automorphism | Maximal labeled template | Class |
| --- | --- | ---: | ---: | ---: |
| Five-vertex path | \(01,12,23,34\) | 2 | 24,734 | 12,367 |
| Four-leaf star | \(01,02,03,04\) | 24 | 34,376 | 1,447 |
| Fork tree | \(01,02,03,34\) | 2 | 30,006 | 15,003 |
| Four-cycle | \(01,03,12,23\) | 16 | 27,112 | 1,698 |
| Paw | \(01,02,12,23\) | 4 | 35,428 | 9,071 |
| Triangle plus edge | \(01,02,12,34\) | 12 | 26,432 | 2,450 |
| Three-leaf star plus edge | \(01,02,03,45\) | 12 | 22,052 | 1,883 |
| Four-vertex path plus edge | \(01,12,23,45\) | 4 | 21,074 | 5,386 |
| Two three-vertex paths | \(01,02,34,35\) | 8 | 19,616 | 2,452 |
| Total | | | 240,830 | 51,757 |

A pair \(ij\) is missing when neither repeated edge \(iij\) nor \(ijj\) is present. Each fixed graph leaves eleven nonmissing pairs and therefore \(2^{11}=2,048\) orientations.

## Independent template enumeration

The review derives distinct-triple eligibility from the literal forbidden clauses on four-label multisets. It then generates every maximal legal subset of the eligible triples by repeatedly deleting one face of a remaining tetrahedron and filtering the resulting subsets by inclusion maximality. The primary classification uses incremental minimal hitting sets instead.

The deletion recursion is complete: any prescribed maximal legal target can be followed down a branch that always deletes a face outside the target. The terminal legal superset must equal that target. Every generated labeled template passes all 90 literal multiset clauses, and every omitted eligible triple creates a tetrahedron when added. Ineligible omitted triples are already forbidden by their repeated-edge clauses.

For each fixed missing graph, canonicalization transports the entire repeated-and-distinct edge mask under its automorphism group. Every canonical mask, orbit size, and decoded edge list agrees exactly with the corresponding primary classification. The review also checks the orientation conflict histogram, the maximal-output-count histogram, and the sorted full labeled-mask digest. Exact data equality is checked directly; the file hashes serve as provenance.

Templates permitting an additional arc on a missing pair remain in the classification. Every legal template in the exact missing-graph family can be extended to a maximal distinct-edge set without changing its repeated edges, and these additions cannot decrease density at nonnegative weights. Filtering for full edge maximality would change that coverage argument.

## Independent weighted audit

For every available bound file, the review checks that its certified, unresolved, and unexamined mask lists partition the independently classified masks. Each proposed convex merge is checked through exact density evaluations along the weight-transfer direction.

For a ray certificate, define the homogeneous deficit and the subtraction by

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad r=\min_{i:v_i>0}\frac{w_i}{v_i},
\qquad x=w-rv.
\]

The direction \(v\) is a nonzero nonnegative integer vector and may have unequal positive coordinates. Then \(x\ge0\), and at least one positive coordinate of \(v\) gives a zero residual weight. The established [five-label theorem](five-label-bound.md) gives \(D_E(x)\ge0\). Every possible minimizing label must appear exactly once in the certificate.

The review expands the entire substituted cubic using integers and regenerates every matrix in

\[
D_E(x+rv)-D_E(x)
=\frac r2 z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}).
\]

This direct expansion is independent of the primary gradient/Hessian calculation. Each distinct matrix is checked for copositivity on all 63 nonempty principal faces using the independent criterion proved in the [earlier sparse-family review](six-label-sparse-review.md): no nonsingular principal matrix \(A\) may satisfy \(A^{-1}(-\mathbf1)>0\) coordinatewise. Bareiss determinants and Cramer's-rule signs use exact integer arithmetic. Simpler generator certificates are also checked by entrywise signs and all principal minors.

The reviewer retains the principal-face result for every distinct matrix within a family, avoiding recomputation after the bounded helper cache evicts an entry. Every remainder occurrence is still expanded and compared independently. This bookkeeping changes no mathematical test.

### Initial certificate coverage

| Missing graph | Audited class | Initially unexamined class | Remainder occurrence | Distinct matrix within the family |
| --- | ---: | ---: | ---: | ---: |
| Five-vertex path | 4,901 | 7,466 | 25,974 | 23,595 |
| Four-leaf star | 1,447 | 0 | 7,515 | 6,824 |
| Fork tree | 0 | 15,003 | 0 | 0 |
| Four-cycle | 1,698 | 0 | 8,574 | 7,754 |
| Paw | 9,071 | 0 | 44,758 | 38,017 |
| Triangle plus edge | 2,450 | 0 | 10,676 | 9,759 |
| Three-leaf star plus edge | 1,883 | 0 | 9,143 | 8,240 |
| Four-vertex path plus edge | 5,386 | 0 | 26,119 | 23,831 |
| Two three-vertex paths | 2,452 | 0 | 12,333 | 11,252 |
| Total | 29,288 | 22,469 | 145,092 | 129,272 |

No initially provided certificate failed or remained unaudited. The last column sums deduplication within each family and does not assert that matrices from different families are distinct. Initial classification and certificate review used 95.610363 CPU seconds, with peak resident memory 452,280,320 bytes.

### Supplemental coverage rule

Supplemental files are checked only against the unresolved or unexamined mask set of the unchanged initial bound file. The review verifies that initial and supplemental certified masks are disjoint and that their union, together with any remaining residual, equals the complete independently classified set. Initial proof hashes and audit records remain intact. A completed union additionally requires that every certificate in both layers has passed its independent audit.

| Supplemental family | Initial certified class | Additional audited class | Complete union | Additional remainder | Distinct matrix within supplemental file |
| --- | ---: | ---: | ---: | ---: | ---: |
| Five-vertex path | 4,901 | 7,466 | 12,367 | 36,120 | 32,093 |
| Fork tree | 0 | 15,003 | 15,003 | 76,386 | 65,295 |

Both supplemental files passed completely, with no unresolved, unexamined, or unaudited mask. The path's two certificate files can share matrices, so summing their distinct-matrix counts is a count after deduplication within each file rather than within the combined family.

The full proof uses 2,373 convex merges and 49,384 ray-subtraction certificates. Twenty-four rays have unequal positive coordinates. Across all matrix records after deduplication within each certificate file, the principal-system audit checks 1,067,508 singular and 13,212,072 nonsingular faces. It finds no negative principal-face witness.

The final [primary coverage manifest](six-label-four-missing-coverage.json) agrees exactly with the independent coverage unions and all seven initially complete families. The review also streams a fresh SHA-256 check of all nine classification files and all eleven certificate files against the reviewed snapshots. Their contents remain unchanged.

## Reproduction and budget

From the repository root, reproduce the initial audit, the two supplemental audits in separate processes, and the final coverage check:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-four-missing-review.py --cpu-limit 150
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-four-missing-review.py --phase resume --family path5 --cpu-limit 300
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-four-missing-review.py --phase resume --family fork --cpu-limit 300
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-four-missing-review.py --phase manifest --cpu-limit 300
```

The optional `--phase classification` starts a fresh classification record. `--phase certificate --family <family> [...]` reuses the independent classification and reviews selected families after their primary files are stable. Their recorded CPU times count cumulatively toward the same campaign limit. The program verifies that the primary classification hashes and independent helper hash remain unchanged. `--phase resume --family <family> [...]` audits supplemental bound files and appends their coverage union while preserving the initial audit.

The completed independent campaign used 155.949194 CPU seconds: 95.610363 for the initial classification and certificates, followed by 60.338831 for the authorized supplemental audit and final reconciliation. Its peak resident memory was 464,076,800 bytes, below the 600 MB review limit. The final fork audit used a fresh process, a bounded 40,000-entry determinant cache, compact exact matrix encodings, and prompt release of raw JSON input; it retained no path-family matrix data.

All computations run in one review process at a time. Missing bound files, unexamined primary classes, failed primary ray searches, and unaudited certificates are distinct recorded states. A family is marked completely covered and audited only if none of these gaps remains. A certificate-search failure or a CPU limit supplies no counterexample and no continuous upper bound for an unproved class.
