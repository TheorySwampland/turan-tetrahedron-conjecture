# Seven-label four-missing-pair feasibility

## Status

This is a bounded feasibility record, not a four-missing-pair exclusion theorem. The complete missing-graph catalog has ten shapes. Producer classification is complete for the four-leaf star and the five-vertex fork, containing 1,090,444 maximal distinct-edge classes in total. The other eight shapes remain unclassified; the five-vertex path has a preserved empty partial checkpoint.

All 256 sampled survivor classes from the two completed families have exact certificates: 253 rays and three convex merges. No sampled direction pool was exhausted, no sample timed out, and no strict rational candidate was found. These successful samples do not bound the unsampled classes or resolve the unrestricted counterexample objective. The established [seven-label theorem with at most three missing pairs](seven-label-three-missing.md) remains the applicable complete seven-label result.

The initial producer exceeded its 300 MB memory allocation while creating an in-memory serialization for a record digest, then failed in progress reporting. The original source and all three class files are preserved. A subsequent bounded streaming pilot stayed below 48 MB. No additional missing-graph family and no bulk certificate campaign was run after the failure.

## Complete missing-graph catalog

There are \(\binom{21}{4}=5,985\) labeled four-edge missing graphs on seven labels. Exhaustive permutation orbits give the following ten shapes. Each has 17 present pairs and \(2^{17}=131,072\) labeled orientations.

| Shape | Stored family | Missing-graph orbit size | Automorphism order | Orientation class |
| --- | --- | ---: | ---: | ---: |
| Four-leaf star \(K_{1,4}\) | `star4` | 105 | 48 | 2,816 |
| Five-vertex fork | `fork` | 1,260 | 4 | 32,768 |
| Five-vertex path \(P_5\) | `path5` | 1,260 | 4 | 32,768 |
| Four-cycle \(C_4\) | `cycle4` | 105 | 48 | 2,780 |
| Paw | `paw` | 420 | 12 | 11,632 |
| Triangle plus edge | `triangle_pair` | 210 | 24 | 6,832 |
| Three-leaf star plus edge | `star_pair` | 420 | 12 | 11,360 |
| Four-vertex path plus edge | `path_pair` | 1,260 | 4 | 33,792 |
| Two three-vertex paths | `two_paths` | 630 | 8 | 16,384 |
| Three-vertex path plus two edges | `path_two_pairs` | 315 | 16 | 8,740 |
| Total | | 5,985 | | 159,872 |

Isolated labels are understood. A four-edge matching requires eight labels and is absent from this catalog. The fork has missing edges \(01,02,03,34\); the paw has missing edges \(01,02,12,03\). The [manifest](seven-label-four-missing-feasibility.json) records every representative and every signed-action fixed-point histogram.

Both producer and independent reviewer derive the graph orbits from all four-edge subsets. Orientation counts use Burnside's lemma with endpoint-reversal signs. An edge-permutation cycle contributes fixed orientations only when the xor of its reversal signs is zero. A consistent action with \(c\) cycles fixes \(2^c\) orientations. Both derivations agree on every table entry. These are complete orientation-orbit counts, including the eight families whose distinct-edge sets were not enumerated.

## Producer classification and reduction

The [preserved initial producer](seven-label-four-missing-initial.py) uses the previously reviewed outgoing-fan eligibility and generic inclusion-minimal tetrahedron-face cover routine. It first chooses the minimum signed orientation code under the missing graph's automorphism group, then quotients maximal distinct-edge sets under that orientation's stabilizer. A distinct-edge orbit of size \(h\), stabilizer \(S\), and full missing-graph group \(G\) gives full template orbit size \(|G|h/|S|\).

The retained class row is `[mask, full_orbit_size, extension_or_null]`. A stored `['extend', a, b]` is legal precisely when no retained distinct triple \(abc\) meets an existing outgoing arc \(a\to c\). The opposite arc is absent because \(ab\) is missing. Adding \(aab\) preserves legality and increases density by \(3w_a^2w_b\ge0\); the resulting template has three missing pairs and is covered by the existing seven-label theorem. Survivors block every possible missing-arc addition.

| Family | Maximal labeled template | Class | Extension | Survivor | Convex merge | Remaining after merge |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-leaf star | 6,588,176 | 137,407 | 62,812 | 74,595 | 199 | 74,396 |
| Fork | 3,812,148 | 953,037 | 413,124 | 539,913 | 7,607 | 532,306 |
| Total | 10,400,324 | 1,090,444 | 475,936 | 614,508 | 7,806 | 606,702 |

The first two families exhausted their respective 2,816 and 32,768 orientation orbits. Their producer literal corroboration is limited to 64 representatives per family; the classification argument is the complete generic cover enumeration. The independent feasibility audit does not regenerate every distinct-edge class, so this record labels the full class totals as producer results, with independent structural and sampled validation.

The class files occupy 5,301,151 and 35,582,640 bytes, respectively: 40,883,791 bytes for just two families. The empty path checkpoint is 992 bytes, has zero examined orientations, and explicitly leaves all 32,768 orientation classes unexamined. No zero count in that file is a completed-family count. The other seven families have no class artifact.

## Bounded exact sample

The replacement [streaming producer](seven_label_four_missing.py) reconciles every completed class row, incrementally reconstructs each exact compact-record digest, and scans all survivor classes for the existing convex-merge criterion. It then samples 128 evenly spaced survivor ordinals per family. A selected merge remains a sampled merge proof; every other selected class is tested against the reviewed pool of 2,059 binary or ternary ray directions.

For a merge or ray subtraction, the boundary has at most six positive labels and is covered by the ordinary [six-label theorem](six-label-complete.md). The ray remainder uses the same exact cubic identity and copositivity method as the completed three-missing-pair campaign. Every possible minimizing label of an accepted direction is checked. No adjacent-pair-specific assumption is used.

| Family | Sample | Merge | Ray | Quadratic remainder | Direction containing two | Ray CPU second |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-leaf star | 128 | 0 | 128 | 569 | 0 | 0.335509 |
| Fork | 128 | 3 | 125 | 509 | 1 | 0.339681 |
| Total | 256 | 3 | 253 | 1,078 | 1 | 0.675190 |

All sampled proofs are retained in the [pilot record](seven-label-four-missing-pilot.json). It has no exhausted-pool, unexamined-sample, candidate-search, or strict-candidate record. The two-second candidate-search reserve was unused.

Dividing each measured ray time by the number of successful sampled rays and multiplying by the full nonmerge count gives approximately 195 and 1,447 CPU seconds for the first two families alone. These are small-sample linear estimates, not runtime guarantees: cache reuse, sample variation, and genuinely difficult unsampled classes could change the cost. Counts and costs for the other eight distinct-edge classifications remain unknown. Already observed growth supports prioritizing structural analysis before another full layer campaign.

## Resource record

The initial allowance was 35 producer CPU seconds and 300 MB. The first command requested a 25-second classification phase before any pilot. The star classification used 1.256781 CPU seconds and the fork classification used 3.231685; the empty path initialization used 0.005291. The record-hash expression created a full temporary JSON serialization, producing a historical peak of 371,146,752 resident bytes. This exceeds the allocation and is retained as an actual resource failure.

The next family's memory guard stopped before examining an orientation. Its empty `Counter` omitted `maximal_H_labeled_count`; the progress formatter then raised `KeyError`, so no end-to-end CPU total was finalized. The original source creation time and final empty checkpoint differ by 14.251253 seconds. To avoid understating this failed attempt, the accounting conservatively charges it 25 CPU seconds. The failed source is frozen byte for byte, and no completed class file was overwritten.

The replacement does not resume the classifier. It parses one class row at a time, hashes incrementally, and retains only the small selected proof sample. Its single completed command used 5.077863 CPU seconds and peaked at 47,366,144 resident bytes. A separate catalog recovery and manifest reconciliation used 0.145817 CPU seconds. The conservative producer charge is therefore 30.223680 CPU seconds, within the original 35-second allowance. This accounting explicitly distinguishes the missing historical timer from the precisely measured successful run. Small interpreter startup and final report writes are outside the recorded computation timers.

The independent feasibility allocation is 15 CPU seconds and 300 MB. Its scope is a complete graph/orientation catalog, streamed class accounting, sampled literal classification checks, and all sampled continuous certificates. Its final result and exact resource accounting are recorded in the [review note](seven-label-four-missing-review.md).

## Reproduction

The historical initial source is retained to explain the failed attempt, not offered as a memory-safe command to rerun. It writes fixed class paths and would overwrite the preserved checkpoints. No classifier was resumed during this feasibility batch.

The completed streaming pilot can be reproduced from the repository root after preserving its fixed output path:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_four_missing.py --cpu-limit 9 --search-reserve 2
```

This reads the two complete class artifacts and writes `seven-label-four-missing-pilot.json`. It neither enumerates further families nor runs bulk certificates. The manifest records the frozen failed source hash, every preserved class hash, the pilot hash, the explicit partial scope, and the conservative resource accounting.
