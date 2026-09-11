# Independent five-missing-pair review

## Result

**Every admissible six-label template with exactly five missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one.** The independent review covers all 15 missing graphs and all 145,978 template classes. No class is unresolved, unexamined, or unaudited.

The proof consists of 132,749 legal repeated-edge additions, 926 convex merges, and 12,303 ray-subtraction certificates. Adding a repeated edge reduces to the established [four-missing-pair theorem](six-label-four-missing.md); merging and subtracting weights reduce to the established [five-positive-label theorem](five-label-bound.md). Together with the earlier results, a six-positive-label counterexample now requires at least six missing pairs. The unrestricted counterexample objective remains open.

The [new independent program](six-label-five-missing-review.py) and [its result](six-label-five-missing-review.json) preserve every earlier source and proof artifact. The program imports only the prior independent reviewer's generic deletion and exact arithmetic helpers, whose source hash is recorded. No primary classification, edge-addition search, gradient/Hessian routine, or certificate generator is imported.

## Complete graph list

The independent catalog starts with all \(\binom{15}{5}=3,003\) labeled five-edge graphs on six vertices. It discovers their permutation orbits directly and obtains exactly 15. The catalog, including the exact canonical masks, fixed missing pairs, orbit sizes, and automorphism orders, agrees with the [primary catalog](six-label-five-missing-catalog.json).

There is also an elementary graph classification. A connected five-edge graph on six vertices is a tree. Its possible degree patterns give six trees: the path, the star, the tree of degrees \((4,2,1,1,1,1)\), the tree of degrees \((3,3,1,1,1,1)\), and the two trees of degrees \((3,2,2,1,1,1)\). A connected five-edge graph on five vertices is unicyclic: a five-cycle, a four-cycle with a leaf, or a triangle with two added vertices, giving three further forms according to their attachment. On four vertices, the unique connected five-edge graph is \(K_4\) minus an edge. Disconnected graphs add exactly a four-cycle plus an edge, a paw plus an edge, and a triangle plus a three-vertex path. Other edge-component partitions require at least seven vertices. Thus the total is \(6+5+1+3=15\).

The table identifies graphs by their canonical bit mask in the 15-pair `combinations(range(6), 2)` order. Isolated vertices are included to make six labels. The two trees with one degree-three vertex are described by their three arm lengths from that vertex.

| Graph mask | Missing graph | Class | Add an edge | Merge | Ray |
| ---: | --- | ---: | ---: | ---: | ---: |
| 31 | Five-leaf star | 249 | 249 | 0 | 0 |
| 47 | Triangle with two leaves at one vertex | 9,899 | 9,344 | 74 | 481 |
| 61 | Tree of degrees \((4,2,1,1,1,1)\) | 6,398 | 6,261 | 0 | 137 |
| 103 | \(K_4\) minus an edge | 5,069 | 4,624 | 84 | 361 |
| 107 | Triangle with leaves at two vertices | 18,220 | 16,653 | 80 | 1,487 |
| 110 | Four-cycle with a leaf | 17,017 | 15,094 | 19 | 1,904 |
| 121 | Tree of degrees \((3,3,1,1,1,1)\) | 4,685 | 4,419 | 3 | 263 |
| 122 | Tree with arm lengths \((3,1,1)\) | 15,868 | 14,437 | 36 | 1,395 |
| 617 | Triangle with a pendant two-edge path | 18,766 | 16,924 | 261 | 1,581 |
| 632 | Triangle plus a three-vertex path | 2,741 | 2,464 | 79 | 198 |
| 659 | Tree with arm lengths \((2,2,1)\) | 18,137 | 16,740 | 47 | 1,350 |
| 662 | Paw plus an edge | 7,935 | 7,149 | 149 | 637 |
| 684 | Five-cycle | 3,348 | 2,869 | 8 | 471 |
| 692 | Six-vertex path | 15,885 | 14,005 | 69 | 1,811 |
| 920 | Four-cycle plus an edge | 1,761 | 1,517 | 17 | 227 |
| Total | | 145,978 | 132,749 | 926 | 12,303 |

## Independent template classification

Each fixed missing graph leaves ten nonmissing pairs and therefore \(2^{10}=1,024\) orientations. A nonmissing pair has exactly one repeated edge, while a missing pair has neither. The review derives eligible distinct triples from the literal four-label-multiset clauses, independently of the primary outgoing-fan calculation.

It then starts with every eligible triple and recursively deletes one face of any remaining tetrahedron. Inclusion-maximal filtering gives every maximal legal distinct-edge set. To see completeness, follow a prescribed maximal legal target through a branch that always deletes a face outside that target. Its terminal legal superset must equal the target. The primary enumeration instead uses incremental minimal hitting sets.

Every resulting labeled template passes all 90 literal multiset clauses. Every omitted eligible triple creates a tetrahedron when added. Canonicalization transports the complete repeated-and-distinct edge mask under the fixed missing graph's automorphism group. The review obtains 512,487 labeled templates over the 15 fixed graph representatives, and exactly the same 145,978 canonical masks and orbit sizes as the primary records. Orientation conflict histograms and complete labeled-mask digests also agree.

The compact primary class record is `[mask, orbit_size, extension_or_null]`. The first two entries are compared exactly with the independent enumeration; no duplicated edge list is needed. Exact canonical encodings and orbit sizes are retained in the independent result, so classification agreement does not rest on hashes alone.

Every legal template with the specified exact missing graph is contained in one of these templates with the same repeated edges and a maximal distinct-edge set. Adding distinct edges cannot decrease density at nonnegative weights. Thus the maximal classification covers all nonmaximal templates as well.

## Adding a repeated edge

For a recorded proof `['extend', i, j]`, the reviewer checks that \(i\ne j\), that \(ij\) is one of the five missing pairs, and that both \(iij\) and \(ijj\) are absent. It then adds \(iij\) and checks all literal four-label-multiset clauses again.

The new admissible template has exactly four missing pairs. For the same weights, its density differs by

\[
F_{E\cup\{iij\}}(w)-F_E(w)=3w_i^2w_j\ge0.
\]

The four-missing-pair theorem therefore gives \(F_E(w)\le5/9\). The argument also holds when some weights vanish. Requiring both repeated edges to be absent ensures that the operation actually reduces the missing-pair count; adding an already-present edge would not suffice.

All 132,749 recorded additions pass these independent checks. For every `null` record, the reviewer tests both directions of every missing pair and verifies that no repeated edge can be added legally. Exactly 13,229 classes survive this test. Such classes have maximal distinct-edge sets already, so they are fully edge-maximal templates.

This use of edge maximality preserves complete coverage: classes admitting an addition are retained with explicit proofs using the four-missing-pair theorem. They are not silently discarded from the exact five-missing-pair family.

## Survivor proof

Each survivor proof file maps a template mask to `['merge', i, j]` or `['ray', v0, ..., v5]`. The review verifies that its certified, truly unresolved, and unexamined mask sets partition exactly the independent survivor set. Every survivor has a proof; both residual lists are empty.

A merge proof is checked through exact evaluations of the density cubic along the direction that transfers weight between its two labels. The pair has neither repeated edge between the labels. The resulting quadratic coefficient is nonnegative for every nonnegative choice of the other weights, so at least one endpoint has no smaller density and at most five positive labels.

All stored ray directions are nonzero zero-one vectors. Put

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad S=\{i:v_i=1\},
\qquad r=\min_{i\in S}w_i,
\qquad x=w-rv.
\]

Then \(x\ge0\), and \(x_k=0\) for some \(k\in S\). The five-label theorem gives \(D_E(x)\ge0\). For every possible minimizing label, the reviewer directly expands the cubic to obtain

\[
D_E(x+rv)-D_E(x)
=\frac r2 z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}).
\]

No remainder matrix is supplied in the compact certificate. The reviewer derives every matrix from the template mask and direction, and checks every minimizing label itself. It therefore cannot accept an incomplete list of remainders or a matrix unrelated to the stored template.

All 71,254 regenerated remainder occurrences pass exact copositivity checks. After deduplication within each family, there are 66,104 matrices. The independent principal-system criterion checks all 63 nonempty principal faces of each matrix: no nonsingular principal matrix \(A\) may have \(A^{-1}(-\mathbf1)>0\) coordinatewise. Bareiss determinants and Cramer's-rule signs use exact integer arithmetic. The [proof of this criterion](six-label-sparse-review.md) includes singular matrices and needs no genericity assumption.

The review checks 217,138 singular and 3,947,414 nonsingular principal faces, with no negative witness. Positive, negative, and singular arithmetic fixtures also pass. There is no numerical weight grid, floating-point optimizer, or tolerance in these certificates.

## Complete coverage and reproduction

The final [compact coverage manifest](six-label-five-missing-coverage.json) agrees exactly with the independent results. For each family, extension masks and survivor proof masks are disjoint and their union is the complete classified set. The method counts sum to 145,978. All 30 class and bound files, together with the catalog, pass a fresh hash check against their reviewed snapshots.

From the repository root, run:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-five-missing-review.py --phase all --cpu-limit 150
```

The complete classification and certificate replay used 45.291648 CPU seconds, followed by a 0.101249-second final manifest check. Preliminary catalog, classification, and extension checks used another 8.382338 CPU seconds, so the full review task used about 53.78 CPU seconds. Peak resident memory was 121,995,264 bytes, within the 500 MB limit. Only one review process ran at a time.

The program supports separate `catalog`, `classification`, `comparison`, `certificate`, and `manifest` phases. The latter phases reuse the independent class record; `--graph <mask> [...]` can select certificate families. Missing proof files, unexamined classes, genuinely unresolved searches, and unaudited certificates remain separate states. A completed coverage claim requires all of them to be empty.

The theorem covers exactly five missing pairs on six labels, with arbitrary nonnegative real weights of total one. The use of the previous four-missing-pair and five-positive-label bounds is explicit. No strict counterexample is produced by this exclusion.
