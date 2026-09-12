# Singular proper-face obstruction

## Result

No actual legal old-pair link on the fixed ordered RBRB seed has a three-row face with internal-count multiset `(0,3,4)` and all three crossing counts six. This is a literal legality theorem in every physical three-row support and every assignment of the three internal counts to those rows. It does not use a unit-score bound, a weight choice, or a finite solver result.

The singular formal face has a positive null vector, but the face itself is impossible. In particular, the new formal four-row matrix below and all 24 of its distinct simultaneous row placements are excluded as actual links by this hand theorem. No new native realization attempt is needed to exclude that target.

There is also a general useful criterion. When every proper support is copositive and a three-row face has a null vector positive on the entire face, the full four-row matrix is copositive exactly when the remaining coordinate has nonnegative coupling to that vector. Proper-support copositivity alone cannot supply that sign; the formal matrix gives an explicit countercontrol. For the present target, literal legality supplies a stronger obstruction by excluding its face.

Lacia read the complete [entry](../ENTRY.md), the current [saturation report](../output/row-saturation-report.md), the frozen [one-two-three-four proof](row-one-two-three-four.md), and the literal [old-edge predicate](row-link-model.py). The phase catalogues and unchanged witness tables are reused only after checking their dependence on the formerly positive third-row internal count. Two formerly needed internal choices are replaced by new witnesses below. Independent hand analysts checked the P, E/Q, and E/L branches, and a separate full-note review records the complete audit. No mathematical program, model import, enumeration program, native solver, proof checker, or historical replay was run. No earlier proof or source was edited, and no new execution is allocated here.

## Null-face criterion

Let C be a symmetric matrix of order `n≥2` whose every proper principal matrix is copositive. Let I contain `n−1` indices, let j be the remaining index, and suppose a vector z has positive coordinates on I, zero coordinate j, and

\[
z^{\mathsf T}Cz=0.
\]

Since the face coordinates are all positive, first variations within that face give `C_II z_I=0`: every sufficiently small positive or negative variation of one face coordinate remains in the nonnegative orthant, so the corresponding first derivative must vanish. Put `g=(Cz)_j`. Thus `Cz=g e_j`.

If `g<0`, then for all sufficiently small positive t,

\[
(z+t e_j)^{\mathsf T}C(z+t e_j)=2gt+C_{jj}t^2<0.
\tag{1}
\]

If instead `g≥0`, take any x with nonnegative coordinates and set

\[
\lambda=\min_{i\in I}\frac{x_i}{z_i},
\qquad y=x-\lambda z.
\]

Then y is nonnegative and has a zero face coordinate, hence has proper support. Consequently

\[
x^{\mathsf T}Cx
=y^{\mathsf T}Cy+2\lambda g y_j
\ge0.
\tag{2}
\]

Equations (1) and (2) prove the exact equivalence

\[
C\text{ is copositive}\quad\Longleftrightarrow\quad g\ge0.
\tag{3}
\]

When a zero vector occupies a smaller face, a negative coupling to another coordinate would already violate a proper-support condition. Here the zero occupies an entire codimension-one face, so adding the remaining coordinate uses full support. That distinction is why proper-support closure alone does not force the sign in (3).

## Formal four-row control

The proposed matrices are

\[
A=\begin{pmatrix}
0&7&6&6\\
7&2&5&5\\
6&5&4&6\\
6&5&6&3
\end{pmatrix},
\qquad
C=5J-A=\begin{pmatrix}
5&-2&-1&-1\\
-2&3&0&0\\
-1&0&1&-1\\
-1&0&-1&2
\end{pmatrix}.
\tag{4}
\]

The exact quadratic form is

\[
x^{\mathsf T}Cx
=(x_2-x_0-x_3)^2+(x_3-2x_0)^2+3x_1^2-4x_0x_1.
\tag{5}
\]

Its principal pair determinants in lexicographic support order are `(11,4,9,3,6,1)`, and its triple determinants are `(8,19,0,3)`. Every proper principal matrix is positive semidefinite, with only the triple `023` singular. On that face, the positive kernel vector is `(1,3,2)` in face order, so

\[
z=(1,0,3,2)^{\mathsf T},
\qquad Cz=(0,-2,0,0)^{\mathsf T}.
\tag{6}
\]

Thus (1) becomes `3t²−4t<0` for `0<t<4/3`. The positive vector `(1,1,3,2)` already has value minus one. This confirms that the nonnegative triple-minor filter must retain equality in general; deleting every singular proper face would discard a genuine formal full-support obstruction.

Eliminating the positive definite block on rows two and three, whose determinant is one, gives Schur complement

\[
\begin{pmatrix}0&-2\\-2&3\end{pmatrix}.
\]

Hence `det C=-4`. Direct multiplication also gives

\[
u=(5,3,12,8)^{\mathsf T}>0,
\qquad Cu=-\mathbf1,
\qquad \operatorname{adj}(C)\mathbf1=4u.
\tag{7}
\]

The unit score is 79 and the four crossing triangle sums are `(18,18,18,16)`. Its count-seven endpoints have internal counts zero and two, so it survives the latest endpoint-count restrictions. Three saturated triangles do not imply the all-four-saturated premise of the separate all-six geometry theorem, and that theorem is not used here.

For completeness, the formal construction data are consistent. Final old row cell weights `w=2u=(10,6,24,16)` have sum `S=56` and satisfy `Cw=-2·1`. Each old row contains three cells of its listed weight, and the new-label weight would be one. The retained exact extension identity gives

\[
Q=3S+1=169,
\qquad
K=15S^3+3(5S^2+2S)=2681616,
\]

\[
9K-5Q^3=9S-5=499>0.
\tag{8}
\]

These are conditional arithmetic data. The literal face theorem below excludes every actual link realizing (4), so (8) supplies no accepted template or ordinary-density counterexample.

## Literal convention and exhaustive type

Write columns modulo three and `e_i={i,i+1}`. The count-four row has type P, one ordinary pair and two loops, or type E, two ordinary pairs and no loops. The count-three row has type Q, one ordinary pair and one allowed loop, or type L, all three loops. Denote the empty row by X. The count-zero condition means every internal pair of X is absent.

The [pair-zero rules](row-three-three-four.md) and their phase catalogues follow from the literal old-edge clauses. A selected old triple requires at least one of its three link pairs to be absent. An old triple containing a selected internal ordinary pair or loop therefore imposes a crossing-pair zero as well. Distinct loops in the endpoints force distinct crossing zeros.

Simultaneous cyclic column rotation and reflection with color exchange preserve the old-edge predicate, including its final deletion rule; they do not reorder physical rows. Every three-row restriction of RBRB is nonmonochromatic. Two-digit cells are oriented from the first named endpoint to the second, whether or not that endpoint is higher in the seed. Every saturated crossing block has exactly three zero cells.

The proof divides into P/Q, P/L, E/Q, and E/L, covering all internal types. P/L immediately has five distinct loop-forced zeros and cannot have crossing count six.

## Count-four type P with Q

Normalize P to red with pair `e_0` and loops 0,2. Its saturated block with Q has the established necessary phases

| Q | Pair and loop | P-to-Q zero mask | Order |
| --- | --- | --- | --- |
| Red | `e_1`, loop 1 | `Z={02,01,21}` | Either |
| Blue | `e_0`, loop 1 | `N={02,11,21}` | P above Q |

The saturated block from P to the empty row has mask N or Z when X is red in either order or blue below P. If X is blue above P, the two possibilities are

\[
T=\{00,22,02\},\qquad T'=\{00,22,12\}.
\tag{9}
\]

This empty-row catalogue uses only P's loops and ordinary pair. In the normal positions its two loops force `02,21`, and its pair requires `01` or `11`. In the inverse position, P's loops force `00,22` in X-to-P coordinates, and its pair requires `20` or `21`; transposing gives T or T'. No internal choice in X is imposed in this catalogue.

For normal N/Z masks at both neighbors, the complete [four-corner table](row-three-three-four.md) forces four Q-to-X or X-to-Q zeros `00,02,20,22`. Its witnesses use only selected P-incident cells and the actual ordered colors. P cannot be lowest in this normal regime, and the table covers P highest and middle. Thus it applies unchanged when one leaf is empty.

For inverse T, the all-column old triples

\[
P_2Q_0X_1,\qquad P_1Q_0X_2,\qquad P_1Q_2X_0
\]

force Q-to-X zeros `01,02,20`. Q's mandatory loop 1 supplies a fourth zero: `10` if Q is red above X, `11` if red Q is below blue X, and `12` if blue Q is below blue X. These are precisely the repeated-label clauses checked in the [positive-low proof](row-one-two-three-four.md); none uses an internal pair of X.

For inverse T' and red Q, the all-column triples `P_2Q_0X_1` and `P_1Q_2X_0` force `01,20` in Q-to-X coordinates. If Q is above X, its loop supplies `10`; the selected Q pair `e_1` and old triple `Q_1Q_2X_2` then require `12` or `22`, a fourth zero.

If instead red Q is below blue X, its loop supplies `11`. The former positive-low proof used an ordinary pair in the upper low row at this point, so that step cannot be transferred to an empty row. The replacement is

\[
X_0P_1Q_0.
\tag{10}
\]

Both P-incident pairs are selected under Z and T'. The triple forces Q-to-X zero `00`, outside `01,20,11`. It is old in both possible orders `X_B,Q_R,P_R` and `X_B,P_R,Q_R`: the highest repeated-column vertex is blue X at column zero, and its singleton is the permitted successor column one. The bottom two columns differ, preventing the final deletion.

For inverse T' and blue Q, the order is `X_B,P_R,Q_B`. The three all-column triples `P_2Q_0X_1`, `P_0Q_1X_2`, and `P_1Q_2X_0` force Q-to-X zeros `01,12,20`. Q's selected pair `e_0` and old triple `X_0Q_0Q_1` require `00` or `10`, again a fourth zero. Its blue highest repeated-column vertex permits the successor singleton, and its bottom two columns differ.

Every inverse case therefore has at least four zeros. This completes the P/Q branch without assigning any loop or ordinary pair to X.

## Count-four type E with Q

Normalize E to red with pairs `e_0,e_1`. The complete saturated E-to-neighbor masks in the [positive-low proof](row-one-two-three-four.md) are

\[
\begin{array}{lll}
A=\{12,01,10\},&B=\{12,01,20\},&K=\{12,11,10\},\\
T=\{12,11,20\},&\overline A=\{10,12,21\},&\overline B=\{10,02,21\},\\
V=\{10,02,11\}.&&
\end{array}
\tag{11}
\]

For an empty red neighbor in either order, or an empty blue neighbor below E, the possibilities are A,B,K,T. For an empty blue neighbor above E, they are `overline A,overline B,K,V`. E's two ordinary pairs alone give these catalogues; no positive-count restriction is imposed on X.

Red Q has mask T, pair `e_0`, and loop 0 or 2. Blue Q below E has mask T, pair `e_0`, and loop 1. Blue Q above E has mask V, pair `e_1`, and loop 0 or 2. The following position division is exhaustive.

When E is highest, the triples with named column tuples

\[
(E,Q,X)=(0,1,2),\ (2,2,1),\ (0,2,0),\ (0,0,2)
\]

force Q-to-X zeros `12,21,20,02`, for every permitted X mask and either actual leaf order. The first has all columns. In the others E is the red highest repeated-column vertex and the singleton is its predecessor; differing bottom leaf columns prevent deletion.

When E is in the middle, write the actual order as U,E,D. If U is blue, the tuples

\[
(U,E,D)=(0,0,0),\ (2,2,2),\ (0,2,1),\ (1,0,2)
\]

force UD zeros `00,22,01,12`, whether Q is U or D. The first two have differently colored highest two rows; the last two have all columns. Every required incident pair is selected under the permitted masks.

Otherwise the ordered colors are red,red,blue. If U is Q and D is empty, the empty row may now have masks A or B in addition to K or T. Thus the former positive-count restriction on D cannot be reused. The uniform replacement list is

\[
(Q,E,X)=(1,0,2),\ (2,2,1),\ (2,0,0),\ (0,0,2),
\tag{12}
\]

forcing `12,21,20,02` in Q-to-X coordinates for all four masks. The new witness `Q_2E_2X_1` uses selected `E_2Q_2` under T and selected `E_2X_1` under A,B,K,T. Its highest repeated-column vertex is red Q and its singleton is the predecessor; its bottom two columns differ. The other witnesses have the all-column or red-predecessor checks already displayed in the preceding proof.

If D is Q, its blue phase has mandatory loop 1. The tuples `(U,E,Q)=(0,0,2),(2,0,0),(2,0,1)` force `02,20,21` for every mask of the empty upper row. The same-column old triple `U_1Q_1Q_1` supplies `11`. This step uses Q's actual loop, not an internal choice in X.

When E is lowest, orient the leaf block Q-to-X. The following complete color cases give four zeros for all allowed X masks and either actual leaf order:

| Q, X colors | Named tuples `(Q,X,E)` | Q-to-X zeros |
| --- | --- | --- |
| Red, blue | `000,222,102,210` | `00,22,10,21` |
| Blue, red | `222,000,120,012` | `22,00,12,01` |
| Blue, blue | `010,100,202,022` | `01,10,20,02` |

Two red leaves would make the triple monochromatic. In the mixed-color rows, the first two witnesses have differently colored highest two rows and the last two have all columns. In the blue-blue row, the highest repeated-column vertex is a blue leaf and its singleton is its successor; both occupied-column highest vertices are blue, so deletion cannot apply.

All E/Q cases force at least four crossing zeros. For the particular placement `0=empty_R, 2=E_R, 3=Q_B`, the middle-E argument can be written with physical old labels: `(0,6,11),(2,6,9),(2,6,10),(1,10,10)` force the four distinct missing pairs `(0,11),(2,9),(2,10),(1,10)` after the stated E normalization.

## Three-loop row with E

Normalize L to red. Its loops force the exact L-to-neighbor mask

\[
D=\{02,10,21\}
\tag{13}
\]

unless the neighbor is blue above L, when they instead force the three diagonal zeros. An ordinary-pair neighbor cannot have this exceptional diagonal mask at crossing count six: for any selected pair `e_i`, the all-column old triple `E_iE_{i+1}L_{i-1}` requires an additional off-diagonal zero. Thus the E block always has mask D, and only X can have the exceptional mask.

First suppose both incident L blocks have mask D. L cannot be lowest, since both upper neighbors would then be red, making the triple monochromatic. If the highest two colors differ, the old same-column triples `L_jE_jX_j` force every E-to-X diagonal zero. Otherwise the ordered colors are red,red,blue; use `L_{j-1}E_jX_j`. Its highest repeated-column vertex is red, its singleton is the predecessor, and both occupied-column highest vertices are red. All required L-incident pairs are selected under D.

These three diagonal zeros already exhaust the possible E-X zero budget. But E contains a selected ordinary pair `e_i`, and the all-column old triple

\[
E_iE_{i+1}X_{i-1}
\tag{14}
\]

requires a zero at `(i,i-1)` or `(i+1,i-1)` in E-to-X orientation. Both are off-diagonal. This argument works whether E or X is the upper leaf, so it does not require an ordinary pair in the empty row.

It remains that X is blue above red L, with diagonal L-X zeros. For each i, the all-column old triple

\[
E_iX_{i+1}L_{i-1}
\tag{15}
\]

has both L-incident pairs selected, and therefore forces E-to-X zero `(i,i+1)`. The three forced cells are `01,12,20`.

If X is above E, choose any selected E pair `e_i`. The old triple `X_iE_iE_{i+1}` requires an E-to-X zero at `ii` or `(i+1,i)`, outside those three cells. Its highest repeated-column vertex is blue X and its singleton is the successor. The bottom two E columns differ, preventing the final deletion regardless of E's color.

If E is above X, it must be red, because an opposite-color E above L was already excluded. The order is necessarily `E_R,X_B,L_R`. The old triple

\[
E_iX_iL_{i-1}
\tag{16}
\]

forces E-to-X diagonal zero `ii`. Its red highest repeated-column vertex has a red predecessor singleton, so the final deletion is impossible. The L-incident pairs are selected under its cyclic mask to E and diagonal mask to X. Again a fourth zero is necessary.

The normal and exceptional masks exhaust every E/L case. Together with the P/Q, P/L, and E/Q branches, this proves the stated literal theorem.

## Consequence and remaining mechanism

The principal face `023` of (4) has precisely the forbidden internal counts `(0,4,3)` and three crossing counts six. The theorem covers all row positions, so it excludes all 24 exact placements of the formal matrix; no permutation symmetry of actual seed legality is assumed. This is a new hand explanation for this particular target, not a claim of an executed SAT or DRAT exclusion.

The face criterion (3) remains useful for other singular proper faces. It identifies the exact outside coupling that would need a literal nonnegativity theorem. The present proof establishes no such universal coupling inequality, because its specific face cannot occur at all. It neither excludes every possible singular proper face nor closes every remaining four-row count matrix.

The actual benchmark remains `5/9`, and the ordinary strict-density counterexample objective is unresolved. No candidate receiver was invoked and no finite execution is authorized by this note.
