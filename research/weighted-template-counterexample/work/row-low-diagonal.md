# First low-diagonal row stratum

## Result

Every legal old-pair link on the fixed RBRB seed has a copositive principal matrix `C=5J-A` on any three rows with diagonal-count multiset `(3,4,4)`. This holds on all four row triples and for every position of the row with count three. Consequently every strictly improving link satisfies

\[
\sum_{r=0}^3 a_r\le15,
\tag{1}
\]

and every negative three-row support has selected diagonal sum at most ten. The remaining four-row diagonal pattern `(3,4,4,4)` is not excluded by this note.

Lacia read the full entry, the [row geometry proof](row-count-geometry.md), the [star frontier](row-star-frontier.md), and the literal [old-edge predicate](row-link-model.py). The argument is by hand, with an independent analytic agent checking the pair phases and remaining case coverage. A separate [review](row-low-diagonal-review.md) audits the complete note. No mathematical program, model import, enumeration program, native solver, or proof checker was run. No frozen implementation was changed.

## Exact aggregate obstruction

Let `u` be the row of count three and `v,w` the rows of count four. The established pair inequalities give all three cross counts at most six. Write their nonnegative masses as `x,y,z`, respectively. Their quadratic form is

\[
F=2x^2+y^2+z^2+2pxy+2qxz+2tyz,
\qquad
p=5-b_{uv},\quad q=5-b_{uw},\quad t=5-b_{vw}.
\tag{2}
\]

All three mixed coefficients are integers at least minus one. Precisely the following aggregate pattern is noncopositive:

\[
b_{vw}=6,
\qquad
\{b_{uv},b_{uw}\}\in\bigl\{\{6,5\},\{6,6\}\bigr\}.
\tag{3}
\]

Indeed, if `t≥0`, entrywise domination gives

\[
F\ge2x^2+y^2+z^2-2xy-2xz
=(x-y)^2+(x-z)^2\ge0.
\]

If `t=-1` and `p+q≥0`, either both `p,q` are nonnegative, or, after exchanging y and z, `p=-1,q≥1`. In the latter case

\[
F\ge2x^2+(y-z)^2-2x(y-z)
=(y-z-x)^2+x^2\ge0.
\]

The former case is immediate from `2x²+(y-z)²`. The remaining possibility is `t=-1,p+q≤-1`, exactly (3), and `F(1,2,2)=2+4(p+q)≤-2`.

For example, the formal count matrix

\[
\begin{pmatrix}3&6&5\\6&4&6\\5&6&4\end{pmatrix}
\]

has weighted score 127 at `(1,2,2)`, exceeding `5·5²=125`. It obeys the pair bounds and the cross-triangle bound. This is an aggregate obstruction only, not an actual legal link. The rest of the proof shows that legality forbids exactly the dangerous simultaneous saturations.

## Internal and pair phase

Use cyclic column indices in `Z/3Z`, with `e_i={i,i+1}`. A red row containing `e_i` can have loops only at `i,i-1`; a blue row containing `e_i` can have loops only at `i+1,i-1`. This follows from the repeated-label old triples. The triple with all three columns forbids selecting all three ordinary pairs.

A row of count four is therefore either P, one ordinary pair and two loops, or E, two ordinary pairs and no loops. A row of count three is either L, three loops, or Q, one ordinary pair and one allowed loop. As proved in the [star frontier](row-star-frontier.md), a cross count of six between two count-four rows forces opposite P/E types. If their colors differ, P must be above E.

We retain the pair zero rules from the [geometry proof](row-count-geometry.md). Normalize the upper row to red by reflecting columns and exchanging colors. An upper ordinary pair `e_i` needs a zero in each of columns `i+1,i-1`, within rows `i,i+1`; a lower ordinary pair `e_j` needs a zero in each of rows `j+1,j-1`, within columns `j,j+1`. An upper loop at i forces cell `(i,i-1)` to be zero. A lower loop at j forces `(j-1,j)` when red and `(j,j)` when blue. Distinct loops in either endpoint, and loops in opposite endpoints, force distinct cells. These rules include all color choices through the stated reflection symmetry.

The low type L immediately fails (3). Its three loops and the high P row's two loops force five distinct zeros between them, so `b(L,P)≤4`. It remains to treat Q.

Write

\[
N=\{02,11,21\},\qquad
H=\{20,11,01\},\qquad
Z=\{02,01,21\}.
\tag{4}
\]

These are zero-cell sets; a two-digit cell lists the indicated first endpoint followed by the second. Transposition changes endpoint orientation, not the row order of the seed.

For a saturated Q/P pair, normalize P to red with ordinary pair `e_0` and loops 0,2. The complete necessary possibilities are:

| Q color | Q ordinary pair and loop | Zero set, oriented P to Q | Order restriction |
| :--- | :--- | :--- | :--- |
| Red | `e_1`, loop 1 | Z | Either order |
| Blue | `e_0`, loop 1 | N | P above Q |

To check the table, first put the red P above Q. Its loops already force `02,21`; its ordinary pair requires the remaining zero to be `01` or `11`. A lower red loop can supply only `01`, after which the only possible lower ordinary pair is `e_1`. A lower blue loop can supply only `11`, after which internal admissibility permits only `e_0` with loop 1. In the opposite order, normalize the upper red Q to `e_0` with loop 0 or 2. The three loop-forced zeros must satisfy both ordinary-pair rules. For a lower red P with pair `e_j`, its loop zeros are `(j-1,j),(j+1,j-1)`; testing the three cyclic values of j leaves only Q loop 0 and `j=2`, with zeros `02,12,01`. Rotating once and transposing gives Z. Lower blue P loops would occupy diagonal cells; none of the three choices meets both ordinary-pair rules. Reflection supplies the cases with blue upper Q. This gives exactly the displayed table.

For a saturated Q/E pair, normalize an upper red Q to `e_0`. Either allowed loop, 0 or 2, forces exactly N, and the lower E pairs must be `e_0,e_1`. To see this, the lower E requires all three zero rows. With Q loop 0, cell `02` is forced; the ordinary-pair requirement and the two lower pairs then force `11,21`. With Q loop 2, the only other arrangement worth considering is `01,12,21`, which permits only one lower ordinary pair; hence again only N survives.

If red E is above Q, normalize its pairs to `e_0,e_1`. Its three zeros must occupy every column: `12` in column two, `01` or `11` in column one, and `10` or `20` in column zero. A lower ordinary pair can only be `e_0`; its row requirements force `20,11`, so the zero set is `Nᵀ`. A lower red Q may have loop 0 or 2. A lower blue Q instead has `e_0` and loop 1, since `11` is the sole available diagonal zero. This last case is the inverse-color exception. It cannot be justified by adding Q's missing loop, since that would force a new zero at `22`.

## Q saturated with P

Assume `b(P,E)=b(P,Q)=6`. Normalize P as red `e_0`. Then E has pairs `e_0,e_1`, its P-oriented zero set is N, and Q has loop 1 with P-oriented zero set N or Z by the preceding table.

Every actual three-row restriction of RBRB is nonmonochromatic. P cannot be lowest, because each differently colored saturated neighbor must lie below P. Write the three rows in increasing order as A,B,C.

If P is highest and the next row is blue, the old triples

\[
P_0B_0C_0,\quad P_1B_0C_2,\quad
P_1B_2C_0,\quad P_2B_2C_2
\]

force the four leaf-block zeros `00,02,20,22`. The first and fourth are same-column old triples with different highest colors; the other two have all columns. The P-incident pairs are selected under both N and Z.

If P is highest and the next row is red, the ordered colors are RRB. Use instead

\[
P_2B_0C_0,\quad P_1B_0C_2,\quad
P_1B_2C_0,\quad P_1B_2C_2.
\]

They force the same four zeros. In the repeated-column triples the highest repeated-column vertex is red and the singleton is its predecessor. The singleton's highest color is red, so the final old-edge exception does not remove either triple.

If P is in the middle, its higher neighbor must be red and its lower neighbor blue. The four old triples

\[
A_0P_2C_0,\quad A_0P_1C_2,\quad
A_2P_1C_0,\quad A_2P_1C_2
\]

again force `00,02,20,22`, by the same predicate cases. All required pairs are selected for either assignment of Q and E to the leaves and for both N and Z.

Q's loop 1 forces one more leaf-block zero incident to its column 1, regardless of its color or whether it is the upper or lower leaf. This zero is outside the four corners. Consequently

\[
b(P,E)=b(P,Q)=6\quad\Longrightarrow\quad b(Q,E)\le4.
\tag{5}
\]

## Q saturated with E

Now assume `b(P,E)=b(Q,E)=6`. The following cases exhaust the necessary pair phases and establish `b(P,Q)≤4` throughout. The color notation records row order, not a freely chosen permutation. Reflecting columns while exchanging colors is used to normalize the highest row to red in the normal cases.

### Normal phase

Red leaves have ordinary pair `e_0`; blue leaves have `e_1`. P has loops 0,2; Q has one of these loops. E has ordinary pairs `e_0,e_1`. A leaf-to-E zero set is N for a red leaf and H for a blue leaf.

* In `(P_R,Q_R,E_B)` or `(Q_R,P_R,E_B)`, write the top leaves as A,B. Both incident blocks to E have zero set N. The old triples `A_0B_2E_0`, `A_1B_1E_0`, `A_1B_2E_0`, `A_2B_0E_0`, and `A_2B_1E_0` force the five leaf zeros `02,11,12,20,21`. Every incident pair to E's column zero is selected. The two triples with three columns are old immediately. The repeated-column rule permits the other three. For `A_1B_1E_0`, the possible final color exception fails because the bottom two columns are different; in the other repeated-column cases the highest singleton is red.
* In `(P_R,Q_B,E_R)` or `(P_R,Q_B,E_B)`, P's loops force leaf zeros `02,21`. The same-column old triples `P_0Q_0E_0` and `P_2Q_2E_2` force `00,22`, since the two highest rows have different colors and their incident pairs are selected under N and H. P's ordinary pair then requires another zero in `01` or `11`.
* In `(Q_R,P_B,E_R)` or `(Q_R,P_B,E_B)`, P's loops force `00,22` in the Q-to-P block. The all-column old triple `Q_2P_1E_0` forces `21`. Q's ordinary pair requires a zero in each of columns one and two within rows zero and one. Neither requirement is met by those three existing zeros, so two more distinct zeros are necessary.
* In `(P_R,E_B,Q_B)`, the blocks PE and EQ have zero sets N and `Hᵀ`. P's loops force `02,21`; the old triples `P_0E_0Q_0` and `P_2E_2Q_2` force `00,22`; and P's ordinary pair requires `01` or `11`.
* In `(Q_R,E_B,P_B)`, the blocks QE and EP have zero sets N and `Hᵀ`. P's loops force `00,22`; the all-column old triple `Q_2E_0P_1` forces `21`; and Q's ordinary pair requires the same two additional zeros as in the third case.

These are eight normal ordered cases, counting the alternatives explicitly. There is no normal E-highest case: a P below E must have its color, while the other row must have the opposite color and would be an exceptional lower Q. The other omitted E-middle orders either violate P-above-E for opposite colors or are exceptional.

### Inverse-color phase

Normalize E as red with pairs `e_0,e_1`. Q is blue with `e_0`, loop 1, and E-oriented zero set `Nᵀ`. The following four cases exhaust the possible P position and color. Each row lists three zeros forced directly by the P and Q loops and two more forced by the displayed old triples.

| Ordered rows | Other saturated block | Loop-forced zeros in the P/Q leaf block, oriented by row order | Two old triples and their further forced zeros |
| :--- | :--- | :--- | :--- |
| `P_R,E_R,Q_B` | PE has N | `02,21,11` | `P_1E_0Q_2 → 12`; `P_2E_0Q_0 → 20` |
| `E_R,P_R,Q_B` | EP has `Nᵀ` | `02,21,11` | `E_0P_1Q_2 → 12`; `E_0P_2Q_0 → 20` |
| `P_B,E_R,Q_B` | PE has H; P has `e_1`, loops 0,2 | `01,20,21` | `P_0E_0Q_0 → 00`; `P_2E_2Q_2 → 22` |
| `E_R,Q_B,P_R` | EP has `Nᵀ` | `12,00,22` | `E_0Q_0P_2 → 02`; `E_0Q_2P_0 → 20` |

All displayed incident pairs are selected under the listed zero sets. The all-column triples and different-highest-color same-column triples are old directly. Every remaining triple has a red highest repeated-column vertex and its predecessor singleton. When blue-left/red-right colors occur in the last row, the bottom two columns differ, so the final deletion rule does not apply. The five forced zeros in each case are distinct.

Combining the normal and exceptional cases gives

\[
b(P,E)=b(Q,E)=6\quad\Longrightarrow\quad b(P,Q)\le4.
\tag{6}
\]

Every row triple of RBRB, and every position of its count-three row, is covered by (5), (6), or the type-L argument. They exclude (3), proving the claimed copositivity.

## Necessary diagonal loss and remaining support

A row with count five has nonnegative entries in its C row by the established ordered pair bound. Removing its mass cannot increase the quadratic form. A minimal negative support therefore has no count-five row. Supports of sizes one and two are excluded by the retained pair theorem.

A negative three-row support has diagonal counts at most four. The [star frontier](row-star-frontier.md) excludes `(4,4,4)`, and this note excludes `(3,4,4)`, so its diagonal sum is at most ten. Its one omitted row can contribute at most five, proving total sum at most 15 in this case. A minimal four-row negative support already has diagonal sum at most 15 by the star frontier. This proves (1) without asserting a universal bound on arbitrary legal links.

The five-support criterion still governs the remainder. In particular, `(3,4,4,4)` could have a negative direction requiring all four coordinates even though each of its three-row restrictions is now copositive. This note neither closes that case nor supplies a literal improving link. Its substantive gain is that the first diagonal loss to three cannot produce an improvement on a three-row support, and the necessary total diagonal loss increases by one.
