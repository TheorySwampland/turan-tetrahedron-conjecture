# Internal-row factorization

## Result

Fix every crossing-pair indicator between the four physical rows of the RBRB equality seed. If those indicators pass every old-edge constraint on three distinct rows, then the admissible choices of the four internal-row masks form a Cartesian product. Each factor has six Boolean variables, including the row's three loops. Consequently, one can maximize each row's weighted internal count independently and combine the four maxima into an actual legal old-pair link.

This factorization holds for any fixed crossing assignment, without an improvement assumption or a restriction on its crossing counts. For the all-six case, it gives an exact reduction: write `a_r^max` for the four independently maximal internal counts. Every link with these fixed crossings is copositive if and only if

\[
\boxed{\displaystyle\sum_{r=0}^3\frac1{6-a_r^{\max}}\le1.}
\tag{1}
\]

Here every `a_r^max≤4` follows from an unconditional endpoint bound. If (1) fails, the simultaneous maximum is itself an actual legal link with an explicit strictly positive rational negative direction. This is a theorem about the representation; no crossing assignment is claimed here to make (1) fail.

Lacia read the complete [entry](../ENTRY.md), the literal [row-link model](row-link-model.py), the independent [link certificate checker](row-cone-certificate.py), the [row-pair lemma](row-mass-mechanism.md), and the reviewed [all-six reciprocal criterion](row-saturation-assembly.md). This note and its [independent hand review](row-internal-factorization-review.md) use source reading, hand reasoning, and metadata only. No mathematical program, import, finite enumeration, formula generation, native solver, proof checker, or historical replay was executed. The theorem retains the old seed edges, equal cell masses within each row, one new label, and omission of every repeated-new-label edge `xxi`.

## Exact old-edge premise

Labels are `3r+c`, where the physical row is `r∈{0,1,2,3}` and the cyclic column is `c∈Z/3Z`. Rows zero and two are red; rows one and three are blue. The old predicate is exactly `present()` in the frozen model with SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`.

For completeness, its rule on an old three-label multiset is as follows. Sort the three positions by row and then column, retaining repetitions.

* Three distinct columns give an old edge.
* One occupied column gives an old edge exactly when the highest two positions have different row colors.
* With two occupied columns, let `c` be the repeated column and `d` the singleton column. Delete the triple if the highest position in column `c` is red and `d=c+1`, or if that position is blue and `d=c−1`.
* For a triple surviving that deletion, orient its two columns as left `l` and right `l+1`. Apply the additional final deletion if the highest left-column position is blue, the highest right-column position is red, and the bottom two sorted positions share a column. Otherwise the triple is an old edge.

These are rules on positions, so the highest and bottom positions can carry equal labels. The theorem does not replace them by a color-free Latin-cover test. In particular, passing the cover equations alone does not replace the three-distinct-row old-edge check below.

Let `L_ij=L_ji∈{0,1}` select the new-label edge `xij`, allowing `i=j`. The link is legal exactly when, for every actual old edge `(i,j,k)`,

\[
L_{ij}L_{ik}L_{jk}=0.
\tag{2}
\]

Repeated occurrences are the same Boolean variable. Thus an old edge `(i,i,j)` gives `L_ii L_ij=0`, not a constraint on two independent copies of `L_ij`.

To verify this equivalence, four-label multisets without `x` are already handled by the retained valid seed. A multiset containing `x` exactly once consists of an old triple and the three new-label edges in (2). It is forbidden precisely when that old triple is an edge and all three pair indicators are selected. Every multiset with at least two copies of `x` has a missing `xxi` or `xxx` edge by the route's definition. Therefore it creates no further link constraint. This covers repeated old labels and repeated new labels, not just four distinct labels.

## Product of row-mask sets

Write `B_uv` for the fixed crossing indicator when `u` and `v` lie in different rows. These are 54 exact Boolean indicators, not merely their six crossing counts. Call `B` cross-admissible if

\[
B_{uv}B_{uw}B_{vw}=0
\tag{3}
\]

for every old edge with its three labels in three distinct rows. If (3) fails, no choice of internal pairs can repair the link, since all three indicators in that violated clause are fixed crossings.

For a row `r`, let `U_r(u,v)` denote its six internal indicators, with `u≤v` in that row. Define a forbidden internal set directly from the actual old predicate:

\[
F_r(B)=\bigl\{(u,v):u\le v,\ u,v\text{ in row }r,\quad
\exists w\text{ outside row }r:\quad
(u,v,w)\text{ is an old edge and }B_{uw}B_{vw}=1\bigr\}.
\tag{4}
\]

This definition includes `u=v`. In that case `B_uw B_vw=B_uw`, so one selected crossing can forbid an internal loop.

Let `\mathcal U_r(B)` consist of the six-bit internal masks satisfying both conditions:

* Every pair in `F_r(B)` is absent.
* Equation (2) holds for every actual old edge entirely in row `r`.

For cross-admissible `B`, the exact full feasible set is

\[
\boxed{\mathcal L(B)=
\mathcal U_0(B)\times\mathcal U_1(B)
\times\mathcal U_2(B)\times\mathcal U_3(B).}
\tag{5}
\]

Indeed, classify any old triple by its number of occupied rows. A three-row triple is covered by (3). A two-row triple has two positions in one row and one position outside it. It contains exactly one internal indicator, including a loop when the two same-row labels coincide. Substituting the fixed crossings into (2) either forbids that single internal indicator, as in (4), or makes the clause automatically true. A one-row triple involves only that row's mask. These cases exhaust all old triples; no clause can couple internal indicators from two different rows because that would require at least four positions.

Conversely, any choice from the four displayed factors satisfies every clause by the same classification, proving sufficiency as well as necessity. All four factors are nonempty: their zero masks satisfy all local clauses. Hence cross-admissibility is also equivalent to existence of at least one legal internal completion. None of these statements depends on a crossing count or an improving direction.

## Within-row rule and canonical maximum

The within-row clauses can be given explicitly, retaining the color dependence. Denote the three loop bits by `\ell_c` and the three ordinary-pair bits by `e_{cd}=e_{dc}`. The all-column old edge gives

\[
e_{01}e_{02}e_{12}=0.
\tag{6}
\]

In a red row the other old edges are exactly `(c,c,c−1)`; in a blue row they are exactly `(c,c,c+1)`. They give, respectively,

\[
\ell_c e_{c,c-1}=0\quad\text{(red)},
\qquad
\ell_c e_{c,c+1}=0\quad\text{(blue)}.
\tag{7}
\]

The all-equal-label triple is absent because its highest two positions have the same color. The final blue-left/red-right deletion cannot occur within a homogeneous row. Equations (6) and (7) therefore include all within-row clauses, with no additional loop or pair restriction silently imposed.

Use the fixed internal-pair order

\[
(00,01,02,11,12,22).
\]

For its bit vector `(u_0,\ldots,u_5)`, define the unsigned mask and weighted internal count by

\[
m(U)=\sum_{k=0}^5 2^k u_k,
\qquad a(U)=u_0+2u_1+2u_2+u_3+2u_4+u_5.
\tag{8}
\]

Thus ordinary pairs count twice and loops once. Neither the number of selected bits nor inclusionwise maximality is the optimization target. For each row, define

\[
a_r^{\max}=\max_{U\in\mathcal U_r(B)}a(U),
\qquad U_r^*=\underset{\substack{U\in\mathcal U_r(B)\\a(U)=a_r^{\max}}}{\operatorname{argmin}}m(U).
\tag{9}
\]

The finite, nonempty set and injective unsigned-mask encoding make `U_r^*` uniquely defined. This tie rule is independent of row masses and of optimization or traversal order. It fixes a canonical actual 78-bit link when the crossing indicators and physical label order are fixed. It asserts no symmetry between the physical rows.

## Simultaneous domination

Equation (5) makes `U^*=(U_0^*,\ldots,U_3^*)` an actual legal completion, with diagonal vector `a^max`. Its off-diagonal matrix entries remain

\[
b_{rs}=\sum_{u\text{ in }r,\ v\text{ in }s} B_{uv}.
\]

For any other legal completion `U` and any row-mass vector `z`,

\[
W_{U^*}(z)-W_U(z)
=\sum_r(a_r^{\max}-a_r(U_r))z_r^2\ge0.
\tag{10}
\]

In particular, one simultaneous choice maximizes the score for every nonnegative row-mass vector, including boundary vectors with a zero coordinate. The masks themselves need not contain one another; it is their diagonal scores that are ordered. Writing `C_U=5J−A_U`,

\[
C_U=C_{U^*}
+\operatorname{diag}\bigl(a_r^{\max}-a_r(U_r)\bigr).
\tag{11}
\]

The added diagonal matrix is positive semidefinite. Therefore every legal completion of `B` is copositive if and only if `C_{U^*}` is copositive. The reverse implication in this equivalence uses that `U^*` is itself a feasible completion; a fictitious coordinatewise maximum would not suffice.

## Exact all-six decision

Now assume all six crossing counts are six. The retained unconditional [row-pair lemma](row-mass-mechanism.md) gives `a_r+b_rs≤10` at either endpoint, for every color and physical ordering. Apply it to the actual legal simultaneous maximum and any other row. It follows that

\[
0\le a_r^{\max}\le4.
\tag{12}
\]

This deduction needs no improvement assumption, unit-score bound, score-eighty closure, proper-support theorem, or all-saturation classification. The within-row clauses alone would give only `a_r≤5`: at most two ordinary pairs can be present, and each forbids a distinct loop, so `2m+\ell≤5`.

Set `\beta_r=6-a_r^{\max}≥2` and `R=\sum_r1/\beta_r`. The simultaneous maximum has

\[
C_{U^*}=\operatorname{diag}(\beta_r)-J.
\]

If `R≤1`, weighted Cauchy gives

\[
\left(\sum_r z_r\right)^2
\le R\sum_r\beta_r z_r^2
\le\sum_r\beta_r z_r^2,
\]

so this matrix is positive semidefinite and hence copositive. If `R>1`, the strictly positive rational vector `z_r=1/\beta_r` gives

\[
z^{\mathsf T}C_{U^*}z=R-R^2<0.
\tag{13}
\]

This proves (1) together with (11), including equality. At `R=1`, the maximum has the reciprocal vector in its kernel and remains non-improving. If `R>1`, all four row masses in (13) are positive; denominator clearing and the retained exact single-label extension identity yield a strict finite weighted construction from this actual legal link. That would still require the prescribed literal reception and independent candidate review before acceptance as a counterexample certificate. This note supplies no such crossing assignment or executed certificate.

Consequently, the complete all-six branch is copositive if every cross-admissible all-six assignment satisfies (1) for its canonical maxima. Conversely, one cross-admissible assignment violating it would be constructive. A complete external representation of the crossing assignments is a separate premise; factorization does not itself enumerate or classify those assignments.

## Finite evaluation contract

The theorem replaces an internal product of `64^4=16777216` raw mask combinations for each fixed crossing assignment by at most `4·64=256` local mask examinations, followed by one four-term exact reciprocal comparison in the all-six case. This is a count of the prescribed finite representation, not an executed enumeration or a runtime claim.

Every old-label three-multiset occurs in precisely one of these source categories:

| Occupied rows | Number of multisets | Use |
| --- | ---: | --- |
| Three | `4·3³=108` | Check cross-admissibility using the full old predicate |
| Two | `4·6·9=216` | Derive the individual forbidden internal bits |
| One | `4·10=40` | Check the within-row rule, or use (6) and (7) |
| Total | `364` | Covers repetitions as well as distinct labels |

These counts concern all old triple positions, not only present old edges. They justify the clause partition without running it. The four six-bit searches may use the explicit local rule and the precomputed forbidden-bit sets. No product of independently feasible row masks needs to be visited.

Useful future controls are the weighted score convention, repeated-label reduction, forbidden-bit rule, and minimum-integer tie. For example, with all crossing indicators zero, every row has maximal score five; the canonical red mask is 19 and the canonical blue mask is 14 under (8). For red, the three score-five possibilities use two ordinary pairs and their one permitted loop, with masks 19, 28, and 38. For blue they have masks 14, 21, and 50. This small hand check also shows why the all-six bound four cannot be imposed on arbitrary crossing assignments. No control was executed here, and this note does not allocate a preflight or native run.

## Scope

The result proves an exact product decomposition and simultaneous weighted maximization for fixed exact crossings in this old-pair link model. Repeated old labels, both initial color cases, and the final deletion exception are retained through the full predicate. It does not infer cross-admissibility from six aggregate counts, replace a complete crossing-family classification, admit `xxi` edges, or permit different masses within a row while retaining the same mass-independent score objective.

No crossing-family classifier was written or executed for this note, and no numerical classification outcome is assumed. A separate geometric exclusion of a crossing family would make its conditional corollary vacuous while leaving the general fixed-crossing factorization intact. The broader ordinary counterexample objective above `5/9` remains open.
