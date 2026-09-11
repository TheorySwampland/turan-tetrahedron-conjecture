# Complete six-label weighted exclusion

## Status

**Theorem.** Every admissible template with at most six positive-weight labels has density at most \(5/9\), for arbitrary nonnegative real weights of total one. The new classification and all certificates have passed [independent review](six-label-complete-review.md). The proof combines them with the established [five-missing-pair theorem](six-label-five-missing.md) and the structural reduction below. Zero-weight labels can be deleted; templates with fewer than six remaining labels can then be padded with zero-weight labels.

The new finite classification contains 15,319 fully edge-maximal labeled templates and 5,057 isomorphism classes. Every class has a continuous certificate: 613 convex merges and 4,444 ray-subtraction certificates. There are no unresolved or unexamined classes. No numerical candidate search was needed.

This is a bounded exclusion, not a counterexample or a proof of the unrestricted Turán conjecture. Any counterexample requires at least seven positive-weight labels.

## Reduction to full maximality

Fix six labels and the 50 nonconstant unordered triples, allowing a repeated label. Any admissible template can be extended by adding legal edges until no further edge can be added. This process terminates because the alphabet is finite. At any nonnegative weights, every added edge has nonnegative density contribution. It therefore suffices to bound fully edge-maximal templates.

Write \(i\to j\) for the repeated edge \(iij\). Admissibility forbids both orientations on one pair. A missing pair has neither orientation. Adding a repeated edge \(iij\) on a missing pair can violate admissibility only by creating an outgoing fan: an existing arc \(i\to k\) together with the distinct edge \(ijk\). Four distinct labels are unaffected, the reverse arc is absent, and constant triples are not allowed.

**Lemma.** If a vertex has outdegree zero and has a missing neighbor, the template is not fully edge-maximal.

**Proof.** Add an arc from that vertex to its missing neighbor. There is no existing outgoing arc that can complete a forbidden fan. Thus the new repeated edge is legal, contradicting full maximality. ∎

The earlier results bound every six-label template with at most five missing pairs. The new finite classification below covers missing-pair counts six through nine. The larger counts require no new template search.

**Lemma.** No fully edge-maximal six-label template has eleven or more missing pairs.

**Proof.** There are at most four arcs, so some vertex has outdegree zero. At most four pairs can be nonmissing in the entire graph, whereas that vertex has five neighbors. It therefore has a missing neighbor, contradicting the preceding lemma. ∎

**Lemma.** Every fully edge-maximal six-label template with ten missing pairs has density at most \(4/9\).

**Proof.** There are five arcs on six vertices, so some vertex \(s\) has outdegree zero. Full maximality and the first lemma force all five pairs incident to \(s\) to be nonmissing. Thus the five arcs are exactly \(i\to s\), one from each other label. All leaf pairs are missing.

For distinct leaves \(i,j\), adding \(i\to j\) could create a forbidden fan only through the existing arc \(i\to s\). Full arc maximality therefore forces the distinct edge \(sij\). This argument applies to every leaf pair. Once all such edges are present, any leaf triple \(ijk\) would complete a tetrahedron on \(s,i,j,k\), so every leaf triple is absent. The resulting template is uniquely determined by its sink label.

Put \(s=w_s\) and let the leaf weights sum to \(1-s\). Its density is

\[
F(w)=3s\sum_iw_i^2+6s\sum_{i<j}w_iw_j
=3s(1-s)^2\le\frac49,
\]

where the sums range over leaves. The exact difference is

\[
\frac49-3s(1-s)^2=\frac{(1-3s)^2(4-3s)}9\ge0
\qquad(0\le s\le1).
\]

The forced star triples follow from repeated-edge maximality. They are not assumed to be independently addable to an arbitrary distinct-edge set. ∎

These lemmas and the earlier bound reduce the complete six-label problem to fully edge-maximal templates with six through nine missing pairs. No individual extension certificate is needed for a discarded nonmaximal template: it is dominated by some fully maximal extension, and every possible final missing-pair count is covered.

## Complete survivor classification

The [catalog](six-label-complete-catalog.json) derives every missing graph directly from permutation orbits of labeled pair masks. For missing counts six through nine there are respectively 21, 24, 24, and 21 graph types. The corresponding labeled graph sets have 5,005, 6,435, 6,435, and 5,005 elements. Their generated orbits partition each entire set.

Graph masks use the 15 pairs in `combinations(range(6), 2)` order. Template masks use the 50 nonconstant triples in `combinations_with_replacement(range(6), 3)` order. The catalog supplies the actual missing-pair sets and automorphism orders, rather than relying on graph names.

For each fixed missing graph, all orientations of its nonmissing pairs are considered. An orientation is discarded immediately if it has a zero-outdegree vertex with a missing neighbor, by the first lemma. This discards an entire orientation without enumerating or counting its possible distinct-edge sets.

For each remaining orientation, a distinct triple is eligible precisely when it contains no outgoing fan. The previously reviewed generic minimal-cover routine enumerates every maximal tetrahedron-free subset of the eligible triples. It handles arbitrary overlapping four-face clauses; its completeness proof is in [the three-missing-pair note](six-label-three-missing.md).

For a proposed missing arc \(a\to b\), let \(B_{a,b}\) be the set of triples \(abc\) for existing arcs \(a\to c\). The candidate distinct-edge set \(H\) blocks that addition exactly when \(H\cap B_{a,b}\ne\varnothing\). The program retains only candidates blocking both additions on every missing pair. Since their distinct-edge sets are already maximal and reverse arcs are forbidden, these are exactly the fully edge-maximal templates.

Every retained representative passes the literal four-label-multiset checker. Adding any one of its absent alphabet edges is also checked and must fail. Quotienting uses precisely the automorphisms of the fixed missing graph. Any isomorphism between two templates in that family preserves their missing graph, so this is the full isomorphism quotient.

| Missing pair count | Graph type | Orientation pruned | Orientation examined | Maximal \(H\) examined | Fully maximal labeled template | Isomorphism class | Merge | Ray |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 21 | 7,770 | 2,982 | 487,715 | 13,873 | 4,515 | 476 | 4,039 |
| 7 | 24 | 5,126 | 1,018 | 418,622 | 1,359 | 515 | 118 | 397 |
| 8 | 24 | 2,838 | 234 | 214,922 | 83 | 25 | 17 | 8 |
| 9 | 21 | 1,312 | 32 | 58,752 | 4 | 2 | 2 | 0 |
| Total | 90 | 17,046 | 4,266 | 1,180,011 | 15,319 | 5,057 | 613 | 4,444 |

The maximal-\(H\) counts concern only examined orientations. They are not the total maximal distinct-edge counts before orientation pruning. Among these examined candidates, 1,164,692 admit a repeated-edge addition and are discarded. The class files retain every surviving canonical mask and its full orbit size, together with screening counts and digests of the complete labeled survivor sets.

## Continuous bound

The continuous proof uses the previously established [convex-merge and ray-subtraction arguments](six-label-sparse.md), with the universal [five-positive-label theorem](five-label-bound.md) on the boundary. A merge transfers weight between two labels along a segment on which density is convex. Some endpoint has at least the original density and at most five positive labels.

For a nonzero nonnegative direction \(v\), set

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),\qquad
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\), and \(x_k=0\) for some minimizing label \(k\). Thus \(D_E(x)\ge0\) by the five-label theorem. For every possible such label, the cubic expansion is

\[
D_E(x+rv)-D_E(x)=\frac r2z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

with integer matrix

\[
M_{v,k}=
\begin{pmatrix}
2D_E(v)&(\nabla D_E(v))_{i\ne k}^{\mathsf T}\\
(\nabla D_E(v))_{i\ne k}&(\nabla^2D_E(v))_{i,j\ne k}
\end{pmatrix}.
\]

Every matrix must be copositive. The producer checks this by the earlier exact rational procedure, including its justified treatment of singular stationary systems. The weights only determine which already verified minimizing-label case applies. No numerical tolerance or finite weight denominator enters this argument.

All 4,444 accepted directions happen to be zero-one vectors. They produce 26,511 quadratic remainder occurrences. The other 613 classes have a convex merge. No class exhausts the ray search without a certificate, and no class is interrupted by the CPU deadline.

## Compact artifact and reproduction

The [new producer](six_label_complete.py) imports earlier reviewed routines without changing their source or records. Each `six-label-complete-r<r>-class.json` file, for \(r=6,7,8,9\), maps a graph mask to its family metadata and records `[template_mask, fixed_graph_orbit_size]`. Each corresponding bound file supplies a mask-to-proof map whose values are `['merge', i, j]` or `['ray', v0, ..., v5]`. Matrices and edge lists are reconstructed from these choices, rather than duplicated in the artifacts.

The eight class and bound files together occupy 386,168 bytes. The [coverage manifest](six-label-complete-coverage.json) checks that the proof, genuinely unresolved, and unexamined sets partition every survivor class list. Both residual sets are empty in every family. It records hashes of the catalog and all eight primary data files. The [campaign record](six-label-complete-all-campaign.json) supplies exact method counts and resource use.

From the repository root, regenerate the complete primary campaign with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_complete.py --phase all --cpu-limit 150
```

Add `--output-directory <fresh-output-directory>` to preserve the checked artifacts during reproduction. The program also supports `classify`, `certify`, and `coverage` phases. It uses only Python's standard library. Classification and certification together used 21.737518 CPU seconds and peaked at 34,963,456 resident bytes, within the 150-second and 500 MB allocation.

Ten CPU seconds were reserved for an exact positive-weight candidate search if any fully examined class lacked a ray certificate. Timeout-interrupted classes would instead remain explicitly unexamined. Neither condition occurred, so the candidate search branch was not used.

The earlier [counting-only probe](six-label-next-count.json), generated by [its separate program](six-label-next-count.py), guided the allocation. It was a preliminary estimate without an independent proof claim; the present complete classification supersedes its partial counts for the remaining layers.

## Independent review

The [independent review program](six-label-complete-review.py) regenerated the graph catalog and every fully maximal survivor through a separate literal-constraint and recursive-deletion implementation. Every family, including each empty family, has exactly the same representative and orbit-size set, labeled-mask digest, and screening count as the producer. The orientation pruning and ten-missing-pair structural case also passed independent checks.

All 613 merges and all 26,511 regenerated ray remainders passed. Deduplication within each family left 24,023 matrices. The independent exact integer procedure checked 67,770 singular and 1,445,679 nonsingular principal faces, finding no negative witness. These matrix and face counts are summed over families, not globally deduplicated. Every stored direction was also explicitly checked to be zero-one.

The final reconciliation verified the exact class sets, disjoint proof and residual partition, all nine primary catalog and data hashes, and the recorded source dependencies. Classification, certificate replay, and reconciliation used 37.942027 CPU seconds in total and peaked at 78,462,976 resident bytes, within the separate 100-second and 500 MB allocation. The [review note](six-label-complete-review.md) gives the independent proof method, recorded result, and reproduction command.
