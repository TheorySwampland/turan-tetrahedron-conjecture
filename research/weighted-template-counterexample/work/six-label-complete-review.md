# Independent review of the complete six-label exclusion

## Result

**Theorem.** Every admissible weighted template with at most six positive-weight labels has density at most \(5/9\), for arbitrary nonnegative real weights of total one.

The new independent audit passes. It exhaustively classifies fully edge-maximal templates with six through nine missing pairs and verifies the continuous bound for all 5,057 isomorphism classes. The [earlier theorem for at most five missing pairs](six-label-five-missing.md) and the structural argument for at least ten missing pairs below complete the six-label exclusion. The continuous certificates use the already established [five-label boundary theorem](five-label-bound.md).

Consequently, any counterexample in the finite weighted-template model needs at least seven positive-weight labels. This does not settle the unrestricted Turán conjecture or produce a counterexample.

The [review program](six-label-complete-review.py) and [exact review record](six-label-complete-review.json) are new artifacts. Earlier sources and certificates remain unchanged. The program imports only earlier independent review helpers; it does not import the producer implementation. Its source hashes and the hashes of all primary catalog, classification, and bound files are recorded or rechecked in the final reconciliation.

## Structural reduction

There are 50 permitted nonconstant unordered triples on six labels. Repeated labels are allowed, but constant triples are forbidden. Adding any legal edge has nonnegative density contribution at nonnegative weights. Therefore every admissible template is dominated by an inclusion-maximal admissible template on the same labels. The extension process terminates after at most 50 additions.

Write \(i\to j\) for the repeated edge \(iij\). Opposite arcs on one pair are forbidden by the four-label multiset \(iijj\). A missing pair has neither arc. Adding \(i\to j\) on a missing pair can violate a remaining literal condition only if there is already an arc \(i\to k\) and a distinct edge \(ijk\).

**Lemma.** If a label has outdegree zero and has a missing neighbor, an outgoing arc to that neighbor is legal regardless of the current distinct-edge set.

**Proof.** The opposite arc is absent because the pair is missing. No existing outgoing arc can combine with the new arc to complete a forbidden repeated-label condition. Conditions on four distinct labels are unchanged. ∎

With at least eleven missing pairs, at most four arcs remain. Some vertex has outdegree zero, and no vertex can have all five incident pairs nonmissing because only four nonmissing pairs exist in total. The lemma therefore excludes full maximality.

With exactly ten missing pairs there are five arcs. Some label \(s\) has outdegree zero. Full maximality forces it to have no missing neighbor, so all five arcs are exactly \(i\to s\) from the other five labels. For two leaves \(i,j\), adding \(i\to j\) can be blocked only by the existing arc \(i\to s\) together with the distinct edge \(sij\). Thus full **arc** maximality forces every distinct triple containing \(s\).

Once those ten triples are present, each leaf triple \(ijk\) is forbidden because it would complete the tetrahedron on \(s,i,j,k\). This determines the entire template. The argument does not assume that a star triple can be added independently to an arbitrary distinct-edge set; it obtains the star triples from the requirement that every missing arc be blocked.

The program independently checks all six choices of \(s\), all 120 directed leaf-pair additions, and their relevant literal clauses. For each proposed addition it finds exactly the blocking condition just described. It also checks that the resulting star template is admissible and fully maximal and that every leaf triple completes a tetrahedron.

Writing \(s\) also for its weight, the density is

\[
F(w)=3s\sum_iw_i^2+6s\sum_{i<j}w_iw_j
=3s(1-s)^2\le\frac49,
\]

where the sums run over leaves. The inequality follows from the exact identity

\[
\frac49-3s(1-s)^2
=\frac{(1-3s)^2(4-3s)}9\ge0
\qquad(0\le s\le1).
\]

It remains to bound fully maximal templates with six through nine missing pairs. A nonmaximal template from any layer need not remain in its original layer during extension: its final maximal extension lies in one of the now exhaustively covered cases. Fewer than six positive labels are already covered by the boundary theorem, or can be padded with zero weights before applying this argument.

## Independent classification

The graph catalog independently partitions all \(2^{15}=32,768\) labeled pair graphs into permutation orbits, rather than relying on a list of graph names. For missing counts zero through fifteen the orbit counts are

\[
1,1,2,5,9,15,21,24,24,21,15,9,5,2,1,1.
\]

There are 156 graph types in total. For every layer, the orbit sizes sum to the corresponding binomial coefficient \(\binom{15}{r}\); each automorphism order is checked using orbit-stabilizer. The 90 graph types in layers six through nine, including types with no surviving template, agree exactly with the [primary catalog](six-label-complete-catalog.json).

For each fixed missing graph, the review considers every orientation of its other pairs. If a zero-outdegree label has a missing neighbor, the program verifies the proposed universal extension directly from the literal clauses containing its new arc. For this check it allows every distinct triple simultaneously: none of those relevant clauses can become complete. Consequently every admissible distinct-edge subset on that orientation is safely discarded.

On each remaining orientation, distinct-triple eligibility is independently derived from the literal four-label-multiset clauses. The review then recursively deletes one face from a present tetrahedron and retains inclusion-maximal leaves. This differs from the producer's incremental minimal-cover algorithm. Completeness follows because every tetrahedron-free target omits some face of each encountered tetrahedron; following such deletions reaches every maximal target. Removing leaves contained in larger admissible leaves preserves all maximal targets.

Every generated distinct-edge set is checked directly for legality and maximality with the arcs fixed. Every omitted eligible triple must complete a tetrahedron when added. The complete template is then checked against all 90 literal clauses, and each missing-pair arc is tested by literal addition. Only templates with no legal arc addition survive. Opposite arcs are already forbidden, and omitted ineligible distinct triples violate their eligibility clauses, so the survivors are fully edge-maximal in the entire 50-position alphabet.

The fixed missing graph's automorphism group acts on all 50 template positions. The review reconstructs every surviving orbit and its minimum representative. Representative masks, orbit sizes, complete labeled-mask digests, and all pruning and candidate counts agree exactly with the producer, including empty families.

| Missing pair count | Graph type | Pruned orientation | Examined orientation | Examined maximal \(H\) | Fully maximal labeled template | Class |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 21 | 7,770 | 2,982 | 487,715 | 13,873 | 4,515 |
| 7 | 24 | 5,126 | 1,018 | 418,622 | 1,359 | 515 |
| 8 | 24 | 2,838 | 234 | 214,922 | 83 | 25 |
| 9 | 21 | 1,312 | 32 | 58,752 | 4 | 2 |
| Total | 90 | 17,046 | 4,266 | 1,180,011 | 15,319 | 5,057 |

The maximal-\(H\) counts concern only examined orientations. Among their 1,180,011 candidates, 1,164,692 admit a repeated-edge addition. No count of distinct-edge sets on the 17,046 pruned orientations is asserted or needed.

## Exact continuous certificate

Each stored proof is either a pair of labels for a convex merge or a nonnegative integer ray direction. The independent review reconstructs the entire template from its mask, so the input cannot supply an incorrect edge list or omit a difficult quadratic remainder.

For a merge, the review checks that both arcs on the merged pair are absent. It evaluates the cubic density directly along the signed coordinate-transfer direction: the cubic coefficient vanishes, and the quadratic coefficient contributed by each other label is nonnegative. Density is therefore convex along every allowed transfer segment. An endpoint has at least the original density and at most five positive labels, where the established boundary theorem applies.

For a ray \(v\), define

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w),
\qquad r=\min_{i:v_i>0}\frac{w_i}{v_i},
\qquad x=w-rv.
\]

Then \(x\ge0\), and some minimizing coordinate \(x_k\) vanishes. The boundary theorem gives \(D_E(x)\ge0\). For every possible minimizing label, the review expands the cubic monomial by monomial, independently of the producer's derivative-based construction, obtaining an integer symmetric matrix \(M\) such that

\[
D_E(x+rv)-D_E(x)=\frac r2 z^{\mathsf T}Mz,
\qquad z=(r,(x_i)_{i\ne k})\ge0.
\]

All these matrices pass the independent exact copositivity check. For each of the 63 nonempty principal faces, integer Bareiss elimination and Cramer's rule test whether a nonsingular principal matrix \(A\) admits a strictly positive solution of \(Ay=-\mathbf1\). Such a solution would give \(y^{\mathsf T}Ay=-\sum_i y_i<0\).

Conversely, if a symmetric matrix is not copositive, choose a negative minimum on the nonnegative simplex with smallest support. Its principal matrix satisfies \(Ax=\lambda\mathbf1\) with \(\lambda<0\). If that matrix were singular, a nonzero kernel vector \(u\) would have \(\sum_i u_i=0\), because \(x^{\mathsf T}Au=\lambda\sum_i u_i=0\). Moving along \(u\) to the first boundary point preserves both the total weight and the quadratic value, contradicting minimal support. Thus this principal matrix is nonsingular, and rescaling \(x\) gives a strictly positive solution of \(Ay=-\mathbf1\). This justifies ignoring singular faces while still obtaining a complete copositivity test.

| Missing pair count | Merge | Ray | Regenerated remainder | Unique matrix within family |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 476 | 4,039 | 24,081 | 21,927 |
| 7 | 118 | 397 | 2,382 | 2,056 |
| 8 | 17 | 8 | 48 | 40 |
| 9 | 2 | 0 | 0 | 0 |
| Total | 613 | 4,444 | 26,511 | 24,023 |

Every stored ray is explicitly checked to be a zero-one vector. Matrix deduplication uses complete integer-entry encodings within each fixed missing-graph family; the unique counts above sum those family counts. All 1,513,449 principal faces are accounted for: 67,770 singular and 1,445,679 nonsingular. No negative witness is found. Positive and negative arithmetic fixtures and direct determinant expansions also pass.

## Coverage and resource

For every one of the 90 families, including empty families, the bound proof keys equal the independently reconstructed class set. The genuinely unresolved and unexamined lists are both empty, making the proof/residual partition disjoint and exhaustive. There is no unaudited class.

The final reconciliation agrees exactly with the [coverage manifest](six-label-complete-coverage.json), including all family counts and proof methods. It rechecks the catalog hash, all eight class and bound hashes, and the producer's dependency hashes. Final source hashes for the new producer, its two dependencies, the new independent review, and its two helpers are retained in the review record. The manifest SHA-256 is `609da9124756898be0bed9d8c5eca85c79feacfb7202f1cb0b7502afd9b61af6`.

Reproduce the entire independent audit from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six-label-complete-review.py --phase all --cpu-limit 100 --output <fresh-review-json>
```

The program also supports `catalog`, `classification`, `certificate`, and `manifest` phases. Later phases consume the existing review JSON and recheck their inputs. It uses Python's standard library and the earlier independent helper files; no native solver or numerical weight grid is needed.

The recorded phases used 37.942027 CPU seconds: 25.345521 for the complete graph catalog, star checks, and classification; 12.588162 for classification comparison and all continuous certificates; and 0.008344 for final reconciliation. Peak resident memory was 78,462,976 bytes. Interpreter startup and small report I/O lie outside these phase timers. One review process ran at a time, within the authorized 100 CPU seconds and 500 MB. No additional preliminary mathematical campaign was needed.
