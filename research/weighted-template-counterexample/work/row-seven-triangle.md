# Count-three endpoint in a saturated triangle

## Result

For every actual legal old-pair link on the ordered RBRB seed,

\[
a_Q=3,\qquad b_{QU}=7,\qquad
b_{QU}+b_{QV}+b_{UV}=18
\quad\Longrightarrow\quad
\max(b_{QV},b_{UV})\ge8.
\tag{1}
\]

This covers every physical three-row support, placement of Q, and choice of its count-seven neighbor. In particular, a count-three endpoint cannot belong to a saturated triangle with crossing counts `{7,6,5}` or `{7,7,4}`. This conclusion uses literal pair clauses and equality in a nine-triple cover, not three-row copositivity alone.

Combining (1) with the reviewed [large-cross reduction](row-large-cross-four.md) gives a new necessary condition for a remaining improving four-row link:

\[
b_{ij}=7\quad\Longrightarrow\quad a_i,a_j\le2.
\tag{2}
\]

Indeed every such edge must belong to a saturated triangle, and every candidate cross count is at most seven. The endpoint pair bound already gives `a_i,a_j≤3`; equation (1) excludes equality. Condition (2) concerns improving candidates, not all legal count-seven links.

Lacia read the complete entry, the [latest report](../output/row-large-cross-report.md), [joint pair geometry](row-count-geometry.md), triangle cover, and the exact [old-edge predicate](row-link-model.py) as text. A separate [independent hand review](row-seven-triangle-review.md) audits the complete proof. No mathematical program, model import, enumeration program, native solver, proof checker, or historical arithmetic replay was run. Only new authorized notes are written; no older file or commit is changed.

## Internal type and pair phase

An internal count-three row is either three loops, or one ordinary pair and one loop. Three loops force three distinct zeros in every incident cross block and cannot meet a count-seven block. Normalize the remaining row Q red with ordinary pair `e_0={0,1}`, using global column reflection and color exchange if necessary. Its legal loop is at column zero or two.

Write every incident block in Q-to-neighbor orientation. A neighbor is called normal when Q is above it or the neighbor is red, and inverse when it is blue and above Q. Direct two-row clauses give the following necessary zero requirements:

| Neighbor | Ordinary-pair requirement | Loop-zero requirement at loop 0 | Loop-zero requirement at loop 2 |
| --- | --- | --- | --- |
| Normal | One of `01,11` and one of `02,12` | `02` | `21` |
| Inverse | One of `00,10` and one of `02,12` | `00` | `22` |

These are the retained ordered pair conditions, transposed when Q is lower. A loop at two would force a third zero outside the ordinary pair's two required rows. Thus a count-seven incident block forces Q's loop to be zero and has exactly one of the following zero sets:

\[
N_0=\{01,02\},\quad N_1=\{02,11\}
\quad\text{at a normal neighbor},
\]

\[
J_0=\{00,02\},\quad J_1=\{00,12\}
\quad\text{at an inverse neighbor}.
\tag{3}
\]

For every other neighbor, without assuming its crossing count, the loop and ordinary pair still force `02` and one of `01,11` in the normal case, or `00` and one of `02,12` in the inverse case.

## Exact crossing relation and cover notation

Write A,B,C for three rows in their actual order. The literal crossing triples depend only on the first two colors. When they differ, the old triples are the nine triples

\[
a+b+c=0\pmod3
\tag{4}
\]

and six further triples. If A is red these are `(i,i,i−1)` and `(i,i−1,i)`; if A is blue they are `(i,i,i+1)` and `(i,i+1,i)`. The nine triples in (4) are the six all-column and three same-column triples. Of the other eighteen assignments, only the two repeated-column shapes containing A survive; the shape with the repeated pair in B,C is deleted by the predicate's final exception.

For ordered colors RRB, the old crossing triples are the nine triples of column sum two and the six all-column triples. For BBR they are the nine triples of column sum one and the six all-column triples. These follow directly from the predecessor/successor rule when the first two colors agree. The same-column triples are absent. Thus the lists exhaust all old crossing triples in every case, including the exceptional RRB support.

Every listed nine-triple family partitions the 27 cross pairs. At total cross count eighteen, each of its triples has exactly one missing pair. Let its column sum be h, and use the first two named coordinate roles for a,b. Define `f_ab` to be X, Y, or Z according as its unique missing pair is in the first–second, first–third, or second–third block. Thus

\[
f_{ab}=X\iff ab\text{ is missing in the first–second block},
\]

\[
f_{ab}=Y\iff (a,h-a-b)\text{ is missing in the first–third block},
\]

\[
f_{ab}=Z\iff (b,h-a-b)\text{ is missing in the second–third block}.
\tag{5}
\]

Each color count is exactly its block's missing-pair count. In particular, after the two cells of a count-seven block are specified, its color is forbidden at every other cell; the deductions below use this exactness. The shorthand `Xab` means `f_ab=X`, and similarly for Y and Z. Different colors at the same cell are incompatible. Each additional old triple requires at least one of its three indicated colors; the clauses used below are therefore literal legality requirements.

## Different first colors

With column sum zero, a missing Q-to-U cell `(q,u)` forces the corresponding Q-to-V cell `(q,−q−u)` selected by unique-zero tightness. If both neighbors are normal, phase `N_0` forbids the other block's forced `02`, while `N_1` forbids both choices `01,11`. Hence saturation is impossible when Q is the highest red row, covering RBR and RBB with Q first.

The remaining mixed normal/inverse cases split by the highest color.

### Highest blue, Q red below

Use physical order `A_B,B_Q,C`, where C may be red or blue. For BRR with Q lowest, exchange the two red lower roles in this crossing relation: the relation is symmetric in them and Q's normal pair requirements to the other red row are unchanged. This is an explicit symmetry of the required relations, not an assumption that arbitrary physical row permutations preserve legality.

Use `f_ab` for A,B. The six additional clauses are

\[
f_{ab}=X\ \lor\ f_{a,b-1}=Y\ \lor\ f_{a-1,b}=Z,
\qquad(a,b)=(i,i)\text{ or }(i,i+1).
\tag{6}
\]

If `b_AQ=7`, its inverse phases give the following exhaustive deductions:

* `J_0` gives `X00,X20`. Q's normal requirements to C force `Z10` and `Z11`: the alternative ordinary-pair zero would be `Z20`, already occupied by X. Clauses (6) at `11,12,01,22` then force, respectively, `Z01,Z02,Z21,Z12`. There are at least six Z cells.
* `J_1` gives `X00,X21`. Clause (6) at `01` is false: its X cell is outside the exact two X cells, its Y cell is `00`, and its Z cell is `21`, both occupied by X.

If `b_QC=7`, its normal phases instead give:

* `N_0` gives `Z20,Z10`. Q's inverse requirements to A force `X00,X21`; the alternative is `X20`, occupied by Z. Clauses (6) at `01,11,12,22` force `X01,X11,X12,X22`. There are at least six X cells.
* `N_1` gives `Z10,Z11`, and Q's loop forces `X00`. Clause (6) at `11` forces a third Z cell, `Z01`, contradicting exactly two missing Q–C pairs.

In either noncontradictory branch, one block has exactly two missing pairs and another at least six. Their total with the third block is nine. The third block therefore has at most one missing pair, giving cross count at least eight as required by (1).

### Highest red, Q lowest red

The remaining order is `A_R,B_B,C_Q`. The six additional clauses are

\[
f_{ab}=X\ \lor\ f_{a,b+1}=Y\ \lor\ f_{a+1,b}=Z,
\qquad(a,b)=(i,i)\text{ or }(i,i-1).
\tag{7}
\]

All four count-seven phases contradict these clauses:

| Count-seven block and phase | Forced cells from the pair phases | Contradiction |
| --- | --- | --- |
| A–Q, `N_0` | `Y12,Y21,Z00,Z02` | Clause (7) at `02` is false |
| A–Q, `N_1` | `Y21,Y11,Z00` | Clause at `11` forces a third Y cell `Y12` |
| B–Q, `J_0` | `Z00,Z12,Y21,Y11` | Clause at `11` is false |
| B–Q, `J_1` | `Z00,Z02,Y21` | Clause at `02` forces a third Z cell `Z12` |

For the first row, Q's inverse ordinary pair cannot use `Z12`, already Y, so it forces `Z02`. For the third row, Q's normal ordinary pair cannot use `Y12`, already Z, so it forces `Y11`. The other displayed cells follow from the loop or the exact two-zero count-seven phase. This verifies every entry used by the table.

## Equal first colors

### Red, red, blue

Q is one of the red rows, so both its neighbors are normal. The crossing relation is symmetric in its three row roles: column sum two plus all-column triples. Name its roles Q,U,V, with Q's count-seven neighbor U, and use `f_qu` with `h=2`. All additional clauses are

\[
f_{qu}=X\ \lor\ f_{q,u-1}=Y\ \lor\ f_{q-1,u}=Z,
\qquad q\ne u.
\tag{8}
\]

For `N_0`, we have `X01,X02`. Q's loop forces `Y00`. Its ordinary pair cannot use `Y01`, already X, so it forces `Y10`. Clauses (8) at `10,12,20,21` force, in order, `Y12,Y11,Y22,Y20`. Thus Y has at least six cells and the third block has at most one missing pair, proving (1).

For `N_1`, we have `X02,X11` and Q's loop gives `Y00`. Clause (8) at `10` forces `Y12`. Clause at `12` is then false: its X alternative lies at a Y cell, and its other two alternatives lie at the X cells `11,02`. Saturation is impossible in this branch.

### Blue, blue, red

Q is the lowest red row, so both neighbors are inverse. Use roles Q,U,V again, now with `h=1`. The additional clauses are

\[
f_{qu}=X\ \lor\ f_{q,u+1}=Y\ \lor\ f_{q+1,u}=Z,
\qquad q\ne u.
\tag{9}
\]

For `J_0`, we have `X00,X02`. Q's loop forces `Y01`; its ordinary pair cannot use `Y02`, already X, and forces `Y11`. Clause (9) at `01` is false. For `J_1`, we have `X00,X12`; clause (9) at `02` is false immediately, since both its Y and Z alternatives are the two X cells. These cover both choices of the inverse count-seven neighbor.

## Coverage and actual scope

After normalizing Q red, the possible ordered nonmonochromatic colors and Q positions are exhausted by:

| Color order | Q position | Proof case |
| --- | --- | --- |
| RBR or RBB | Highest | Two normal neighbors with sum-zero cover |
| BRB | Middle | Highest-blue mixed case |
| BRR | Middle or lowest | Highest-blue mixed case and the stated lower-red-role symmetry |
| RBR | Lowest | Highest-red mixed case |
| RRB | Highest or middle | Sum-two cover with two normal neighbors |
| BBR | Lowest | Sum-one cover with two inverse neighbors |

Global reflection with color exchange covers every originally blue Q. The case list therefore includes every Q position in all four physical RBRB restrictions. Every surviving branch forces another cross count at least eight, and every other branch is inconsistent, proving (1). The large-cross theorem and its necessary saturated-triangle condition then prove (2).

The crossing counts alone do not forbid saturation. For example, on ordered `A_R,B_B,C_R` or `A_R,B_B,C_B`, select every cross pair except

\[
Z_{AB}=\{01,12\},\qquad
Z_{AC}=\{00,11,22\},\qquad
Z_{BC}=\{21,02,01,10\},
\tag{10}
\]

and select no internal pair or loop. The crossing counts are `(7,6,5)`. In the sum-zero cover notation, the missing-pair colors are X at `01,12`, Y at `00,11,22`, and Z at the other four cells. Each cover triangle has one zero. Every extra clause in (7) holds: its diagonal positions use the predecessor-row Z cell, and its `b=a−1` positions use the diagonal Y cell. Thus all fifteen old crossing triples are covered. Any old triple repeating a row has its internal pair missing, so this is an actual legal link on those three rows. Empty blocks incident to the omitted fourth row extend it legally to the fixed seed.

This fixture has zero internal counts and is not an improving construction. The separate [count-seven centered theorem](row-seven-center.md) addresses the `{7,7,4}` pattern without excluding its legal cross-only realizations. Neither fixture supplies a counterexample above `5/9`, and (2) alone does not close every remaining count-seven four-row link. No new mathematical execution or encoded cutoff is authorized by this note.
