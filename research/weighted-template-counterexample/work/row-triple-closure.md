# Complete three-row closure

## Result

For every actual legal old-pair link on the fixed four-row RBRB equality seed, every principal deficit matrix of order at most three is copositive. Here `A` is the row-count matrix and `C=5J−A`. Consequently, every nonnegative negative direction of C has all four coordinates strictly positive.

Combining this result with the retained unit-score theorem and the reviewed four-row diagonal-loss proofs, any improving link in this route must satisfy

\[
0\le a_r\le4,\qquad \sum_{r=0}^3a_r\le13.
\tag{1}
\]

The [conditional four-row criterion](row-four-support.md) therefore applies to every actual legal link on this seed: improvement is equivalent to `det C<0` and `adj(C)1>0` componentwise. Its principal-minor filters are necessary only for an improving candidate. They are not universal legal-link inequalities.

This note assembles independently reviewed hand proofs and explicitly retained finite premises. Lacia read the full entry and the constituent proofs; the assembly receives a separate [independent review](row-triple-closure-review.md). No mathematical program, model generation, solver, proof checker, or old arithmetic replay was run for this assembly.

## Exhaustive proper-support argument

The [pair geometry](row-count-geometry.md) bounds every internal count by five and gives `a_i+b_ij≤10` at either endpoint. Single-row deficits are nonnegative, and every two-row deficit is copositive. If a three-row restriction contains a count-five row, its entire incident C row is nonnegative. Dropping its terms leaves a copositive pair. Such a triple is therefore copositive.

For a triple with all counts at most four, all hypotheses of the [complete deficit classification](row-triple-deficit.md) hold: the endpoint pair bounds, cross-sum at most eighteen from the [triangle cover](row-triple-cover.md), and the joint implication `b_ij=7 ⇒ a_i+a_j≤4`. The classification excludes every cross count at least seven by an explicit nonnegative quadratic decomposition. At smaller cross counts, its complete noncopositive list, up to renaming coordinates, is

\[
A_{\rm I}(k,t)=\begin{pmatrix}4&6&6\\6&4&t\\6&t&k\end{pmatrix},
\quad 0\le k\le4,\quad t\in\{5,6\},
\]

\[
A_{\rm II}(\ell)=\begin{pmatrix}4&6&6\\6&3&6\\6&6&\ell\end{pmatrix},
\quad1\le\ell\le3.
\]

Every entry in this list is excluded by an actual literal-link theorem:

| Classified case | Complete literal exclusion |
| --- | --- |
| I, `k=4` | [Count-four star](row-star-frontier.md) |
| I, `k=3` | [First low diagonal](row-low-diagonal.md) |
| I, `k=2` | [Two-four-four](row-two-four-four.md) |
| I, `k=0,1` | [Unrestricted third-row interior](row-zero-one-four-four.md) |
| II, `ℓ=3` | [Three-three-four](row-three-three-four.md) |
| II, `ℓ=1,2` | [One-two-three-four](row-one-two-three-four.md) |

Each cited exclusion covers both possible cross patterns when applicable, every placement of the counts, and every relevant relative row order and color pattern inherited from RBRB. Renaming coordinates in the aggregate classification does not assert that physical row permutations preserve seed legality. The literal proofs supply the required placements separately. Every three-row restriction of RBRB is nonmonochromatic; no unproved monochromatic low-diagonal exclusion is used.

This exhausts the classified noncopositive matrices and proves the proper-support result. In particular, the six exact mass tests from the classification now become unconditional inequalities on every actual legal three-row restriction. For each ordered permutation `(r,s,t)` of its indices,

\[
36a_r+25a_s+4a_t+60b_{rs}+24b_{rt}+20b_{st}\le845.
\tag{2}
\]

Count-five cases satisfy the same inequality by copositivity. A finite campaign of these weighted three-row tests is thus unnecessary: the hand proof already closes every case it would target.

## Four-row consequence

Suppose C has a negative value on a nonnegative vector. The preceding theorem forces full positive support. A count-five row would have only nonnegative incident terms; removing it would leave a negative proper-support value. Thus all four diagonal counts are at most four.

The only diagonal multisets with sum at least fourteen are `4444`, `3444`, `2444`, and `3344`. The [star proof](row-star-compression.md) excludes `4444`; the [first loss](row-first-loss-four.md) excludes `3444`; the [second loss](row-second-loss-four.md) excludes `2444` and `3344`. The latter two notes explicitly identify where they use the retained [unit maximum 80](row-link.md) and [score-80 copositivity](../output/row-mass-report.md). Those proof-checked finite results are premises of the unrestricted actual-link conclusion here. No score-80 arithmetic or proof checker is rerun. This proves (1).

The proper-support theorem supplies premise P of the reviewed four-row criterion. It follows that any improving actual link has positive definite principal pairs, positive semidefinite principal triples, negative full determinant, and a positive integer adjugate row-sum vector. In particular, two count-four rows in such a candidate must have cross count exactly five. The exact multiplier-two construction in that note then gives margin at least 67 and total mass at most 72001, provided an actual legal link satisfying the sign criterion is found.

## Remaining gap

This is a complete closure of proper supports for one fixed-seed, omitted-`xxi` extension route. It is not a proof that its four-row matrices are all copositive, and it is not a proof of the original Turán conjecture. The formal score-79 matrix in the four-row note satisfies the reduced matrix criterion; its legal realizability remains a separate question. No actual strict improvement is supplied by this assembly.
