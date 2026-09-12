# Internal completion and a loop-only inequality

## Result

Every actual legal old-pair link whose internal-row choices contain only loops is non-improving at every nonnegative homogeneous row-mass vector. This covers arbitrary crossing counts and every physical placement in the fixed twelve-label RBRB seed. It does not assume a unit-score cutoff, a crossing-sum cutoff, an improvement-only endpoint bound, or the completed proper-support theorem.

Write `a_i` for the internal count, `b_ij` for the crossing count, `A` for this row matrix, `C=5J−A`, and `S=∑z_i`. Thus `d_i=C_ii=5−a_i`, `c_ij=5−b_ij`, and the ordered link score is `W_L(z)=zᵀAz`. The conclusion is

\[
z^{\mathsf T}Az\le\left(5-\frac1{32}\right)S^2
\qquad(z_i\ge0).
\tag{1}
\]

When every crossing is at most seven and at least one is seven, the proof gives the stronger quantitative inequality

\[
z^{\mathsf T}Cz\ge\frac{S^2}{11}.
\tag{2}
\]

When a crossing is eight or nine, it gives `zᵀCz≥S²/5`. These statements concern selected internal masks containing no ordinary pair; a row with one selected ordinary pair and no selected loop has internal count two but does not belong to this family.

For an arbitrary actual link, let `m_i` be its number of selected ordinary internal pairs in row i. Deleting those pairs and applying (1) gives the necessary weighted tradeoff

\[
W_L(z)-5S^2\le2\sum_i m_i z_i^2-\frac{S^2}{32}.
\tag{2a}
\]

In particular, improvement requires `∑m_i z_i²>S²/64`. For arbitrary fixed exact crossings, there is also a closed formula for their maximal internal completion. It replaces the six-bit local maximization in the [factorization theorem](row-internal-factorization.md) by three counts of available bits. The theorem below therefore supplies both a direct weighted exclusion and a compact way to identify the internal choices a remaining constructive direction must use.

Lacia read the complete [entry](../ENTRY.md), the [current report](../output/row-crossing-34-report.md), the frozen [literal predicate](row-link-model.py), and the full factorization proof. The argument has a separate [independent hand review](row-lower-crossing-mechanism-review.md). This note uses hand reasoning and source reads only: no mathematical program, model import, enumeration execution, compilation, native call, or historical replay was performed. No exact-target list or new experiment is proposed.

## Literal loop tradeoff

The old predicate is `present()` in `row-link-model.py`, with SHA-256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. Physical row zero is highest; colors are RBRB. Columns lie in `Z/3Z`. A selected loop at label u means the edge `xuu` is present, while every edge with the new label repeated, including `xxu`, remains omitted.

Legality requires that every actual old triple have a missing link pair, with repeated occurrences interpreted as the same Boolean variable. In particular, an old edge `(u,u,v)` and a selected loop `uu` force the crossing `uv` to be absent. This repeated-label condition is essential here.

For any two rows, normalize the physically upper row U to red by reflecting all columns and exchanging both colors if needed. This operation preserves the predicate, including the final deletion: cyclic orientation and the red/blue deletion directions reverse together, and left/right exchange preserves the final blue-left/red-right test. Let V denote the lower row, and write a crossing cell as `(U-column,V-column)`.

| Selected loop | A forced missing crossing | Reason the repeated-label old triple is present |
| --- | --- | --- |
| U loop i | `(i,i−1)` | The repeated highest red column i has singleton predecessor, so the first deletion does not apply. If the left column is blue, the right is the upper red column, but the bottom two positions are in different columns, so the final deletion does not apply. |
| Red V loop j | `(j−1,j)` | The repeated lower red column j has singleton predecessor. The highest left-column position is the upper red label, so the final deletion does not apply. |
| Blue V loop j | `(j,j)` | All columns agree and the highest two positions have different colors. |

Within each row, distinct loops force distinct cells. The three displayed offset classes `V-column−U-column` are respectively `−1,+1,0`, so the upper and lower endpoint sets are disjoint in both color cases. Undoing the normalization covers upper blue as well. Thus every link, even one also selecting ordinary internal pairs, obeys the loop-count bound

\[
b_{ij}\le9-\ell_i-\ell_j,
\tag{3}
\]

where `ℓ_i` is the number of selected loops in row i. In the family studied here `a_i=ℓ_i`, hence

\[
0\le a_i\le3,\qquad
b_{ij}\le9-a_i-a_j.
\tag{4}
\]

The second unconditional premise is the accepted nine-triple covering inequality, on each of the four physical row supports:

\[
b_{ij}+b_{ik}+b_{jk}\le18.
\tag{5}
\]

The [triangle-cover proof](row-triple-cover.md) supplies the exceptional support, and the [triple-deficit proof](row-triple-deficit.md) records the complete four-support bound. The literal covering premise retains the RRB exception; it is not an assumption that every support has the same Latin equation.

The remaining proof works for every symmetric aggregate matrix with integral internal and crossing counts satisfying (4), (5), and crossing counts between zero and nine. It consequently does not require any further literal realization argument or physical row permutation symmetry.

## Two elementary comparison tools

All quadratic inequalities below are on the nonnegative orthant. Replacing a positive off-diagonal coefficient by zero, or by a smaller positive coefficient, lowers the form there. Such a replacement need not preserve matrix order on arbitrary real vectors. The lower comparison matrices used in the proof are positive semidefinite; the original matrices are asserted to be copositive.

First, let M be symmetric with nonpositive off-diagonals. If a strictly positive vector t satisfies

\[
M_{ii}t_i\ge\sum_{j\ne i}|M_{ij}|t_j,
\tag{6}
\]

then M is positive semidefinite. Indeed, `diag(t) M diag(t)` has nonnegative diagonal residuals after subtracting one nonnegative multiple of `(e_i−e_j)(e_i−e_j)ᵀ` for each negative off-diagonal. It is a sum of those positive semidefinite matrices and a nonnegative diagonal matrix.

Second, suppose a symmetric matrix D has `D_ij=−p`, with `p>0`. For masses `z_i=t+u`, `z_j=u`, where `t,u≥0`, put `z'` equal to z except that its i-coordinate is t and its j-coordinate is zero. Direct expansion gives

\[
\begin{aligned}
z^{\mathsf T}Dz-(z')^{\mathsf T}Dz'
={}&2(D_{ii}-p)tu
 +(D_{ii}+D_{jj}-2p)u^2\\
&+2u\sum_{k\notin\{i,j\}}(D_{ik}+D_{jk})z_k.
\end{aligned}
\tag{7}
\]

If `z_j≥z_i`, exchange the endpoint names. Consequently D is copositive whenever its proper principal forms are copositive, both endpoint diagonals are at least p, and every outside coefficient sum in (7) is nonnegative. This is the endpoint contraction used in the [large-cross proof](row-large-cross-four.md), with its identity included here so the quantitative application can be checked directly.

## Quantitative bound on three rows

For any three rows satisfying (4) and (5), the stronger proper-support statement is

\[
z^{\mathsf T}Cz\ge z_1^2+z_2^2+z_3^2
\qquad(z_1,z_2,z_3\ge0).
\tag{8}
\]

Equivalently, `D=C−I` is copositive. Its diagonal at a count-a row is `4−a`.

Every two-row principal form of D is copositive. If its crossing coefficient is nonnegative, all its coefficients are nonnegative. Otherwise write it as `−p`, so `p=b−5>0`. Equation (4) gives

\[
p\le4-a_i-a_j\le\min(4-a_i,4-a_j).
\tag{9}
\]

Its quadratic form is therefore at least `p(z_i−z_j)²`.

If one crossing is eight or nine, then `p≥3`. The triangle bound implies

\[
D_{ik}+D_{jk}=10-b_{ik}-b_{jk}\ge p-3\ge0.
\tag{10}
\]

Both endpoint diagonals of D are at least p by (9). Applying (7) and the two-row result proves (8) in this case.

It remains to consider crossings at most seven. Let H be the graph of pairs having crossing count seven. Three such edges would violate (5), so H has zero, one, or two edges.

### No count-seven edge

Every negative off-diagonal is `−1`, and (4) permits it only when the endpoint counts sum to at most three. Replace all nonnegative off-diagonals of D by zero. For the resulting comparison matrix choose

\[
t(a)=\begin{cases}2,&a=3,\\1,&a\in\{0,1,2\}.\end{cases}
\]

A count-zero row has scaled diagonal four and at most two neighbors of weight two. A count-one row has scaled diagonal three and only neighbors of weight one. A count-two row has scaled diagonal two and only neighbors of weight one. A count-three row has scaled diagonal two and only count-zero neighbors. Thus (6) holds in all four cases. This proves (8).

### One count-seven edge

The endpoint counts of this edge satisfy `a+b≤2`. Its coefficient is `−2`. The two coefficients to the third row are each at least minus one, and their sum is at least minus one by (5). Integrality therefore permits at most one further negative coefficient. If present, call its endpoint on the count-seven edge the count-a row and call the third count c. This light coefficient is `−1`, and (4) gives `a+c≤3`.

Discard all nonnegative mixed coefficients. Eliminating the other two diagonal coordinates in this lower path matrix for D leaves

\[
4-a-\frac4{4-b}-\frac1{4-c}.
\tag{11}
\]

For fixed `a∈{0,1,2}`, this is minimized by `b=2−a` and `c=3−a`. The three resulting lower bounds are

\[
4-a-\frac4{2+a}-\frac1{1+a}
=\begin{cases}
1,&a=0,\\
7/6,&a=1,\\
2/3,&a=2.
\end{cases}
\tag{12}
\]

All eliminated diagonals are positive. This lower comparison matrix is positive definite. If the light negative edge is absent, the positive two-row block and the isolated positive diagonal give the same conclusion without its last subtraction. This proves (8).

### Two count-seven edges

The two edges share a center of count `a∈{0,1,2}`. Each leaf has count at most `2−a` by (4), and the leaf crossing is at most four by (5). On nonnegative vectors D dominates

\[
\begin{pmatrix}
4-a&-2&-2\\
-2&2+a&1\\
-2&1&2+a
\end{pmatrix}.
\tag{13}
\]

The leaf block has eigenvalues `3+a` and `1+a`, both positive. Its Schur complement is

\[
4-a-\frac8{3+a}
=\begin{cases}
4/3,&a=0,\\
1,&a=1,\\
2/5,&a=2.
\end{cases}
\tag{14}
\]

This lower matrix is positive definite, completing the exhaustive three-row argument. No actual saturated-center theorem was needed for this comparison; even formal count-two centers are safely included.

## Four-row consequence

First suppose every crossing is at most six. Every negative coefficient of C is minus one, with endpoint counts summing to at most three. Apply the comparison to `C−I/8`: delete its nonnegative off-diagonals and use (6) with

\[
t(a)=\begin{cases}8/5,&a=3,\\9/8,&a=2,\\1,&a\in\{0,1\}.\end{cases}
\]

The diagonal and neighbor bounds are respectively

\[
\begin{array}{c|c|c}
a& (5-a-1/8)t(a)&\text{maximum neighbor-weight sum}\\\hline
0&39/8&24/5\\
1&31/8&27/8\\
2&207/64&3\\
3&3&3
\end{array}
\tag{15}
\]

Each diagonal in the table is at least its displayed neighbor sum. A count-three row has only count-zero negative neighbors; a count-two row only count-zero or count-one negative neighbors; a count-one row only neighbors of count at most two. These restrictions follow directly from (4). The comparison is positive semidefinite, proving

\[
z^{\mathsf T}Cz\ge\frac18\sum_i z_i^2\ge\frac{S^2}{32}.
\tag{15a}
\]

This first case needs no triangle or score premise.

Next suppose a crossing is eight or nine, and use its endpoints in (7) for C. Put `p=b_ij−5`. Equations (4) and (5) give

\[
d_i-p\ge1,\qquad d_j-p\ge1,\qquad
d_i+d_j-2p\ge11-b_{ij}\ge2,
\qquad c_{ik}+c_{jk}\ge p-3\ge0.
\tag{16}
\]

Apply (8) to the remaining three-row form. With outside masses y and w, (7) yields

\[
z^{\mathsf T}Cz\ge t^2+y^2+w^2+2u^2
\ge\frac{(t+y+w+2u)^2}{5}
=\frac{S^2}{5}.
\tag{17}
\]

The second inequality is weighted Cauchy. This step uses the newly proved three-row inequality at arbitrary crossing counts, so it does not invoke any earlier improvement-only large-cross exclusion.

Finally suppose all crossings are at most seven and one is seven. Choose its endpoints in (7), so `p=2`. From (4), their internal counts sum to at most two, and hence

\[
d_i,d_j\ge3,\qquad d_i+d_j-4\ge4.
\tag{18}
\]

Each outside coefficient sum is at least minus one by (5). Write `V=y+w`. Using (8), (7) gives

\[
\begin{aligned}
z^{\mathsf T}Cz
&\ge t^2+y^2+w^2+4u^2-2uV\\
&\ge t^2+\left(2u-\frac V2\right)^2+\frac{V^2}{4}.
\end{aligned}
\tag{19}
\]

Since

\[
S=t+\left(2u-\frac V2\right)+3\left(\frac V2\right),
\]

Cauchy bounds `S²` by eleven times the final expression in (19). The middle summand may be negative; Cauchy is valid for either sign. This proves (2). Equations (15a), (17), and (19) cover all crossing counts from zero to nine. The smallest of the three uniform constants is `1/32`, establishing (1).

## Exact maximal internal completion

Fix all 54 crossing indicators, and first require their complete three-distinct-row old-edge legality. For each row, call an internal bit available if no two-row old-edge clause forbids it after those crossings are fixed. This definition includes repeated-label clauses and the complete initial and final color deletions. It is the forbidden-set definition in the [factorization theorem](row-internal-factorization.md); availability is not inferred merely from the six aggregate crossing counts.

Pair loop i with its unique incompatible ordinary pair: `{i,i−1}` in a red row and `{i,i+1}` in a blue row. Let `L_i` indicate that loop's availability, and let `P_i` indicate the paired ordinary bit's availability. Define

\[
\ell=\sum_i L_i,\qquad
p=\sum_i P_i,\qquad
q=\sum_i P_i(1-L_i).
\tag{20}
\]

All three loop/pair exclusions are disjoint. The sole additional within-row restriction is that at most two ordinary pairs can be selected. For any selected ordinary index set T, choose every available loop outside T. The resulting internal count is

\[
\ell+\sum_{i\in T}(2-L_i),\qquad |T|\le2.
\tag{21}
\]

Each permitted gain is positive. There are q gains of two and `p−q` gains of one. Therefore the exact maximum is

\[
\boxed{a^{\max}=\ell+\min(2,p)+\min(2,q).}
\tag{22}
\]

Equivalently, a small exact dual description is

\[
a^{\max}=\ell+\min_{\lambda\in\{0,1,2\}}
\left[2\lambda+\sum_i P_i\max(0,2-L_i-\lambda)\right]
=\ell+\min(p+q,2+q,4).
\tag{23}
\]

For the canonical minimum-integer tie rule, retain the internal bit order `(00,01,02,11,12,22)` from the factorization proof. Start with all available loops. Selecting ordinary i changes the unsigned mask by

\[
\Delta_i=2^{\operatorname{pos}(\text{ordinary }i)}
-L_i\,2^{\operatorname{pos}(\text{loop }i)}.
\tag{24}
\]

Choose `min(2,p)` available ordinary bits, ordered first by decreasing gain `2−L_i` and then by increasing `Δ_i`. This maximizes (21), and within the only equal-gain group it minimizes the sum of the independent mask changes. Thus it gives exactly the canonical mask, without inspecting all 64 masks. The ordinary and loop positions are fixed physical-column positions; no color or row permutation symmetry is assumed.

By factorization, the four independently maximizing masks coexist in an actual legal completion and dominate every other completion at every row-mass vector. If all ordinary bits are unavailable in all four rows, every completion is in the family already excluded by (1). More generally, any improving actual link must select an ordinary internal pair somewhere. Its corresponding crossing-dependent availability must survive both the repeated-label loop exclusions and the ordinary-pair two-row clauses. Formula (22) evaluates the maximal diagonal gain exactly, but it does not prove that every crossing-admissible skeleton permits too little gain.

## Scope and remaining mechanism

The weighted inequality is unconditional within the family with only selected internal loops. It is stronger than a statement about the remaining `B≤33` region: it allows all crossing sums and all six crossing counts, and closes them using only (4) and the accepted four-support triangle covers. The proof includes zero masses and zero internal masks. Its positive-gap statements do not require a maximal internal completion. The constants are sufficient bounds, not claimed to be optimal.

To justify the arbitrary-link tradeoff (2a), delete all selected ordinary internal pairs from an actual legal link L, leaving its loops and crossings unchanged. Deletion preserves legality, and the new link belongs to the proved family. If row i had `m_i` selected ordinary pairs, its ordered internal score decreases by exactly `2m_i z_i²`. Thus (1) proves (2a). When the unchanged maximum crossing is seven, (2) strengthens the subtracted term to `S²/11`; improvement then requires `∑m_i z_i²>S²/22`. When there is a crossing eight or nine, (17) strengthens it to `S²/5`. No claim of sufficiency follows from any of these necessary mass inequalities.

The exact completion formula applies to arbitrary legal crossing skeletons, including those supporting ordinary pairs. It is a representation theorem, not a finite classifier result. A potentially improving lower-crossing link must retain an ordinary internal pair and obtain enough of its doubled internal weight to offset the crossings that make that pair available. An inequality strong enough to rule out every such gain remains unproved here. In particular, this note neither declares all lower-crossing links copositive nor supplies an actual improving link or finite template above `5/9`.

The ordinary strict-density counterexample objective remains open. All statements retain the old RBRB seed edges, homogeneous masses within each row, one added label, and omission of `xxi` and `xxx`.
