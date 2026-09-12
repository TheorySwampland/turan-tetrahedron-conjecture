# Count-seven positive endpoint

## Result

For every actual legal old-pair link on the fixed ordered RBRB seed and distinct rows r,s,t,

\[
b_{rs}=7,\qquad a_r>0,\qquad a_s>0
\quad\Longrightarrow\quad
b_{rs}+b_{rt}+b_{st}\le17.
\tag{1}
\]

Here an internal count is the number of selected loops plus twice the number of selected ordinary pairs. This is a literal legality theorem. It has no hypothesis on the third internal count, either other crossing count, row masses, score, or principal matrix.

Together with the retained [necessary saturation](row-large-cross-four.md), every improving link in the fixed four-row route therefore satisfies

\[
b_{rs}=7\quad\Longrightarrow\quad a_ra_s=0.
\tag{2}
\]

The retained [count-three endpoint theorem](row-seven-triangle.md) still gives each endpoint count at most two. Thus the only remaining improving count-seven endpoint types, up to exchanging endpoints, are `(0,0)`, `(0,1)`, and `(0,2)`. The present theorem removes `(1,1)` and `(1,2)`; it does not close those zero-endpoint cases or the whole four-row route.

The [formal B matrix](row-seven-contraction.md) has endpoint counts one and two at its seven-block and two saturated containing triangles. Equation (1) explains its exclusion independently of its other diagonal counts, cofactor calculation, or [verified exact-placement attempt](../output/row-saturation-report.md). It is not a new counterexample construction. The ordinary strict-density objective remains open, with best actual verified density `5/9`.

## Method and preparation

Lacia read the complete entry, current report, literal [predicate](row-link-model.py) as text, and the retained [two-row geometry](row-seven-pair.md), [cover and pair bound](row-count-geometry.md), and [center proof](row-seven-center.md). Separate hand analysts developed the two-loop and ordinary-pair-plus-loop cases, including delegated checks of their exceptional and endpoint placements. This full note receives a separate [independent review](row-seven-wedge-review.md).

No mathematical program, source import, AST processing, formula generation, program enumeration, native solver, proof checker, or historical replay ran. Only this new note and its authorized review are written; older files and commits remain unchanged.

An intermediate ordinary-pair analysis transposed three coordinates in the lower-edge cover clauses. It incorrectly suggested surviving lower phases and a third-count refinement. The separate lower-phase audit detected this error before acceptance; all proposed fixtures and that refinement were withdrawn. The corrected physical witness table below supplies the proof actually retained. A conditional matrix contraction and a separate three-saturated-cover calculation were also checked by hand but are unnecessary for (1); no conclusion here depends on them.

Write a three-row support in its physical order as A,B,C. Columns are in `Z/3Z`. Cyclic column rotation, and simultaneous color exchange with column reflection, preserve the predicate without permuting physical rows. The usual normalized supports have A red and B blue, with C either red or blue. They cover physical supports `012`, `013`, and the reflected/color-exchanged `123`. Their crossing old triples are exactly

\[
a+b+c=0,\qquad (i,i,i-1),\qquad(i,i-1,i).
\tag{3}
\]

The exceptional support `023` is RRB. Its crossing old triples are exactly

\[
a+b+c=2,\qquad\text{the six all-column triples}.
\tag{4}
\]

These complete lists, including the final deletion exception, were derived from the literal predicate in the retained center proof. The relation (3) is symmetric in its two lower crossing roles; (4) is symmetric in all three crossing roles. These observations are about crossing triples. Every internal pair rule used after a change of role is checked separately below.

In either cover, each of the nine first-listed triples uses three pairs, and these triples partition all twenty-seven cross pairs. If the crossing sum is eighteen, there are nine missing pairs, so every cover triple contains exactly one missing pair. We assume this equality for the contradiction proofs. The existing cover bound excludes crossing sums above eighteen.

At a seven-block exactly two cells are missing. The retained joint pair proof implies that its two endpoint rows together contain at most one selected ordinary pair. Therefore positive internal count at both endpoints has only two possibilities:

* Each endpoint contains a selected loop.
* One endpoint contains an ordinary pair and the other a loop.

Additional internal pairs can only add constraints. The next two sections exclude saturation in both cases.

## Two loop

In this section matrix entries equal one when the crossing pair is selected. On a usual support put `M=AB`, `N=AC`, and `P=BC`. The literal loop rules are: an upper red loop i forces cell `i,i−1` missing; an upper blue loop i forces `i,i+1` missing; a lower loop i beneath the same color forces the transpose of that cell; and a lower loop beneath the opposite color forces cell `ii` missing. These rules include every repeated-label clause needed here.

### Usual support

For edge AB, normalize the A loop to column zero and let the B loop be j. Then

\[
Z_M=\{02,jj\},\qquad N_{02}=P_{j,j+1}=0.
\]

Each row of the table contradicts saturation. A final three-digit triple lists its A,B,C columns and belongs to (3).

| j | Consequence of cover equality | Contradiction |
| --- | --- | --- |
| 0 | `M02=0` gives `P21=1`; `P01=0` gives `N21=1` | Old triple `221` has selected `M22,N21,P21` |
| 1 | `N02=P12=0` | Cover triple `012` has two missing pairs |
| 2 | `M22=0` gives `N22=1`; `N02=0` gives `P12=1` | Old triple `212` has selected `M21,N22,P12` |

For edge AC with C red, normalize the A loop to zero. If the C loop is j, then

\[
Z_N=\{02,(j-1)j\},\qquad M_{02}=P_{jj}=0.
\]

| j | Consequence of cover equality | Contradiction |
| --- | --- | --- |
| 0 | `N20=0` gives `M21=1`; `N02=0` gives `P12=1` | Old triple `212` has selected `M21,N22,P12` |
| 1 | `M02=N01=0` | Cover triple `021` has two missing pairs |
| 2 | `M02=0` gives `P21=1`; `P22=0` gives `M22=1` | Old triple `221` has selected `M22,N21,P21` |

For AC with C blue, swapping the two lower blue roles reduces this case to AB. This is the same restricted literal symmetry established in the retained center proof: triples involving the highest red row retain both lower colors and bottom-column equality, while triples avoiding it are monochromatic blue. It does not permute arbitrary physical rows.

For edge BC, normalize the B loop to zero. When C is red with loop j,

\[
Z_P=\{01,jj\},\qquad M_{00}=N_{j-1,j}=0.
\]

| j | Consequence of cover equality | Contradiction |
| --- | --- | --- |
| 0 | `M00=P00=0` | Cover triple `000` has two missing pairs |
| 1 | `M00=0` gives `N00=1`; `N01=0` gives `M02=1` | Old triple `020` has selected `M02,N00,P20` |
| 2 | `P01=0` gives `N21=1`; `P22=0` gives `M22=1` | Old triple `221` has selected `M22,N21,P21` |

When C is blue instead,

\[
Z_P=\{01,(j+1)j\},\qquad M_{00}=N_{jj}=0.
\]

| j | Consequence of cover equality | Contradiction |
| --- | --- | --- |
| 0 | `M00=N00=0` | Cover triple `000` has two missing pairs |
| 1 | `M00=0` gives `N00=1`; `P21=0` gives `M02=1` | Old triple `020` has selected `M02,N00,P20` |
| 2 | `P01=0` gives `N21=1`; `N22=0` gives `M22=1` | Old triple `221` has selected `M22,N21,P21` |

Every pair used in a final contradiction and not derived in its row lies outside the displayed complete two-zero set of the seven-block. The cover triples used for each derived entry are determined uniquely by the two displayed pair columns. All final triples are among the six extras in (3).

### Exceptional support

Name the seven-block endpoint roles U,V and the unused row T; write `M=UV`, `X=UT`, and `Y=VT`, always with the named endpoint coordinate first. The crossing cover is `u+v+t=2`, independently of these role names.

For the two red endpoints, U is the physically upper one. Normalize its loop to zero and let the V loop be j. Then

\[
Z_M=\{02,(j-1)j\},\qquad X_{02}=Y_{j,j-1}=0.
\]

| j | Consequence of cover equality | Contradiction in U,V,T coordinates |
| --- | --- | --- |
| 0 | `X02=Y02=0` | Cover `002` has two missing pairs |
| 1 | `M02=0` gives `Y20=1`; `Y10=0` gives `X10=1` | All-column triple `120` has selected `M12,X10,Y20` |
| 2 | `M12=0` gives `X12=1`; `X02=0` gives `Y02=1` | All-column triple `102` has selected `M10,X12,Y02` |

For a red/blue endpoint pair, U is the upper red endpoint, V the bottom blue endpoint, and T the other red row. The loop rules give

\[
Z_M=\{02,jj\},\qquad X_{02}=Y_{jj}=0.
\]

For physical edge BC, the endpoint-first blocks to T are transposes of the physical AB and AC blocks. The red/red and opposite-color rules give exactly the displayed forced cells after transposition; no internal-rule symmetry is assumed.

| j | Consequence of cover equality | Contradiction in U,V,T coordinates |
| --- | --- | --- |
| 0 | `M00=X02=0` | Cover `002` has two missing pairs |
| 1 | `M02=0` gives `Y20=1`; `M11=0` gives `X10=1` | All-column triple `120` has selected `M12,X10,Y20` |
| 2 | `Y22=0` gives `X12=1`; `X02=0` gives `Y02=1` | All-column triple `102` has selected `M10,X12,Y02` |

These cases complete the two-loop exclusion on all physical supports and endpoint placements.

## Ordinary pair and opposite loop

Normalize the selected ordinary pair to columns `01` by cyclic rotation. For the next two subsections it is convenient to label each cover triple by the columns of the seven-block endpoints. At saturation let its label be X, Y, or Z according to which of its three pairs is missing. These labels are mutually exclusive and exhaustive. For example, writing `Y10` means that the cover cell indexed `10` has label Y, not that a raw crossing-matrix entry equals one. An assertion `X{01,02}` specifies the complete two-cell X set.

### Seven-block touching the highest row

On a usual support name the highest red row A and the seven-block's other endpoint P; let T be the other lower row. Index the cover by `(a,p)`, with `t=−a−p`, and assign X to AP, Y to AT, and Z to PT when that pair is missing. Relation (3) is symmetric in the two lower crossing roles. Its six extra old triples require

| Control cell | Missing-pair disjunction |
| --- | --- |
| `00` | `X00 or Y01 or Z10` |
| `02` | `X02 or Y00 or Z12` |
| `11` | `X11 or Y12 or Z21` |
| `10` | `X10 or Y11 or Z20` |
| `22` | `X22 or Y20 or Z02` |
| `21` | `X21 or Y22 or Z01` |

If A contains the ordinary pair, its complete possible X sets are

\[
\{01,02\},\quad\{01,12\},\quad\{02,11\},\quad\{11,12\}.
\]

The pair toward T also requires `(Y02 or Y11)` and `(Y01 or Y10)`. The first two X phases force Y10, while the `00` extra forces Z10. Phase `{02,11}` makes the `22` extra force Y20 and the `10` extra force Z20. Phase `{11,12}` first forces Y02, then its `22` extra forces Y20 and its `10` extra forces Z20. Each case assigns two different labels to the same cover cell. In fact this highest-pair exclusion did not need a loop at P.

If P contains the ordinary pair and A a loop, the lower-pair rule and available highest loops leave only

| X set | Possible A loop |
| --- | --- |
| `{10,20}` | 1 |
| `{10,21}` | 1 or 2 |
| `{11,21}` | 2 |

The pair toward T requires `(Z00 or Z21)` and `(Z10 or Z01)`. If P is the physical middle blue row, these are the upper-blue ordinary-pair rules; if P is bottom, they are the transposed lower-pair rules beneath the middle blue row. Thus both physical positions have been checked.

The first two phases contain X10. Their `00` extra forces Y01, while the pair requires Z01, a contradiction. In the last phase the A loop at 2 omits AT21 and hence forces Y20. The `10` extra forces Z20 because cell `11` has label X. Again there is a contradiction.

### Seven-block between the lower rows

Now the seven-block is BC in the physical usual order A red, B blue, C red or blue. Index the cover by `(b,c)`, so `a=−b−c`. Labels X, Y, Z indicate missing BC, BA, CA pairs, respectively. The correct extra-clause table, with its literal physical witness, is

| Control cell | Old triple in A,B,C columns | Missing-pair disjunction |
| --- | --- | --- |
| `01` | `101` | `X01 or Y02 or Z11` |
| `12` | `212` | `X12 or Y10 or Z22` |
| `20` | `020` | `X20 or Y21 or Z00` |
| `02` | `002` | `X02 or Y00 or Z12` |
| `10` | `110` | `X10 or Y11 or Z20` |
| `21` | `221` | `X21 or Y22 or Z01` |

If B contains pair `01`, the complete X sets are

\[
\{00,02\},\quad\{00,12\},\quad\{10,02\},\quad\{10,12\}.
\]

Its pair toward the highest red row requires `(Y02 or Y11)` and `(Y01 or Y10)`. The two phases containing X02 force Y11 from the first pair condition; their `01` extra forces Z11. Phase `{00,12}` falsifies its `02` extra directly, because both remaining labels are blocked by X00 and X12.

For the last phase `{10,12}`, a red C has no available loop: an opposite-color lower loop would require a diagonal X cell. A blue C has exactly one available loop, at zero, because its same-color lower-loop cell is `10`. Against the highest red row this loop omits AC00, forcing Z00. The `02` extra forces Y00 because cell `12` has label X. This is a contradiction.

If C contains pair `01`, the complete X sets are

\[
\{00,20\},\quad\{00,21\},\quad\{01,20\},\quad\{01,21\}.
\]

The pair toward A requires `(Z20 or Z11)` and `(Z10 or Z01)`. The two phases containing X20 force Z11 from the first condition, while the `10` extra forces Y11. Phase `{00,21}` has no available B loop, since an upper-blue loop requires one of `01,12,20`. In the remaining phase `{01,21}`, the only possible B loop is at zero. It omits AB00 and forces Y00. The `20` extra forces Z00 because cell `21` has label X. Again the two labels conflict.

This completes every usual support and placement. Reflection with color exchange supplies physical support `123` without a row permutation.

### Exceptional support

Name the ordinary-pair endpoint P, the loop endpoint L, and the third row T. Return to raw selected-pair matrices `X=PL`, `Y=PT`, `Z=LT`; entries equal one when selected. Their crossing cover is `p+l+t=2` and their extras are the all-column triples. The ordinary pair P01 forces the complete seven-block zero sets

\[
U_1=\{01,02\},\quad U_2=\{01,12\},\quad
U_3=\{02,11\},\quad U_4=\{11,12\}.
\]

This rule holds for every actual P position: an upper red pair uses its usual two-column requirements, while a lower pair beneath red uses their transpose in the endpoint-first orientation. In particular a blue bottom pair uses that separately checked transpose.

For U2 and U4, `X12=0` makes cover `P1 L2 T2` force `Y12=1`. The pair P01 and the old all-column triple `P0 P1 T2` then force `Y02=0`. Cover `P0 L0 T2` forces `Z02=1`. The all-column old triple `P1 L0 T2` has selected `X10,Y12,Z02`, a contradiction.

For U3, the zeros `X02,X11` make covers `P0 L2 T0` and `P1 L1 T0` force `Z20=Y10=1`. The all-column triple `P1 L2 T0` has all three pairs selected.

For U1, if L is blue it is bottommost and has no available loop: its repeated-label rule requires a diagonal PL zero. If L is red, its only available loop is at one. This follows from the same-red or transposed upper-red-to-blue loop rule, in each case requiring cell `01` in PL. That red loop forces `Z10=0` toward T in every remaining position and color. Now `X02=0` forces `Z20=1`; cover `P1 L1 T0`, with `X11=1` and `Z10=0`, forces `Y10=1`. The all-column triple `P1 L2 T0` is again unblocked.

These are all four ordinary-pair phases. All internal rules were checked in their physical positions, while only the explicit symmetry of the crossing relation (4) was used to name P,L,T. This completes the ordinary-pair-plus-loop exclusion and proves (1).

## Consequence and remaining case

An improving candidate must put every seven-block in a saturated containing triangle, by the retained contraction and proper-support result. Equation (1) therefore yields (2) immediately. The proof does not require another unit-score premise or a new matrix criterion.

This explains B and every other legal-realization question with a positive-positive seven-block and a saturated containing triangle through one common obstruction. It neither asserts that every remaining count-seven pattern is legal nor excludes a zero-endpoint block. In particular `(0,2)` can have two loops or one ordinary pair at its nonzero endpoint; the opposite endpoint is empty, so neither proof case applies. The next literal question must preserve those candidates or examine a different construction mechanism. No new execution is allocated by this note.
