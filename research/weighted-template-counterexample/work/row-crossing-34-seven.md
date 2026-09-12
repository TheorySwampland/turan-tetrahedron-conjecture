# Crossing sum thirty-four with a seven

## Result and scope

At crossing sum `B=34`, the retained necessary conditions for an improving link containing a count-seven block give exactly twelve aggregate crossing patterns. Seven contain multiple count-seven blocks; all seven have explicit positive definite lower deficit matrices. Consequently, any improving link at this crossing sum that contains a seven must have exactly one seven and one of the five crossing vectors

\[
\begin{gathered}
(7,6,6,5,5,5),\quad (6,6,7,6,5,4),\quad
(7,5,6,6,5,5),\quad (5,7,6,6,6,4),\quad
(6,7,5,5,6,5).
\end{gathered}
\tag{1}
\]

Vectors use edge order `(01,02,03,12,13,23)`. These are necessary aggregate patterns, with no actual realization claimed. This note leaves their internal-matrix classification to a separate task. All assignments of aggregate indices to the fixed physical rows remain relevant: index relabeling in the proof does not assert a symmetry of physical seed legality.

The route fixes the ordered twelve-label RBRB seed, retains all old edges, gives equal cell masses within each row, and adds one label through an old-pair link while omitting all repeated-new-label edges `xxi`. Write `a_i` for its internal row counts, `A` for its count matrix, and `C=5J−A`. Improvement requires `wᵀCw<0` at positive row masses. The [canonical crossing-sum-thirty-five report](../output/row-crossing-35-report.md) supplies `B≤34`, at most two saturated triangles, `0≤a_i≤4`, and `b_ij≤7`. Every seven belongs to a saturated containing triangle by the retained [large-cross reduction](row-large-cross-four.md). Its endpoint types are only `00`, `01`, or `02`, by the [positive-endpoint theorem](row-seven-wedge.md) and retained endpoint bounds. The [double-seven center theorem](row-seven-center.md) forces the center's internal count to zero in each `774` triangle.

Lacia read the complete entry and canonical report. The classification and lower forms below were derived by hand, with a separate analyst independently classifying the crossing patterns and checking the forms. The complete primary has a separate [independent review](row-crossing-34-seven-review.md). No mathematical program, source import, AST processing, enumeration program, model generation, native call, or historical replay was used. This note supplies no execution allocation. The ordinary counterexample objective remains open.

## Triangle deficit parameterization

Let `T_i` be the crossing-count sum on the triangle omitting row i and put `δ_i=18−T_i`. The cover bound gives `δ_i≥0`, and each edge belongs to two triangles, so

\[
\sum_i\delta_i=72-2B=4.
\tag{2}
\]

A seven needs a saturated containing triangle, so at least one deficit vanishes. At most two deficits vanish by the retained saturated-triangle bound. The partitions of four satisfying these two requirements are exactly

\[
(3,1,0,0),\qquad(2,2,0,0),\qquad(2,1,1,0).
\tag{3}
\]

Indeed, the other partitions are `(4,0,0,0)`, which has three saturated triangles, and `(1,1,1,1)`, which has none. Since the degree sum incident to row i is `B−T_i=16+δ_i`, opposite edges satisfy

\[
b_{ij}-b_{k\ell}=\delta_i+\delta_j-2,
\qquad \{i,j,k,\ell\}=\{0,1,2,3\}.
\tag{4}
\]

This identity follows by adding the incident sums at i and j: the result is `B+b_ij−b_kℓ`.

### Two saturated triangles

Name the deficits `(p,q,0,0)`, where `p+q=4` and `p≥q>0`. Put `b_23=z`, `b_02=x`, and `b_03=y`. Equations (4) and `T_1=18−q` give the complete parameterization

\[
\begin{aligned}
(b_{01},b_{02},b_{03},b_{12},b_{13},b_{23})
&=(z+2,x,y,y-(p-2),x-(p-2),z),\\
x+y+z&=14+p.
\end{aligned}
\tag{5}
\]

Interchanging the two zero-deficit index names permits `x≤y`. The crossing maximum gives `z≤5` and `x,y≤7`.

For `p=3`, the equation is `x+y+z=17`, so `3≤z≤5`. The complete ordered possibilities are

\[
(z;x,y)=(5;5,7),\ (5;6,6),\ (4;6,7),\ (3;7,7).
\tag{6}
\]

For `p=2`, the equation is `x+y+z=16`, so `2≤z≤5`. The complete ordered possibilities are

\[
(z;x,y)=(5;4,7),\ (5;5,6),\ (4;5,7),\
(4;6,6),\ (3;6,7),\ (2;7,7).
\tag{7}
\]

For each fixed z these lists are simply all pairs of integers at most seven with the required sum and `x≤y`. The entry `(4;6,6)` in (7) gives `(6,6,6,6,6,4)` and contains no seven, so it is omitted from the present branch. Every seven in the other nine vectors belongs to triangle `012` or `013`, both saturated. The values of z and the unordered pair `{x,y}` distinguish their aggregate orbits: the positive-deficit index set and zero-deficit index set must each be preserved.

### One saturated triangle

Name the deficits `(2,1,1,0)`, so the sole saturated triangle is `012`. Every seven must lie in this triangle. Set `b_01=x`, `b_02=y`, and `b_12=z`; then (4) gives

\[
(b_{01},b_{02},b_{03},b_{12},b_{13},b_{23})
=(x,y,z,z,y-1,x-1),\qquad x+y+z=18.
\tag{8}
\]

Because the outside edge `03` cannot be seven, `z≤6`. Interchanging indices 1 and 2 permits `x≤y`. At least one of x,y must be seven, so the full list is

\[
(z;x,y)=(6;5,7),\ (5;6,7),\ (4;7,7).
\tag{9}
\]

The only other bounded pair at z six is `(6,6)`, which has no seven. Smaller z would require `x+y>14`. Every seven in (9) lies in the required triangle `012`. The unique deficit-two and deficit-zero rows fix indices 0 and 3; only indices 1 and 2 can be exchanged, so the listed orbits are distinct.

### Complete crossing list

The following twelve vectors therefore satisfy exactly the crossing-count conditions being classified. The labels preserve the six-entry list (7), with its no-seven case B4 absent.

| Tag | Triangle deficits | Crossing vector | Count-seven edges | Present conclusion |
| --- | --- | --- | --- | --- |
| A1 | `(3,1,0,0)` | `(7,5,7,6,4,5)` | `01,03` | Positive definite lower matrix |
| A2 | `(3,1,0,0)` | `(7,6,6,5,5,5)` | `01` | Retained in (1) |
| A3 | `(3,1,0,0)` | `(6,6,7,6,5,4)` | `03` | Retained in (1) |
| A4 | `(3,1,0,0)` | `(5,7,7,6,6,3)` | `02,03` | Positive definite lower matrix |
| B1 | `(2,2,0,0)` | `(7,4,7,7,4,5)` | `01,03,12` | Positive definite lower matrix |
| B2 | `(2,2,0,0)` | `(7,5,6,6,5,5)` | `01` | Retained in (1) |
| B3 | `(2,2,0,0)` | `(6,5,7,7,5,4)` | `03,12` | Positive definite lower matrix |
| B5 | `(2,2,0,0)` | `(5,6,7,7,6,3)` | `03,12` | Positive definite lower matrix |
| B6 | `(2,2,0,0)` | `(4,7,7,7,7,2)` | `02,03,12,13` | Positive definite lower matrix |
| C1 | `(2,1,1,0)` | `(5,7,6,6,6,4)` | `02` | Retained in (1) |
| C2 | `(2,1,1,0)` | `(6,7,5,5,6,5)` | `02` | Retained in (1) |
| C3 | `(2,1,1,0)` | `(7,7,4,4,6,6)` | `01,02` | Positive definite lower matrix |

Distinct deficit multisets separate the three groups. The parameter arguments above separate the entries within each group. Thus there is neither an omitted aggregate orbit nor a duplicate orbit in the table. This does not say that all twelve patterns satisfy every literal or proper-support condition.

## Multiple-seven exclusion

Write `d_i=5−a_i`. Every row has `d_i≥1`; every seven endpoint has `d_i≥3`; and each forced empty center has `d_i=5`. For each multiple-seven pattern define `C_*` to have exactly its actual off-diagonal entries `5−b_ij` and the following diagonal:

| Tag | Diagonal of `C_*` | Empty center used |
| --- | --- | --- |
| A1 | `(5,3,1,3)` | Row 0 of `013` |
| A4 | `(3,1,3,3)` | None |
| B1 | `(5,5,3,3)` | Row 0 of `013`, row 1 of `012` |
| B3 | `(3,3,3,3)` | None |
| B5 | `(3,3,3,3)` | None |
| B6 | `(3,3,5,5)` | Row 2 of `012`, row 3 of `013` |
| C3 | `(5,3,3,1)` | Row 0 of `012` |

Each cited center has exactly two incident sevens and leaf count four. Therefore the actual C equals `C_*` plus a nonnegative diagonal matrix. It suffices to prove `C_*` positive definite. In fact, this part needs only the endpoint bound `a_i≤2`, rather than the stronger zero-endpoint condition, together with the listed center theorem and `a_i≤4`. Neither the internal total bound nor a unit-score condition is needed.

### Adjacent seven with an outside row

For A1, direct expansion gives

\[
\begin{aligned}
w^{\mathsf T}C_*w
={}&(w_2-w_1)^2
+2(w_1-w_0+w_3/2)^2\\
&+\frac52(w_3-2w_0/5)^2+\frac{13}{5}w_0^2.
\end{aligned}
\tag{10}
\]

The form has diagonal `(5,3,1,3)` and off-diagonal entries `(-2,0,-2,-1,1,0)`, as required. Its four squares can vanish together only at zero.

For A4, put `U=w_2+w_3` and `V=w_2−w_3`. Then

\[
w^{\mathsf T}C_*w
=(w_1-U)^2+\frac32(U-4w_0/3)^2
+\frac13w_0^2+\frac12V^2.
\tag{11}
\]

Expanding gives `3w_0²+w_1²+3w_2²+3w_3²−4w_0(w_2+w_3)−2w_1(w_2+w_3)+4w_2w_3`, exactly its lower matrix. The square conditions again force every coordinate zero.

For C3, the corresponding identity is

\[
\begin{aligned}
w^{\mathsf T}C_*w
={}&(w_3+w_0-w_1-w_2)^2\\
&+2(w_1-w_0/2)^2+2(w_2-w_0/2)^2+3w_0^2.
\end{aligned}
\tag{12}
\]

It gives diagonal `(5,3,3,1)` and off-diagonal entries `(-2,-2,1,1,-1,-1)`. Vanishing of its four squares also forces zero.

### Paired-row form

For the remaining four cases define

\[
U=w_0+w_1,\quad P=w_0-w_1,\quad
V=w_2+w_3,\quad Q=w_2-w_3.
\tag{13}
\]

The exact lower forms and their square decompositions are:

\[
\begin{aligned}
\mathrm{B1}:\quad
w^{\mathsf T}C_*w
&=\frac32U^2+\frac72P^2+\frac32V^2+\frac32Q^2-UV+3PQ\\
&=\frac32(V-U/3)^2+\frac43U^2
+\frac32(Q+P)^2+2P^2;\\[3pt]
\mathrm{B3}:\quad
w^{\mathsf T}C_*w
&=U^2+2P^2+2V^2+Q^2-2UV+2PQ\\
&=(U-V)^2+V^2+(Q+P)^2+P^2;\\[3pt]
\mathrm{B5}:\quad
w^{\mathsf T}C_*w
&=\frac32U^2+\frac32P^2+\frac52V^2+\frac12Q^2-3UV+PQ\\
&=\frac32(U-V)^2+V^2+\frac12(Q+P)^2+P^2;\\[3pt]
\mathrm{B6}:\quad
w^{\mathsf T}C_*w
&=2U^2+P^2+4V^2+Q^2-4UV\\
&=2(U-V)^2+2V^2+P^2+Q^2.
\end{aligned}
\tag{14}
\]

For example, B1 has within-pair entries `C_01=−2`, `C_23=0`, and between-pair block `[[1,−2],[−2,1]]`, giving the first expanded line. B3, B5, and B6 have between-pair blocks `[[0,−2],[−2,0]]`, `[[-1,−2],[-2,−1]]`, and `[[-2,−2],[-2,−2]]`, respectively; their displayed expansions retain both signs of every off-diagonal entry. Each final line is a sum of positive multiples of squares that vanish simultaneously only when `U=P=V=Q=0`. Thus all four matrices are positive definite.

Equations (10)–(14) prove positive definiteness for all seven multiple-seven lower matrices. Adding the actual nonnegative diagonal difference preserves it. This rules out improvement for every actual physical placement and every internal assignment obeying the retained endpoint and center bounds, without asserting that the aggregate crossing patterns themselves are illegal.

## Handoff

The complete crossing classification and seven uniform exclusions reduce this branch to the five single-seven vectors in (1). Their zero-endpoint restriction remains available for the separate matrix analysis; this note neither discards an endpoint orientation nor assumes row-permutation symmetry of the literal seed. A further proof or exact realization analysis must cover all relevant physical assignments.

No finite candidate, native exclusion, or stronger global crossing bound is claimed by this note. In particular the no-seven part of `B=34`, lower crossing sums, and changes to the fixed construction route remain outside its conclusion.
