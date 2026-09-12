# Count-seven endpoint geometry

## Result

For every actual legal old-pair link on the fixed ordered RBRB seed and any three distinct rows r,s,t,

\[
b_{rs}=7,\qquad a_r+a_s=4
\quad\Longrightarrow\quad
b_{rs}+b_{rt}+b_{st}\le17.
\tag{1}
\]

There is no restriction on the third internal count, or on either of the other two crossing counts. The proof classifies the two missing pairs in the seven-block and uses literal loops and ordinary pairs to exclude equality in the nine-triple covering bound.

Consequently, an improving link in the retained four-row route must satisfy the stronger necessary condition

\[
b_{rs}=7\quad\Longrightarrow\quad a_r+a_s\le3.
\tag{2}
\]

Condition (1) is a legality theorem. Condition (2) is improvement-only. Neither excludes every count-seven link or supplies an actual counterexample. The ordinary strict-density objective remains open.

Lacia read the full entry, current report, [joint pair and triangle geometry](row-count-geometry.md), and literal [predicate](row-link-model.py) as text. The two-row classification and same-color endpoint proof were developed by a separate hand analyst, who delegated and independently checked the outside-third orders. The opposite-color proof was developed independently and sent for a separate full hand audit. The complete primary receives an additional [independent review](row-seven-pair-review.md). No mathematical program, source import, enumeration, model generation, native solver, proof checker, or historical arithmetic replay was executed. Only this new note and its authorized review are written; no older file or commit is changed.

## Exact endpoint classification

Normalize the upper endpoint U red, using a column reflection and color exchange if needed. Write L for its actual lower endpoint, and M for the U-to-L Boolean crossing matrix. A cell `ij` joins column i of U to column j of L. All column indices are modulo three. No physical row permutation is used for this normalization.

The crossing count seven means exactly two cells of M are zero. The [joint pair proof](row-count-geometry.md) shows that at most one selected ordinary pair occurs across the two endpoint rows. Selected loops at U and L force distinct zero cells:

\[
U_iU_i:\ M_{i,i-1}=0;
\qquad
L_jL_j:\
\begin{cases}
M_{j-1,j}=0,&L\text{ red},\\
M_{j,j}=0,&L\text{ blue}.
\end{cases}
\tag{3}
\]

If neither endpoint has an ordinary pair, any two-zero set is compatible with precisely the loop subsets permitted by (3). These choices are legal on the induced two-row system: every old triple involving two distinct labels in one row has a missing ordinary internal pair, while every repeated-label clause is exactly a loop rule in (3). There are at most two endpoint loops, so the diagonal sum is at most two.

If exactly one ordinary pair is selected, rotate it to `01`. An upper ordinary pair requires one zero in column 1 and one in column 2, each in rows 0 or 1. A lower ordinary pair requires one zero in row 1 and one in row 2, each in columns 0 or 1. The four respective patterns and all available loops are:

| Ordinary pair | M zero set | Available U loops | Available lower-red loops | Available lower-blue loops |
| --- | --- | --- | --- | --- |
| U: `01` | `01,02` | 0 | 1 | None |
| U: `01` | `01,12` | None | 1,2 | None |
| U: `01` | `02,11` | 0 | None | 1 |
| U: `01` | `11,12` | None | 2 | 1 |
| L: `01` | `10,20` | 1 | 0 | None |
| L: `01` | `10,21` | 1,2 | None | None |
| L: `01` | `11,20` | None | 0 | 1 |
| L: `01` | `11,21` | 2 | None | 1 |

“Available” means any subset may be selected. The table is necessary and sufficient on the induced two-row system, under the stated unique-ordinary-pair premise. It does not assert extension to a third row.

The necessary ordinary-pair witnesses are `U0 U1 L1`, `U0 U1 L2`, or `U1 L0 L1`, `U2 L0 L1` for a lower pair. The all-column witnesses are old directly. Each remaining repeated-column witness has a red highest repeated-column vertex and a predecessor singleton; the final deletion exception is absent. Internally, a red `01` pair forbids loop 1 and a blue `01` pair forbids loop 0. Applying these internal rules and (3) gives exactly the table. Conversely, old triples on the two rows have either a repeated label, the selected ordinary pair and two crossing pairs, or an absent ordinary pair. These are all the clauses just checked.

At diagonal sum four, exactly one ordinary pair and both available loops must be selected. The complete maximal phase list is therefore:

| Endpoint color | Phase | M zero set | Selected ordinary pair | U loops | L loops | `(a_U,a_L)` |
| --- | --- | --- | --- | --- | --- | --- |
| RR | I | `01,02` | U: `01` | 0 | 1 | `(3,1)` |
| RR | II | `01,12` | U: `01` | None | 1,2 | `(2,2)` |
| RR | III | `10,20` | L: `01` | 1 | 0 | `(1,3)` |
| RR | IV | `10,21` | L: `01` | 1,2 | None | `(2,2)` |
| RB | I | `02,11` | U: `01` | 0 | 1 | `(3,1)` |
| RB | II | `10,21` | L: `01` | 1,2 | None | `(2,2)` |
| RB | III | `11,21` | L: `01` | 2 | 1 | `(1,3)` |

## Saturated cover rule

Suppose for contradiction that the three crossing counts sum to eighteen. Every triple in a nine-triple cover then has exactly one missing pair, since the cover partitions all 27 crossing pairs and every old triple requires at least one missing pair.

For actual ordered rows A,B,C whose highest two colors differ, the cover consists of the three same-column and six all-column triples, equivalently all triples with column sum zero. For colors RRB, use the nine predecessor triples

\[
(A_{i-1},B_i,C_i),\quad
(A_i,B_{i-1},C_i),\quad
(A_i,B_i,C_{i-1}).
\tag{4}
\]

The [retained covering proof](row-count-geometry.md) verifies these triples and their pair partition against the full predicate. Reflection with color exchange supplies the corresponding normalized case. All later equality deductions refer to these covers; extra old triples only supply additional legality clauses.

## Same-color endpoint

Both endpoints may be normalized red. The third row is then blue because every three-row support in RBRB is nonmonochromatic. Call the endpoints A,B in their actual order and the third row C. Put `X_ij=L(A_i,C_j)` and `Y_ij=L(B_i,C_j)`.

### Third row outside the endpoints

For C below both endpoints, the order is RRB and the cover is (4). For C above both, the order is BRR and the cover has column sum zero. The following chains contradict saturation for phases I and II. Every M entry used in the final witness is selected under its displayed zero set.

| Actual order and phase | Forced selected or missing cells | Final old triple with all three pairs selected |
| --- | --- | --- |
| A,B,C; I | Cover `A0 B2 C0` gives `Y20=1`; loop B1 gives `Y10=0`; cover `A1 B1 C0` gives `X10=1`. | `A1 B2 C0` |
| A,B,C; II | Cover `A1 B2 C2` gives `X12=1`; pair A01 gives `X02=0`; cover `A0 B0 C2` gives `Y02=1`. | `A1 B0 C2` |
| C,A,B; I | Cover `C1 A0 B2` gives `Y21=1`; loop B1 gives `Y11=0`; same-column cover gives `X11=1`. | `C1 A1 B2` |
| C,A,B; II | Cover `C0 A1 B2` gives `X10=1`; pair A01 gives `X00=0`; same-column cover gives `Y00=1`. | `C0 A1 B0` |

The RRB final triples use all columns. In each BRR final triple, the highest repeated-column vertex is blue C and its singleton is the successor. Its bottom two columns differ, so the final exception does not delete it. The pair witnesses in the second and fourth rows are respectively `A0 A1 C2` and `C0 A0 A1`; the latter has a blue highest repeated-column vertex and successor singleton, with different bottom columns.

Phases III and IV are the transposes of I and II. Interchanging the two red endpoint names, X and Y, and transposing M gives the corresponding chains. This step uses only the following restricted symmetry: when a differently colored third row lies outside two same-colored rows, swapping those endpoint rows preserves the literal three-row predicate. For two-column triples the relevant highest colors are unchanged, and in the above-third case the bottom-column equality is symmetric in the two endpoints. In the below-third case the exceptional opposite-color singleton is bottommost and therefore cannot have equal bottom columns. The equal-color two-row clauses are also invariant under endpoint transposition. No general physical row-permutation symmetry is assumed. The transposed witness chains were checked separately.

### Third row between the endpoints

The actual order is A red, C blue, B red. Fix column j of C and put `S_i=L(A_i,C_j)`, `T_k=L(B_k,C_j)`. The three cover triples incident to C_j partition these six crossing indicators. Saturation therefore requires

\[
\sum_i S_i+\sum_k T_k
=3+\#\{(i,k)\in Z_M:i+k=-j\}.
\tag{5}
\]

Each phase contradicts (5) by the following local constraints. “Forbidden pair” means two indicators cannot both be selected because their endpoint pair is selected and the stated triple is old.

| Phase and column | Required count | Forced zero and forbidden pairs | Maximum count |
| --- | --- | --- | --- |
| I, j=1 | 4 | `T1=0`; forbidden `S1 T0` and `S2 T2` | 3 |
| II, j=1 | 3 | `T1=0`; the other five indicators form the forbidden cycle `S0–S1–T0–S2–T2–S0` | 2 |
| III, j=0 | 3 | `S1=T0=0`; forbidden `S0 T2` and `S2 T1` | 2 |
| IV, j=0 | 4 | `S1=0`; forbidden `S0 T0`, `S0 T2`, `T0 T1` | 3 |

In phase I, the witnesses are `A1 C1 B0` and `A2 C1 B2`. They have a red highest repeated-column vertex and predecessor singleton, and different bottom columns. In phase II, the cycle witnesses in order are

\[
A_0A_1C_1,\quad A_1C_1B_0,\quad A_2C_1B_0,\quad
A_2C_1B_2,\quad A_0C_1B_2.
\]

The third and fifth use all columns. The other triples obey the same red predecessor rule, with the first witnessing the selected internal A pair. A five-cycle has at most two mutually nonadjacent vertices, proving the stated local bound.

In phase III, the witnesses are `A0 C0 B2` and `A2 C0 B1`; the first uses the red predecessor rule and different bottom columns, while the second uses all columns. In phase IV, the three witnesses are `A0 C0 B0`, `A0 C0 B2`, and `C0 B0 B1`. The last has blue highest repeated-column vertex C0 and successor singleton B1; its bottom columns differ. The forbidden pairs form a four-vertex path on `T2,S0,T0,T1`, allowing at most two selected indicators. The only remaining unconstrained indicator is S2. All forced zeros are the direct loop rules. This proves (1) for every same-color endpoint placement.

## Opposite-color endpoint

Normalize U red above L blue and use the three RB phases in the classification. Put `X_ij=L(U_i,T_j)` and `Y_ij=L(L_i,T_j)` for the third row T. Its three positions and two colors are covered by the following three groups.

### T below L, or blue T between U and L

The cover has column sum zero. Endpoint loops force `X_i,i−1=0` and `Y_j,j+1=0`. If T lies between U and L, the two blue rows' equal-color clauses give the same conditions.

* Phase I: the two loops force `X02=Y12=0`. The cover triple `U0 L1 T2` already has two missing pairs, contradicting the exactly-one rule.
* Phase II: the zero `M10` makes the cover triple `U1 L0 T2` force `Y02=1`. The selected ordinary pair L01 and old all-column triple `L0 L1 T2` force `Y12=0`. Cover `U0 L1 T2` then forces `X02=1`. Now `U0 L0 T2` is an old triple with selected pairs `M00,X02,Y02`, a contradiction.
* Phase III: `M11=0` forces `X11=1` in the same-column cover. Loop U2 gives `X21=0`; cover `U2 L0 T1` forces `Y01=1`. The old triple `U1 L0 T1` then has selected pairs `M10,X11,Y01`.

The extra old triples in phases II and III have a red highest repeated-column vertex in U and a predecessor singleton. In either actual row order, the bottom two columns differ, so a potentially exceptional blue-left/red-right orientation does not delete them. No third-row internal edge is used.

### Red T between the endpoints or above U

The actual color order is RRB. The predecessor cover (4) is symmetric in its two red row positions. In the present U,L,T orientation, the third column for M cell `(a,b)` is

\[
k=\begin{cases}
a-1,&b=a,\\
b,&b=a+1,\\
a,&b=a-1.
\end{cases}
\tag{6}
\]

The red endpoint loops give `X_i,i−1=0`, and the lower blue endpoint loops give `Y_j,j=0`.

* Phase I: `M02=0` forces `Y20=1` and `M11=0` forces `X10=1`. The all-column triple `U1 L2 T0` has all three pairs selected, since `M12=1`.
* Phase II: `M10=0` forces `Y01=1`. The lower ordinary pair L01 requires a zero in T-column 1 among `Y01,Y11`, by the old triple `T1 L0 L1`. Thus `Y11=0`, and its cover triple with `M01=1` forces `X01=1`. Loop U2 gives `X21=0`; its cover triple with `M22=1` forces `Y21=1`. The all-column triple `U0 L2 T1` then has selected pairs `M02,X01,Y21`.
* Phase III: loop L1 gives `Y11=0` and its cover triple forces `X01=1`. Loop U2 gives `X21=0` and its cover triple forces `Y21=1`. Again `U0 L2 T1` has all three pairs selected.

The ordinary-pair witness in phase II has red highest repeated-column vertex T1 and predecessor singleton L0, with different bottom columns. All final witnesses use all three columns. The argument is valid in both positions of the red third row.

### Blue T above U

The actual order is blue T, red U, blue L, and the cover has column sum zero.

* Phase I: `M02=0` forces `Y21=1`, and `M11=0` forces `X11=1`. The old triple `T1 U1 L2` has selected pairs `M12,X11,Y21`.
* Phases II and III: `M21=0` forces `Y10=1`. The selected lower blue pair L01 and old triple `T0 L0 L1` force `Y00=0`. The same-column cover, with `M00=1`, forces `X00=1`. The old triple `T0 U0 L1` now has selected pairs `M01,X00,Y10`.

Every extra old triple here has blue highest repeated-column vertex T and successor singleton in blue L. Both occupied-column highest colors are blue, so the final deletion exception is absent. These groups cover both colors in each of the three third-row positions. Thus every opposite-color maximal phase contradicts saturation, completing (1).

## Weighted consequence and limit

Set `C=5J−A`, `d_i=C_ii`, and suppose a seven-block has endpoint diagonal sum four. The existing endpoint bounds give `d_r,d_s≥2`. By (1), every outside row t has

\[
c_{rt}+c_{st}=10-b_{rt}-b_{st}\ge0.
\]

For `h=e_r+e_s`, the endpoint coordinates of Ch are `d_r−2,d_s−2`, also nonnegative. Hence `Ch≥0`. For any nonnegative four-row mass vector x, subtract `m h`, where `m=min(x_r,x_s)`, to obtain a vector u of proper support. The [completed proper-support theorem](row-triple-closure.md) and the exact identity

\[
x^{\mathsf T}Cx=u^{\mathsf T}Cu+2m\,u^{\mathsf T}Ch+m^2 h^{\mathsf T}Ch\ge0
\]

exclude improvement. Combining this with the existing universal bound `a_r+a_s≤4` at crossing count seven proves (2).

The contraction uses no unit-score maximum, score-eighty theorem, determinant filter, or assumption that all four triangles are saturated. In particular it independently excludes the previous formal count-seven target because one of its seven-blocks has endpoint counts three and one. The earlier finite UNSAT proof remains a valid retained result; this hand proof does not replay it.

Lower endpoint sums remain outside (1), and no assertion is made here that every such pair can extend to an actual improving four-row link. The new result supplies a stronger necessary endpoint condition and its exact literal mechanism. No further mathematical execution or resource allocation follows from this note.
