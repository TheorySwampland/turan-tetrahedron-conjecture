# Large-cross row report

## Result

The actual best density remains `5/9`; no ordinary simple tetrahedron-free family with strictly larger limiting density has been constructed. The new hand proofs strengthen the remaining construction conditions in the fixed four-row RBRB route to

\[
0\le a_r\le4,\qquad \sum_r a_r\le12,
\qquad b_{rs}\le7.
\tag{1}
\]

These are necessary conditions for an improving link, not universal cutoffs for every legal link. The route retains the twelve-label equality seed, equal weights within each row, an arbitrary old-pair link to one new label, and omission of repeated-new-label edges `xxi`. Its four-row remainder is still open.

A new formal count-seven matrix survives the general aggregate inequalities and principal tests used here. One proof-checked finite attempt has now excluded all 24 of its exact row placements as actual legal links, with independent execution-artifact review PASS. The exclusion concerns that matrix only; the lower-diagonal, count-at-most-seven remainder remains open.

## New hand reduction

The [high-centered literal theorem](../work/row-high-centered-equality.md), with [independent review](../work/row-high-centered-equality-review.md), proves

\[
a_A=a_B=3,\quad a_H=4,\quad b_{AH}=b_{BH}=6
\quad\Longrightarrow\quad b_{AB}\le4.
\tag{2}
\]

It covers every physical three-row support and center position, both count-four internal types, and both count-three internal types. Explicit old-triple and loop clauses force five missing leaf pairs. The earlier copositivity theorem alone allowed the singular leaf count five; the stronger conclusion follows from literal legality.

The [last diagonal-thirteen proof](../work/row-three-three-three-four.md), with [full review](../work/row-three-three-three-four-review.md), uses (2) to close `(3,3,3,4)`. Its deficit diagonals are `(2,2,2,1)`, and every negative mixed coefficient is minus one. Grouping cases by the degree of the count-four row gives explicit nonnegative square decompositions. The sole case needing the unit-score premise is a negative low-row triangle with the high row attached to one vertex. The checked [unit maximum eighty](../work/row-link.md) and odd score force a positive high-row nonedge, supplying the last square decomposition. This stratum does not need the score-80 copositivity theorem.

The prior [third-loss proof](../work/row-third-loss-four.md) already closed `(1,4,4,4)` and `(2,3,4,4)`. These and `(3,3,3,4)` exhaust the previous sum-thirteen boundary, so the necessary total becomes twelve. The earlier bound and its explicitly retained finite premises remain part of the dependency chain; they were not rerun.

The independent [large-cross proof](../work/row-large-cross-four.md) and [review](../work/row-large-cross-four-review.md) prove that every actual link containing cross count eight or nine is non-improving. If `c_ij=5-b_ij=-p` with `p≥3`, the pair bounds give `d_i,d_j≥p`, while each triangle bound gives `c_ik+c_jk≥p-3≥0`. Thus, for `h=e_i+e_j`, the vector `Ch` is nonnegative. Subtracting `min(x_i,x_j)h` from any nonnegative mass vector reaches a proper support, and every removed quadratic term is nonnegative. Proper-support copositivity finishes the argument. No unit-score or positive-semidefinite premise is needed for this contraction.

The same argument supplies an exact condition on the remaining count-seven edges: every such edge in an improving candidate must lie in a saturated triangle,

\[
b_{ij}+b_{ik}+b_{jk}=18,
\qquad \{b_{ik},b_{jk}\}\in\bigl\{\{5,6\},\{4,7\}\bigr\}.
\tag{3}
\]

Otherwise its endpoint contraction would again reduce to proper support. This saturation condition is also improvement-only.

## Exact construction criterion

The retained [complete proper-support closure](../work/row-triple-closure.md) proves that every actual principal matrix of order at most three is copositive. Therefore a negative direction must use all four row masses positively. The [full-support theorem](../work/row-four-support.md) applies with its previously conditional premise now supplied:

\[
C\text{ is noncopositive}
\quad\Longleftrightarrow\quad
D=\det C<0,
\quad v=\operatorname{adj}(C)\mathbf1>0.
\tag{4}
\]

Here `C=5J-A`. An improving candidate must have strictly positive principal pair determinants and nonnegative principal triple determinants; the latter inequalities must retain equality. These are candidate filters, not universal legality conditions.

For an actual legal satisfying link, the positive integer vector v obeys `Cv=D1`. Writing `S=∑v_i`, old cell masses `2v_i` and new-label mass one give

\[
Q=6S+1,
\qquad 9K-5Q^3=(108|D|-90)S-5\ge67.
\tag{5}
\]

The conservative total-mass bound is 72001. Criterion (4) and this conversion do not supply the missing legal link.

## Formal count-seven target

The new exact aggregate is

\[
A_*=
\begin{pmatrix}
3&7&5&6\\
7&0&6&5\\
5&6&3&7\\
6&5&7&1
\end{pmatrix},
\qquad
\det(5J-A_*)=-1,
\qquad
\operatorname{adj}(5J-A_*)\mathbf1=
\begin{pmatrix}57\\35\\62\\45\end{pmatrix}.
\tag{6}
\]

Its unit score is 79, its internal-count sum is seven, and all four triangle cross sums are eighteen. It obeys the endpoint and joint pair inequalities. Every proper principal is positive definite: its pair determinants are `(6,4,7,9,20,4)` and its triple determinants are `(10,19,6,16)` in lexicographic support order. No count-four row is present, so the count-four equality obstructions do not apply. At the smaller mass vector `(5,3,5,4)`, the deficit form is already minus one.

Thus this is a formal full-support obstruction to closing the route with the existing aggregate conditions. It is not an actual legal link. The matrix has no nontrivial simultaneous row-column symmetry, giving 24 distinct placements in the fixed physical row order; that order is not treated as a legality-preserving permutation symmetry.

For the canonical vector in (6), `S=199` and `W(v)=198204`. If a legal realization is supplied, old cell masses `(114,70,124,90)`, each repeated across three columns, and new-label mass one would yield

\[
Q=1195,
\qquad K=948050328,
\qquad 9K-5Q^3=3577>0.
\tag{7}
\]

These exact values are formal construction data for a target whose actual realization is now excluded by the finite proof check below. They do not constitute an ordinary-density counterexample.

## Realization attempt

The [new allocation](../work/row-large-anchor-experiment.md) is separate from the previous twelve-profile attempt, which was retired without execution after a hand exclusion. The [static source review](../work/row-large-anchor-source-review.md) passes the new model, focused preflight, complete candidate receiver, source manifest, and resource contract.

The model preserves the actually preflighted 1188-variable, 4121-clause base and adds 24 exact-profile selectors. Their 457 clauses give the observed dimensions 1212 variables and 4578 clauses. The new high-centered, internal-sum-twelve, and maximum-cross-seven results were not added to this base; the exact target already has internal sum seven and maximum cross count seven. Synthetic suffix controls test the exact-count encoding and make no legal-primary claim. The reserved SAT branch requires complete CNF reconstruction and the literal template receiver.

The allocation is 16 aggregate CPU seconds, 200000000 bytes of memory, and 20000000 bytes per output file. It permits one focused preflight, one CaDiCaL call, and at most one conditional DRAT check, sequentially, with no automatic retry. Complete-command timings overlap body timings and must not be added to them. The recorded memory bound is a conservative sum of process peaks, not a simultaneous operating-system measurement.

## Execution outcome

Root completed exactly one [preflight](../work/row-large-anchor-preflight-run.json), status `PASS`, followed by exactly one [pilot](../work/row-large-anchor-pilot-run.json), status `UNSAT_VERIFIED`. The preflight checked 24 correct selectors, 24 all-false selector controls, 552 wrong selectors, 456 single-count perturbations, and 24 formal arithmetic controls. It called no native solver or candidate receiver.

The pilot made one CaDiCaL call, which returned clean exit 20, and one DRAT-trim call, which returned clean exit zero with the exact verification line `s VERIFIED`. The complete retained trace and unchanged CNF passed the proof check. Thus all 24 exact placements of (6) are excluded within the fixed-seed route. No candidate decoder or literal receiver ran; no dependency setup, historical mathematical replay, retry, or additional campaign occurred.

The retained CNF has 1212 variables and 4578 clauses, with SHA-256 `cb9251a759c87f5b2499011f4f496e9474e288120f9c923297f29c28f4692edc`. Its 161489-byte complete DRAT trace has SHA-256 `972413a124bfcb2f4c545e7b3cc8f3001cd5f2d8039494429cb318b8bc2356c9`. The [frozen source manifest](../work/row-large-anchor-source.json) pins the source batch and dependencies; both stages archive the same three new sources.

External complete-command CPU was 0.18 seconds for preflight and 0.17 for pilot, totaling **0.35 seconds** at the timers' displayed precision. The combined recorded body CPU was **0.270061 seconds**; it overlaps the complete-command intervals and is not added to them. The conservative mathematical-process RSS bound was **133758976 bytes**, below the 200000000-byte allocation. This sum-of-peaks bound covers the controller, one native child, and one monitor; it is not a simultaneous operating-system peak and excludes outer launchers. Both final resource guards passed.

The full independent [execution review](../work/row-large-anchor-execution-review.md) is **PASS**. It confirms source and artifact identity, the complete native proof chain, invocation counts, resources, and exact exclusion scope without a mathematical rerun. The [ledger](../work/row-large-cross-ledger.json) pins the final proof, source, execution, and report records. The successful finite exclusion does not exclude every count-seven profile or every link with diagonal counts `(3,0,3,1)`. The remaining structural questions concern saturated count-seven triangles and full four-row matrices with internal-count sum at most twelve. No further execution is allocated by this result.

## Frozen proof batch

| Commit | Scope |
| --- | --- |
| `6d5aef9` | High-centered literal equality theorem and large-cross reduction with the formal count-seven target |
| `4df0fce` | Last diagonal-thirteen stratum and necessary internal-count bound twelve |
| `789b118` | Static exact count-seven realization source and review |
| `cbd3b52` | Complete execution evidence, independent audit, and allocation outcome |

The report was assembled by reading the complete new proofs and independent reviews. No mathematical program, import, solver, checker, or old arithmetic replay was executed for this writing task. The unchanged actual benchmark is `5/9`; the finite realization attempt cannot by itself close every remaining four-row profile or settle the original conjecture.
