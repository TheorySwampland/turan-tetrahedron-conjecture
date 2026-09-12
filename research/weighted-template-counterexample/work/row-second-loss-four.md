# Four-row second diagonal loss

## Result

Every actual legal old-pair link on the fixed RBRB seed with diagonal-count multiset `(2,4,4,4)` has a copositive deficit matrix `C=5J−A` without a unit-score premise. The same conclusion holds for `(3,3,4,4)` under the retained target cutoff `W(1)≤79`. The previously checked unit maximum 80 and the separately established copositivity of every score-80 link extend the second conclusion to every actual legal link in that stratum. These finite premises are explicit; no old proof is rerun.

The proof uses the independently established three-row strata `(4,4,4)`, `(3,4,4)`, `(2,4,4)`, and `(3,3,4)`, together with their exact aggregate obstruction classifications. It classifies the possible four-vertex negative graphs and gives explicit nonnegative lower forms. The [independent review](row-second-loss-four-review.md) checks all graph types, low-row positions, identities, and premises.

Lacia read the full [entry](../ENTRY.md) and the relevant proof notes. This is a hand argument with independent hand review. No mathematical program, model import, enumeration program, native solver, or proof checker was executed. No frozen program or execution evidence was changed.

## Local premise

Call a count-four row high. The [pair lemma](row-mass-mechanism.md) gives cross counts at most six whenever one endpoint is high. In the `(3,3,4,4)` pattern, the [joint pair bound](row-count-geometry.md) also gives at most six between the two count-three rows: count at least seven would require their diagonal sum at most four, whereas it is six.

Thus every off-diagonal deficit is at least minus one, and each negative entry is exactly minus one. Form the graph G whose edges are those negative entries, equivalently cross counts six. A triangle in G would lie on one of the four three-row diagonal types listed above. Their established copositivity excludes the all-six cross profile. Hence G is triangle-free.

The exact obstruction in the [first low-diagonal proof](row-low-diagonal.md) and the [two-four-four proof](row-two-four-four.md) gives a stronger local implication: if a negative wedge has a high center and one high leaf, then its other leaf-to-leaf coefficient is at least one. The two incident cross counts are six; if the leaf cross count were at least five, it would be precisely a forbidden `(3,4,4)` or `(2,4,4)` negative aggregate. With all three rows high, the [star theorem](row-star-frontier.md) gives the same implication.

For the `(3,3,4,4)` case, a wedge with two high leaves and a count-three center does **not** necessarily give a positive leaf coefficient from the existing triple theorem. The formal `(3,4,4)` profile with both low-high cross counts six and high-high count five has form `(x−y)²+(x−z)²`, so its copositivity is consistent with a zero leaf coefficient. The [three-three-four theorem](row-three-three-four.md) likewise forbids a triangle when two low rows and one high row are involved, without forcing every other leaf coefficient positive. This distinction matters in three graph cases below.

Entries between different connected components of G are nonnegative. Components of size at most three are copositive by the established three-row and pair results. A connected triangle-free graph on four vertices is a path, a three-leaf star, or a four-cycle: a degree-three vertex forces independent leaves, while maximum degree at most two gives a path or cycle. This exhausts the remaining possibilities.

## One count-two row

Write x for the mass of the count-two row, with deficit diagonal three; every other diagonal deficit is one. A negative wedge with a high center forces its leaf coefficient at least one, by the preceding local premise.

Whenever each pair in the same bipartition class has a high common neighbor, the signed component vector s gives the entrywise lower bound

\[
C\ge ss^{\mathsf T}+2e_xe_x^{\mathsf T}.
\tag{1}
\]

Here s alternates between plus and minus one on the two parts. Diagonals match, opposite-part coefficients are at least minus one, and same-part coefficients are at least one. This covers a path with the low row at an endpoint, a star with a high center, and a four-cycle. In the cycle, each same-part pair has two common neighbors and at least one of them is high.

For a path `y−x−z−w` whose count-two row is internal, the high center z forces `C_xw≥1`. Other nonedges need only be nonnegative. The form satisfies

\[
\begin{aligned}
F&\ge3x^2+y^2+z^2+w^2-2xy-2xz-2zw+2xw\\
&=(x-y)^2+(x-z+w)^2+x^2\ge0.
\end{aligned}
\tag{2}
\]

For a star centered at the count-two row, the leaf-to-leaf coefficients are nonnegative. Therefore

\[
F\ge3x^2+y^2+z^2+w^2-2x(y+z+w)
=(x-y)^2+(x-z)^2+(x-w)^2\ge0.
\tag{3}
\]

Unlike the count-three-centered star in the preceding four-row theorem, this case needs no score bound. The low row's third diagonal unit already pays for all three incident negative terms. Equations (1)–(3) finish the `(2,4,4,4)` case.

## Two count-three rows

Write x,y for the low masses, each with deficit diagonal two, and z,w for the high masses, each with deficit diagonal one. Every negative graph edge again has coefficient minus one.

Here assume `W(1)≤79`. The diagonal sum is fourteen, so the score is even and in fact at most 78. Thus the sum of all six cross counts is at most 32. This score premise is used only when the local wedge implications do not supply the needed positive coefficient.

### Four-cycle

If the low rows occupy the same bipartition class, the four cycle edges have cross count six. The two nonedge counts therefore sum to at most eight, or equivalently `C_xy+C_zw≥2`. Both coefficients are nonnegative integers. If `C_zw≥1`, then

\[
\begin{aligned}
F&\ge2x^2+2y^2+(z+w)^2-2(x+y)(z+w)\\
&=(z+w-x-y)^2+(x-y)^2\ge0.
\end{aligned}
\tag{4}
\]

If instead `C_zw=0`, then `C_xy≥2`, giving

\[
F\ge2(x+y)^2+z^2+w^2-2(x+y)(z+w)
=(x+y-z)^2+(x+y-w)^2\ge0.
\tag{4a}
\]

If each part contains one high and one low row, each within-part mixed pair has a high common neighbor. Both such coefficients are at least one. The signed component lower bound, with one additional square on each low coordinate, gives

\[
F\ge(s^{\mathsf T}v)^2+x^2+y^2\ge0.
\tag{5}
\]

### Three-leaf star

For a high center z, both mixed pairs from high leaf w to low leaves x,y have coefficients at least one. The low-to-low coefficient need only be nonnegative. Consequently

\[
\begin{aligned}
F&\ge z^2+w^2+2x^2+2y^2-2z(w+x+y)+2w(x+y)\\
&=(z-w-x-y)^2+(x-y)^2\ge0.
\end{aligned}
\tag{6}
\]

For a low center x, the three center-leaf counts are six. The score bound forces the three leaf counts to sum to at most fourteen, so at least one leaf coefficient is at least one. If `C_zw≥1`, then

\[
\begin{aligned}
F&\ge2x^2+2y^2+(z+w)^2-2x(y+z+w)\\
&=(x-y)^2+(x-z-w)^2+y^2\ge0.
\end{aligned}
\tag{7}
\]

Otherwise a mixed leaf coefficient is positive; interchange z,w if needed to take `C_yz≥1`. Then

\[
\begin{aligned}
F&\ge2x^2+2y^2+z^2+w^2-2x(y+z+w)+2yz\\
&=(x-w)^2+(x-y-z)^2+y^2\ge0.
\end{aligned}
\tag{7a}
\]

### Four-vertex path

Up to reversal and interchange of equal-type names, the two low positions have exactly four possibilities. These are changes of variable names in a fixed coefficient comparison; no physical row-permutation symmetry is assumed.

| Path order | Positive nonedge coefficients used | Nonnegative lower form |
| --- | --- | --- |
| `x−y−z−w` | `C_yw≥1` | \((z-w-y)^2+(y-x)^2+x^2\) |
| `x−z−y−w` | A positive nonedge from the score bound; see below | Three alternatives below |
| `x−z−w−y` | `C_xw,C_zy≥1` | \((z-w-x+y)^2+(x+y)^2\) |
| `z−x−y−w` | None | \((z-x)^2+(w-y)^2+(x-y)^2\) |

Each displayed square form expands to the diagonal contribution `2x²+2y²+z²+w²`, minus twice the three adjacent products, plus twice exactly the indicated nonedge products. In the first and third rows, each indicated mixed leaf pair has a high center, so the `(3,4,4)` classification applies. All other coefficients are discarded only when nonnegative.

For the alternating path `x−z−y−w`, the three edges have cross count six. The score bound forces the nonedge counts to sum to at most fourteen. Thus at least one of `C_xy,C_zw,C_xw` is at least one. The corresponding lower forms are:

| Available coefficient | Nonnegative lower form |
| --- | --- |
| `C_zw≥1` | \(2(x-z/2)^2+2(y-(z+w)/2)^2+w^2/2+zw\) |
| `C_xy≥1` | \((z-x-y)^2+(w-y)^2+x^2\) |
| `C_xw≥1` | \((z-x-y)^2+(w+x-y)^2\) |

Each expands to the alternating-path core plus twice the indicated nonedge product. The extra term `zw` in the first expression is nonnegative on the required domain. This case uses no unsupported low-centered wedge implication.

This covers all path positions. Together with the cycle and star cases and the smaller components, it proves copositivity for `(3,3,4,4)` under the stated score cutoff. The retained [unit maximum](row-link.md) leaves only score 80 outside that cutoff, and the [score-80 row-mass closure](../output/row-mass-report.md) already proves copositivity there. Its inequality for positive row masses extends to nonnegative masses by continuity of the quadratic form. Invoking those recorded premises extends the result to every actual legal link in the stratum.

The score premise cannot simply be omitted from this aggregate argument. For example, a formal low-centered star with all three center-leaf counts six and all leaf counts five has unit score 80. With masses `(x,y,z,w)=(2,1,2,2)`, its deficit form is minus two. The aggregate is not claimed to be a legal link; the established score-80 theorem excludes that possibility. Independent review caught the preliminary attempt to infer a positive high-high leaf coefficient from `(3,4,4)` copositivity alone. The corrected proof instead uses the explicit score bound in the three affected graph cases, preserving the purely local proof for `(2,4,4,4)`.

## Diagonal consequence and scope

Together with the preceding [four-row first-loss theorem](row-first-loss-four.md), every minimal negative four-row support in the retained score-at-most-79 target must now have diagonal sum at most thirteen. All its counts are at most four; the only higher sums are `(4,4,4,4)`, `(3,4,4,4)`, `(2,4,4,4)`, and `(3,3,4,4)`, all excluded. The first-loss theorem also uses the score premise. The independently proof-checked maximum 80, parity in its odd-score stratum, and the score-80 copositivity theorem supply the stated extension to actual legal links. Only the `(2,4,4,4)` part of the present proof is independent of these finite score results.

The new `(2,4,4)` and `(3,3,4)` triple exclusions also lower the selected diagonal sum of a minimal negative triple to at most nine. Its omitted fourth row has count at most five. Consequently, using the recorded premises, every improving fixed-RBRB link satisfies

\[
\sum_{r=0}^{3}a_r\le14.
\tag{8}
\]

This is a necessary improvement bound. It does not restrict arbitrary legal non-improving links and is not imposed on every subset unconditionally. A later complete three-row exclusion, if established, would leave only a genuinely four-row negative support and would sharpen the global bound to thirteen. That conclusion is not assumed by this note.

No new clause, solver invocation, or candidate follows from this hand proof. Smaller diagonal sums, other seeds, and the original ordinary-density counterexample goal remain open.
