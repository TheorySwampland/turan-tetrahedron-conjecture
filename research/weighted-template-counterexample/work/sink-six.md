# Six-label sink-substitution bound

## Claim

For every legal weighted template on at most six labels and every designated set of sinks \(I\),

\[
F(E,w)+\frac59\sum_{i\in I}w_i^3\le\frac59,
\qquad w_i\ge0,\quad\sum_iw_i=1.
\]

A designated sink has no repeated edge whose repeated label is that sink. Incoming repeated edges and missing pairs are permitted. The empty designated set is covered by the [ordinary six-label theorem](six-label-complete.md). The proof below addresses every nonempty designated set. The [earlier marked theorem](sink-template.md) supplies the boundary on at most five labels and proves the substitution lemma.

The complete producer covers all 90,078 marked isomorphism classes on six labels, using 4,893 convex transfers and 85,185 rays. Every class has a certificate; none is unresolved or unexamined. The [independent review](sink-six-review.md) records the separate classification and polynomial replay. This theorem is a restricted exclusion, not a counterexample or a bound for all larger bases.

## Classification

Relabel the designated set as \(I=\{0,\ldots,k-1\}\), with \(1\le k\le6\). A marked-marked pair is missing. A pair with one marked endpoint permits only the arc into that endpoint or no arc. Each unmarked pair permits either orientation or no arc. Thus the number of labeled partial orientations is

\[
2^{k(6-k)}3^{\binom{6-k}{2}}.
\]

The [producer](sink-six.py) reduces symmetry before generating distinct-edge sets. First it quotients the orientation on the unmarked labels by \(S_{6-k}\). For each representative, it quotients the arcs into marked labels by \(S_k\) times the stabilizer of the unmarked orientation. The stabilizer of the resulting whole orientation then acts on its distinct-edge sets. Finally, each recorded full template is put into the minimum-mask convention under \(S_k\times S_{6-k}\). Orbit sizes from the two stages multiply, and their sum recovers the full labeled counts.

An unmarked vertex with no outgoing arc cannot occur in a maximal template in this permitted alphabet. Every marked vertex is a missing neighbor of that vertex, and adding its first outgoing arc to such a neighbor creates neither an opposite arc nor a two-outgoing-edge fan. The producer prunes precisely this class of orientations before generating distinct edges. Marked zero-outdegree vertices are retained, as required.

For every retained orientation, a distinct triple is eligible exactly when no vertex has two outgoing arcs to its other labels. A four-set all of whose faces are eligible gives a deletion clause. The incremental minimal-hitting-set enumeration returns every inclusion-minimal deletion set, hence every maximal legal distinct-edge set. A permitted missing arc is blocked exactly when one retained distinct triple completes its potential outgoing fan. Applying this test to every missing arc sourced outside \(I\) retains exactly the maximal templates in the permitted alphabet.

Any legal marked template extends to such a maximal one. At fixed nonnegative weights, adding a permitted edge cannot decrease the augmented objective. Therefore it suffices to bound these maximal classes.

| Designated sink count | Labeled orientation | Maximal labeled template | Marked class | Convex transfer | Ray |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1,889,568 | 6,295,963 | 53,330 | 3,350 | 49,980 |
| 2 | 186,624 | 1,301,831 | 27,767 | 1,320 | 26,447 |
| 3 | 13,824 | 258,534 | 7,628 | 207 | 7,421 |
| 4 | 768 | 50,612 | 1,225 | 16 | 1,209 |
| 5 | 32 | 9,890 | 119 | 0 | 119 |
| 6 | 1 | 1,896 | 9 | 0 | 9 |
| Total | 2,090,817 | 7,918,726 | 90,078 | 4,893 | 85,185 |

The compact [classification](sink-six-class.json) stores the exact mask and full marked-group orbit size of every representative. The producer checks each representative against every four-label multiset. Its candidate counters distinguish representatives actually generated from their orbit-weighted labeled counts; orientations pruned before distinct-edge generation are not included in those candidate counts.

The independent enumeration reverses the order. It first quotients every legal distinct-edge set under \(S_6\), then the designated sets under its automorphism group, and finally enumerates maximal compatible repeated-edge sets through a compatibility graph. It found 477,965 legal labeled distinct-edge sets, 964 unmarked classes, 48,278 colored distinct-edge classes, and 6,086,195 maximal compatible arc candidates before the final maximality test. Every one of the producer's 90,078 canonical masks and every individual orbit size agrees with this independent result.

## Continuous certificate

Homogenize the target inequality as

\[
D(w)=5\left(\sum_iw_i\right)^3-9F(E,w)-5\sum_{i\in I}w_i^3\ge0.
\]

Here \(F\) denotes its degree-three homogeneous polynomial before normalization: coefficient three for a repeated edge and six for a distinct edge. The [certificate producer](sink-six-bound.py) stores only a transfer pair or a ray direction for each class in the compact [bound record](sink-six-bound.json). Review reconstructs the polynomial and all quadratic matrices from the edge set.

A convex transfer certificate chooses \(i,j\) such that the second derivative of \(D\) along \(e_i-e_j\) is nonpositive throughout the nonnegative orthant. This derivative is linear, so checking its coefficients suffices. On the fixed-sum transfer interval, \(D\) is concave and its minimum is at an endpoint. That endpoint has at least one fewer positive coordinate and is bounded by the five-label boundary theorem.

For a nonzero direction \(v\ge0\), write \(w=r+tv\), where

\[
t=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad r\ge0,
\]

and at least one \(r_k=0\) with \(v_k>0\). The exact cubic identity is

\[
D(r+tv)=D(r)+\frac t2
\begin{pmatrix}t&r_{-k}^{\mathsf T}\end{pmatrix}
\begin{pmatrix}
2D(v)&\nabla D(v)_{-k}^{\mathsf T}\\
\nabla D(v)_{-k}&\nabla^2D(v)_{-k,-k}
\end{pmatrix}
\begin{pmatrix}t\\r_{-k}\end{pmatrix}.
\]

The certificate checks copositivity of this matrix for every possible pivot \(k\) in the support of \(v\). The boundary term is nonnegative by the earlier theorem. Zero coordinates and vanishing marked weights are therefore covered, including the case in which the remaining boundary has no designated sink: that boundary is an ordinary template on at most five labels.

The 85,185 rays give 474,096 quadratic remainder occurrences. All but 13 directions have only zero-one coordinates; those 13 also use the coordinate two. The producer uses exact integers and rational arithmetic. Entrywise nonnegative matrices and positive-semidefinite sufficient decompositions are handled first. Remaining matrices are checked through the previously reviewed exact principal-face criterion, with bounded determinant and matrix caches. Its preliminary diagonal screen includes the sink term:

\[
D_{ii}(v)=30\sum_jv_j-54\sum_{j:i\to j}v_j-30\mathbf1_{i\in I}v_i.
\]

Each diagonal must be nonnegative whenever coordinate \(i\) occurs in a required remainder. Omitting the final term would miss some negative augmented diagonals. This screen only rejects trial directions; the complete emitted certificates are checked independently without relying on it.

## Consequence

The [substitution lemma](sink-template.md) gives density \(F+\sum_{i\in I}d_iw_i^3\) when each designated sink is filled with a legal construction of internal density \(d_i\). The new bound therefore excludes every finite hierarchy whose bases have at most six labels, whose internal filling occurs only at designated sinks, and whose terminal constructions have density at most \(5/9\). Base templates and weights may vary between nodes, and the final support size is unbounded.

The same inequality gives the ordinary quantitative deficit

\[
F(E,w)\le\frac59\left(1-\sum_{i\in I}w_i^3\right).
\]

For repeated self-substitution with \(s=\sum_{i\in I}w_i^3<1\), it bounds the limiting density \(F/(1-s)\) by \(5/9\). If \(s=1\), all mass lies in one marked label and \(F=0\); the quotient is undefined and gives no amplification. These are restrictions on the specified construction mechanism, not a proof of the unrestricted Turán conjecture.

## Reproduction and resource

Run from the repository root:

```sh
uv run --no-project research/weighted-template-counterexample/work/sink-six.py --phase calibrate --cpu-limit 10
uv run --no-project research/weighted-template-counterexample/work/sink-six.py --phase classify --cpu-limit 90
uv run --no-project research/weighted-template-counterexample/work/sink-six-bound.py --cpu-limit 85
```

The independent review note records its replay command. The classification and certificate files hash their producer sources and direct mathematical dependencies. The classification source was frozen before the separate accelerated certificate driver was created. The two compact records occupy 9,058,676 bytes. No matrix expansion is stored in them.

Calibration exactly reproduced all 15 previously classified marked families on at most five labels, in 0.050023 CPU seconds. The six-label classification used 31.696051 CPU seconds and 73,711,616 bytes of peak resident memory. The certificate phase, including 234 comparisons of the direct derivative formulas with the original symbolic derivative implementation, used 66.003540 CPU seconds and 195,297,280 bytes. Their total is below the initial 120-CPU-second, 400 MB producer allocation. No native SAT solver or heuristic weight search was needed, because every class obtained a continuous certificate.

The independent classification used 22.602822 CPU seconds. Its first certificate replay reached a 95-second hard cap after passing every one-sink class. An optimized literal expansion then passed the one- and two-sink families and saved their complete checkpoints before reaching a separately allocated 60-second cap. A final resume checked only the remaining families in 4.222415 CPU seconds, within a further 15-second allocation. The union of these two successful segments covers all 90,078 classes and all 474,096 remainder occurrences. Deduplicating separately in each successful segment gives 433,345 checked matrices; this is not a globally distinct count across segments. Both capped runs remain in the resource record.

Classification and review checkpoints preserve completed families when a later phase is interrupted. Such a checkpoint is a partial result. The complete theorem requires all six marked-count families and an independently verified certificate for every classified representative; passing every family present in an incomplete file would not suffice. The final review assembly enforces this full coverage requirement.
