# Six-label sparse missing-pair exclusion

**Theorem.** Every legal weighted template on six labels has density at most \(5/9\), for arbitrary nonnegative real weights of total one, if its graph of missing pair orientations consists of exactly two pairs, adjacent or disjoint, or is a perfect matching. Zero weights are allowed. The conclusion is invariant under all label permutations.

This result closes three complete six-label families arising from [the missing-pair note](missing-pair.md), including all choices of legal distinct edges and all real weights. Combined with that note's arbitrary-support theorem for at most one missing pair, every six-label counterexample must have at least three missing pairs, and their graph cannot be a perfect matching. It does not cover every missing graph on six labels, a larger support, or the full tetrahedron density conjecture.

## Classification

Fix the missing graph as \(\{01,02\}\), \(\{01,23\}\), or \(\{01,23,45\}\). Every other pair has exactly one orientation; an arc \(i\to j\) means that the repeated-label edge \(iij\) is present. Enumerate every binary choice of these orientations.

For each orientation, let \(\mathcal B\) consist of all distinct-label triples containing no vertex with two outgoing arcs inside that triple. The legal distinct-edge sets are exactly the subsets of \(\mathcal B\) that contain no complete tetrahedron. At nonnegative weights, any such set is dominated by one that is maximal within \(\mathcal B\).

The exact repair formulas in [the missing-pair note](missing-pair.md) enumerate every such maximal set, independently of the weights.

* For two adjacent missing pairs \(01,02\), all conflicting tetrahedra contain the triple \(012\). Their other three faces are disjoint across conflicts. A minimal deletion set is either the singleton \(\{012\}\), or one independently selected other face from each conflict. With \(c>0\) conflicts there are exactly \(1+3^c\) maximal distinct-edge sets; with no conflicts there is one.
* For a missing matching, conflicting tetrahedra have disjoint face sets. Independently delete exactly one of the four faces from each conflict. There are exactly \(4^c\) maximal distinct-edge sets.

The enumeration retains all of these maximal distinct-edge sets, including those whose template admits an additional repeated edge. Removing the latter would lose coverage within the fixed missing-graph family unless an additional domination argument were supplied.

| Missing graph | Orientation count | Maximal distinct-edge template count | Isomorphism class count |
| --- | ---: | ---: | ---: |
| Two adjacent pairs | 8,192 | 18,704 | 1,566 |
| Two disjoint pairs | 8,192 | 11,264 | 772 |
| Perfect matching | 4,096 | 10,648 | 250 |

The conflict-count histograms, for \(c=0,1,2,3\), are \((5488,2352,336,16)\) for adjacent pairs and \((2744,1176,168,8)\) for a perfect matching. For two disjoint pairs there is only one possible conflicting tetrahedron, and the \(c=0,1\) histogram is \((7168,1024)\). These reproduce the template counts by the preceding formulas.

The fixed missing graphs have automorphism groups of orders 12, 16, and 48, respectively. An isomorphism between two templates with the same fixed missing graph must preserve that graph. Therefore quotienting by these groups gives the full template isomorphism classes, even though their chosen mask representatives are minima under the fixed graph's automorphism group rather than minima over all 720 label permutations.

The masks use the 50 nonconstant triples in `combinations_with_replacement(range(6), 3)` order. Every representative passes a literal check against all four-label multisets, and adding any missing distinct triple fails that check. The complete classifications are [the adjacent-pair class record](six-label-sparse-adjacent-class.json), [the disjoint-pair class record](six-label-sparse-disjoint-class.json), and [the matching class record](six-label-sparse-matching-class.json).

## Exact weighted bound

The proof uses the established [five-label theorem](five-label-bound.md) as its boundary bound. The merge criterion from that note directly handles 50 adjacent-pair classes, 128 disjoint-pair classes, and 45 perfect-matching classes. Every remaining class has a ray-subtraction certificate.

For a nonzero vector \(v\in\mathbb Z_{\ge0}^6\), set

\[
r=\min_{i:v_i>0}\frac{w_i}{v_i},\qquad x=w-rv.
\]

Then \(x\ge0\) and at least one coordinate \(x_k\), with \(v_k>0\), is zero. Let

\[
D_E(w)=5\left(\sum_iw_i\right)^3-9F_E(w).
\]

The five-label theorem gives \(D_E(x)\ge0\). For every possible minimizing label \(k\), the certificate verifies the identity

\[
D_E(x+rv)=D_E(x)+\frac r2 z^{\mathsf T}M_{v,k}z,
\qquad z=(r,(x_i)_{i\ne k}),
\]

with the other labels in increasing order and

\[
M_{v,k}=\begin{pmatrix}
2D_E(v)&(\nabla D_E(v))_{i\ne k}^{\mathsf T}\\
(\nabla D_E(v))_{i\ne k}&(\nabla^2D_E(v))_{i,j\ne k}
\end{pmatrix}.
\]

The primary implementation evaluates the cubic, its gradient, and its Hessian directly with integers. It then verifies copositivity of each symmetric \(6\times6\) matrix using the dimension-independent exact checks proved in [the five-label note](five-label-bound.md). These checks either exhibit a positive semidefinite matrix plus an entrywise nonnegative matrix, or enumerate every nonempty face's stationary system with rational arithmetic. The singular-system argument in that note applies in every finite dimension; in this case there are 63 faces.

Thus \(z^{\mathsf T}M_{v,k}z\ge0\), proving \(D_E(w)\ge0\). Every possible minimizing label is certified in advance; the weights only determine which verified case applies.

| Missing graph | Convex merge | Ray subtraction | Total covered |
| --- | ---: | ---: | ---: |
| Two adjacent pairs | 50 | 1,516 | 1,566 |
| Two disjoint pairs | 128 | 644 | 772 |
| Perfect matching | 45 | 205 | 250 |

The matching family uses only zero-one rays. Of the adjacent-pair ray certificates, 1,502 use zero-one rays, and the remaining 14 use rays with coordinates in \(\{0,1,2\}\), each supported on four labels. The disjoint-pair family uses 638 zero-one rays and six nonuniform rays, again supported on four labels. Searching only indicator rays therefore left a real method gap, which the nonuniform rays closed.

The [adjacent-pair bound record](six-label-sparse-adjacent-bound.json) contains 6,252 remainder occurrences with 5,019 distinct matrices; [the matching bound record](six-label-sparse-matching-bound.json) contains 944 occurrences with 846 distinct matrices. The [disjoint-pair bound record](six-label-sparse-disjoint-bound.json) contains 2,459 occurrences with 1,905 distinct matrices. Every stored class has a certificate. The result files explicitly record empty unresolved and unexamined lists.

## Reproduction and resource

The [standard-library program](six_label_sparse.py) has separate classification and certification phases. From the repository root, run:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind adjacent --phase classify --cpu-limit 60 --output research/weighted-template-counterexample/work/six-label-sparse-adjacent-class.json
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind adjacent --phase certify --cpu-limit 60 --input research/weighted-template-counterexample/work/six-label-sparse-adjacent-class.json --output research/weighted-template-counterexample/work/six-label-sparse-adjacent-bound.json
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind disjoint --phase classify --cpu-limit 30 --output research/weighted-template-counterexample/work/six-label-sparse-disjoint-class.json
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind disjoint --phase certify --cpu-limit 60 --input research/weighted-template-counterexample/work/six-label-sparse-disjoint-class.json --output research/weighted-template-counterexample/work/six-label-sparse-disjoint-bound.json
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind matching --phase classify --cpu-limit 60 --output research/weighted-template-counterexample/work/six-label-sparse-matching-class.json
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/six_label_sparse.py --kind matching --phase certify --cpu-limit 60 --input research/weighted-template-counterexample/work/six-label-sparse-matching-class.json --output research/weighted-template-counterexample/work/six-label-sparse-matching-bound.json
```

The final primary runs took approximately 1.8 CPU seconds for all three classifications and 16.5 CPU seconds for all three certificate passes. Peak resident memory stayed below 62 MB. The initial indicator-ray pass and a bounded residual experiment brought the total primary computation, including artifact consolidation, below 35 CPU seconds. These are single-worker runs; the requested classification and certificate limits were not approached.

The certificate phase imports the previously reviewed exact quadratic routines from `five-label-bound.py` without modifying that file. Its classification is independent of the earlier local weight search. The [independent review](six-label-sparse-review.md) reproduces the classifications using generic tetrahedron deletion, additionally compares every eligible submask, regenerates every remainder by cubic expansion, and checks every unique matrix with a separate exact principal-face criterion. All 2,588 class certificates passed, including all nonuniform rays. The independent audit regenerated all 9,655 quadratic remainders and checked all 7,770 matrices after deduplication within each family.

## Scope

The new conclusion is an arbitrary-real-weight exclusion for three complete six-label missing-graph families. It strengthens the earlier orientation-exhaustive local searches, whose weight optimization alone did not supply continuous upper bounds. Together with the at-most-one-missing-pair theorem, it excludes every six-label missing matching and every six-label graph with at most two missing pairs. It does not exclude all six-label templates or assert an upper bound for arbitrary missing matchings on larger supports.
