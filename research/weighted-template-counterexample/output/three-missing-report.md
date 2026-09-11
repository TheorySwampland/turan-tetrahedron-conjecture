# Seven-label refinement and tail moment

## Status

The counterexample objective remains open on 2026-09-11, and the best verified limiting density remains \(5/9\). This continuation excludes every seven-label template with at most three missing pairs, proves the adjacent-pair bound whenever the positive tail has only one incidence type, and strengthens the arbitrary-support energy analysis with sharp moments and quantitative tournament stability.

The [entry](../ENTRY.md) and [statement](../input/statement.md) retain the strict objective. The [previous recursive report](recursive-report.md) remains a historical checkpoint. The new finite-template bounds apply to arbitrary nonnegative real weights; they are not finite denominator searches.

## Seven-label third missing pair

Every legal template on seven labels with at most three missing pairs has density at most \(5/9\). The [new theorem](../work/seven-label-three-missing.md) and its [independent review](../work/seven-label-three-missing-review.md) cover the four remaining three-edge missing graphs. Three disjoint missing pairs are already covered by the arbitrary-support matching theorem, and the earlier seven-label theorem covers at most two missing pairs.

| Missing graph, with isolated labels implicit | Maximal distinct-edge class | Legal addition reduction | Convex merge | Ray |
| --- | ---: | ---: | ---: | ---: |
| Triangle | 31,608 | 14,112 | 612 | 16,884 |
| Three-edge star | 83,280 | 21,602 | 456 | 61,222 |
| Four-vertex path | 169,846 | 46,812 | 1,964 | 121,070 |
| Two-edge path plus disjoint edge | 151,914 | 34,750 | 6,052 | 111,112 |
| Total | 436,648 | 117,276 | 9,084 | 310,288 |

The classification represents 10,666,672 labeled maximal distinct-edge templates. It reduces orientation symmetry before generating all minimal tetrahedron-deletion covers. An independently written enumeration recovers every staged mask and orbit size and checks every literal legality condition. Every missing arc is tested, so each reduction to the previous two-missing theorem has an explicit legal witness.

The 319,372 classes without a legal addition have complete continuous certificates, using the ordinary six-label theorem on the boundary. Their rays give 1,154,954 quadratic remainder occurrences; 2,683 directions use a coordinate equal to two. Every remainder was independently reconstructed and verified. All unresolved, unexamined, and unaudited sets are empty.

The independent arithmetic uses bounded caches. Its 487,990 cache hits and 666,964 exact check executions sum to the number of remainder occurrences; executions are not a globally unique matrix count. The 249,098 principal-system executions examine 31,635,446 faces without a negative witness. No numerical weight search was needed in this layer because every class received a continuous certificate.

Thus a counterexample with exactly seven positive labels now needs at least four missing pairs. This does not exclude all seven-label templates or settle the conjecture.

## Complete sole-type bound

For exactly two adjacent missing pairs \(ab,ac\), fix \(b\to c\). The [sole-type theorem](../work/adjacent-one-type.md) proves the density bound whenever every positive tail label has the same incidence pattern toward the three core labels. The number of labels inside that type is unrestricted.

The proof bounds the original assembled relaxation itself, for every formal second moment \(0\le Q\le h^2\), including moment pairs not realized by a finite tail. Replacing the tail by one empty label gives a legal four-label base of density numerator \(F_4\). The formal internal bonus is

\[
h^3-I(h,Q)-3\ell(h^2-Q),
\]

where \(\ell\) is the type's outgoing core mass. The proof maximizes this expression exactly over \(Q\), then bounds it by a rational quadratic for \(0\le\ell/h\le1/2\); the maximum bonus is zero for \(\ell/h\ge1/2\). Exact polynomial certificates handle the six previously open incidence patterns. The \(101\) pattern retains the full optimal repair, split into the required endpoint regions.

Independent analytic and implementation reviews pass all eight patterns. The checker reconstructs 72 Bernstein coefficients and checks 648 legal four-label fixtures, covering 22,680 four-label multisets and 3,240 comparisons with the frozen bound. The universal conclusion follows from the algebraic case proof, not from those fixtures.

Any counterexample with exactly two adjacent missing pairs therefore needs at least two distinct positive tail incidence types. The theorem does not require the new moment sharpening below and leaves the multiple-type problem open.

## Sharp moment and quantitative energy

For nonnegative finite weights with \(h=\sum_iw_i>0\), \(Q=\sum_iw_i^2>0\), and \(R=\sum_iw_i^3\), the [sharp third-moment theorem](../work/tail-moment-bound.md) identifies the minimum of \(R\). If

\[
\frac{h^2}{k+1}\le Q\le\frac{h^2}{k},
\]

the optimizer has \(k\) equal larger atoms and one smaller atom, with an explicit radical formula. The minimum is attained in every sufficiently large feasible finite dimension. Reciprocal endpoints give uniform positive support.

For every integer \(k\ge1\), a global rational consequence is

\[
R\ge\frac{(2k+1)hQ-h^3}{k(k+1)}.
\]

The strongest such bound uses \(k=\lfloor h^2/Q\rfloor\) and dominates the earlier moment bound. The proof uses compactness at each fixed dimension, the Lagrange equations, and an exact perturbation that rules out two copies of the smaller positive atom. It does not assume compactness over an unbounded union of support sizes.

For a complete weighted tournament with outgoing scores \(d_i\), the new quantitative bound is

\[
R+3\sum_iw_id_i^2
\ge\frac49h^3+\frac{3}{4h}\left(Q-\frac{h^2}{3}\right)^2.
\]

Equality occurs only for a balanced directed three-cycle after deleting zero weights. This supplies a positive penalty away from the equality second moment. Its proof sharpens the earlier weighted-tournament argument and covers the heavy-atom cases explicitly. Both statements have independent analytic and exact-arithmetic review.

The new moment and internal-energy bounds can replace the corresponding terms in every type and every partition while preserving the original core offset. In the existing exact fixtures, 380 of 863 partition bounds become strictly stronger. The earlier jointly realizable relaxation obstruction receives a further exact improvement. Neither this sharpening nor the sole-type result yet gives a universal adjacent-pair exclusion.

## Search across the type supports

The [first partition probe](../work/adjacent-partition-probe.md) visited all 84 supports with two or three positive types and all 70 with four types, using the original partition bound. Its 86 saved rational incumbents were all independently reproduced and have negative strongest upper-bound margins.

The [large-type probe](../work/adjacent-partition-large.md) visited the remaining 93 supports with five through eight types. It evaluates a proposal's partitions lazily: one partition upper value below the current fully evaluated incumbent is enough to reject it, while an accepted proposal must finish every partition. This preserves the minimum-over-partitions objective. A CPU interruption discards an unfinished proposal.

That run attempted 41,944 proposals, including one CPU-interrupted proposal, and completed 2,942,993 partition evaluations. It accepted 13,246 fully evaluated improvements and retained one exact winner at each type count. All four have negative margins. Each has \(Q_\sigma=h_\sigma^2\), so each type is one atom and its flow directions are forced. Their explicit realizations on eight through eleven labels pass all 2,541 four-label multisets, with actual densities equal to the partition upper bounds.

Across the two campaigns, every one of the 247 positive incidence supports of size at least two has been visited. Only selected continuous points were searched; this is not a coverage theorem for weights or moments. The 90 retained exact points are below threshold. The best upper values approach a boundary with small core or type masses, and no strict counterexample emerged.

## Resource and frontier

The seven-label classification and pilots used 13.104498 CPU seconds. Two certificate runs covering all four families used 393.522004 CPU seconds including their I/O, within the 600-second allocation. Their peak resident memory was about 223 MB. The full independent classification and certificate audit used 285.655783 CPU seconds and about 193 MB, within its 350-second allocation. All families completed without a certificate cutoff; the reserved candidate-search branch was unused.

The sole-type primary and independent exact checks each used less than 0.2 CPU seconds. The new moment primary used 0.585425 CPU seconds and about 27 MB; the independent algebraic check used 0.041713 seconds and about 22 MB. The two-through-four-type proposal campaigns and their audits remained below 35 CPU seconds. The five-through-eight-type producer used 22.123716 CPU seconds and about 38 MB. Its realization and independent checks bring the recorded total to 24.055636 CPU seconds, within 45. Those timers exclude the final JSON serialization and write. No new native solver or dependency was needed.

The remaining frontier includes seven-label missing graphs with at least four edges, larger finite templates, and sink-substitution bases with at least seven labels. Within the arbitrary-support two-adjacent-pair class, only tails using at least two positive incidence types remain possible. The sharpened partition relaxation has no universal certificate yet despite the unsuccessful probes.

The next analytic priority is the strengthened partition bound on exactly two positive tail types, the smallest remaining adjacent-pair case. Its finitely many moment and energy branches may admit exact polynomial certificates. Alternatively, a strict rational aggregate point above threshold would expose a remaining relaxation gap and should be tested for realization by actual weighted labels before enlarging the numerical search. On the finite-template route, seven-label missing graphs with four edges are the next unexcluded layer; their classification size and certificate feasibility should be measured before allocating a bulk run.

The earlier primitive-denominator lower bound of twelve retains its recorded finite-bound premises, and the twenty-four eleven-label residual profiles remain unresolved. These restrictions and failed searches do not establish a counterexample or settle the unrestricted conjecture.
