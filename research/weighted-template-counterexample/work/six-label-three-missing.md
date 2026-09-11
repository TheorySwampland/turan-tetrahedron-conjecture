# Six-label exclusion with three missing pairs

**Theorem.** Every admissible six-label weighted template with exactly three missing pair orientations has density at most \(5/9\), for all nonnegative real weights of total one. Together with [the previous sparse-family theorem](six-label-sparse.md) and its zero-or-one-pair dependency, this excludes every six-label template with at most three missing pairs.

A missing pair \(ij\) has neither repeated edge \(iij\) nor \(ijj\). A graph with exactly three edges is, after isolated vertices are omitted, one of a triangle, a three-leaf star, a four-vertex path, a two-edge path plus a disjoint edge, or a three-edge matching. The matching case was already excluded in the sparse-family theorem. This campaign covers the other four types completely, including every orientation, every legal distinct-edge set, and arbitrary real weights.

The full counterexample objective remains open. A hypothetical counterexample with exactly six positive-weight labels must now have at least four missing pairs. The theorem gives no restriction on larger support beyond the previously established results.

## Classification

The fixed missing graphs and their complete classification counts are:

| Kind | Missing pair set | Orientation count | Maximal distinct-edge template count | Isomorphism class count | Graph automorphism count |
| --- | --- | ---: | ---: | ---: | ---: |
| `triangle` | \(01,02,12\) | 4,096 | 36,352 | 1,102 | 36 |
| `star` | \(01,02,03\) | 4,096 | 26,224 | 2,196 | 12 |
| `path` | \(01,12,23\) | 4,096 | 21,948 | 5,487 | 4 |
| `path_pair` | \(01,02,34\) | 4,096 | 14,872 | 3,833 | 4 |
| Total | | 16,384 | 99,396 | 12,618 | |

Every nonmissing pair has exactly one orientation. An arc \(i\to j\) contributes the repeated-label edge \(iij\). For each of the 4,096 orientations in a family, construct the eligible set \(\mathcal B\) of distinct triples containing no vertex with two outgoing arcs inside that triple. The possible distinct-edge sets are exactly those subsets of \(\mathcal B\) that contain no complete tetrahedron.

For fixed orientation and nonnegative weights, adding distinct edges cannot decrease density. It therefore suffices to enumerate all distinct-edge sets maximal within \(\mathcal B\). As in the prior sparse classification, templates that permit adding a missing repeated edge are retained: they remain necessary for direct coverage of the specified exact missing graph.

### Generic minimal cover

The program derives every conflicting tetrahedron directly from its four faces in \(\mathcal B\). Its deletion set must meet every such four-face clause. A maximal legal distinct-edge set is the complement, within \(\mathcal B\), of an inclusion-minimal hitting set of these clauses.

The primary enumeration constructs all minimal hitting sets by processing the clauses successively. Start with the empty cover. For the next clause, retain each current cover that already meets it; otherwise extend that cover by each possible face in the clause. Then discard every strict superset of another resulting cover. After the final clause, the retained covers are exactly all inclusion-minimal covers.

For completeness, fix any minimal cover \(C\) of all clauses. After each step, at least one retained partial cover is contained in \(C\): an uncovered clause has a face in \(C\), and the extension using that face remains inside \(C\); absorption only replaces it by a smaller cover, still inside \(C\). The final retained cover contained in \(C\) must equal \(C\) by its minimality. Conversely, every final retained set is a cover, and the absorption step ensures minimality.

This argument and algorithm apply to arbitrary overlaps among the tetrahedron clauses. No assumption about a shared face, disjoint clauses, or the special repair formulas of the earlier sparse families enters the enumeration. There are up to three conflicts in the triangle and `path_pair` families and up to four in the star and path families.

The masks use the same 50 nonconstant triples as the prior classification. Each family is quotiented by the automorphism group of its fixed missing graph. This identifies exactly the full template isomorphism classes within that family: every isomorphism must preserve the graph of missing pair orientations. Every representative passes the literal four-label-multiset check, and adding any absent distinct triple fails that check.

The complete class data are [triangle](six-label-three-missing-triangle-class.json), [star](six-label-three-missing-star-class.json), [path](six-label-three-missing-path-class.json), and [path plus pair](six-label-three-missing-path_pair-class.json). They include edge lists, orbit sizes, all conflict and cover histograms, and hashes of the complete labeled mask sets.

## Exact weighted certificate

The certificate phase imports the previously reviewed convex-merge and ray-subtraction routines from [six_label_sparse.py](six_label_sparse.py), without modifying that source. The boundary dependency is the established [five-label theorem](five-label-bound.md).

The merge criterion fixes the sum of two weights, checks that redistribution makes the density a convex quadratic, and moves to an endpoint with at most five positive weights.

For every remaining class, choose a nonzero integer vector \(v\ge0\), set

\[
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv,
\]

and choose any minimizing label \(k\), so \(x_k=0\). The certificate covers every possible such label. With

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\]

the exact cubic identity is

\[
D_E(x+rv)=D_E(x)+\frac r2 z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}).
\]

The integer matrix is built from \(D_E(v)\), its gradient, and its Hessian, as in the sparse-family note. The five-label theorem gives \(D_E(x)\ge0\). Exact rational positive-semidefinite or copositivity certificates establish \(z^{\mathsf T}M_{v,k}z\ge0\) for every nonnegative \(z\). This proves the density bound on the entire real simplex, not merely on a weight grid.

| Kind | Convex merge | Ray subtraction | Nonuniform ray count | Quadratic remainder occurrence | Distinct matrix within family |
| --- | ---: | ---: | ---: | ---: | ---: |
| `triangle` | 76 | 1,026 | 0 | 4,905 | 4,340 |
| `star` | 27 | 2,169 | 3 | 10,422 | 8,823 |
| `path` | 161 | 5,326 | 8 | 25,047 | 20,886 |
| `path_pair` | 393 | 3,440 | 11 | 15,993 | 13,686 |
| Total | 657 | 11,961 | 22 | 56,367 | 47,735 |

The matrix total sums counts after deduplication within each family; matrices may also agree across families. All directions have entries in \(\{0,1,2\}\); exactly 22 stored class certificates use unequal positive entries. No class remains unresolved or unexamined. The certificate records are [triangle](six-label-three-missing-triangle-bound.json), [star](six-label-three-missing-star-bound.json), [path](six-label-three-missing-path-bound.json), and [path plus pair](six-label-three-missing-path_pair-bound.json).

The positive-semidefinite checks use exact rational elimination. When those sufficient checks fail, the copositivity routine examines all 63 nonempty principal faces using exact bordered stationary systems. The singular-system omission is justified by the minimal-support argument proved in the five-label note. It uses no numerical eigenvalue threshold or floating-point optimizer.

## Reproduction and resource

From the repository root, run:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_three_missing.py --phase all --cpu-limit 120
```

The program uses only the Python standard library and writes the class, certificate, and [campaign record](six-label-three-missing-campaign.json) within this unit. The separate `classify` and `certify` phases are available for restarting from persisted classifications. The primary run completed in 98.17 CPU seconds, with peak resident memory 312,328,192 bytes, within its 120-second and 500-MB limits.

The implementation reserves time for a bounded exact-score candidate search if the ray certificates leave unresolved classes. That fallback was unnecessary here because every class received a continuous certificate. Consequently this campaign produced no numerical candidate, and its conclusion is not inferred from a failed local search.

The [independent review](six-label-three-missing-review.md) passed every classification and every weighted certificate. It regenerates eligibility from literal multiset clauses and uses generic tetrahedron deletion, independently of the primary incremental-cover algorithm. It also expands every cubic directly and checks all 63 principal faces of every distinct matrix with an independent integer determinant criterion. All 12,618 classes, 56,367 remainder occurrences, and 47,735 matrices after deduplication within each family passed. The separate review used 54.84 CPU seconds and peak resident memory 277,512,192 bytes, within its 60-second and 500-MB limits.
