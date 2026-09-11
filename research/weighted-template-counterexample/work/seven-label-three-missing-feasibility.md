# Seven-label three-missing-pair feasibility

## Status

The initial bounded stage has complete producer classifications for the four nonmatching three-missing-pair graphs on seven labels. It has not run a bulk continuous certificate campaign or a full independent classification review. No theorem for the complete three-missing-pair layer is asserted here.

The classifications contain 436,648 isomorphism classes of maximal distinct-edge templates. Legal missing-arc additions account for 117,276 classes, leaving 319,372 fully maximal survivors. Of these, 9,084 have a convex merge. Every sampled ray case received an exact certificate: 4,608 successful sample evaluations covering 4,596 distinct classes. No sampled class exhausted the selected direction pool or reached a cutoff, so no candidate search was triggered.

The projected full ray campaign is about 508 CPU seconds using the observed contiguous-window timings, with possible further savings from longer cache reuse. That exceeds the initial feasibility allocation and awaits a separate bulk authorization. The unrestricted counterexample objective remains open.

## Exhaustive graph and symmetry reduction

The five simple three-edge graphs are a triangle, a three-leaf star, a four-vertex path, a three-vertex path plus a disjoint edge, and a three-edge matching, with isolated vertices added to make seven labels. This list follows by separating the cyclic case, the two connected trees, and the disconnected component partitions. The matching case already satisfies the [arbitrary-support matching theorem](matching-theorem.md).

The new [producer](seven_label_three_missing.py) uses the four remaining fixed missing graphs:

| Family | Missing pair set | Automorphism order | Orientation class |
| --- | --- | ---: | ---: |
| Triangle | \(01,02,12\) | 144 | 2,208 |
| Star | \(01,02,03\) | 36 | 7,360 |
| Path | \(01,12,23\) | 12 | 21,888 |
| Path plus pair | \(01,02,34\) | 8 | 33,792 |

Every family has 18 nonmissing pairs and \(2^{18}=262,144\) labeled orientations. The program derives the automorphism group by testing all seven-label permutations. Its action on orientation bits includes the reversal caused when a permutation exchanges the sorted endpoints of a pair. A permutation therefore acts as a bit permutation followed by a fixed xor mask.

For speed, each signed action is precomputed on three six-bit blocks. This changes the implementation cost, not the group action. The program partitions the entire orientation space into group orbits and chooses each minimum orientation code. Every orbit passes the orbit-stabilizer identity, and the orbit sizes sum to the full labeled orientation count.

A separate initial analytic review confirmed the complete five-graph list, all four automorphism orders, the signed-action convention, and the quotient argument. Its standalone signed-action Burnside calculation obtained exactly the orientation counts in the table, using 0.017121 CPU seconds. This was a limited analytic/count check, not the pending full template and weight-certificate review.

## Maximal distinct-edge classification

For each selected orientation, the eligible distinct triples are exactly those containing no outgoing fan. The producer forms the four-face clause of every tetrahedron whose faces are eligible. The previously reviewed generic minimal-cover algorithm enumerates every inclusion-minimal hitting set of those clauses. Its complement in the eligible set is precisely a maximal admissible distinct-edge set.

This works for arbitrary overlap between tetrahedron clauses and assumes no special shared-face formula. An ineligible triple cannot be added because it creates an outgoing fan. Adding any deleted eligible triple breaks a clause's coverage by minimality. Conversely, every maximal legal distinct-edge set gives an inclusion-minimal cover of the eligible tetrahedra.

After the repeated orientation is fixed, the distinct-edge quotient uses only its stabilizer \(S\) within the missing-graph automorphism group \(G\). If the distinct-edge orbit has size \(h\), the full template orbit has size

\[
\frac{|G|h}{|S|}.
\]

The stored representative convention is minimum signed orientation code, followed by minimum distinct-edge bit mask under that orientation's stabilizer. It need not minimize the full template mask under all of \(G\). The stored orbit sizes refer to the full group.

The complete producer counts are:

| Family | Maximal labeled template | Class | Legal extension | Fully maximal survivor | Convex merge | Remaining ray case |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Triangle | 4,440,064 | 31,608 | 14,112 | 17,496 | 612 | 16,884 |
| Star | 2,993,728 | 83,280 | 21,602 | 61,678 | 456 | 61,222 |
| Path | 2,036,272 | 169,846 | 46,812 | 123,034 | 1,964 | 121,070 |
| Path plus pair | 1,196,608 | 151,914 | 34,750 | 117,164 | 6,052 | 111,112 |
| Total | 10,666,672 | 436,648 | 117,276 | 319,372 | 9,084 | 310,288 |

Each compact class record is `[template_mask, full_orbit_size, extension_or_null]`. Template masks use the 77 nonconstant unordered triples on seven labels. The four class JSON files retain every representative, rather than only a sample. Together they occupy 15,901,187 bytes.

The primary legality argument is the exact fan criterion, generic cover construction, and missing-arc blocker criterion. The initial run additionally checks the first 64 representatives per family by the full literal multiset checker, including maximality and the recorded extension decision. Those 256 checks are explicitly corroboration; they are not presented as a complete independent literal audit. That full audit is still required before asserting a new family theorem.

## Existing bound and continuous boundary

If a missing arc \(a\to b\) can be added legally, the resulting template has exactly two missing pairs. The established [seven-label theorem for at most two missing pairs](seven-label-adjacent.md) applies, and the density increase is \(3w_a^2w_b\ge0\). Thus every recorded extension supplies a valid reduction once its class record is independently checked.

For a missing pair, the only new repeated-label obstruction to adding \(a\to b\) is a distinct triple \(abc\) together with an existing arc \(a\to c\). The producer records an extension exactly when none of these blockers is present. If all six missing-arc additions are blocked, the already maximal distinct-edge set defines a fully edge-maximal template.

The merge count checks the established exact convexity criterion separately on all three missing pairs. It does not reuse the old adjacent-family merge routine, whose pair list contains only two pairs.

The ray pilots reuse the generic seven-dimensional deficit routines with

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w).
\]

These derivative and copositivity routines depend on the actual edge mask, not on the shape or count of missing pairs. Subtracting a nonnegative direction until a coordinate vanishes reduces to the ordinary [complete six-label theorem](six-label-complete.md). Every possible minimizing label must still receive its exact quadratic remainder check. Legal extensions use the seven-label two-missing theorem; ray and merge boundaries use the six-label theorem. The two dependencies are distinct.

## Pilot and projected cost

The first [pilot](seven-label-three-missing-probe.json), generated by [its source](seven-label-three-missing-probe.py), sampled 128 evenly spaced nonmerge classes from each family. All 512 passed. Three accepted directions contain a coordinate equal to two; the rest are zero-one. The pilot also computed the complete merge counts in the main table.

The second [pilot](seven-label-three-missing-window-probe.json), generated by [its source](seven-label-three-missing-window-probe.py), checked two contiguous windows of 512 nonmerge classes per family. All 4,096 passed. Overlap between the two experiments leaves 4,596 distinct certified sample classes, not 4,608 distinct classes.

| Family | Contiguous ray sample | Ray CPU second | Projected full ray CPU second |
| --- | ---: | ---: | ---: |
| Triangle | 1,024 | 1.451450 | 23.93 |
| Star | 1,024 | 1.466173 | 87.66 |
| Path | 1,024 | 1.569122 | 185.52 |
| Path plus pair | 1,024 | 1.944508 | 210.99 |
| Total | 4,096 | 6.431253 | 508.11 |

The projections multiply the observed per-class ray cost by the full nonmerge count. They are estimates, not completed computations. Longer consecutive runs can reuse more matrices than separated windows, while an unsampled hard class could cost more. The complete direction pool has 2,059 nonzero binary or ternary representatives, with proportional all-two directions omitted. An exhausted pool would be recorded separately from a timeout and would trigger the reserved exact positive-weight search at denominator 3,600. Neither state arose in these pilots.

Classification used 3.436628 CPU seconds, the first pilot 2.195423, and the contiguous-window pilot 7.472447, for 13.104498 CPU seconds in total. Peak resident memory was 132,841,472 bytes, within the initial 20-second and 400 MB allocation. No native solver was used. No bulk certificate or full independent review has started.

## Reproduction and next action

The [classification campaign record](seven-label-three-missing-classify-campaign.json) confirms that all four orientation and template classifications completed. The four files `seven-label-three-missing-<family>-class.json` use family identifiers `triangle`, `star`, `path`, and `path_pair`. Their record digests, signed-orbit histograms, actual missing pairs, and canonical conventions are explicit.

From the repository root, the initial stages run as:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_three_missing.py --cpu-limit 15
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven-label-three-missing-probe.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven-label-three-missing-window-probe.py
```

These initial scripts write their named artifacts in this unit. A future authorized continuation should preserve these records, process natural family batches, retain every successful compact proof, distinguish genuinely exhausted pools from unexamined classes, and send any strict rational candidate to the full direct checker. The finite samples do not imply the complete three-missing-pair bound.
