# Independent seven-label three-missing-pair review

## Result

**Theorem.** Every admissible seven-label template with at most three missing pairs has density at most \(5/9\), for arbitrary nonnegative real weights of total one.

The full independent audit passes. It regenerates all 436,648 maximal distinct-edge classes in the four nonmatching three-missing-pair families, checks every extension and survivor, and verifies all 1,154,954 quadratic remainder occurrences. The three-edge matching is covered by the existing arbitrary-support theorem; the earlier seven-label result covers at most two missing pairs.

A counterexample with exactly seven positive-weight labels therefore needs at least four missing pairs. This is a restricted template exclusion; the unrestricted counterexample objective remains open.

The [review program](seven-label-three-missing-review.py) and [review record](seven-label-three-missing-review.json) preserve the complete classification checks and each completed certificate family. They import the frozen [seven-label adjacent review helper](seven-label-adjacent-review.py) for the independent generic deletion, integer determinant, Schur-complement, and direct cubic routines. They import no producer implementation. The helper source hash is recorded and checked on subsequent runs.

No finite denominator grid or numerical tolerance enters the bound.

## Exhaustive graph and orientation

There are exactly five simple three-edge graphs after isolated labels are ignored: a triangle, a three-leaf star, a four-vertex path, a three-vertex path plus an edge, and a three-edge matching. This follows by separating the cyclic case, the two connected trees, and the disconnected component partitions. The matching case already satisfies the [arbitrary-support matching theorem](matching-theorem.md).

The remaining four missing graphs on seven labels are:

| Family | Missing pair | Automorphism order | Orientation class |
| --- | --- | ---: | ---: |
| Triangle | \(01,02,12\) | 144 | 2,208 |
| Star | \(01,02,03\) | 36 | 7,360 |
| Path | \(01,12,23\) | 12 | 21,888 |
| Path plus pair | \(01,02,34\) | 8 | 33,792 |

Each family has 18 nonmissing pairs and \(2^{18}=262,144\) labeled orientations. The review derives its missing-graph automorphism group by testing all seven-label permutations. Its action on orientation bits includes a sign reversal whenever the image of an increasing pair has decreasing endpoint order. This is a bit permutation followed by an xor mask.

For every group element, an independent Burnside calculation follows the cycles of its pair permutation. A cycle with odd accumulated reversal has no fixed orientation. Otherwise each pair cycle has two choices. Averaging these fixed counts gives exactly the orientation counts in the table.

The entire orientation space is independently partitioned into these group orbits. Every new orbit is disjoint from those already visited, its selected code is its minimum, and its orbit and stabilizer orders satisfy orbit-stabilizer. The orbit sizes sum to \(2^{18}\) in every family. Three six-bit lookup blocks implement each signed permutation; their entries are derived directly from its pair action.

After selecting a complete orientation \(A\), the review quotients distinct-edge sets only by \(S=\operatorname{Stab}_G(A)\). If the distinct-edge orbit has size \(h\), the full template orbit has size \(|G|h/|S|\). This follows because the stabilizer of the full template is the stabilizer of its distinct-edge set inside \(S\).

The representative convention is minimum signed orientation code, followed by minimum distinct-edge mask under that orientation's stabilizer. These representatives need not minimize the full 77-position template mask under all of \(G\); the stored orbit sizes nevertheless refer to the full group.

## Full literal classification

The independent helper constructs the 77 nonconstant unordered triple positions and all 161 literal four-label-multiset conditions. The review derives each distinct triple's eligibility from those literal conditions, separately from the producer's outgoing-fan test.

For an eligible tetrahedron, generic deletion branches on all four faces and retains inclusion-maximal admissible leaves. Every tetrahedron-free target omits a face of each encountered tetrahedron, so some branch preserves that target. Removing leaves contained in larger admissible leaves preserves every maximal target. Thus the deletion recursion generates every maximal eligible distinct-edge set, independently of the producer's incremental minimal-cover construction.

Each generated set is checked to contain no complete tetrahedron. Adding each omitted eligible triple must complete a tetrahedron. An ineligible triple already violates one of its literal eligibility conditions. Every retained full template is then checked against all 161 literal conditions; this is a complete representative audit, not a sample.

All six directed additions on the three missing pairs are tested for every representative. Since the current full template has just passed the literal checker, only clauses containing the new repeated edge can change their truth value. The review constructs those six clauses directly for each proposed arc and tests all of them. This is an exact incremental literal check, independent of the producer's outgoing-neighbor blocker representation. Both repeated edges on the proposed missing pair are also required to be absent.

Every full template mask, orbit size, and extension witness agrees exactly with the corresponding primary class record. Null witnesses are checked to have no legal missing-arc addition. All orientation histograms, conflict histograms, family counts, and complete record digests agree.

| Family | Maximal labeled template | Class | Legal extension | Fully maximal survivor |
| --- | ---: | ---: | ---: | ---: |
| Triangle | 4,440,064 | 31,608 | 14,112 | 17,496 |
| Star | 2,993,728 | 83,280 | 21,602 | 61,678 |
| Path | 2,036,272 | 169,846 | 46,812 | 123,034 |
| Path plus pair | 1,196,608 | 151,914 | 34,750 | 117,164 |
| Total | 10,666,672 | 436,648 | 117,276 | 319,372 |

Each labeled count uses the fixed missing-pair set displayed above.

Every admissible nonmaximal distinct-edge template is contained in a maximal one with the same arcs, and adding distinct edges cannot decrease density at nonnegative weights. Consequently complete bounds on these classes cover every admissible distinct-edge subset in the fixed family.

## Extension and continuous boundary

A legal repeated-edge addition reduces the missing-pair count from three to two and increases density by \(3w_i^2w_j\ge0\). The [seven-label theorem for at most two missing pairs](seven-label-adjacent.md) therefore bounds all 117,276 extension classes once their witnesses have passed the literal audit above.

Merge and ray certificates instead use the [complete six-label theorem](six-label-complete.md) on their boundary. A merge transfers weight along a segment where the cubic coefficient is zero and every other label's contribution to the quadratic coefficient is nonnegative. The review checks these coefficients through exact evaluations of the actual density polynomial. Convexity gives an endpoint with at least the original density and at most six positive weights.

For a nonzero nonnegative integer direction \(v\), set

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad r=\min_{i:v_i>0}\frac{w_i}{v_i},
\qquad x=w-rv.
\]

Then \(x\ge0\) and \(x_k=0\) for some minimizing label \(k\). The six-label theorem gives \(D_E(x)\ge0\). The remaining difference is

\[
D_E(x+rv)-D_E(x)=\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k})\ge0.
\]

The new review expands the cubic once in eight formal variables \((r,x_0,\ldots,x_6)\), retaining every term containing \(r\). Setting \(x_k=0\) then selects the corresponding seven-dimensional principal submatrix. This is exact monomial expansion, independent of the producer's derivative construction. At regular intervals, every selected submatrix is also compared with the earlier independent expansion that sets \(x_k=0\) before expanding, followed by direct integer evaluations of the cubic identity.

Every positive coordinate of each stored direction receives its own remainder check. No minimizing-label case may be omitted. The actual compact masks and directions are used to reconstruct the polynomials; no serialized matrix supplied by the producer is trusted.

All continuous certificates pass:

| Family | Extension | Merge | Ray | Remainder occurrence | Direction with maximum coordinate two |
| --- | ---: | ---: | ---: | ---: | ---: |
| Triangle | 14,112 | 612 | 16,884 | 59,605 | 81 |
| Star | 21,602 | 456 | 61,222 | 234,781 | 304 |
| Path | 46,812 | 1,964 | 121,070 | 447,173 | 1,110 |
| Path plus pair | 34,750 | 6,052 | 111,112 | 413,395 | 1,188 |
| Total | 117,276 | 9,084 | 310,288 | 1,154,954 | 2,683 |

The other 307,605 ray directions are zero-one vectors. There are 239 exact comparisons between the two independent expansion arrangements and 717 direct integer evaluations of the cubic identity.

## Exact arithmetic and bounded cache

The independent arithmetic implementation was introduced and reviewed in [the adjacent-pair audit](seven-label-adjacent-review.md). It first tries entrywise nonnegativity, then exact positive semidefiniteness, then positive semidefiniteness after positive off-diagonal entries are replaced by zero. The last case proves that the original matrix is the sum of a positive-semidefinite matrix and an entrywise nonnegative matrix.

Positive semidefiniteness is tested by integer Schur complements with explicit negative-pivot rejection and zero-row requirements at zero pivots. Positive common gcd factors may be removed. This differs from the producer's earlier rational positive-semidefinite tests.

Remaining matrices receive the complete principal-system copositivity criterion. On every nonsingular principal face \(A\), Cramer's rule checks whether \(Ay=-\mathbf1\) has a strictly positive solution. Such a solution gives a negative quadratic value. Conversely, a negative simplex minimum of smallest support has a nonsingular principal matrix: a kernel vector would have coordinate sum zero and permit moving to a smaller support without changing the objective. Thus the criterion is complete even when some principal faces are singular.

The review's determinant uses integer Gaussian elimination with gcd row multipliers and an exactly tracked determinant scale, rather than the producer's Bareiss routine. Deterministic `Fraction` determinant comparisons and positive/negative matrix fixtures are repeated at certificate-phase startup.

The first two certificate families used an 18,000-matrix copositivity cache; the two larger families use at most 40,000 matrices. The determinant cache holds at most 40,000 entries. Both are cleared between families, and each segment records its actual cache limit. Every remainder occurrence is regenerated and either independently checked or matched exactly to a retained successful cache entry. There is no unbounded matrix dictionary and no claimed global distinct-matrix count. Execution counts may include a matrix checked again after cache eviction; they are labeled as executions, while occurrence counts account for every remainder.

The complete audit has 487,990 matrix-cache hits and 666,964 exact copositivity-check executions:

| Independent certificate | Remainder occurrence | Exact-check execution |
| --- | ---: | ---: |
| Entrywise nonnegative | 14,542 | 4,487 |
| Positive semidefinite | 1,985 | 458 |
| Positive semidefinite plus nonnegative | 517,648 | 412,921 |
| Complete principal-system test | 620,779 | 249,098 |
| Total | 1,154,954 | 666,964 |

The principal-system executions account for all \(127\times249,098=31,635,446\) nonempty principal faces: 6,415,420 singular and 25,220,026 nonsingular. No negative witness occurs. These execution counts include any repeat caused by eviction and do not claim that all counted matrices or faces are distinct.

## Coverage and reproduction

The review record separates the complete classification from each family's continuous audit. Within each family, extensions and survivors are disjoint and exhaustive; proof keys, genuinely unresolved masks, and unexamined masks partition the survivor set. Every one of the four families has empty unresolved, unexamined, and unaudited lists. All 319,372 survivor proofs have passed.

All primary class and bound hashes are checked when consumed. Each bound's producer source hash and recorded dependency hashes are also verified. The final whole-layer reconciliation passes after all four audits: it rechecks all eight primary data hashes, the producer source and dependency hashes, the independent helper hash, and the complete coverage totals. It records the final review source hash as well.

From the repository root, a fresh complete replay is:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/seven-label-three-missing-review.py --phase all --cpu-limit 350 --total-cpu-limit 350 --output <fresh-review-json>
```

The program also supports `classification`, `certificate`, and `reconcile` phases and `--family <family> [...]`. Its JSON records the CPU cost and peak memory of each actual run. Completed family data are retained across runs, and later phases recheck the frozen helper hash. The total CPU limit includes the initial 0.017121-second Burnside probe.

Fresh default replays use the 40,000-matrix cache for all families. The first two historical segments retain their recorded 18,000 limits. Cache-dependent execution counts and timings can therefore differ on a fresh replay; the complete classification, proof coverage, and remainder-occurrence counts are unchanged.

The actual recorded resource use is:

| Run | CPU second | Peak resident byte |
| --- | ---: | ---: |
| Full classification and in-file Burnside check | 13.472210 | 136,757,248 |
| Triangle certificate phase | 14.380199 | 95,649,792 |
| Star certificate phase | 61.031960 | 124,780,544 |
| Path certificate phase | 99.584753 | 192,774,144 |
| Path-plus-pair certificate and final reconciliation | 97.169540 | 189,497,344 |

Adding the initial 0.017121-second analytic Burnside probe gives 285.655783 CPU seconds. Peak resident memory was 192,774,144 bytes. These main-process timers include certificate fixtures and reconciliation; interpreter startup and small final report writes lie outside them. No additional mathematical pilot or failed audit run occurred. One review process ran at a time, within the authorized 350 CPU seconds and 400 MB. Earlier sources and records remain unchanged.
