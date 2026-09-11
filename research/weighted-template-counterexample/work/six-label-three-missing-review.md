# Independent three-missing-pair review

## Result

The independent classification and weighted-certificate audit passed for all four new six-label missing-pair families: a triangle, a star, a four-vertex path, and the disjoint union of a three-vertex path with an edge. Every admissible template in these families has density at most \(5/9\) for arbitrary nonnegative real weights of total one. Together with the previously reviewed [perfect-matching family](six-label-sparse-review.md), this excludes every six-label template with exactly three missing pairs.

Here a pair is missing precisely when neither repeated edge \(iij\) nor \(ijj\) is present. The weighted argument uses the established [five-label boundary theorem](five-label-bound.md). This remains a restricted-template result; it does not settle the full counterexample objective.

The new [review program](six-label-three-missing-review.py) and [review result](six-label-three-missing-review.json) preserve all earlier sparse-family files. The review reuses the earlier independent reviewer's generic tetrahedron-deletion recursion, cubic expansion, and exact matrix arithmetic, identified by a source-file SHA-256 value. It imports no primary enumeration or certificate-generation code.

| Quantity | Triangle | Star | Path | Path plus edge |
| --- | ---: | ---: | ---: | ---: |
| Exact missing pair | \(01,02,12\) | \(01,02,03\) | \(01,12,23\) | \(01,02,34\) |
| Pair orientation | 4,096 | 4,096 | 4,096 | 4,096 |
| Missing-graph automorphism | 36 | 12 | 4 | 4 |
| Maximal distinct-edge set with fixed arcs, labeled | 36,352 | 26,224 | 21,948 | 14,872 |
| Isomorphism class | 1,102 | 2,196 | 5,487 | 3,833 |
| Convex-merge certificate | 76 | 27 | 161 | 393 |
| Ray-subtraction certificate | 1,026 | 2,169 | 5,326 | 3,440 |
| Quadratic remainder occurrence | 4,905 | 10,422 | 25,047 | 15,993 |
| Distinct quadratic matrix within the family | 4,340 | 8,823 | 20,886 | 13,686 |
| Unresolved or unaudited class | 0 | 0 | 0 | 0 |

In total, 12,618 classes and 56,367 quadratic remainder occurrences passed. Summing the unique matrix counts within each family gives 47,735; matrices belonging to different families may coincide.

## Complete missing-graph list

A simple graph with exactly three edges has edge-component partition \(3\), \(2+1\), or \(1+1+1\). A connected three-edge graph is a triangle or a tree on four vertices; the two possible trees are the star and the path. Partition \(2+1\) gives a three-vertex path plus an isolated edge, and partition \(1+1+1\) gives a perfect matching. Adding the needed isolated vertices gives exactly the five six-label shapes used here and in the earlier matching review.

The automorphism orders on all six labels are \(3!3!=36\) for the triangle, \(3!2!=12\) for the star, \(2\cdot2!=4\) for the path, and \(2\cdot2=4\) for the path plus edge. Each fixed graph leaves twelve nonmissing pairs and therefore exactly \(2^{12}=4,096\) orientations.

## Independent classification

The review starts from the 90 literal forbidden clauses derived from all four-label multisets. For each distinct triple, it extracts the three clauses whose other faces are repeated-label edges. Comparing the fixed repeated-edge mask with these requirements identifies exactly which distinct triples are eligible. This does not reuse the primary program's outgoing-fan calculation.

For each orientation, the independent recursion begins with all eligible triples and deletes one face of a remaining tetrahedron in every possible way. Inclusion-maximal filtering retains the maximal legal distinct-edge sets. The primary enumeration instead builds inclusion-minimal hitting sets by incremental clause processing. The two independent procedures agree exactly.

The deletion recursion is complete by following any prescribed maximal legal target through the branching tree: a remaining tetrahedron must have a face outside that target, so some child still contains the target. A terminal legal superset of a maximal target equals the target. Every generated labeled template is checked against all literal multiset clauses, and every omitted eligible triple is checked to create a tetrahedron when added.

Complete 50-position template masks encode repeated and distinct edges together. Canonicalization uses only automorphisms of the fixed missing graph. The review compares every canonical mask, orbit size, and decoded edge list with the corresponding primary classification:

* [Triangle classification](six-label-three-missing-triangle-class.json).
* [Star classification](six-label-three-missing-star-class.json).
* [Path classification](six-label-three-missing-path-class.json).
* [Path-plus-edge classification](six-label-three-missing-path_pair-class.json).

The result retains exact canonical masks and orbit sizes, the full labeled-mask digest, and the primary file hashes. Exact data equality is checked directly, rather than inferred from a hash match. The orientation conflict histograms and maximal-output-count histograms also agree.

### Scope of maximality

Every legal template with the specified exact missing graph is contained in a template with the same repeated edges and a maximal eligible distinct-edge set. Since all weights are nonnegative, adding distinct edges cannot decrease density. This establishes coverage of every nonmaximal template in each family.

Templates that permit adding an arc on a missing pair remain in the enumeration. Such an addition changes the exact missing graph, so filtering these templates for full edge maximality would not preserve the same direct coverage argument. The proof uses maximality only among distinct triples while keeping the repeated edges fixed.

### Counting cross-check

An eligible tetrahedron has internal outdegree at most one at every vertex. An independent count gives total tetrahedron conflicts over all orientations equal to 6,144 for the triangle, 4,096 for the star, 4,096 for the path, and 2,560 for the path plus edge. These agree with the exact enumeration histograms.

For the triangle, the three potential tetrahedra each become eligible with probability \(1/2\), independently, so the conflict-count histogram is \((512,1536,1536,512)\). When \(k\ge1\) conflicts occur, they share a common triple and otherwise have disjoint sets of three private faces. Their maximal legal subsets are obtained either by deleting the common triple, or by deleting one private face from each conflict, giving \(1+3^k\) possibilities. Hence the labeled total is independently

\[
512+4(1536)+10(1536)+28(512)=36,352.
\]

## Independent weighted certificate

The audit verifies exact certificate-mask coverage for each primary bound file, including disjointness and completeness of its certified, unresolved, and unexamined mask lists:

* [Triangle bound](six-label-three-missing-triangle-bound.json).
* [Star bound](six-label-three-missing-star-bound.json).
* [Path bound](six-label-three-missing-path-bound.json).
* [Path-plus-edge bound](six-label-three-missing-path_pair-bound.json).

All four files have every class certified, and every stored certificate passed the review. No class was left unaudited by the review's CPU limit.

For a convex merge, the pair has neither repeated edge between its labels. The review evaluates the density cubic at signed basis vectors to check the nonnegative quadratic coefficient along the direction that transfers weight between those two labels. At least one endpoint has at least the original density and at most five positive weights.

For a ray certificate, let

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad r=\min_{i:v_i>0}\frac{w_i}{v_i},
\qquad x=w-rv.
\]

The nonzero stored direction \(v\) has nonnegative integer coordinates; its positive coordinates may be unequal. Then \(x\ge0\), and a label \(k\) with \(v_k>0\) has zero residual weight. The five-label theorem gives \(D_E(x)\ge0\). Every possible minimizing label is present exactly once in the certificate.

The independent checker substitutes \(w=x+rv\) into the entire density cubic and expands it monomial by monomial using integer arithmetic. It obtains the exact identity

\[
D_E(x+rv)-D_E(x)
=\frac r2 z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}).
\]

Every expanded matrix agrees entry by entry with the primary matrix, which was generated through a gradient/Hessian calculation. The review then checks each matrix by the independent principal-system copositivity criterion proved in the [earlier review](six-label-sparse-review.md): no nonsingular principal submatrix \(A\) may have \(A^{-1}(-\mathbf1)>0\) coordinatewise. Determinants use fraction-free Bareiss elimination, and solution signs use exact Cramer's-rule numerators and denominators. All 63 nonempty principal faces of every matrix are checked.

| Principal face | Triangle | Star | Path | Path plus edge |
| --- | ---: | ---: | ---: | ---: |
| Singular | 25,704 | 51,593 | 119,804 | 89,758 |
| Nonsingular | 247,716 | 504,256 | 1,196,014 | 772,460 |
| Negative witness | 0 | 0 | 0 | 0 |

The review additionally verifies each simpler subcertificate provided by the generator: entrywise nonnegativity, positive semidefiniteness by every principal minor, or an entrywise lower positive semidefinite matrix. Positive, negative, and singular matrix fixtures exercise the checker, and direct determinant expansion checks its arithmetic primitive. There is no numerical optimization, floating-point tolerance, or finite weight grid in this proof.

## Reproduction

From the repository root, run:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-three-missing-review.py --cpu-limit 60
```

The recorded complete run used 54.840079 CPU seconds in a single process and 277,512,192 bytes of peak resident memory. The review result records the four classifications, all four weighted audits, the eight primary input file hashes, and the independent helper hash.

The optional `--phase classification` regenerates classification only. `--phase certificate` reuses the stored independent classification, verifies that the primary classification file hashes are unchanged, and reruns the weighted audit. If a bound file is unavailable or a certificate audit reaches its CPU limit, the output explicitly records the missing or unaudited portion and does not mark that family completely covered and audited.

All exactly-three-missing-pair shapes are now covered using these four families together with the earlier matching theorem. Other missing-pair counts and larger supports remain outside this particular result.
