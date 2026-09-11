# Compact six-label exclusion with five missing pairs

## Status

**Theorem.** Every admissible six-label template with exactly five missing pairs has density at most \(5/9\) for arbitrary nonnegative real weights of total one. The complete exact classification and every certificate have passed [independent review](six-label-five-missing-review.md). The classification contains 15 missing-graph types, 512,487 labeled maximal distinct-edge templates, and 145,978 isomorphism classes.

Legal repeated-edge addition reduces 132,749 classes directly to the established [four-missing-pair theorem](six-label-four-missing.md). Only 13,229 classes need a new weight argument: 926 have a convex merge and 12,303 have an exact ray-subtraction certificate. No class remains unexamined or lacks a certificate. No finite candidate search was needed because there were no completed ray failures.

The result combines with the earlier bounds to exclude every six-label template with at most five missing pairs. A counterexample with exactly six positive-weight labels therefore requires at least six missing pairs. The unrestricted counterexample objective remains open.

## Graph catalog and complete classification

The [catalog](six-label-five-missing-catalog.json) is generated from all \(\binom{15}{5}=3003\) labeled five-edge graphs on six vertices. The program repeatedly takes the least remaining pair mask, generates its orbit under all 720 label permutations, and removes that orbit. The 15 resulting orbits partition the entire set; no hand-selected list is assumed.

A graph mask uses the 15 pairs in `combinations(range(6), 2)` order. A template mask instead uses the 50 nonconstant triples in `combinations_with_replacement(range(6), 3)` order. The catalog records each graph's actual missing-pair set and automorphism order, so these two integer encodings are unambiguous.

| Graph mask | Missing pair set | Maximal labeled template count | Isomorphism class count | Class with an extension | Remaining class |
| --- | --- | ---: | ---: | ---: | ---: |
| 31 | \(01,02,03,04,05\) | 29,128 | 249 | 249 | 0 |
| 47 | \(01,02,03,04,12\) | 38,782 | 9,899 | 9,344 | 555 |
| 61 | \(01,03,04,05,12\) | 38,308 | 6,398 | 6,261 | 137 |
| 103 | \(01,02,03,12,13\) | 39,368 | 5,069 | 4,624 | 445 |
| 107 | \(01,02,04,12,13\) | 36,440 | 18,220 | 16,653 | 1,567 |
| 110 | \(02,03,04,12,13\) | 34,034 | 17,017 | 15,094 | 1,923 |
| 121 | \(01,04,05,12,13\) | 37,480 | 4,685 | 4,419 | 266 |
| 122 | \(02,04,05,12,13\) | 31,736 | 15,868 | 14,437 | 1,431 |
| 617 | \(01,04,12,13,23\) | 36,687 | 18,766 | 16,924 | 1,842 |
| 632 | \(04,05,12,13,23\) | 30,826 | 2,741 | 2,464 | 277 |
| 659 | \(01,02,05,14,23\) | 36,274 | 18,137 | 16,740 | 1,397 |
| 662 | \(02,03,05,14,23\) | 30,514 | 7,935 | 7,149 | 786 |
| 684 | \(03,04,12,14,23\) | 33,480 | 3,348 | 2,869 | 479 |
| 692 | \(03,05,12,14,23\) | 31,770 | 15,885 | 14,005 | 1,880 |
| 920 | \(04,05,14,15,23\) | 27,660 | 1,761 | 1,517 | 244 |
| Total | | 512,487 | 145,978 | 132,749 | 13,229 |

Each missing graph leaves ten oriented pairs, so all \(2^{10}=1024\) orientations are enumerated. A repeated-label edge \(iij\) is the arc \(i\to j\). The eligible distinct triples are those containing no vertex with two outgoing arcs inside the triple.

The generator uses the previously reviewed generic minimal-cover routine to enumerate every maximal tetrahedron-free subset of the eligible triples. Its finite proof is in [the three-missing-pair note](six-label-three-missing.md): minimal hitting sets of all eligible tetrahedra's four-face clauses correspond exactly to maximal distinct-edge sets. This applies to arbitrary overlaps among clauses.

Every legal template with the specified pair orientation is contained in one of these maximal distinct-edge templates, and adding distinct edges cannot decrease density at nonnegative weights. Every representative is checked against the literal four-label-multiset constraints, and adding any absent distinct triple fails those constraints.

Quotienting uses exactly the permutations preserving the fixed missing graph. Every isomorphism between two templates in the same family must preserve that graph, so this yields the full isomorphism classes within the family. Sorted orbit traversal avoids repeated scans for the smallest remaining mask.

The 15 `six-label-five-missing-g<graph-mask>-class.json` files retain the complete compact class records and hashes of their labeled template sets. The [classification campaign](six-label-five-missing-classify-campaign.json) records all family counts and costs.

## Repeated-edge extension

**Lemma.** Suppose an admissible six-label template with five missing pairs admits the addition of a repeated edge \(iij\), where neither \(iij\) nor \(ijj\) was present. Then its density is at most \(5/9\) for arbitrary nonnegative real weights of total one.

**Proof.** The added edge reduces the number of missing pairs from five to four, while the template remains admissible. The established four-missing-pair theorem bounds the new density by \(5/9\). At the same weights, adding the edge changes the density by

\[
3w_i^2w_j\ge0.
\]

The original density is therefore also at most \(5/9\). This argument permits zero weights. ∎

Each extension certificate explicitly records its source \(i\) and singleton \(j\). The checker requires the two repeated edges on that pair to be absent and verifies legality after adding exactly \(iij\); an already present edge cannot be used as a vacuous extension.

The primary search checks every literal constraint incident to the inserted edge, then independently checks all literal constraints for the accepted extension. Since the old template is legal, no unaffected constraint can become a new violation. The remaining 13,229 classes admit no legal repeated-edge addition. Because their distinct-edge sets are already maximal and reverse arcs on present pairs are forbidden, they are maximal full templates.

This domination step accounts for about 90.9% of all classes before any quadratic calculation. It depends on the previously proved four-missing-pair theorem, not on a new optimization over weights.

## Compact continuous certificate

Every remaining class is certified by the established convex-merge or ray-subtraction argument from [the sparse-family theorem](six-label-sparse.md), with the universal [five-label theorem](five-label-bound.md) on the boundary.

For a nonzero integer direction \(v\ge0\), set

\[
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\), and some minimizing label \(k\) has \(x_k=0\). For

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\]

the ray identity is

\[
D_E(x+rv)=D_E(x)+\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

where

\[
M_{v,k}=\begin{pmatrix}
2D_E(v)&(\nabla D_E(v))_{i\ne k}^{\mathsf T}\\
(\nabla D_E(v))_{i\ne k}&(\nabla^2D_E(v))_{i,j\ne k}
\end{pmatrix}.
\]

The five-label theorem gives \(D_E(x)\ge0\). The producer regenerates the integer matrix for every possible minimizing label and checks its copositivity by the previously reviewed exact rational procedure. The procedure either supplies a positive-semidefinite plus entrywise nonnegative decomposition or checks every nonempty principal face's stationary system. Its treatment of singular systems is justified by the minimal-support argument in the five-label note.

The search permits directions in \(\{0,1,2\}^6\), but all 12,303 stored ray certificates use only zero and one. They entail 71,254 quadratic remainder occurrences. A convex merge handles the other 926 classes. These are continuous bounds over all nonnegative real weights; no denominator restriction or numerical optimizer enters the proof.

## Schema and coverage

Each class record is the compact array

```text
[template_mask, fixed_graph_orbit_size, extension_or_null]
```

The extension, when present, is `["extend", i, j]`. For each null entry, the corresponding bound file supplies either `["merge", i, j]` or `["ray", v0, v1, v2, v3, v4, v5]`, keyed by the template mask. This stores every finite choice needed to verify the proof without duplicating edge lists or serializing any quadratic matrix.

The [coverage manifest](six-label-five-missing-coverage.json) verifies that extension masks and new certificate masks are disjoint, belong to their full class lists, and together exhaust all 145,978 classes. It records the hashes of all 30 class and bound files. A bound file's coverage flag concerns its explicitly stated remaining class set; whole-family coverage also includes the extensions in the class file.

The complete primary class and bound data occupy 5,496,787 bytes. The checker reconstructs every edge set from its mask and every quadratic matrix from its edge set and direction. Omitting those deterministic expansions from the stored data does not weaken the verification requirement.

## Reproduction and resource

From the repository root, regenerate the two phases and their coverage manifest with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_five_missing.py --phase classify --cpu-limit 240
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_five_missing.py --phase certify --cpu-limit 231
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_five_missing.py --phase coverage
```

The default writes within this unit. Add `--output-directory <fresh-output-directory>` to each command to regenerate in a separate directory. The code uses only Python's standard library and imports earlier reviewed routines without modifying their source or artifacts.

The recorded producer used 7.79 CPU seconds for classification and domination, followed by 59.08 seconds for the new certificates: 66.87 seconds in total, within the 240-second initial allocation. Peak resident memory was 47,562,752 bytes, below 500 MB. The matrix cache retains only bounded Boolean results, and JSON is written incrementally.

Ten CPU seconds were reserved for a positive-weight integer search at \(Q=3600\) if a fully examined class had no ray certificate. A timeout-interrupted class is explicitly marked unexamined rather than counted as a true ray failure. Neither situation occurred, so the search branch was not invoked.

The [independent program](six-label-five-missing-review.py) regenerated the complete graph and template catalogs, checked every extension and every claimed absence of an extension, and reconstructed all 71,254 quadratic remainder occurrences. Deduplication within each family left 66,104 matrices; the exact arithmetic audit checked 217,138 singular and 3,947,414 nonsingular principal faces, with no negative witness. These matrix and face counts are summed over families, rather than globally deduplicated. All 926 merges also passed, and the final coverage manifest and all 31 catalog, class, and bound hashes agreed.

The complete independent replay and final manifest check used 45.39 CPU seconds. Including preliminary catalog and classification checks, the review task used 53.78 CPU seconds and peaked at 121,995,264 resident bytes, within its separate 150-second and 500 MB allocation. The independent [review note](six-label-five-missing-review.md) gives its distinct enumeration and exact copositivity arguments, recorded result, and reproduction command.
