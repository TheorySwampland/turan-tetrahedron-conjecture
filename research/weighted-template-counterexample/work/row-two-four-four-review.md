# Two-four-four row support review

## Status

Lacia independently read the full [two-four-four note](row-two-four-four.md), the exploration entry, the preceding [low-diagonal proof](row-low-diagonal.md), the [four-row continuation](row-first-loss-four.md), and the literal old-edge predicate. The reviewed main-note SHA256, supplied by the lead, is `cca32a9e894426c95e70448eec8c6def0fc571c981b8c323bddc447c6e734990`. The mathematical and transcription review is PASS, with no outstanding blocker.

The review checks the exact aggregate obstruction, the complete two-loop D classification, both ordinary-pair S branches, every exceptional ordering, and the final scope. A bounded independent analytic subagent checked both D middle orders and the inverse S/P witnesses. The lead independently developed the S cases; Lacia checked them against the literal rules. No mathematical program, enumeration program, import, native solver, or proof checker was executed. Only this new review was written.

## Aggregate and scope

The complement has diagonal `(3,1,1)` and integer mixed coefficients at least minus one. The three nonnegative lower bounds in the main note expand correctly. They leave precisely a count-six high-high pair with low-high counts `(6,5)`, `(5,6)`, or `(6,6)`. In those cases, the complement at `(1,2,2)` is `3+4(p+q)≤-1`.

The stated formal example has weighted score 126 against threshold 125. It is correctly identified as an aggregate assignment without a supplied legal realization. Excluding its entire dangerous pattern requires the subsequent literal compatibility argument.

The proof of copositivity on `(2,4,4)` uses neither a unit-score bound nor a gradient condition. Its classification works directly with row types, cross-zero cells, and old triples, without a negative-graph argument.

## Two loops

The D/P block has four distinct loop-forced zeros, so only `b(DE)=6,b(DP)=5` can accompany the saturated P/E pair in a dangerous pattern. At count five, those four cells exhaust the D/P zero set.

For red D above E with ordinary pairs `e_0,e_1`, E's constraints force one zero in each matrix row, in supports `{01,02}`, `{10,11}`, and `{21}`. Substituting D's three possible loop sets gives exactly the displayed R, R/N, and R/M table. Transposition is valid for the stated same-color reverse order. The reflection `c↦2-c` together with color exchange preserves E's ordinary-pair set and produces the stated upper-blue sets. A lower opposite-color D is impossible because it needs two diagonal zeros while the saturated upper E block permits at most one.

The D/P count-five phase rule is correct. With normalized red P above D, or with equal colors in either order, D must include loop 1. With red D above blue P having pair `e_1`, it must instead include loop 0. The second loop has the two indicated choices. These restrictions follow from P's remaining ordinary-pair zero requirement after the four loop cells have been fixed.

All six E-bottom ordered instances are covered. In the red/red cases and the D-red/P-blue cases, each tabulated witness has both incident E pairs selected and forces the listed fifth cell outside the four loop zeros. The repeated-column witnesses use a red highest repeated vertex and a predecessor red singleton, so their final exception is absent. In the two P-red/D-blue cases, the same-column witnesses force both diagonal corners; P's loop cells and D's loop-one cell then give five distinct zeros.

The E-middle proofs are also correct and do not need a D-loop split. For `P_R,E_B,D_B`, the E/D phase leaves both diagonal corner pairs selected; the same-column witnesses, P loops, and P's ordinary pair force five zeros. For `D_B,E_R,P_R`, the two all-column witnesses force `DP01,DP12`, P's loops force `00,22`, and its ordinary pair requires `20` or `21`. E cannot be highest: both lower P and lower D would have to share its color, contradicting the nonmonochromatic row triple. Thus no D order or color case remains.

## Ordinary pair saturated with E

The S/E phase derivation remains valid without a loop. For upper red S with pair `e_0`, the three available zeros and lower E's three required zero rows give the two displayed patterns. The pattern `01,12,2k` permits at most one lower ordinary pair; the other forces k equal to one and zero set N. Upper red E and lower S give `e_0,Nᵀ` as claimed.

The eight normal cases inherited from the low-diagonal proof never used the low row's loop. Their old triples, P loops, and ordinary-pair requirements therefore still apply. The four inverse-color replacements are independently valid:

* With red P and red E preceding blue S in either relative order, E's column zero is adjacent to every P and S column. The five specified column pairs `02,11,12,20,21` are all old-triple witnesses. When the final exceptional color orientation occurs, the lowest two columns differ.
* For `P_B,E_R,S_B`, P's loops and the same-column witnesses give four zeros, and its pair `e_1` requires `11` or `21` as a fifth.
* For `E_R,S_B,P_R`, P's loops give `00,22`; the three displayed witnesses give `02,20,12`. Their incident pairs are selected. The delicate triple `E_0 S_2 P_0` survives because its bottom columns differ.

These eight normal and four exceptional ordered instances exhaust the S/E branch.

## Ordinary pair saturated with P

The broader normal phase table is correct: P-oriented N permits S pair `e_0` or `e_1`, while Z permits only `e_1`. The reverse same-color order gives their transposes; the upper-P opposite-color order imposes no extra internal loop restriction. The earlier P-centered witnesses still force all four S/E corners. E's two ordinary pairs require a zero in every relevant row or column, so the missing middle row or column supplies a fifth zero.

The additional inverse phase is essential and correctly retained. For blue S above red P, the P loops force `SP00,SP22`; only the choice `SP21` for the third zero permits an upper ordinary pair, namely blue `e_2`. Neither permissible S loop has its forced cell in V, so this phase cannot be handled by adding a loop and invoking the previous Q argument.

All four inverse ordered instances and all selected incident pairs were checked. The three all-column witnesses force `SE02,SE10,SE21`. When S is highest, the other two witnesses force `SE00,SE12`; each has a highest blue repeated vertex, successor singleton, and different bottom columns. In order `E_R,S_B,P_R`, the replacement witnesses force `SE11,SE20`; the red repeated-column rules hold, and the potentially exceptional second triple again has different bottom columns. Each instance therefore supplies five distinct zeros. E's four possible positions/colors relative to S above P are exhausted by the stated list.

## Boundary

Both S branches and the D branch exclude every dangerous aggregate pattern, proving the complete score-free `(2,4,4)` theorem.

A count-five row contributes only nonnegative terms on nonnegative masses, so this theorem excludes the full improving diagonal pattern `(5,4,4,2)`. Combining it with the retained earlier diagonal reductions and first-loss four-row theorem leaves only `(5,4,3,3)` at total diagonal sum 15. That combined boundary uses the earlier results as stated; it is not an assertion that the `(3,3,4)` support is copositive or that its containing full pattern is realizable.

No new encoded cutoff, model run, actual improving link, or resolution of the original Turán problem follows from this review.
