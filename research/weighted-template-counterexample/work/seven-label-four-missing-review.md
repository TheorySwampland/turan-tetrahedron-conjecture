# Seven-label four-missing-pair feasibility review

## Result

**PASS within the bounded feasibility scope.** The independent [review program](seven-label-four-missing-review.py) and [exact record](seven-label-four-missing-review.json) establish the complete missing-graph and orientation-orbit catalog, reconcile the two completed producer class files, validate sampled classes, and verify every retained pilot certificate. They do not independently regenerate the full distinct-edge classification or establish a whole-family weight bound. The four-missing-pair layer remains open.

The [producer feasibility note](seven-label-four-missing-feasibility.md) states this scope correctly. Its historical memory overrun and empty partial checkpoint remain explicit. No strict counterexample is certified by this work.

## Complete catalog

The reviewer independently partitions all \(\binom{21}{4}=5,985\) labeled four-edge missing graphs into permutation orbits. Every graph has 17 present pairs and \(2^{17}=131,072\) labeled orientations. The resulting catalog agrees with the final producer manifest in every graph orbit, automorphism order, signed-action fixed-point histogram, and orientation-orbit count.

| Missing graph | Producer family | Labeled graph orbit | Automorphism order | Orientation orbit |
| --- | --- | ---: | ---: | ---: |
| \(K_{1,4}\) | `star4` | 105 | 48 | 2,816 |
| Five-vertex fork | `fork` | 1,260 | 4 | 32,768 |
| \(P_5\) | `path5` | 1,260 | 4 | 32,768 |
| \(C_4\) | `cycle4` | 105 | 48 | 2,780 |
| Paw | `paw` | 420 | 12 | 11,632 |
| Triangle plus edge | `triangle_pair` | 210 | 24 | 6,832 |
| \(K_{1,3}\) plus edge | `star_pair` | 420 | 12 | 11,360 |
| \(P_4\) plus edge | `path_pair` | 1,260 | 4 | 33,792 |
| Two copies of \(P_3\) | `two_paths` | 630 | 8 | 16,384 |
| \(P_3\) plus two edges | `path_two_pairs` | 315 | 16 | 8,740 |
| Total | | 5,985 | | 159,872 |

Isolated labels are implicit. A connected four-edge graph is one of the three five-vertex trees, the four-cycle, or the paw. A disconnected graph has nontrivial component edge counts \(3+1\), \(2+2\), or \(2+1+1\), giving respectively three, one, and one further shapes. Four isolated edges require eight labels. This also proves the ten-shape list analytically.

For Burnside's lemma, an automorphism permutes the present unordered pairs and reverses some chosen endpoint orders. A pair-permutation cycle with odd total reversal parity admits no fixed orientation. Otherwise each cycle supplies one free binary choice. Averaging these exact fixed-orientation counts gives the table. The reviewer uses its own graph enumeration and signed-action calculation.

## Class artifact and sampled classification

The reviewer streams all 1,090,444 rows of the two completed class arrays, without loading either nested array into memory. It verifies strict mask ordering, row syntax, group-order divisibility of stored orbit sizes, row and reduction counts, summed orbit sizes, exact compact-array digests, and whole-file hashes.

| Family | Stored class | Summed labeled orbit | Extension | Survivor | Convex merge | Other survivor |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-leaf star | 137,407 | 6,588,176 | 62,812 | 74,595 | 199 | 74,396 |
| Fork | 953,037 | 3,812,148 | 413,124 | 539,913 | 7,607 | 532,306 |
| Total | 1,090,444 | 10,400,324 | 475,936 | 614,508 | 7,806 | 606,702 |

These are reconciled producer classification totals. A complete independent regeneration of the maximal distinct-edge class sets was outside this feasibility review.

For 128 evenly spaced class rows in each completed family, the reviewer checks every literal legality clause, the exact missing graph, maximality against every absent distinct triple, all eight possible missing-arc additions, the stored first legal extension or absence of any extension, the staged canonical representative, and the full template orbit size. It additionally reconstructs all maximal distinct-edge subsets by generic tetrahedron deletion for four sampled orientations per family and checks membership of the sampled class. Thus all 256 selected class rows pass, with independent generic deletion corroboration on eight orientations.

The empty path checkpoint is also reconciled. It examined zero orientations and leaves all 32,768 orientation orbits, or 131,072 labeled orientations, unexamined. The other seven families have no class artifact. None of these empty or absent records is treated as a completed classification.

## Reduction and exact pilot

A legal repeated-edge addition \(aab\) decreases the missing-pair count from four to three and increases the density polynomial by \(3w_a^2w_b\geq0\). The established [seven-label theorem with at most three missing pairs](seven-label-three-missing.md) therefore bounds a legal template admitting that addition. The sampled literal addition checks independently validate this reduction where it is used in the selected class rows.

The reviewer also scans all 614,508 stored survivors for the algebraic pair-transfer convexity criterion and reproduces all 7,806 merge counts. This complete algebraic scan does not substitute for a complete legality audit of those stored templates. The 128 evenly spaced survivor ordinals selected by the producer are independently reproduced for each family. These pilot selections and the preceding class-row selections can overlap.

Every one of the 256 pilot templates is independently checked for literal legality, distinct-edge maximality, and absence of a legal missing-arc addition. All 256 retained proofs then pass exact review:

| Family | Pilot proof | Merge | Ray | Quadratic remainder | Ray containing coordinate two |
| --- | ---: | ---: | ---: | ---: | ---: |
| Four-leaf star | 128 | 0 | 128 | 569 | 0 |
| Fork | 128 | 3 | 125 | 509 | 1 |
| Total | 256 | 3 | 253 | 1,078 | 1 |

For a ray \(v\), set \(r=\min_{v_i>0}w_i/v_i\) and \(x=w-rv\). Then \(x\geq0\) has at most six positive coordinates. With \(Q(w)=5(\sum_iw_i)^3-9F(w)\), the reviewer directly expands each cubic monomial in \(Q(x+rv)-Q(x)\), independently of the producer's derivative construction. It reconstructs the exact integer quadratic matrix for every possible minimizing label. Copositivity of each remainder and the [six-label theorem](six-label-complete.md) give the accepted sample's weight bound. The three sampled merges are checked directly by the same density polynomial and six-label boundary theorem.

All 1,078 remainder occurrences are covered. They contain 1,076 distinct matrices within this bounded pilot sample: 12 pass entrywise nonnegativity, nine pass positive semidefiniteness, 587 pass a positive-semidefinite-plus-nonnegative decomposition, and 468 require the exact principal-system test. The last group checks all 59,436 nonempty principal faces: 9,526 singular and 49,910 nonsingular, with no negative witness.

The independent arithmetic implementation is imported read-only from the previously reviewed [seven-label adjacent reviewer](seven-label-adjacent-review.py). It uses integer elimination and Schur tests, followed where needed by exact determinant signs on every principal face. Its source hash is pinned in the review record. This run also repeats 84 determinant comparisons against rational elimination and positive and negative copositivity fixtures. No unbounded matrix cache is used; the small pilot contains only 1,076 distinct matrices.

There is no exhausted direction pool, capped pilot, candidate-search run, or strict candidate in the retained pilot. Successful samples establish no bound for the unsampled nonmerge survivors.

## Reconciliation and resource

The final [manifest](seven-label-four-missing-feasibility.json) passes an independent catalog, scope, source-hash, data-hash, and resource-accounting reconciliation. The preserved initial producer reached 371,146,752 resident bytes, exceeding its 300 MB allocation. Its failed progress formatter left no finalized end-to-end CPU timer. The manifest explicitly preserves that uncertainty and charges 25 CPU seconds conservatively. The replacement streaming pilot used 5.077863 CPU seconds and 47,366,144 resident bytes; catalog recovery and reconciliation used 0.145817 CPU seconds. Exact rational addition confirms the conservative 30.223680-second producer charge is within 35 seconds. This accounting does not erase the historical memory failure.

The independent review used **2.817358 recorded CPU seconds** across catalog, class sample, pilot, and manifest phases, with a peak of **79,298,560 resident bytes**, within its 15-second and 300 MB allocation. These are process computation timers; interpreter startup, source inspection, and final documentation writes are outside them. No additional full classification or certificate campaign was run by the reviewer.

All producer source and data hashes were rechecked after the arithmetic audit. The final manifest SHA-256 is `412eaf275fc122c35eb22ac8ffcc496ae20e7928b34afab02d90dce6166fbbff`. The review record includes the other exact hashes and sampled masks.

## Reproduction

From the repository root, write a fresh review record without modifying the retained record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven-label-four-missing-review.py --phase all --cpu-limit 15 --output <fresh-review-json>
```

This reproduces the complete graph/orientation catalog, streamed accounting, selected class checks, every pilot proof, and final manifest reconciliation. It does not resume the producer classification. Further progress requires new structural reductions or explicitly bounded work on the unsampled survivors and eight unclassified families.
