# Row support report

## Result

The ordinary Turán counterexample objective remains open. No actual simple tetrahedron-free family with limiting density above \(5/9\) has been constructed. The hand-proof batch closes every proper row support in the fixed four-row RBRB extension route and reduces its remaining constructive question to a full four-row determinant and cofactor condition.

The route retains the twelve-label ordered seed, equal cell weights within each row, an arbitrary old-pair link to one new label, and omission of outgoing repeated-new-label edges `xxi`. If A is its row-count matrix and `C=5J-A`, every actual legal principal matrix of order at most three is now copositive. An improving link must therefore use all four row masses positively and satisfy

\[
0\le a_r\le4,\qquad \sum_r a_r\le13.
\tag{1}
\]

These are necessary conditions for improvement, not inequalities imposed on every legal non-improving link. The [complete assembly](../work/row-triple-closure.md) states the precise dependency chain. The four-row remainder is not closed.

## Hand-proof reduction

The [star compression theorem](../work/row-star-compression.md) first extends the diagonal-four exclusion to any finite number of homogeneous ordered red/blue rows. A negative wedge forces its leaf coefficient to be at least one. Moving mass between those leaves makes the quadratic form concave along the transfer, so one endpoint removes a positive coordinate without increasing the value. Repetition reduces the negative graph to a matching, where the form is nonnegative. Thus every legal link with all diagonal counts in `{4,5}` is non-improving in arbitrary dimension. This argument needs no unit-score bound.

For three rows, the [deficit classification](../work/row-triple-deficit.md) makes the continuous mass question exact and finite. Under the established pair and triangle inequalities, copositivity is equivalent to nonnegativity on the six permutations of `(6,5,2)`. Each vector has total mass 13 and equality score 845; any negative aggregate has one of these scores at least 847. The proof also shows that a cross count at least seven cannot create a three-row improvement under those inequalities.

After the earlier `(4,4,4)` and `(3,4,4)` exclusions, only the following literal cases remained. They are all closed by the new phase and old-triple proofs:

| Diagonal multiset | Required negative aggregate pattern | Literal proof |
| :--- | :--- | :--- |
| `(2,4,4)` | High-high cross count six; low-high counts `{6,5}` or `{6,6}` | [Two-four-four](../work/row-two-four-four.md) |
| `(0,4,4)`, `(1,4,4)` | The same pattern | [Zero-or-one and two count-four rows](../work/row-zero-one-four-four.md) |
| `(3,3,4)` | All three cross counts six | [Three-three-four](../work/row-three-three-four.md) |
| `(1,3,4)`, `(2,3,4)` | All three cross counts six | [One-two-three-four](../work/row-one-two-three-four.md) |

These proofs retain physical row order and cover every placement of the counts in all four RBRB row triples. They handle the missing loops and the inverse-color phases directly. Renaming coordinates in an aggregate classification does not supply a symmetry of the ordered seed. Count-five rows reduce to the retained two-row theorem because their incident deficit entries are nonnegative. The classification and literal exclusions therefore exhaust all proper supports; running the six weighted three-row tests would add no new search coverage.

The four-row [second-loss proof](../work/row-second-loss-four.md) closes `(2,4,4,4)` without a score premise and `(3,3,4,4)` under the lower-score cutoff. Together with the [first-loss proof](../work/row-first-loss-four.md) and star theorem, it excludes all four-row diagonal sums above 13.

One reviewed correction in the second-loss argument is material. The three-row copositivity theorem alone does not force a positive leaf deficit when a count-three center is joined by two count-six blocks to count-four leaves: the formal profile with leaf cross count five has the copositive form `(x-y)²+(x-z)²`. No actual legal realization of that formal profile is asserted. The corrected proof uses the explicit score bound in the affected low-centered star, four-cycle, and alternating-path cases to obtain the missing positive nonedge contribution. It does not infer that contribution from three-row copositivity alone.

Two retained finite premises complete the unrestricted actual-link conclusion. The [checked unit maximum of 80](../work/row-link.md) gives score at most 79 in the odd-score `(3,4,4,4)` stratum. For `(3,3,4,4)`, scores above the lower-score cutoff leave only 80, and the separately checked [score-80 row-mass theorem](row-mass-report.md) proves copositivity there. These premises were not rerun during the hand-proof batch. With all proper supports closed, a count-five row cannot occur in a negative full-support vector, and the four excluded high-sum multisets give (1).

## Remaining exact construction criterion

The [four-support theorem](../work/row-four-support.md) was proved conditionally on proper-support copositivity; the complete assembly supplies that premise for this seed. An actual legal link improves for some row masses exactly when

\[
D=\det C<0,
\qquad v=\operatorname{adj}(C)\mathbf1>0
\quad\text{componentwise}.
\tag{2}
\]

An improving candidate must also have strictly positive principal pair determinants and nonnegative principal triple determinants. In row counts, the pair conditions are

\[
(5-b_{ij})^2\le(5-a_i)(5-a_j)-1.
\tag{3}
\]

They restrict both signs of the mixed deficit. In particular, any two count-four rows in a remaining candidate have cross count exactly five. The triple determinant inequalities must remain non-strict. These filters are necessary for improvement, rather than universal legality constraints.

For the canonical positive integer vector v, put `S=∑v_i`. The identity `Cv=D1` gives exact link excess `|D|S`. Giving every old cell in row i mass `2v_i` and the new label mass one yields

\[
Q'=6S+1,
\qquad
9K'-5(Q')^3=(108|D|-90)S-5\ge67.
\tag{4}
\]

Each cofactor row sum is at most 3000, so this construction has total mass at most 72001. Determinant magnitude at least two permits old multiplier one instead. These are constructive bounds for a legal satisfying link, not a mass enumeration or an existing counterexample.

## Formal target and literal obstruction

The following aggregate survives the reduced matrix conditions:

\[
A_*=
\begin{pmatrix}
2&6&6&4\\
6&4&5&6\\
6&5&4&6\\
4&6&6&3
\end{pmatrix},
\qquad
\det(5J-A_*)=-1,
\qquad
\operatorname{adj}(5J-A_*)\mathbf1=(3,8,8,6)^{\mathsf T}.
\]

Its unit score is 79. All principal pairs of `5J−A_*` are positive definite; that deficit matrix's four principal triple determinants are `(1,2,2,0)`. At masses `(3,8,8,6)`, the link numerator is 3150 and the exact excess is 25. If an actual legal pair assignment realizes this matrix, the multiplier-two extension would have

\[
Q=151,\qquad K=1912800,\qquad 9K-5Q^3=445.
\tag{5}
\]

These numbers describe a formal target whose legal realization is now excluded. The new [count-three centered equality obstruction](../work/row-low-centered-equality.md), with [full independent review](../work/row-low-centered-equality-review.md), proves

\[
a_U=3,\quad a_A=a_B=4,\quad b_{UA}=b_{UB}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\tag{6}
\]

It covers both internal types of the count-three center, every pair of high-row types, and every physical row placement. Five high-to-high missing pairs follow from loop constraints and explicit old-triple witnesses. A draft witness with an absent incident pair was rejected and replaced before the complete table passed independent review; the proof retains that correction.

The formal target violates (6): its count-three row has both required counts six, but the high-to-high count is five. Every simultaneous placement contains that same forbidden triple. Thus all twelve exact target profiles are impossible. This is a literal legality result stronger than the earlier three-row copositivity theorem. The formal singular triple still demonstrates why a general matrix criterion cannot require strictly positive triple determinants; its nonrealizability does not invalidate that matrix-theorem control.

## Remaining diagonal boundary

The [third-loss proof](../work/row-third-loss-four.md), with [independent review](../work/row-third-loss-four-review.md), closes the entire `(1,4,4,4)` and `(2,3,4,4)` strata without a unit-score premise. Under a putative negative value, the strict pair-minor theorem makes the count-four principal block an identity matrix. In the first stratum, completing three squares immediately gives a nonnegative lower form. In the second, (6) allows the count-three row at most one negative coupling to the two high rows. Completing the high-coordinate squares leaves a copositive two-variable form; if the low-to-low coefficient is minus one, the established `(2,3,4)` exclusion prevents a shared negative high neighbor.

The reduced two-variable matrix need not be positive semidefinite when its positive mixed entry is large. The proof uses an entrywise lower bound on nonnegative masses in that branch and an actual positive definite matrix in the other. A missing plus sign between two squares was corrected during independent review before freezing the note.

At total internal count thirteen, the complete list was `(1,4,4,4)`, `(2,3,4,4)`, and `(3,3,3,4)`. Thus **only `(3,3,3,4)` remains at that boundary**. This does not establish a global bound of twelve. That remaining type and smaller diagonal sums are neither known improving examples nor covered by the present exclusions. Their literal constraints, together with the reduced full-support criterion, are the concrete next question; a larger mass grid would not address the missing legality mechanism.

## Prepared attempt retired before execution

The [allocation and final decision](../work/row-four-anchor-experiment.md) record a prepared realization attempt for the twelve distinct target placements. Physical row permutation was never assumed to preserve seed legality. The source retains the 1188-variable, 4121-clause base and adds exact-profile selectors, for expected dimensions of 1200 variables and 4362 clauses. Full [static source review](../work/row-four-anchor-source-review.md) passed, covering ninety-nine dependency pins, the focused suffix-preflight source, the complete candidate receiver, and resource admission. The six-file preparation was frozen in commit `4fde1bb`.

The allocation was 16 aggregate CPU seconds and 200000000 bytes, with one prescribed preflight, one CaDiCaL call, and at most one conditional DRAT check. Before either execution stage, the parallel literal proof established (6). The root read the complete proof and independent review and retired the now-closed target. There was no dependency setup, mathematical preflight, model generation, model import, native solver, proof checker, candidate decoder, literal receiver, or old arithmetic replay. No generated CNF, runtime source archive, command timer, or native result exists for this attempt. Static readiness is the only program-review PASS; it is not a runtime verification.

The mathematical execution count is zero, with no measured mathematical CPU/RSS interval. Reading, source preparation, metadata hashing, and commits still incurred ordinary tool costs; they are not called cost-free work. The unused sixteen-second allocation does not justify another identical campaign or automatically fund a different target. The retained [ledger](../work/row-support-ledger.json) pins the proof and prepared-source record. No execution review or native UNSAT claim is made.

## Review and commit record

Every new principal proof has a separate full hand review. Source readiness and the final [report assembly](../work/row-support-report-review.md) receive independent reviews with explicitly different scopes. The prepared source remains unchanged after its freeze. The root commits exact frozen paths within this research unit and preserves concurrent work.

| Commit | Frozen batch |
| --- | --- |
| `7555e3c` | Arbitrary-row star compression |
| `aed5c72` | Three-row `244` and `334` exclusions |
| `0410bec` | Complete three-row deficit classification and six masses |
| `0265810` | Unrestricted third-row interior around a saturated high pair |
| `4cd8d5b` | Four-row second diagonal loss |
| `6a3b0e5` | Last three-row strata and conditional full-support criterion |
| `558da2b` | Complete proper-support assembly |
| `4fde1bb` | Static exact-anchor source preparation, held before execution |
| `7fe9671` | Stronger count-three centered literal equality obstruction |
| `0868c11` | Four-row `1444` and `2344` closure |

The new results close every proper support of one fixed-seed extension route and give an exact full-support construction criterion. They do not prove that every four-row RBRB matrix is copositive, and they do not settle the original ordinary-density problem. The actual counterexample objective above \(5/9\) remains open.
