# Two-four-four row support

## Result

Every actual legal old-pair link on the fixed RBRB seed has a copositive principal matrix `C=5J-A` on any three rows with diagonal-count multiset `(2,4,4)`. All four row supports and all positions of the count-two row are covered. This theorem needs no unit-score premise.

Together with the [first four-row loss theorem](row-first-loss-four.md), it removes `(5,4,4,2)` from the remaining total-diagonal-15 boundary. The only remaining possible improving multiset on that boundary is `(5,4,3,3)`. This is a necessary reduction, not a claim that the remaining pattern is realizable or improving.

Lacia read the full exploration entry, the [low-diagonal proof](row-low-diagonal.md), the [four-row continuation](row-first-loss-four.md), and the literal [old-edge predicate](row-link-model.py). The proof is by hand. An independent analytic agent developed the two-loop case and checked both ordinary-pair cases, with a bounded child checking exceptional orders. A separate [full-note review](row-two-four-four-review.md) records the final audit. No mathematical program, enumeration program, model import, native solver, or proof checker was run; no frozen file or implementation was changed.

## Aggregate classification

Let x be the mass of the count-two row and y,z the masses of the count-four rows. Every cross count is at most six by the existing ordered pair bound. Put

\[
p=5-b_{xy},\qquad q=5-b_{xz},\qquad t=5-b_{yz}.
\]

The form is

\[
F=3x^2+y^2+z^2+2pxy+2qxz+2tyz,
\tag{1}
\]

with integer `p,q,t≥-1`. Its exact noncopositive cases are

\[
b_{yz}=6,
\qquad
(b_{xy},b_{xz})\in\{(6,5),(5,6),(6,6)\}.
\tag{2}
\]

If `t≥0`, the form dominates `(x-y)²+(x-z)²+x²`. If `t=-1` and `p+q≥0`, either both p,q are nonnegative, giving an immediate lower bound `3x²+(y-z)²`, or exchanging y,z reduces to `p=-1,q≥1`. Then

\[
F\ge(y-z-x)^2+2x^2\ge0.
\]

The only remaining integer case is `t=-1,p+q≤-1`, exactly (2). Here `F(1,2,2)=3+4(p+q)≤-1`.

For example, the formal matrix with diagonal `(2,4,4)` and successive cross counts `(6,5,6)` has score 126 at `(1,2,2)`, exceeding `5·5²=125`. It satisfies the retained pair and cross-triangle bounds. It is an aggregate obstruction only; no legal link realizing it is asserted. The literal arguments below exclude all cases in (2).

## Type and zero rule

Write `e_i={i,i+1}` in cyclic columns `Z/3Z`. A count-two row is either D, two loops and no ordinary pair, or S, one ordinary pair and no loop. As in the [star frontier](row-star-frontier.md), the two count-four rows at cross count six must have opposite types: P has one ordinary pair and two loops, and E has two ordinary pairs with no loops. An opposite-color saturated P/E pair must put P above E.

We use the established literal pair rules. After normalizing the upper color to red, an upper ordinary pair `e_i` requires zeros in each of columns `i+1,i-1`, within rows `i,i+1`; a lower ordinary pair `e_j` requires zeros in each of rows `j+1,j-1`, within columns `j,j+1`. An upper loop i forces zero `(i,i-1)`. A lower red loop j forces `(j-1,j)` and a lower blue loop j forces `(j,j)`. Loops in opposite endpoints force distinct cells. Reflection with color exchange supplies the upper-blue rules.

Two ordinary pairs in an upper endpoint require at least one zero in every column; in a lower endpoint they require at least one in every row. The following zero sets recur:

\[
\begin{gathered}
N=\{02,11,21\},\quad H=\{20,11,01\},\quad Z=\{02,01,21\},\\
R=\{02,10,21\},\quad M=\{01,10,21\}.
\end{gathered}
\tag{3}
\]

A cell's first digit is its first named endpoint. Transposition reverses endpoint orientation. Normalize a red P to ordinary pair `e_0` and loops 0,2. Its saturated P-oriented block with E is N, and E has pairs `e_0,e_1`. A blue P sharing that E phase has pair `e_1`, loops 0,2, and P-oriented zero set H.

## Two loops

The D/P block has at least four distinct loop-forced zeros, so its count is at most five. Thus the only dangerous possibility for D is

\[
b_{PE}=b_{DE}=6,\qquad b_{DP}=5.
\tag{4}
\]

Under (4), the D/P block's four zeros are exactly its four loop-forced cells.

For a red D above E with pairs `e_0,e_1`, the three D/E zeros must lie one in each row: `01` or `02` in row zero, `10` or `11` in row one, and `21` in row two. The D loop sets therefore give

| D loops | D-oriented zeros when red D is above E |
| :--- | :--- |
| `{0,1}` | R |
| `{0,2}` | R or N |
| `{1,2}` | R or M |

For a red D below red E, transpose this table. An opposite-color D below E is impossible at cross count six: normalize E to red; its two ordinary pairs allow only one diagonal zero, `11`, while D's two loops require two different diagonal zeros. Reflection `c↦2-c`, exchanging colors, gives the upper-blue table and preserves E's pair set. In particular, blue D loops `{0,1}` allow zeros `{20,12,01}` or `{21,12,01}`, while loops `{1,2}` allow only `{20,12,01}`.

The four loop zeros of a D/P count-five block must also meet P's ordinary-pair requirements. If P is above D, or if their colors agree, D must use loop 1 after normalizing red P to `e_0`; its other loop is 0 or 2. For red D above blue P with pair `e_1`, D must instead use loop 0, with second loop 1 or 2. These statements follow directly by substituting the three possible two-loop sets in the displayed loop rules. For example, upper red P forces `02,21`; without D loop 1, its required zero in `01` or `11` is absent. In the reverse opposite-color order, P forces `00,22`; its pair `e_1` requires a row-zero zero in column one or two, forcing D loop 0.

### E lowest

Normalize the highest row to red. There are six ordered role/color cases, grouped below. Every witness forces a zero outside the four loop-forced cells, contradicting (4).

| Ordered rows | D loops | D/E zero set | Additional old triple and forced D/P zero |
| :--- | :--- | :--- | :--- |
| `P_R,D_R,E_B` | `{0,1}` | R | `P_1D_2E_0 → PD12` |
| Same order | `{1,2}` | R or M | `P_2D_0E_0 → PD20` |
| `D_R,P_R,E_B` | `{0,1}` | R | `D_2P_1E_0 → DP21` |
| Same order | `{1,2}` | R or M | `D_0P_2E_0 → DP02` |
| `D_R,P_B,E_R` or `D_R,P_B,E_B` | `{0,1}` | R | `D_2P_1E_0 → DP21` |
| Same two orders | `{0,2}` | R or N | `D_1P_0E_2 → DP10` |

The listed incident pairs are selected under N or H and the indicated D/E set. The distinct-column triples are old immediately. In the two repeated-column witnesses the highest repeated-column vertex is red, its singleton is the predecessor, and the singleton's highest vertex is red; the final exception does not delete them.

The remaining two cases are `P_R,D_B,E_R` and `P_R,D_B,E_B`. D uses loop 1 with 0 or 2. The blue D/E sets above leave `DE00,DE22` selected. The same-column old triples `P_0D_0E_0` and `P_2D_2E_2` therefore force `PD00,PD22`. Together with P's loop zeros `02,21` and D's loop-one zero `11`, this gives five distinct zeros.

### E middle or highest

For `P_R,E_B,D_B`, the saturated upper-blue E block has its column-zero zero at `10`, column-one zero at `21` or `11`, and column-two zero at `12` or `02`. Thus `ED00,ED22` are selected. The same-column old triples `P_0E_0D_0` and `P_2E_2D_2` force `PD00,PD22`. P's loops force `02,21`; its ordinary pair requires `01` or `11`, a fifth zero.

The other possible E-middle order may be written `D_B,E_R,P_R` after reflection. Here EP has `Nᵀ`, and the saturated D/E zeros have row-zero cell `01`, row-one cell `11` or `12`, and row-two cell `20` or `21`. The all-column old triples `D_0E_2P_1` and `D_1E_0P_2` force `DP01,DP12`. P's loops force `00,22`. Its ordinary pair still requires a row-two zero in `20` or `21`, giving a fifth distinct zero.

E cannot be highest. P below it must have the same color. D below it must also have that color, by the opposite-color two-loop impossibility. This would make the three rows monochromatic, which no three-row restriction of RBRB is. The remaining E-middle color choices either violate the saturated P/E order rule or the same opposite-color D/E impossibility. This completes the D case.

## One ordinary pair saturated with E

Now the low row is S. If S is above E, normalize S red with pair `e_0`. Three zeros and the lower E's requirement of a zero in every row leave either a pattern `01,12,2k`, which permits at most one lower ordinary pair, or `02,11,2k`. Two lower pairs in the latter force `k=1`. Thus the zero set is N and E has pairs `e_0,e_1`.

If red E is above S, its three-column zero pattern forces the lower ordinary pair to be `e_0` and its zero set to be `Nᵀ`, just as in the [count-three proof](row-low-diagonal.md). A same-color S has the normal phase; an opposite-color lower S gives the previous inverse-color phase, now without its loop.

All eight normal Q/E arguments in that proof apply with S in place of Q. Their premises and forced zeros use only P's loops, ordinary-pair zero requirements, and old triples; none uses Q's loop. Thus they still force at least five S/P zeros. Explicitly, the groups are the two red-leaf orders above blue E; the two `P_R,S_B,E_R/B` orders; the two `S_R,P_B,E_R/B` orders; `P_R,E_B,S_B`; and `S_R,E_B,P_B`. Their N/H phases are unchanged.

The four inverse-color cases require the following loop-free replacements. Normalize E red with pairs `e_0,e_1`, S blue with pair `e_0`, and ES zero set `Nᵀ`.

* For `P_R,E_R,S_B` and `E_R,P_R,S_B`, the five old triples with E's column zero and P/S column pairs `02,11,12,20,21` force exactly those five P/S zeros. All incident pairs to `E_0` are selected. Their old-edge reasons are the same repeated-column and all-column cases already checked in the low-diagonal proof.
* For `P_B,E_R,S_B`, P has pair `e_1`, loops 0,2, and PE zero set H. Its loops force `PS01,PS20`; the same-column old triples `P_0E_0S_0`, `P_2E_2S_2` force `PS00,PS22`. P's ordinary pair requires an additional zero in `11` or `21`.
* For `E_R,S_B,P_R`, P's loops force `SP00,SP22`. The old triples `E_0S_0P_2`, `E_0S_2P_0`, and `E_0S_1P_2` force `SP02,SP20,SP12`, respectively. The first two use a red repeated-column highest vertex with predecessor singleton; the potentially exceptional second triple has different bottom columns. The third has all columns. All incident pairs are selected under `Nᵀ`.

The twelve compatible ordered cases therefore give

\[
b_{PE}=b_{SE}=6\quad\Longrightarrow\quad b_{SP}\le4.
\tag{5}
\]

## One ordinary pair saturated with P

Normalize P red with `e_0` and loops 0,2. The normal saturated P/S possibilities are broader than the earlier P/Q table: P-oriented zero set N permits S pair `e_0` or `e_1`, while Z permits only `e_1`. Both sets occur as necessary possibilities in either same-color order or with P above an opposite-color S. P's two loop zeros and its remaining ordinary-pair requirement give this table immediately; transposition gives the reverse same-color order.

For these normal phases, the earlier P-centered four-triple argument applies unchanged. P cannot be lowest in a nonmonochromatic triple. With P highest or middle, the displayed witnesses in the [low-diagonal proof](row-low-diagonal.md) force all four S/E corner zeros `00,02,20,22`, for both N and Z. The E row's two ordinary pairs require a zero in every column when E is upper, or every row when E is lower. The missing middle column or row therefore supplies a fifth zero, without any S loop.

There is one additional inverse-color phase. If blue S lies above red P, P's loops force `SP00,SP22`; P's ordinary pair requires another zero in `20` or `21`. Only the latter choice permits an upper blue ordinary pair, namely `e_2`. Hence

\[
S\text{ blue above P red},\quad S=e_2,
\qquad Z_{SP}=V=\{00,22,21\}.
\tag{6}
\]

This case cannot be inferred by adding an allowed S loop: neither allowed loop has its forced zero in V.

Keep P-oriented PE zero set N and E pairs `e_0,e_1`. The compatible orders are `S_B,P_R,E_R`, `S_B,P_R,E_B`, `S_B,E_R,P_R`, and `E_R,S_B,P_R`. In every case, the all-column triples with S/E column pairs `02,10,21` and P columns `1,2,0`, respectively, force those three S/E zeros. The selected incident-pair cells are respectively `(SP01,PE12)`, `(SP12,PE20)`, and `(SP20,PE01)`.

When S is highest, the triples with `(S,P,E)` columns `(0,1,0)` and `(1,1,2)` force the further zeros `SE00,SE12`, regardless of the order of P and E. Their highest repeated-column vertex is blue, their singleton is its successor, and the bottom two columns differ; the final exception does not delete them. Their incident pairs are selected under V and N.

For the remaining order `E_R,S_B,P_R`, use `E_1S_1P_0` and `E_0S_2P_0` instead. They force `SE11,SE20`. Both have a red repeated-column highest vertex and predecessor singleton. The second has the potentially exceptional color orientation but different bottom columns. Again the incident pairs are selected.

Every case forces five distinct S/E zeros. Thus

\[
b_{PE}=b_{SP}=6\quad\Longrightarrow\quad b_{SE}\le4.
\tag{7}
\]

Equations (5), (7), and the D argument exclude every dangerous aggregate pattern (2). This proves the theorem for all row supports and orders.

## Remaining scope

The proof closes the entire selected diagonal pattern `(2,4,4)` without a score or gradient assumption. It does not establish copositivity of `(3,3,4)` or of every smaller-diagonal support. In conjunction with the retained first-loss four-row theorem, the only possible improving full diagonal pattern at sum 15 is now `(5,4,3,3)`. Nothing here authorizes a new encoded cutoff, a model run, or a larger campaign. No actual improving link or counterexample to the ordinary Turán conjecture has been found by this hand analysis.
