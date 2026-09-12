# Row count geometry

## Status

Lacia derived this note by hand after reading the complete entry and the frozen [row-count route](row-cone.md), [row-mass mechanism](row-mass-mechanism.md), and literal [old-edge predicate](row-link-model.py). No mathematical program, enumeration, model import, native solver, or proof checker was executed. The nine-triple covering argument and the joint row-pair sharpening were developed with an independent analytic subagent and independently checked. A separate [review](row-count-geometry-review.md) records the final hand audit.

The recorded count cuts do not force copositivity. Three explicit aggregate matrices below exhibit different gaps; none is an actual legal link or counterexample. New legality arguments close these examples, but this note does not claim that the strengthened count conditions decide the complete target. Only the stronger cross-sum bound for rows 023 is assigned for incorporation into the next source batch. The joint pair bounds and saturated-star implication remain proved, unencoded facts.

Write `r_c` for column `c` of row `r`, with columns in `Z/3Z`. The row colors are RBRB. As before, `a_r=A_rr`, `b_rs=A_rs`, and `C=5J-A`.

## Nine-triple cover

The coordinated implementation pins the separately frozen [short covering proof](row-triple-cover.md). The expanded argument and fixed labels below agree with that proof.

The previously exceptional triple of rows 023 also satisfies

\[
b_{02}+b_{03}+b_{23}\le18.
\tag{1}
\]

Denote these rows by `A,B,C`, with colors red, red, blue. For each column `i`, take the three old triples

\[
(A_{i-1},B_i,C_i),\qquad
(A_i,B_{i-1},C_i),\qquad
(A_i,B_i,C_{i-1}).
\tag{2}
\]

Each has a repeated column `i` and singleton column `i-1`. The highest member of the repeated-column pair is red, whether the pair occupies rows AB, AC, or BC. The red rule permits its predecessor singleton. If the singleton belongs to A or B, the highest vertex of its column is red, so the additional blue-left/red-right exception cannot apply. If the singleton belongs to the blue row C, the bottom two positions have different columns, so that exception again cannot apply. Hence all nine triples are old edges under the exact predicate, including its final exception.

Their cross-pair sets partition the 27 pairs between the three rows. A same-column pair `(i,i)` occurs exactly in the triple whose remaining column is `i-1`. For a different-column pair, uniquely write its two columns as `{i,i-1}`; it occurs exactly in the triple whose remaining column is `i`. This proves both coverage and uniqueness without enumerating a link.

Each old triple gives the necessary link inequality that its three pair indicators sum to at most two. Summing the nine inequalities proves (1). The other three row triples already have the bound 18, using the six all-column triples and three same-column triples. Thus every three-row cross sum is at most 18.

For a fixed literal control, the nine triples in natural label coordinates are

\[
\begin{gathered}
(2,6,9),\ (0,8,9),\ (0,6,11),\\
(0,7,10),\ (1,6,10),\ (1,7,9),\\
(1,8,11),\ (2,7,11),\ (2,8,10).
\end{gathered}
\]

These are precisely (2), in `i=0,1,2` order and singleton-row A, B, C order. Their 27 pair occurrences contain each pair from blocks 02, 03, and 23 once.

## Joint pair sharpening

For any ordered pair of homogeneous rows, of either color, the original row-pair bounds can be strengthened to

\[
\begin{array}{c|c}
b& a+c\\\hline
7&\le4\\
8&\le1\\
9&=0.
\end{array}
\tag{3}
\]

Here `a,c` are the two diagonal coefficients and `b` is the cross count. Normalize the upper row to red by column reflection and color exchange when necessary, as in the existing row-pair proof. Let `M` be its `3×3` cross matrix and `q=9-b` the number of zero cells. Let `m_U,m_L` count selected ordinary pairs within the two rows, and let `ell_U,ell_L` count their selected loops. Then

\[
a+c=2(m_U+m_L)+\ell_U+\ell_L.
\]

An ordinary upper pair `e_i={i,i+1}` requires zeros separately in columns `{i+1,i-1}`, both within rows `{i,i+1}`. An ordinary lower pair `e_j` requires zeros separately in rows `{j+1,j-1}`, both within columns `{j,j+1}`. These are the two-row necessary zero conditions already proved from the literal predicate; the ordinary-pair conditions depend only on the upper row's color.

Suppose `q=2` and both rows contain an ordinary pair. The two available zeros must satisfy both ordinary-pair conditions. The lower condition uses two distinct rows, so

\[
\{j+1,j-1\}=\{i,i+1\},
\]

which forces `j=i-1`. But then the lower condition permits only columns `{i-1,i}`, while the upper condition requires a zero in column `i+1`. This is impossible. A single row also cannot contain two ordinary pairs when `q=2`, because its two pairs require zeros in all three columns or all three rows. Thus `m_U+m_L≤1`. For `q≤1`, even one ordinary pair is impossible because it needs two zeros.

Loop constraints give a joint bound rather than two separate bounds. An upper loop at column `i` forces zero cell `(i,i-1)`. A lower red loop at `j` forces `(j-1,j)`, whereas a lower blue loop forces `(j,j)`. Within either row, distinct loops force distinct cells. Across the two rows, the cells are disjoint because their column-minus-row offsets are respectively `-1`, `+1`, or `0` modulo three. Consequently

\[
\ell_U+\ell_L\le q
\]

for either lower color. Combining the ordinary-pair and loop bounds gives `a+c≤4` for `q=2`, `a+c≤1` for `q=1`, and `a+c=0` for `q=0`, proving (3) for every color choice.

A single linear consequence, weaker than the three implications in (3), is

\[
3(a+c)+8b\le72.
\tag{4}
\]

For `b≤5`, use `a+c≤10`; for `b=6`, the old ordered pair inequalities give `a+c≤8`; and for `b=7,8,9`, use (3). The resulting left-side bounds are respectively 70, 72, 68, 67, and 72. Neither (3) nor (4) is used by the currently assigned completion encoding.

## Saturated star

The following implication uses the particular RBR order of rows 012:

\[
a_0=a_1=a_2=4,\quad b_{01}=b_{02}=6
\quad\Longrightarrow\quad b_{12}\le4.
\tag{5}
\]

A row of diagonal score four has one of two types: P has one ordinary pair and two loops, while E has two ordinary pairs and no loops. A cross block with both endpoint scores four and `b=6` has exactly three zero cells. Its endpoint types must differ. PP would force four distinct loop-zero cells by the preceding argument. For EE, normalize the upper ordinary pairs to `01,12`. The upper constraints require one zero per column, with the column-2 zero at `12`, the column-1 zero in `01,11`, and the column-0 zero in `10,20`. The lower E constraints require one zero per row, forcing the zero set `{20,01,12}`. This set satisfies no lower ordinary pair: for any `e_j`, its required zero in row `j+1` would instead lie in column `j-1`, outside `{j,j+1}`.

For an opposite-color upper-red/lower-blue block, upper E and lower P are also impossible. Lower P forces two diagonal zero cells, while the preceding upper-E pattern permits only the diagonal cell `11`. Therefore block 01 forces row 0 to have type P and row 1 type E. Block 02 then forces row 2 type E.

Rotate columns so row 0 has ordinary pair `01` and loops `0,2`. In either of its cross blocks, the loops force zeros `02,21`. The remaining ordinary-pair requirement asks for a zero in `01` or `11`. A lower E row needs a zero in every row of the cross matrix, forcing `11`. Thus both blocks 01 and 02 have exactly zero set `{02,11,21}`. The permissible ordinary pairs in each lower row are exactly `01,12`, so these are its selected pairs.

Now the old triples

\[
(0_0,1_0,2_0),\quad
(0_1,1_0,2_2),\quad
(0_1,1_2,2_0),\quad
(0_2,1_2,2_2)
\]

force block-12 zeros `00,02,20,22`. The two all-column triples are old directly; the two same-column triples are old because their highest two rows have different colors. In each case the other two cross pairs are selected under the fixed zero pattern. Finally `(1_1,1_2,2_1)` is old: its highest repeated-column member is blue, its singleton is the permitted successor, and both column-highest colors are blue, so the final exception does not remove it. Its selected internal pair `1_1 1_2` forces a further block-12 zero in `11` or `21`. There are therefore at least five zero cells, proving (5).

This is a copositive reduction on those three rows. Under the premises of (5), their quadratic form is

\[
(x-y-z)^2+2(4-b_{12})yz\ge0
\qquad(x,y,z\ge0).
\]

The implication is stated only for the specified ordering. No corresponding classification of every center ordering or every three-row score profile is claimed.

## Aggregate obstruction

The matrices in this section are formal count assignments only. No 78-bit legal link realizing any of them has been supplied. Their purpose is to show why particular aggregate inequalities do not imply copositivity, and which new structural constraints exclude them.

First, take

\[
A^{(1)}=\begin{pmatrix}
3&4&7&7\\
4&3&4&4\\
7&4&3&7\\
7&4&7&3
\end{pmatrix}.
\]

It has unit score 78, diagonal sum 12, all ordered pair sums at most 10, and cross sums `(15,15,21,15)` on supports `(012,013,023,123)`. Thus it passes all cuts used in the initial row-cone pilot. At `z=(2,1,2,2)`, its formal score is `255>5·7²=245`. Bound (1) excludes it; bound (3) also excludes each of its `b=7` pairs with diagonal sum six.

Second, take

\[
A^{(2)}=\begin{pmatrix}
4&6&6&5\\
6&4&5&5\\
6&5&4&5\\
5&5&5&3
\end{pmatrix}.
\]

Its unit score is 79, diagonal sum 15, and cross sums are `(17,16,16,15)`. Every ordered pair bound holds, as do all strengthened cross bounds (1) and the pair sharpening (3). Its complement has the top-left block

\[
\begin{pmatrix}1&-1&-1\\-1&1&0\\-1&0&1\end{pmatrix}
\]

and the separate diagonal entry two. At `z=(3,2,2,1)`, its quadratic gap is `-7+2=-5`, or formally `W=325>320`. Its uniform score on rows 012 is 46. The saturated-star implication (5) excludes it because its `b_12` is five.

Third, even adding hypothetical uniform three-row bounds of 45 would not close the aggregate relaxation. Take

\[
A^{(3)}=\begin{pmatrix}
3&7&6&5\\
7&3&5&5\\
6&5&3&5\\
5&5&5&4
\end{pmatrix}.
\]

Its unit score is 79, diagonal sum 13, and cross sums are `(18,17,16,15)`. It passes all old ordered pair inequalities and every strengthened cross bound. Its uniform three-row scores are `(45,44,42,40)`. Nevertheless `z=(2,2,1,1)` gives quadratic gap `-1`, or formally `W=181>180`. Bound (3) excludes its block 01, where `b=7` and `a_0+a_1=6`.

The proposed general inequality

\[
\sum_{r\in I}a_r+2\sum_{r<s,\ r,s\in I}b_{rs}\le45
\qquad(|I|=3)
\]

has not been proved in this note. The ordinary finite-label exclusions and the old homogeneous equality identity do not by themselves establish that link derivative bound. The third example shows that even such a theorem, if later proved, would require additional geometric information to settle arbitrary row masses.

## Remaining question

The new arguments expose concrete information lost by the original ten-count inequalities: cross-block zero cells must cover particular old triples, and simultaneous diagonal saturation restricts the internal pair types and compatible zero patterns. These are valid reasons to strengthen aggregate cuts, independent of a solver's phase heuristic or the scores of its sampled links.

No claim is made that (1), (3), and (5), taken together, force copositivity for every legal link or for every aggregate matrix. The complete five-support criterion remains necessary for the unresolved remainder. The note supplies one small coordinated encoding improvement and additional proved structural reductions, without changing any frozen implementation or extending an execution budget.
