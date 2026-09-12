# Count-seven center

## Result and scope

For an actual legal old-pair link on the fixed four-row RBRB seed, every three-row support and every choice of center satisfy

\[
b_{rs}=b_{rt}=7,\qquad b_{st}=4
\quad\Longrightarrow\quad a_r=0.
\tag{1}
\]

Here `a_r` is the number of selected loops plus twice the number of selected ordinary pairs within row r. The conclusion excludes every internal pair at the common count-seven center. It does not exclude the cross-count triple itself: explicit legal links with these cross counts and all internal pairs absent are supplied below for every physical placement.

Lacia read the full exploration entry, the current [large-cross report](../output/row-large-cross-report.md), the original [old-edge predicate](row-link-model.py), and the [pair and covering proof](row-count-geometry.md). The proof is by hand from those literal rules. It needs no unit-score premise, positive-semidefinite hypothesis, full-support criterion, or mathematical execution. Its separate [independent review](row-seven-center-review.md) checks the complete case coverage and fixtures. Only this new note and its authorized review are written; no older file or implementation is changed and no commit is made.

## Literal preparation

Write the physical rows of a support from highest to lowest as A,B,C, with column indices in `Z/3Z`. A cell `ij` of block AB means pair `A_i B_j`. A zero cell is an omitted link pair. The ordinary pair `e_i` joins columns i and `i+1` in a single row. Cyclic column rotation preserves the original predicate. Simultaneous color exchange and column reflection also preserve it; neither operation permutes physical rows.

The three usual supports have top colors different:

| Physical support | Colors | Normalization |
| --- | --- | --- |
| 012 | RBR | Already has top colors R,B |
| 013 | RBB | Already has top colors R,B |
| 123 | BRB | Reflect columns and exchange colors to obtain RBR |

The remaining support 023 has physical colors RRB and is treated separately.

For ordered top colors R,B, independently of the bottom color, the crossing old triples are exactly

\[
a+b+c=0\pmod3,
\qquad (i,i,i-1),\quad(i,i-1,i)\quad(i\in\mathbb Z/3\mathbb Z).
\tag{2}
\]

The first set consists of six all-column triples and three same-column triples. The additional six have a red highest repeated-column vertex and its predecessor singleton. A triple with only B,C repeating would require a successor singleton in A; the final blue-left/red-right exception deletes it because its bottom two columns coincide. The other cases fail the ordinary repeated-column color rule. This proves the exact fifteen-triple list directly from `present()`.

For RRB, the crossing old triples are exactly

\[
a+b+c=2\pmod3,
\qquad\text{the six all-column triples}.
\tag{3}
\]

The first set is the nine predecessor triples in the exceptional covering proof. Every highest repeated-column vertex is red, and the final exception removes none of these triples. Same-column triples are absent because the highest two colors agree. Unlike the general seed predicate, this particular crossing relation is symmetric in its three row roles.

The nine triples in the first set of either (2) or (3) partition the twenty-seven cross pairs: each pair uniquely determines the third column. Under the cross counts `(7,7,4)`, the three blocks have exactly nine zero cells in total. Every old covering triple must contain a zero. Therefore each of the nine covering triples contains **exactly one** zero. In particular, any zero in an incident count-seven block forces the leaf pair in its covering triple to be selected; two incident zeros may never occur in the same covering triple. This equality rule will be used throughout.

For later checks, (2) gives the following complete old-center lookup. For highest center A with leaf columns j,k, a diagonal leaf pair has sole old center j; an off-diagonal leaf pair has old centers at the third column and the cyclic successor among j,k. For center B with leaf order A,C, or center C with leaf order A,B, write the leaf columns as u,v:

| Leaf columns | Old center columns |
| --- | --- |
| `v=u` | `{u,u-1}` |
| `v=u-1` | `{u,u+1}` |
| `v=u+1` | `{u-1}` |

## Two-row zero rule

The following necessary rules come directly from old triples containing a selected ordinary pair `e_0`. Each count-seven block has only two zero cells, so the two indicated requirements determine their complete support.

| Ordinary pair position | Upper-row color | Necessary zero locations |
| --- | --- | --- |
| Upper row | Red | One in each column 1,2, with rows in `{0,1}` |
| Upper row | Blue | One in each column 0,2, with rows in `{0,1}` |
| Lower row | Red | One in each row 1,2, with columns in `{0,1}` |
| Lower row | Blue | One in each row 0,2, with columns in `{0,1}` |

For example, an upper red `e_0` uses old triples `(U_0,U_1,L_1)` and `(U_0,U_1,L_2)`. A lower `e_0` beneath red uses `(U_1,L_0,L_1)` and `(U_2,L_0,L_1)`. The blue versions replace the first repeated-column triple by the permitted successor case. These triples also show why the lower-row rules depend on the upper color.

A loop at column zero in an upper red or blue row forces cell `02` or `01`, respectively. A lower loop beneath an upper row of the same color forces `20` for red/red or `10` for blue/blue. A lower loop beneath an upper row of the opposite color forces cell `00`. These are respectively the allowed repeated-loop predecessor/successor triple and the same-column triple with different highest colors. We use only these necessary loop zeros.

## Usual support with highest center

Suppose A is the count-seven center, normalized red. If it contains `e_0`, each incident zero set is one of

\[
U_1=\{01,02\},\quad U_2=\{01,12\},\quad
U_3=\{11,02\},\quad U_4=\{11,12\}.
\tag{4}
\]

The equality rule for the Latin cover in (2) allows exactly the ordered pairs

\[
(U_1,U_4),\ (U_2,U_2),\ (U_2,U_4),\
(U_4,U_1),\ (U_4,U_2).
\tag{5}
\]

To check completeness, a row-zero cell in column 1 conflicts with a row-zero cell in column 2 in the other block, and cell `11` conflicts with `11`. These are the only possible covering conflicts among (4). In the first three cases of (5), the equality rule selects leaf pair `BC_{12}`; its old completion at `A_2` has both incident pairs selected. In the final two cases, use leaf pair `BC_{21}` and the same old center `A_2`. All cases contradict legality.

If A instead has a loop at column zero, both incident zero sets contain `02`. These force leaf pairs `BC_{21}` and `BC_{12}` to be selected. Their extra old completions at `A_2` require the remaining zeros to be either `21` in both blocks or `22` in both blocks. The latter doubles the zero on covering triple `(2,2,2)`. The former selects leaf `BC_{10}`, whose old completion at `A_1` is unblocked. No loop is possible.

Cyclic rotation proves that A has neither an ordinary pair nor a loop, so `a_A=0`.

## Usual support with middle center

Now B is the blue count-seven center. A loop at zero forces `AB_{00}` and `BC_{01}` to be zero. The equality rule selects leaf pairs `AC_{00}` and `AC_{21}`. Their additional old completions at `B_2` require

\[
AB_{02}\text{ or }BC_{20},
\qquad AB_{22}\text{ or }BC_{21}
\tag{6}
\]

to be zero. There is only one remaining zero in each incident block. Choosing `AB_{02},BC_{21}` doubles the zero on covering triple `(0,2,1)`. Choosing `AB_{22},BC_{20}` selects leaf `AC_{22}`, whose old completion at `B_1` is unblocked. These are the only ways to satisfy (6) with one zero per block, so B has no loop.

If B contains `e_0`, its AB zeros lie one each in rows 1,2 and in columns `{0,1}`; its BC zeros lie one each in columns 0,2 and in rows `{0,1}`. A zero `AB_{20}` would select leaf `AC_{21}`, whose extra old center `B_2` cannot be blocked: both incident zero sets avoid center column or row 2. Hence the row-2 AB zero is `21`.

A zero `AB_{11}` would select leaf `AC_{11}`. Its extra old center `B_0` requires zero `AB_{10}` or `BC_{01}`. The latter is outside the allowed BC columns, and choosing both AB zeros in row 1 would omit its required row-2 zero. Consequently

\[
Z_{AB}=\{10,21\}.
\]

Latin-cover equality now excludes `BC_{02}` and `BC_{10}`, forcing `Z_{BC}={00,12}`. But `BC_{00}` selects leaf `AC_{00}`, whose old completion at `B_2` has neither `AB_{02}` nor `BC_{20}` zero. This contradiction excludes the ordinary pair. Thus `a_B=0` for either bottom color.

## Usual support with lowest center

For RBR, the bottom count-seven center C is red. A loop at zero forces `AC_{20}` and `BC_{00}`. Their selected leaf pairs are `AB_{21}` and `AB_{00}`. The additional old center `C_2` requires

\[
AC_{22}\text{ or }BC_{12},
\qquad AC_{02}\text{ or }BC_{02}.
\tag{7}
\]

The only choices with one additional zero in each incident block are `AC_{22},BC_{02}` or `AC_{02},BC_{12}`. The first selects leaf `AB_{22}` with old completion `C_1` unblocked; the second doubles the zero on covering triple `(0,1,2)`. Thus C has no loop.

For an ordinary `e_0` in C, the AC zeros lie one each in rows 1,2 and columns `{0,1}`; the BC zeros lie one each in rows 0,2 and columns `{0,1}`. A zero `AC_{20}` selects leaf `AB_{21}`, whose extra old center `C_2` cannot be blocked because both incident zero sets avoid center column 2. A zero `AC_{11}` selects leaf `AB_{11}` and requires `AC_{10}` or `BC_{10}` at its extra old center `C_0`. The BC cell is outside the permitted rows; using both AC cells in row 1 would omit row 2. Therefore

\[
Z_{AC}=\{10,21\}.
\]

A zero `BC_{00}` would select leaf `AB_{00}` with unblocked extra old center `C_2`, so the row-0 BC zero is `01`. If its row-2 zero were `21`, selected leaf `AB_{02}` would require `AC_{00}` or `BC_{20}` at old center `C_0`; the former is absent from the fixed AC zero set, while the latter would consume a second row-2 BC zero. Hence `Z_{BC}={01,20}`. But `AC_{10}` and `BC_{20}` then double the zero on covering triple `(1,2,0)`. No ordinary pair is possible, and `a_C=0`.

For RBB, the lower rows B,C have the same color. Swapping these two row roles preserves the literal predicate restricted to this three-row support, including triples with repeated rows. Triples meeting A see the same red highest row and blue lower colors; triples avoiding A are monochromatic blue. In both cases the repeated-column rule and final exception are unchanged. The middle-center proof therefore also proves the bottom-center result here. This restricted same-color observation is not a claim that arbitrary physical RBRB row permutations preserve legality.

Together with the normalization of support 123, these arguments cover all centers on the three usual supports.

## Exceptional RRB support

For this section write both incident blocks with the center coordinate first, regardless of its physical position, and let X,Y be their zero sets. The covering relation in (3) is symmetric in the three row roles.

For any center containing `e_0`, the two-row zero rule gives

\[
X,Y\in\{U_1,U_2,U_3,U_4\}.
\tag{8}
\]

For a lower center this is the transpose of the lower-pair rule beneath an upper red row. For the middle red center, its block to A uses that transpose and its block to C uses the upper red rule. Thus (8) covers A, B, and the blue bottom center C without a color or row-order assumption.

If either set contains `11`, the sum-two cover selects leaf pair `10` or `01`. Its all-column completion at center column 2 is unblocked because both sets in (8) occupy only center rows 0,1. Neither set can therefore contain `11`; both must contain `01`. Those two zeros belong to the same covering triple with center 0 and leaves 1,1, a contradiction. No center contains an ordinary pair.

For a loop at center column zero, the necessary common zero in X,Y is

| Physical center | Common forced cell |
| --- | --- |
| A, red | `02` |
| B, red | `02` |
| C, blue | `00` |

The middle entry uses the transpose of the red/red lower-loop cell `20`; the bottom entry uses the opposite-color same-column rule. Either common cell forces both leaf pairs `02,20` selected under the sum-two cover. Their all-column completions at center column 1 require the remaining zeros to be both `10` or both `12`. Both `12` doubles the zero on the covering triple with center 1 and leaves 2,2. Both `10` selects leaf pairs `01,10`, whose all-column completions at center column 2 are unblocked. Thus no center loop is possible.

Rotation covers every column. This completes the proof of (1) on the exceptional support and hence on all four physical supports.

## Legal fixture and sharpness

The following actual cross-only fixtures show why (1) cannot be replaced by exclusion of `(7,7,4)`. Every loop and ordinary within-row pair is absent. In each cross block select exactly the cells outside its listed zero set. For physical RRB order A,B,C, use

| Count-seven center | `Z_AB` | `Z_AC` | `Z_BC` |
| --- | --- | --- | --- |
| A | `{00,20}` | `{01,12}` | `{01,10,12,20,21}` |
| B | `{00,02}` | `{01,10,12,20,21}` | `{01,12}` |
| C | `{01,10,12,20,21}` | `{00,02}` | `{10,21}` |

For the first row of this table, selected BC pairs are exactly `00,11,22,02`. Their three diagonal pairs have sole old completions `A_2,A_0,A_1`, blocked by `AB_{20},AC_{01},AC_{12}`, respectively. Pair `BC_{02}` has old completions `A_0,A_1`, blocked by `AB_{00},AC_{12}`. This verifies every crossing old triple. The symmetry of the exact crossing relation (3) gives the remaining two table rows by row-role permutation, with the required transposes already displayed. No permutation of the full physical seed is assumed.

For usual top colors R,B, the corresponding fixtures are

| Count-seven center | `Z_AB` | `Z_AC` | `Z_BC` |
| --- | --- | --- | --- |
| A | `{00,20}` | `{11,22}` | `{02,10,12,20,21}` |
| B | `{20,21}` | `{00,02,10,11,22}` | `{02,21}` |
| C | `{00,02,10,11,22}` | `{20,21}` | `{12,20}` |

To verify the whole table without a new search, transform the preceding RRB fixtures by the explicit column map

\[
(a,b,c)\longmapsto(2-a,-b,-c).
\tag{9}
\]

It maps the nine sum-two predecessor triples to the nine sum-zero triples. It maps the six all-column triples to exactly `(i,i,i-1)` and `(i,i-1,i)`. Therefore (9) is a bijection of the two crossing old-triple relations and proves legality of the displayed images. It is used only for cross-only fixtures, not to transfer the internal-pair proof. For physical BRB support 123, reflect every column of the normalized RBR table.

Every old triple meeting a row at least twice contains an omitted within-row pair, including a loop when labels repeat. To extend any fixture to the full twelve-label seed, omit all pairs incident to the unused fourth row. Thus every old-triple link clause is satisfied, including repeated-label clauses. These are legal old-pair links with the stated counts and center score zero; they supply no improving row weights or counterexample above `5/9`.

The theorem is a literal necessary condition that can support a separate four-row argument. This note makes no four-row copositivity claim beyond it and authorizes no model run, encoding change, or mathematical execution.
