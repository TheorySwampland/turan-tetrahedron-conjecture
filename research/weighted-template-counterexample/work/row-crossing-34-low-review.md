# Crossing sum thirty-four below seven review

## Decision and scope

**PASS.** The complete [primary note](row-crossing-34-low.md) correctly classifies the noncopositive formal matrices with crossing sum 34, all crossing counts at most six, and its stated aggregate, proper-principal, strict-pair, and literal face filters. The three crossing patterns leave exactly seven, thirteen, and six normalized types, representing **492 distinct physical matrix placements**. The previous exact A0/A1 exclusion removes two of these types and precisely 24 placements, leaving **24 normalized formal types and 468 placements** outside the exclusions used in this note.

The reviewed primary SHA-256 is `10f1f554a7b15543bc0beb67428bec9e79e583c0c166678209c482f7751c77e0`.

This is a complete formal classification under the specified filters. It establishes neither literal realizability of a survivor nor closure of the crossing-sum-34 route. The 492 and 468 counts are counts of row-count matrices placed on physical row indices, not counts of legal old-pair links. No stronger crossing-only obstruction or monotone realization reduction is assumed.

Lacia read the complete [entry](../ENTRY.md), the actual primary bytes, the current [crossing-35 report](../output/row-crossing-35-report.md), and the retained [saturation report](../output/row-saturation-report.md) and [A0/A1/B execution review](row-partial-anchor-execution-review.md). The applicable accepted proper-support and literal face results remain retained premises. This independent review checks the full algebra, finite hand branches, table transcription, equality cases, witnesses, placement counts, and historical scope. A separate hand reviewer also checked the actual one-block-four and disjoint-five sections and returned PASS. No mathematical program, enumeration program, model import, syntax execution, native solver, proof checker, or historical replay was used. Only this new review is written by its author.

## Premise and pattern coverage

The substitution `d_i=5-a_i` correctly turns internal counts between zero and four with sum at most eleven into integer deficits between one and five with sum at least nine. At crossing sum 34, these bounds give unit score at most 79. The proper-principal positive semidefiniteness and strict pair determinants are necessary under the accepted improving-candidate hypotheses; they are not asserted for arbitrary formal count matrices.

The six nonnegative integer deficiencies `6-b_ij` sum to two. They therefore consist of one deficiency two or two deficiencies one; in the latter case the two edges are adjacent or disjoint. The three displayed crossing vectors are complete formal representatives. They have respectively two, one, and zero all-six triangles, so the table's saturated-triangle counts agree with the crossing counts.

The 043 all-six exclusion concerns deficit multiset `{1,2,5}` and the 224 all-six exclusion concerns `{1,3,3}`. The stronger 224 and the two count-three/count-four centered implications must also be checked on faces with a deficient leaf edge. The primary applies these distinctions correctly. All four literal results have the retained physical-placement scope; the formal normalization does not assume arbitrary RBRB row permutations preserve legality.

## One block four

The leaf matrix in equation (3) is positive definite because `rs-1>0`. Its inverse applied to the all-ones vector is componentwise nonnegative for the permitted integral deficits. This last fact is essential: it makes the minimizing leaf vector admissible in the nonnegative orthant, despite the positive off-diagonal leaf entry.

Expanding equation (4) restores the hub coefficients p and q, the hub cross coefficient minus two, and both leaf couplings. Thus the completed-square identity is exact. The witness `x=q+1`, `y=p+1`, `z=(p+q+2)h` makes both square terms zero. This proves the full equivalence of copositivity, positive semidefiniteness, and `t≤T`; the negative direction is not inferred from determinant sign alone. Equality is positive semidefinite. Every retained negative row has `r,s≥2`, giving a strictly positive witness after the stated integer scaling.

All four proper triple determinants in equation (6) are correct. With strict positive pair minors, their nonnegativity is equivalent to `r,s≥1/T` and `p,q≥t`. If `r=1`, then `t=1`, and the first inequality forces `T≥1`, closing that branch. For `r,s≥2`, the maximum of t is `2/3`; both remaining hub conditions are automatic and strict. Monotonicity of T leaves precisely the five hub pairs in the primary table.

The hand branches check as follows:

* Hub `12` forces leaf pair `55`, removed by 043.
* Hub `13` gives `(r-3)(s-3)<4`; the `r=3` branch is removed by 224, leaving `44,45`. Pair `55` is equality.
* Hub `14` leaves `33,34`; pair `35` is equality and all larger pairs are nonnegative.
* Hub `15` forces `r=2`, removed by 043.
* Hub `22` also forces `r=2`, and the deficit-sum condition leaves exactly `s=3,4,5`.

Only supports `012,013` are all-six faces. The other two have crossing pattern `6,6,4`; the stronger centered implications are satisfied there, including the active 224 premise for normalized deficits `(1,4;3,3)`, whose leaf crossing is four.

The seven displayed determinant values, in table order, are `−6,−4,−4,−2,−3,−3,−3`. Their internal-count conversions are correct. The first four have all proper principal matrices positive definite. In each of the final three, support `012` is exactly the singular all-six internal `333` face, with positive kernel vector `(1,1,1)` and outside coupling `−1`. The other proper triples are positive definite. These singular cases must remain in the negative classification.

## Two adjacent blocks five

The pendant-square and leaf-square decomposition in equation (9) is exact. The leaf inverse applied to the all-ones vector is strictly positive. Minimizing the squares therefore gives an admissible positive direction whenever `p−1/q−R<0`. This proves equation (10), with equality included as positive semidefinite.

The four triple determinants in equation (11) and the strict pair-product list are correct. Under `r≤s`, their nonnegativity reduces exactly to equation (12). Writing `F=pm−n`, the proper-face condition gives `F≥0`, and strict full negativity is `qF<m`. Consequently `R≤p<R+1`, which forces `p=ceil(R)` even when R is integral.

All fifteen ordered leaf pairs are accounted for: `11` fails pair strictness, and the displayed fourteen-row table covers the rest. Leaf pairs `12,15,25` are removed by 043 and `13,33` by 224. Pair `23` has only the negative choice `q=1`, whose deficit sum is eight. Pair `55` also forces `q=1`, now violating pair strictness. The remaining choices are exactly

\[
\begin{gathered}
(r,s;p;q)=(1,4;3;1),\quad(2,2;2;3,4,5),\quad(2,4;2;1),\\
(3,4;1;2,3,4,5),\quad(3,5;1;2,3),\quad(4,4;1;2),\quad(4,5;1;2).
\end{gathered}
\]

Every displayed q satisfies the proper-face, pair, and total-deficit conditions. The only all-six support is `023`. The stronger centered implications introduce no additional exclusion: in the retained active 224 cases `(1,3,3,4)` and `(1,3,3,5)`, the two count-two leaves have crossing five, satisfying the conclusion. Neither count-three/count-four centered forbidden configuration occurs.

The grouped determinant lists are respectively `−3,−3,−3`; `−1`; `−1`; `−7,−5,−3,−1`; `−6,−2`; `−5`; and `−3`, exactly as printed. Direct multiplication gives equation (14), so its strictly positive integer vector has quadratic value `qmD_A<0`. When `D_A=0`, the same vector is a positive null vector and the matrix is positive semidefinite.

Exactly the three types `(2,q,2,2)` have a singular proper triple: support `023`, with internal counts `333`. Its positive null vector couples to the pendant row by minus one. The other ten types have all proper principal matrices positive definite. The displayed mass vector `(3,1,3,3)` for internal counts `(3,2,3,3)` indeed has quadratic value minus three. This is a formal matrix witness, not a legal-link certificate.

## Two disjoint blocks five

Equation (16) expands to the displayed matrix form. The minimizing splits of the two part sums are nonnegative. The residual two-variable form has positive diagonal coefficients and negative off-diagonal coefficient, and is copositive exactly when `αβ≤1`; the same condition is equivalent to positive semidefiniteness. The four proper triple determinants and equation (18), together with the stated strict cross-pair products, are correct.

If all deficits are at least two, `αβ≤1`. Otherwise a deficit-one vertex can be assigned to p, and strict cross pairs require every deficit-one vertex to lie in the same part. This gives the claimed unique part normalization.

For `q=1`, a leaf deficit two violates the count-three centered implication because the two count-four leaves have crossing five. Thus `r,s≥3`; negativity forces `r=3`, and the sum condition gives exactly `s=4,5`. For `q≥2`, taking `r≥3` would make `αβ≤1`. Hence `r=2`; taking `s=2` violates the count-four centered implication, so `s≥3`. In this range the proper-face inequalities are strict automatically. Negativity and the sum bound reduce to `(q−1)(s−2)<4` and `q+s≥6`. They give exactly `q=3,4` at `s=3`, and `q=2` at each of `s=4,5`.

This exhausts the six rows. Their determinant values are `−2,−1,−2,−1,−2,−1`, with correct internal counts. All proper principal matrices are positive definite. The 043 all-six filter has no applicable support, and the stronger 224 implication is satisfied because its leaf crossing is five whenever its two incident crossings are six. The high and low centered obstructions were used at precisely the necessary branch points.

Multiplication by the positive integer vector in equation (21) gives `(0,0,D_D,D_D)`, and the quadratic value is `pq(r+s)D_D`. This establishes strict noncopositivity for every listed type. Equality in the threshold gives positive semidefiniteness and a positive null vector; it contributes no extra negative type.

## Placement count and historical exclusion

The one-block-four exceptional edge distinguishes the leaf pair from the hub pair. The only possible matrix automorphisms are equal-deficit swaps within those pairs. The primary orbit formula therefore gives `12,24,12,24,12,12,12`, totaling **108**.

For adjacent fives, the degree-three and degree-one vertices of the negative-entry graph fix the hub and pendant roles. Only equal leaves can be swapped. The thirteen types consist of four equal-leaf types with twelve placements each and nine unequal-leaf types with twenty-four each, totaling **264**.

For disjoint fives, the deficit-one part is intrinsic in every retained type. The first two types have the equal pair `p=q=1`, giving twelve placements each. The other four have no nontrivial matrix automorphism, giving twenty-four each. Their total is **120**. The exceptional crossing patterns distinguish all three classes, so their placements do not overlap. Thus `108+264+120=492` is correct.

The current saturation report displays the exact historical matrices A0 and A1. Under a formal permutation, they match `(1,1;3,5)` and `(1,1;3,4)` in the disjoint-five table. The accepted execution review excludes exactly twelve placements of each within the separate 48-profile A0/A1/B union. That retained result removes precisely 24 placements here, leaving `492−24=468`; it does not exclude another disjoint-five type or a general internal-count multiset. No certificate is replayed and no seed symmetry is assumed.

The final statement about proper faces is also correct: six normalized types have a singular all-six `333` proper face, three from each of the first two patterns; all other twenty have positive definite proper principal matrices. The negative coupling of those null faces explains why their full matrices remain noncopositive. The primary preserves both this mechanism and the unresolved distinction between formal matrices and actual legal links.
