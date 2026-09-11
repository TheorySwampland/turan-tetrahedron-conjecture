# Six-label exclusion with four missing pairs

## Status

**Theorem.** Every admissible six-label weighted template with exactly four missing pair orientations has density at most \(5/9\), for arbitrary nonnegative real weights of total one. All nine missing graphs, 240,830 maximal distinct-edge templates, and 51,757 isomorphism classes are covered by independently checked exact certificates.

Combined with the previously proved [six-label exclusion through three missing pairs](six-label-three-missing.md), this excludes every six-label template with at most four missing pairs. Any counterexample with exactly six positive-weight labels therefore needs at least five missing pairs. The unrestricted counterexample objective remains open.

## Complete graph list

A missing pair \(ij\) has neither repeated edge \(iij\) nor \(ijj\). The nine possible four-edge missing graphs on six vertices are classified below, including any isolated vertices.

| Kind | Missing pair set | Maximal distinct-edge template count | Isomorphism class count | Missing-graph automorphism count |
| --- | --- | ---: | ---: | ---: |
| `path5` | \(01,12,23,34\) | 24,734 | 12,367 | 2 |
| `star4` | \(01,02,03,04\) | 34,376 | 1,447 | 24 |
| `fork` | \(01,02,03,34\) | 30,006 | 15,003 | 2 |
| `cycle4` | \(01,03,12,23\) | 27,112 | 1,698 | 16 |
| `paw` | \(01,02,12,23\) | 35,428 | 9,071 | 4 |
| `triangle_pair` | \(01,02,12,34\) | 26,432 | 2,450 | 12 |
| `star_pair` | \(01,02,03,45\) | 22,052 | 1,883 | 12 |
| `path_pair` | \(01,12,23,45\) | 21,074 | 5,386 | 4 |
| `two_path` | \(01,02,34,35\) | 19,616 | 2,452 | 8 |
| Total | | 240,830 | 51,757 | |

The list is exhaustive by partitioning the four edges among nontrivial connected components. A connected four-edge graph is either a tree on five vertices, giving the path, star, and fork, or a unicyclic graph on four vertices, giving the four-cycle and paw. The component edge partition \(3+1\) gives a triangle plus an edge, a three-leaf star plus an edge, or a four-vertex path plus an edge. The partition \(2+2\) gives two three-vertex paths. All other partitions require at least seven nonisolated vertices.

The program independently verifies this list as a finite graph calculation: the nine permutation orbits are disjoint and exhaust all \(\binom{15}{4}=1365\) labeled four-edge graphs. Their stabilizer orders agree with the table. The independent reviewer also derives the nine classes without relying on the primary list.

## Template classification

For each missing graph, all eleven nonmissing pairs receive exactly one orientation, giving \(2^{11}=2048\) orientations. An arc \(i\to j\) contributes the repeated-label edge \(iij\). An eligible distinct triple contains no vertex with two outgoing arcs inside the triple.

Every legal distinct-edge set is contained in the eligible set and omits at least one face of every eligible tetrahedron. The primary generator uses the generic incremental minimal-cover routine proved and reviewed in [the three-missing-pair campaign](six-label-three-missing.md). It enumerates every inclusion-minimal hitting set of the tetrahedron-face clauses, with no assumption on how those clauses intersect.

The complements of these covers are exactly the maximal distinct-edge sets for the fixed orientation. Every legal template with that exact missing graph is dominated by one of them, since adding distinct edges cannot decrease density at nonnegative weights. Templates that admit an additional repeated edge are retained rather than removed from the fixed-graph classification.

Each family is quotiented by the automorphisms of its fixed missing graph. These are exactly the isomorphisms that can identify two templates in that family. Masks use the same 50 nonconstant triples as the prior six-label records. Every representative passes the literal four-label-multiset legality check, and adding any absent distinct triple fails that check.

The nine `six-label-four-missing-<kind>-class.json` records retain every representative's mask, edge list, and orbit size. The [classification campaign](six-label-four-missing-classify-campaign.json) records the complete graph-list audit, family counts, CPU use, and peak memory. Independent enumeration recovered all 240,830 labeled templates and all 51,757 representative records exactly.

## Continuous certificate

The exact bound method is the reviewed convex-merge and ray-subtraction method from [the sparse-family theorem](six-label-sparse.md), using [the five-label theorem](five-label-bound.md) on the boundary.

For a nonzero integer direction \(v\ge0\), put

\[
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\), and at least one minimizing label \(k\) has \(x_k=0\). For the homogeneous deficit

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\]

the certificate verifies

\[
D_E(x+rv)=D_E(x)+\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

for every possible minimizing label. The matrix is calculated exactly from the deficit cubic's value, gradient, and Hessian at \(v\). Exact rational positive-semidefinite or copositivity certificates establish the nonnegativity of its quadratic on every nonnegative vector. The boundary term is nonnegative by the five-label theorem. This proves a density bound of \(5/9\) over all nonnegative real weights of total one whenever the class has a certificate.

The ray search uses directions in \(\{0,1,2\}^6\), preceded by the convex-merge check. A failure to find a direction would be a method gap, not evidence of a counterexample. The two recorded certificate phases ended with no ray failures: the initial phase had only unexamined classes at its CPU cutoff, and the supplemental phase certified all of them.

## Initial cutoff and candidate search

The initial classification took 27.35 CPU seconds. The first certificate phase took 210.00 seconds, so the total was 237.36 CPU seconds within the authorized 240-second limit. Peak resident memory was 392,806,400 bytes. Its exact scope at the cutoff was:

| Family group | Certified class count | Unexamined class count |
| --- | ---: | ---: |
| Seven families other than `path5` and `fork` | 24,387 | 0 |
| `path5` | 4,901 | 7,466 |
| `fork` | 0 | 15,003 |
| Total | 29,288 | 22,469 |

There were no fully attempted classes lacking a ray or merge certificate. The initial bound files retain this cutoff exactly. Independent review checked all 29,288 issued certificates, including 145,092 quadratic remainder occurrences and 129,272 distinct matrices after deduplication within each family.

Before continuing certificates, the reserved candidate search performed exact-score weight optimization at total integer weight \(Q=3600\) on 539 unexamined path classes and 218 fork classes. It used seeded pair-coordinate ascent and direct four-label-multiset validation of each retained family incumbent. Neither search found a positive strict margin \(9K-5Q^3\). The best exact density was \(5/9\), attained after some weights became zero; these incumbents therefore do not improve on the known smaller-support construction.

The search permits zero weights and samples only finitely many starting points. It supplies no continuous upper bound and does not exclude the unexamined classes. Its exact incumbents and counts are preserved in [the path search](six-label-four-missing-path5-search.json), [the fork search](six-label-four-missing-fork-search.json), and [the initial certificate campaign](six-label-four-missing-certify-campaign.json).

## Continuation and reproduction

The separately authorized continuation certified precisely the 7,466 initially unexamined path classes and 15,003 fork classes. It used 151.94 producer CPU seconds within its additional 240-second CPU limit. Initial classifications, certificates, searches, and review evidence remain unchanged. The [path supplement](six-label-four-missing-path5-resume-bound.json) and [fork supplement](six-label-four-missing-fork-resume-bound.json) record their exact selected masks and the hash of the initial bound record.

The [coverage manifest](six-label-four-missing-coverage.json) verifies that initial and supplemental certificate mask sets are disjoint subsets of each classification and that their unions equal all 51,757 representatives. Every family is complete, with no remaining mask. A supplemental file's `all_classes_covered` field refers only to its explicitly selected subset; whole-family completeness is established by the coverage union.

The combined certificate count is:

| Kind | Convex merge | Ray subtraction | Nonuniform ray | Quadratic remainder | Matrix record |
| --- | ---: | ---: | ---: | ---: | ---: |
| `path5` | 446 | 11,921 | 13 | 62,094 | 55,688 |
| `star4` | 3 | 1,444 | 0 | 7,515 | 6,824 |
| `fork` | 377 | 14,626 | 5 | 76,386 | 65,295 |
| `cycle4` | 26 | 1,672 | 1 | 8,574 | 7,754 |
| `paw` | 374 | 8,697 | 2 | 44,758 | 38,017 |
| `triangle_pair` | 376 | 2,074 | 3 | 10,676 | 9,759 |
| `star_pair` | 153 | 1,730 | 0 | 9,143 | 8,240 |
| `path_pair` | 473 | 4,913 | 0 | 26,119 | 23,831 |
| `two_path` | 145 | 2,307 | 0 | 12,333 | 11,252 |
| Total | 2,373 | 49,384 | 24 | 257,598 | 226,660 |

Matrix counts are deduplicated within each certificate file, then summed. A matrix can occur in both path segments or in different families; the table does not claim global distinctness.

To verify the persisted coverage without changing a proof checkpoint, run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_four_missing.py --phase reconcile
```

To regenerate the computational campaign, use a fresh output directory and run the `classify`, `certify`, and `resume` phases there. Each command takes the same explicit directory:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_four_missing.py --phase classify --cpu-limit 240 --output-directory <fresh-output-directory>
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_four_missing.py --phase certify --cpu-limit 211 --output-directory <fresh-output-directory>
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_four_missing.py --phase resume --cpu-limit 240 --output-directory <fresh-output-directory>
```

Use a fresh directory because CPU cutoffs can change the initial selected masks and existing supplements are protected against replacement by a different selection.

The new wrapper imports the previously reviewed generic classification and exact matrix routines without modifying any earlier source or artifact. It clears the quadratic cache between families and now also caps its size within a family. CPU cutoffs may change which class first enters the supplemental phase on another machine; the persisted exact certificate data and coverage union are the mathematical evidence.

## Resource correction and independent review

The historical supplemental producer run reached 888,487,936 bytes of peak resident memory, exceeding its 600-MB memory allowance. This overrun is retained explicitly in [the original continuation record](six-label-four-missing-resume-campaign.json). Its [producer source snapshot](six-label-four-missing-producer-snapshot.py) is preserved. The code retained large certificate and matrix-cache objects during JSON serialization and coverage parsing; the revised wrapper streams JSON writes and hashes, releases objects before reconciliation, and bounds the matrix cache.

A fresh reconciliation using the revised workflow completed in 1.83 CPU seconds with peak resident memory 533,184,512 bytes, below 600 MB. It confirmed that the complete coverage manifest is byte-identical to the historical manifest; all classification and certificate files remained unchanged. The [reconciliation record](six-label-four-missing-reconciliation.json) records both the historical overrun and the corrected pass. The full certificate searches were not rerun after this memory-handling change, so no new full-producer memory measurement is claimed.

Independent review passed all nine classifications and all issued certificates. It uses literal-clause eligibility, a different generic tetrahedron-deletion algorithm, direct cubic expansion, and an integer principal-face copositivity test. It checked all 257,598 quadratic remainders and all 226,660 per-file matrix records, then verified exact disjoint coverage unions and rechecked the hashes of all nine class and eleven bound files. No class is unresolved or unaudited.

The complete [independent review](six-label-four-missing-review.md) used 155.95 CPU seconds, including the separately authorized supplemental review. Its peak memory was 464,076,800 bytes, below 600 MB; the large supplemental families were checked in fresh serial processes. The producer's historical memory overrun therefore supplies no unverified mathematical step or missing review case, while remaining a recorded resource failure.
