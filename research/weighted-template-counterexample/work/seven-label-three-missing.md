# Seven-label exclusion with three missing pairs

## Status

**Theorem.** Every admissible seven-label template with at most three missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one. The complete classification and all continuous certificates have passed [independent review](seven-label-three-missing-review.md). The new four-family result combines with the earlier two-missing-pair theorem and the arbitrary-support matching theorem to cover the entire stated scope.

The four nonmatching three-missing-pair families contain 436,648 maximal distinct-edge classes. Explicit legal additions reduce 117,276 to the established [seven-label bound with at most two missing pairs](seven-label-adjacent.md). The remaining classes have 9,084 convex merges and 310,288 ray certificates, using the ordinary [six-label theorem](six-label-complete.md) on the boundary. All producer and reviewer residual lists are empty. A counterexample with exactly seven positive-weight labels therefore needs at least four missing pairs. The unrestricted counterexample objective remains open.

The [initial feasibility record](seven-label-three-missing-feasibility.md) is a preserved historical checkpoint. It reports the complete producer counts and the small pilots before the bulk campaign was authorized. Sample success there was not a whole-family theorem.

## Complete finite classification

There are exactly five simple three-edge missing graphs: a triangle, a three-leaf star, a four-vertex path, a three-vertex path plus a disjoint edge, and a three-edge matching, with isolated labels added. The cyclic case is the triangle. Connected acyclic cases are the two trees on four vertices. The disconnected edge-component partitions give the last two cases. The matching graph is already covered at arbitrary support by the [matching theorem](matching-theorem.md).

The remaining four families are classified as follows:

| Family | Missing pair set | Automorphism order | Orientation class | Maximal labeled template | Class | Legal extension | Fully maximal survivor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Triangle | \(01,02,12\) | 144 | 2,208 | 4,440,064 | 31,608 | 14,112 | 17,496 |
| Star | \(01,02,03\) | 36 | 7,360 | 2,993,728 | 83,280 | 21,602 | 61,678 |
| Path | \(01,12,23\) | 12 | 21,888 | 2,036,272 | 169,846 | 46,812 | 123,034 |
| Path plus pair | \(01,02,34\) | 8 | 33,792 | 1,196,608 | 151,914 | 34,750 | 117,164 |
| Total | | | 65,248 | 10,666,672 | 436,648 | 117,276 | 319,372 |

Each family has 18 nonmissing pairs and \(2^{18}=262,144\) labeled orientations. The producer computes the fixed missing graph's automorphism group directly from label permutations. Its action on the orientation bits includes a reversal whenever the permuted sorted endpoints exchange order. The whole orientation space is partitioned into these signed-action orbits; no selected orientation list is assumed.

After choosing the minimum orientation code in each orbit, the producer forms the eligible distinct triples by excluding outgoing fans. It constructs every eligible tetrahedron's four-face clause and enumerates all inclusion-minimal hitting sets by the previously reviewed generic cover algorithm. The complement of each cover is a maximal legal distinct-edge set. This argument allows arbitrary overlap between clauses and uses no weight-dependent repair selection.

The distinct-edge quotient then uses only the chosen orientation's stabilizer \(S\) in the missing-graph automorphism group \(G\). If its distinct-edge orbit has size \(h\), the full template orbit size is \(|G|h/|S|\). The stored convention is minimum signed orientation code followed by minimum distinct-edge bit mask under \(S\); it need not be the minimum full template mask under all of \(G\).

Every admissible template is contained in a maximal distinct-edge template with the same arcs, and this extension cannot decrease density at nonnegative weights. Thus the finite maximal classification covers nonmaximal distinct-edge sets as well.

The independent classification has regenerated every staged mask and orbit size through literal eligibility and generic tetrahedron deletion. It checks all 161 four-label-multiset clauses on every representative, maximality of the distinct-edge sets, and every one of the six possible missing-arc additions. All record digests, orbit histograms, conflict histograms, and extension decisions agree. This complete review supersedes the producer's limited literal corroboration samples; the initial samples are not the basis of the final classification claim.

## Legal extension and boundary

For a missing arc \(a\to b\), adding the repeated edge \(aab\) can create a new obstruction only if a distinct triple \(abc\) and an existing arc \(a\to c\) complete an outgoing fan. The opposite arc is absent on a missing pair, and conditions on four distinct labels are unchanged. The producer stores an explicit extension when none of these blockers is present; the independent review verifies its literal legality.

The new template then has exactly two missing pairs. Its density is bounded by the established seven-label theorem, and the change at the same weights is

\[
F_{E\cup\{aab\}}(w)-F_E(w)=3w_a^2w_b\ge0.
\]

This proves the reduction for all 117,276 extension classes. The extension witnesses remain in the complete class record. Every survivor blocks all missing arcs; its distinct-edge set is already maximal, and opposite arcs are forbidden, so it is fully edge-maximal.

A convex merge transfers weight between a missing pair along a segment on which the cubic density has nonnegative quadratic coefficient and zero cubic coefficient. The exact criterion is checked separately on all three missing pairs. An endpoint has at least the original density and at most six positive labels. This gives 9,084 merge cases.

Ray subtraction uses a nonzero nonnegative integer vector \(v\). Put

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),\qquad
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\), and some minimizing coordinate \(x_k\) is zero. The complete six-label theorem and homogeneity give \(D_E(x)\ge0\). For every possible minimizing label, the exact cubic identity is

\[
D_E(x+rv)-D_E(x)=\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

with

\[
M_{v,k}=
\begin{pmatrix}
2D_E(v)&(\nabla D_E(v))_{i\ne k}^{\mathsf T}\\
(\nabla D_E(v))_{i\ne k}&(\nabla^2D_E(v))_{i,j\ne k}
\end{pmatrix}.
\]

Copositivity of every required matrix completes the bound. The producer's derivative and remainder routines use the actual seven-label edge mask; they impose no adjacent-pair assumption. Legal extensions use the seven-label two-missing theorem, whereas both continuous boundary operations use the ordinary six-label theorem.

## Exact arithmetic and compact record

The producer applies the previously reviewed entrywise-nonnegative, exact positive-semidefinite, and complete principal-system copositivity tests. It also uses the necessary Hessian diagonal screen from the seven-label adjacent campaign to avoid constructing directions that cannot work. Every accepted direction still receives all required matrix checks.

For the complete principal-system criterion, a nonsingular principal matrix \(A\) cannot have a strictly positive solution of \(Ay=-\mathbf1\). Such a vector would have negative quadratic value. Conversely, a negative simplex minimum of smallest support gives such a nonsingular principal face: if that face were singular, a kernel vector of coordinate sum zero would preserve the negative value while moving to a smaller support. The criterion therefore covers singular cases without a genericity assumption.

The independent arithmetic reconstructs each remainder by direct cubic expansion and uses the separately written gcd-elimination determinant and exact Schur-complement tests from the [seven-label adjacent review](seven-label-adjacent-review.md). It does not trust a producer-supplied matrix. Matrix caches are bounded and cleared between families; a cache miss causes a full exact check, even if the same matrix was checked before eviction. Arithmetic execution counts therefore need not be counts of globally distinct matrices.

The [producer](seven_label_three_missing.py) writes four class and four bound files. Each class record is `[template_mask, full_orbit_size, extension_or_null]`, with `['extend', a, b]` as an extension witness. Bound files map survivor masks to `['merge', a, b]` or `['ray', v0, ..., v6]`. Template masks use the 77 nonconstant members of `combinations_with_replacement(range(7), 3)`.

The bound proof keys, genuinely exhausted masks, and unexamined masks are required to partition exactly the survivor class set. Every accepted proof is retained in a completed family checkpoint. The class hash, producer source hash, and arithmetic dependency hashes are recorded. The producer source is frozen after the first checkpoint; later reporting cannot silently change its provenance. No quadratic matrix tables or duplicated edge lists are serialized.

## Campaign record

The four complete class records and both initial pilot records remain unchanged. The [first certificate batch](seven-label-three-missing-certify-first.json) handles triangle and star; its completion was reported before the [second batch](seven-label-three-missing-certify-second.json) began the two path families. Each family has its own compact bound checkpoint.

The producer allocation is 600 CPU seconds beyond the initial feasibility work, with 30 seconds reserved only for exact positive-weight searches on genuinely exhausted direction pools. Family caps are 80, 140, 220, and 220 seconds, subordinate to the combined allocation. A timeout is recorded as unexamined, rather than as an exhausted pool. Any strict rational candidate is passed immediately to the full direct checker and stops the campaign.

The direction pool consists of 2,059 primitive binary or ternary choices, including unequal subtraction rates. Failure of this selected pool would not be an upper bound or a proof that no other direction works. The initial pilots used 13.104498 CPU seconds and are preserved separately from the bulk campaign. No native solver is used.

Every producer family completed within its cap:

| Family | Merge | Ray | Quadratic remainder | Direction containing two | Producer CPU second |
| --- | ---: | ---: | ---: | ---: | ---: |
| Triangle | 612 | 16,884 | 59,605 | 81 | 16.705369 |
| Star | 456 | 61,222 | 234,781 | 304 | 79.405846 |
| Path | 1,964 | 121,070 | 447,173 | 1,110 | 145.663192 |
| Path plus pair | 6,052 | 111,112 | 413,395 | 1,188 | 150.947861 |
| Total | 9,084 | 310,288 | 1,154,954 | 2,683 | 392.722268 |

The other 307,605 ray directions are zero-one. The two recorded bulk commands used 393.522004 CPU seconds including checkpoint and report handling, below the combined 600-second allocation. Peak resident memory was 223,100,928 bytes, below 400 MB. No family was terminated, no ray pool was exhausted, no unexamined class remains, and no candidate-search reserve was used. There are no failed or capped producer attempts hidden from these totals.

The eight complete class and bound files together occupy 31,163,189 bytes. All 1,154,954 deterministic matrix expansions are omitted from those compact records and must be reconstructed by the verifier.

The independent allocation was 350 CPU seconds and 400 MB. It includes the full classification, all arithmetic segments, the initial signed-action check, and reconciliation. Completed family segments retain their actual cache limits and timings. Triangle and star used an 18,000-entry matrix cache; the larger families used a 40,000-entry cache. The determinant cache remained bounded at 40,000 entries, and caches were cleared between families.

## Independent review

The [new reviewer](seven-label-three-missing-review.py) has checked every classified mask, orbit, extension, survivor proof, and required quadratic remainder. The final reconciliation confirms the exact disjoint extension/survivor/proof partition, empty unresolved, unexamined, and unaudited sets, and all producer source, class, bound, and dependency hashes. It also records 239 comparisons of shared cubic expansions and 717 direct integer evaluations of the cubic identity.

All 1,154,954 remainder occurrences are accounted for by 487,990 cache hits and 666,964 exact check executions. A matrix that is evicted and later reappears is checked again. These execution counts are not claims of global matrix uniqueness, and no unbounded collection of expanded matrices is retained.

| Independent arithmetic method | Exact check execution |
| --- | ---: |
| Entrywise nonnegative | 4,487 |
| Positive semidefinite | 458 |
| Positive semidefinite plus nonnegative | 412,921 |
| Complete principal-system test | 249,098 |
| Total | 666,964 |

The principal-system executions check all \(127\cdot249,098=31,635,446\) nonempty principal faces: 6,415,420 singular and 25,220,026 nonsingular, with no negative witness. Matrices covered by a sufficient decomposition require no principal-face enumeration. Every one of the 307,605 binary directions and 2,683 directions with a coordinate equal to two passed all of its minimizing-label cases.

The recorded complete review used 285.655783 CPU seconds, including the initial 0.017121-second signed-action check, and peaked at 192,774,144 resident bytes. It stayed within both allocations. There was no terminated arithmetic family or missing proof. The [review note](seven-label-three-missing-review.md) gives the full method, per-family accounting, recorded result, and independent reproduction command.

## Reproduction

The producer accepts selected families so natural batches can be reproduced without repeating completed families. From the repository root, the first recorded certificate command is:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_three_missing.py --phase certify --family triangle star --cpu-limit 600 --search-reserve 30 --run-id first
```

It used 96.305165 CPU seconds, leaving 503.694835 seconds and the full candidate reserve for the second command:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven_label_three_missing.py --phase certify --family path path_pair --cpu-limit 503.694835 --search-reserve 30 --run-id second
```

These commands write the named family checkpoints in this unit. The initial feasibility note gives the classification and pilot commands. Reproduction should preserve the checked artifacts before writing to their fixed paths.
