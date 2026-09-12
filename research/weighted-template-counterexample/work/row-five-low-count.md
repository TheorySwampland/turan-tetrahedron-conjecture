# Five-row count-two target

## Result

The proposed target has the correct formal strict-density arithmetic, but has no actual legal realization. Restricting to its first four RBRB rows contradicts the now reviewed [all-six crossing theorem](row-all-six-geometry.md). That theorem forbids the required six crossing counts before any within-row pair is considered. More generally, the same obstruction applies to every ordered homogeneous seed containing an RBRB subsequence on which all six crossing counts are six.

The target is an old-pair link on the fifteen-label RBRBR equality seed, with five internal counts all equal to two and ten crossing counts all equal to six. The extension retains the old edges, uses equal cell masses within each row, adds one label, and omits every repeated-new-label edge `xxi`. No actual legal link or literal counterexample certificate is supplied.

Lacia read the complete [entry](../ENTRY.md), [fifth-row seed proof](row-fifth-row.md), [arbitrary-row star compression](row-star-compression.md), latest [saturation report](../output/row-saturation-report.md), the literal [old-edge predicate](row-link-model.py), and the complete new four-row crossing argument and [full PASS review](row-all-six-geometry-review.md). The present work used source inspection and hand reasoning only. No mathematical program, model import, AST processing, grid, enumeration execution, native solver, proof checker, or historical arithmetic replay was run. Only this new note and its [independent review](row-five-low-count-review.md) are written; no older source or evidence is changed.

## Formal calibration

The row matrix and its deficit are

\[
A=2I_5+6(J_5-I_5)=6J_5-4I_5,
\qquad C=5J_5-A=4I_5-J_5.
\tag{1}
\]

At the five-dimensional all-ones vector,

\[
\mathbf1^{\mathsf T}A\mathbf1=5\cdot2+20\cdot6=130,
\qquad \mathbf1^{\mathsf T}C\mathbf1=-5.
\tag{2}
\]

Every principal support of size `k≤4` has nonnegative form, since

\[
4\sum_{i=1}^{k}x_i^2-\left(\sum_{i=1}^{k}x_i\right)^2
=\sum_{i<j}(x_i-x_j)^2+(4-k)\sum_i x_i^2.
\tag{3}
\]

It is positive definite for `k<4` and positive semidefinite with all-ones kernel for `k=4`. The formal negative direction therefore genuinely needs all five coordinates. The arbitrary-row diagonal-four compression theorem has an absent premise: the proposed internal counts are two. Neither that theorem nor (3) gives a literal realization.

The retained fifth-row proof establishes the RBRBR seed's legality on every four-label multiset and its homogeneous identity `Q_0=3S`, `K_0=15S³`. Give each of its fifteen old labels mass two. Then the row-mass vector is `(2,2,2,2,2)`, and

\[
S=10,\qquad W=4\cdot130=520,\qquad Q_0=30,\qquad K_0=15000.
\]

If the prescribed legal link existed, adding the new label with mass one would give

\[
Q'=31,\qquad K'=15000+3\cdot520=16560,
\]

\[
9K'-5(Q')^3
=149040-148955=85>0.
\tag{4}
\]

The exact extension identity gives the same margin as `27(520−5·10²)−45·10−5=85`. These are formal target numbers, not receiver output.

## Initial internal-pair restriction

An internal count two has just two possibilities: one ordinary pair with no loops, or two loops with no ordinary pair. Two rows of the second type cannot have crossing count six. To see this, normalize the upper row red using simultaneous color exchange and column reflection. Each upper loop at i forces the zero cell `(i,i−1)`. Each lower loop at j forces `(j−1,j)` when the lower row is red, or `(j,j)` when it is blue. These are direct retained two-row clauses from old repeated-label triples.

The two upper-loop zeros are distinct. The two lower-loop zeros are also distinct. Their column-minus-row offsets are respectively minus one for the upper zeros, and plus one or zero for the lower zeros, so the two sets are disjoint. Four missing cells contradict crossing count six, which allows exactly three missing cells. Thus a hypothetical target would have at most one two-loop row and at least four rows with one ordinary pair.

This was a useful local restriction during the hand construction attempt. The crossing obstruction below is stronger and makes further phase analysis for this target unnecessary.

## Restriction to four rows

The first four rows of RBRBR, numbered `0,1,2,3`, have colors RBRB in the same physical order as the retained twelve-label seed. Restricting the fifteen-label predicate to their twelve labels gives exactly that old-edge predicate: its tests use only the selected positions' relative order, colors, and columns. Removing row four changes none of those data, including when a label or row is repeated.

Now suppose a legal five-row target link existed. Retain only its pair indicators whose endpoints lie in those first four rows. Every old-triple link clause of the twelve-label seed is also a clause of the fifteen-label seed. The restricted link would therefore be legal. Moreover, its six crossing counts would all still equal six; deleting the fifth row removes no cell from any of those six crossing blocks.

The [all-six crossing theorem](row-all-six-geometry.md), with its [independent PASS review](row-all-six-geometry-review.md), excludes exactly this possibility, independently of internal loops, ordinary pairs, or row masses. Hence it excludes the five-row target. The frozen premise identities are:

| Artifact | SHA-256 |
| --- | --- |
| All-six crossing theorem | `6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe` |
| Full independent review | `9aff73cc0b7ee02b0df180668883cee6dfa36c25467831a47d3a5e335f0b9734` |

Proper principal positive semidefiniteness in (3) supplies a quadratic condition, while the crossing theorem imposes a separate literal condition that this formal matrix cannot satisfy.

The same restriction argument excludes any RBRBR old-pair link with all ten crossing counts six, regardless of its five internal counts. Only the six blocks on the first four rows are needed for the contradiction. This does not extend the four-row unit-score theorem into a five-row score bound and uses no such unproved extension.

The first-four-row choice is not essential. In any finite ordered sequence of homogeneous red/blue rows, take indices `r_0<r_1<r_2<r_3` whose colors are RBRB. Relabel their cells by `(r_j,c)→(j,c)`. This preserves relative order, row equality, columns, and colors in every selected triple, including repeated labels. The full literal predicate, and therefore every link-legality clause, is unchanged. Thus no actual legal link on the larger seed can have all six crossing counts among those four selected rows equal to six. Intervening rows and all pair choices outside the selected rows are irrelevant to this restriction. No arbitrary physical row-permutation symmetry is assumed.

## Scope

The bounded target has a fully checked formal margin and a reviewed restriction obstruction from the new four-row crossing result. This exact five-row realization question is closed by hand. No source model or native execution was prepared or authorized for it.

Crossing patterns without the specified all-six RBRB restriction, color sequences without such an ordered subsequence, changes to the old edge relation, and other extension families remain outside this corollary. The crossing obstruction itself is independent of masses. The argument supplies no ordinary construction above `5/9` and makes no general five-row copositivity claim.
