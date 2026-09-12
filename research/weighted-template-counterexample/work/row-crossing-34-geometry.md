# Crossing-sum-thirty-four geometry

## Result and limit

This bounded hand investigation concerns the fixed physical RBRB seed and the three crossing patterns with sum thirty-four and every crossing count at most six:

* One count four and five counts six.
* Two adjacent counts five and four counts six.
* Two disjoint counts five and four counts six.

It establishes two structural obstructions, independently of internal pairs, row masses, and improvement.

1. Every all-six cover assignment requires at least three additional missing pairs for literal legality. Consequently none of the three patterns can arise by deleting just two selected pairs from an all-six cover assignment. More generally, every actual realization of one of the three patterns must have a cover component whose selected missing-pair graph has no perfect matching.
2. For the one-count-four pattern, all four units of cover surplus cannot lie in a single component. Any actual realization must instead have two components with seven missing pairs each and one ordinary component with six.

No actual crossing fixture is obtained. The two split-surplus regimes for the count-four pattern, and the nonmatching regimes for the adjacent-five and disjoint-five patterns, remain open. This is not a universal exclusion of any of the three complete patterns. The [current report](../output/row-crossing-35-report.md) remains the source for the accepted necessary conditions on improving links; the ordinary counterexample objective remains unresolved, with best actual verified density `5/9`.

Lacia read the complete [entry](../ENTRY.md), current report, retained [four-cover graph proof](row-four-triangle-saturation.md), [all-six geometry](row-all-six-geometry.md), [near-six geometry](row-near-six-crossing.md), [exceptional cover](row-triple-cover.md), and the literal `present()` and `pair_data()` definitions in [row-link-model.py](row-link-model.py) as text. Independent hand analysts checked the two-zero repair obstruction, the component counts, and the final physical witnesses. This note receives a separate [full independent review](row-crossing-34-geometry-review.md).

No mathematical program, source import, AST processing, model generation, enumeration program, native solver, proof checker, or historical replay was used. No mathematical resource allocation is made. Only this new note and its authorized review are written; older artifacts remain unchanged.

## Exact cover representation

Write columns in `F_3`, physical rows `0,1,2,3` with colors RBRB, and

\[
t=(0,2,0,0),\qquad y_i=c_i+t_i.
\]

The nine retained old triples on the triangle omitting row i have column sum `t_i`. Each of the four covers partitions that triangle's twenty-seven crossing pairs. In transformed columns, a cover triple has multiset `{a,a,a−1}` for a component index a.

Component a has twelve vertices `(u,v)`, where u is the omitted row and v the minority row carrying `a−1`. Its edges are

\[
(u,v)(w,v)\quad(w\ne u,v),
\qquad (u,v)(v,u).
\tag{1}
\]

The first edges form four minority triangles and the second are exchanges. A selected graph edge represents a missing crossing pair. Its physical block is complementary to its two omitted-row indices. Every cover vertex has selected degree at least one. Every crossing cell belongs to exactly one component.

Put `d_ij=6−b_ij`. At crossing sum thirty-four, `Σd_ij=2` and there are twenty missing crossing pairs. On the cover omitting i the selected-degree surplus above one is

\[
s_i=\sum_{\{j,k\}\subseteq\{0,1,2,3\}\setminus\{i\}}d_{jk},
\qquad \sum_i s_i=4.
\tag{2}
\]

The three cases have the following omitted-class surplus patterns. The index names here describe the actual deficient blocks; they are not seed permutation symmetries.

| Deficient blocks | Surplus in omitted classes |
| --- | --- |
| `d_pq=2`, complement `{r,s}` | `(s_p,s_q,s_r,s_s)=(0,0,2,2)` |
| `d_pq=d_pr=1`, fourth row s | `(s_p,s_q,s_r,s_s)=(0,1,1,2)` |
| `d_pq=d_rs=1` | All four surpluses equal one |

Each twelve-vertex component needs at least six selected edges. Its total surplus is even, since it equals twice its edge count minus twelve. Therefore the component edge counts are exactly

\[
(8,6,6)\quad\text{or}\quad(7,7,6),
\tag{3}
\]

up to component order. A component with six edges is an ordinary perfect matching. No exact-one condition is imposed on a deficient cover.

For reference, the cover clauses have an exact, short literal completion. The extra old triples on physical supports 012 and 013 are

\[
(i,i,i-1),\qquad(i,i-1,i),\qquad i\in\mathbb F_3,
\tag{4}
\]

in physical row order. On support 123 they are

\[
(i,i,i+1),\qquad(i,i+1,i).
\tag{5}
\]

On support 023 the extras are its six all-column triples. Each support has exactly fifteen old triples: its nine cover triples and these six extras. This follows directly by dividing `present()` into its all-column, same-column, and two-column branches. Thus the thirty-six cover clauses together with these twenty-four additional clauses are equivalent to crossing-only legality.

Setting all internal pairs absent then satisfies every clause from an old triple with two positions in one row, including every repeated-label case. With repeated-new-label edges omitted, this would give a legal old-pair link if all sixty crossing clauses held. A cover assignment alone is not such a fixture.

## Two missing pairs never repair an all-six cover

The retained all-six classification has two regimes. Each of the following hand arguments produces three old triples whose selected crossing pairs are pairwise disjoint. Two newly missing pairs cannot block all three.

### Star-or-complete components

Write `h_a` for the center of the star in component a, or `*` for the complete exchange graph. In a physical block ij the unique missing cell from component a is

\[
(y_i,y_j)=
\left(a-\mathbf1_{\{h_a=j\}},\ a-\mathbf1_{\{h_a=i\}}\right).
\tag{6}
\]

Let `S={0,2,3}`. An all-column triple on S is a bijection p assigning the row `p(a)` to column a. Component a blocks it exactly when `h_a=p(a)`. An active center in S covers two of the six bijections; an inactive center covers none.

Except for the cases below, at least three bijections remain unblocked. This is a direct count: zero or one active center leaves at least four; two different active centers cover only three; two equal active centers cover four; and three active centers cover all six only when they coincide, otherwise they cover four. Different all-column triples on the same three physical rows share no crossing pair.

If all centers coincide at an active h, the three uniformly rotated common-star counteredges from the retained proof are old, selected, and pair-disjoint.

Suppose two centers coincide at an active h and the third differs, possibly being inactive. Normalize the exceptional component to zero by a uniform column rotation, so `h_1=h_2=h` and `h_0≠h`. The two unblocked all-column triples put h at column zero and interchange the other columns. Choose `j=2` when `h=0` or `2`, and `j=3` when `h=3`. The old triple

\[
0_1,\quad1_0,\quad j_1
\tag{7}
\]

has transformed values `(1,2,1)`. Under the common star h its three pairs are selected: subtracting one from the coordinate at h gives three distinct values. Changing component zero does not affect these pairs, because every cell of that component contains coordinate zero. Its only pair lying wholly in S has equal columns, so it shares no pair with either of the two all-column violations. The highest repeated-column vertex is red row zero, the singleton is in the predecessor column, and the two lowest columns differ. Hence (7) is literally old.

The final case has three different active centers, a bijection onto S. Exactly two all-column triples remain unblocked. Let a be the component whose center is row zero. Then

\[
0_a,\quad1_{a-1},\quad2_a
\tag{8}
\]

is another old triple, with transformed values `(a,a+1,a)`. Its equal-coordinate 02 pair is selected because component a is centered at an endpoint. Either row-one pair could be missing only if component `a+1` were centered at row one; all centers are in S. Thus all three pairs are selected. Its equal-column 02 pair and its two row-one pairs are disjoint from the pairs of the two all-column violations. The literal check is the same predecessor and unequal-bottom-column check as in (7).

These cases exhaust the star-or-complete regime.

### Three distinct matching types

Let `f(ij)` be the component carrying the ordinary matching type of physical block ij. Complementary blocks have the same f-value. The missing cells of that block are

\[
(f,f),\quad(f-1,f),\quad(f,f-1).
\tag{9}
\]

Normalize `f(23)=0` by a uniform column rotation. There are two orientations of the other two types. The following triples are selected old edges:

| `f(03),f(02)` | First triple | Second triple | Third triple |
| --- | --- | --- | --- |
| `1,2` | `0_0,2_1,3_2` | `0_2,2_0,3_1` | `1_1,2_2,3_1` |
| `2,1` | `0_0,2_2,3_1` | `0_2,2_1,3_0` | `0_0,1_2,2_0` |

The first two are the retained all-column witnesses. In the first orientation, the third triple has transformed values `(0,2,1)` on rows 123. Its cells in blocks 12,13,23 are respectively `(0,2),(0,1),(2,1)`, all outside (9). Its only common physical block with the first two witnesses is 23; its cell differs from both of theirs. The repeated physical column is one, with highest vertex blue row one, and singleton column two is its successor. Its lowest two columns differ, so the final deletion exception is absent.

In the second orientation, the third triple has transformed values `(0,1,0)` on rows 012. Its cells in blocks 01,02,12 are `(0,1),(0,0),(1,0)`, again outside (9). Its 02 cell differs from those of the first two witnesses, the only common physical block. The repeated physical column zero has highest vertex red row zero, the singleton column two is its predecessor, and the lowest columns differ. Thus the third triple is old in this orientation too.

The three witnesses in each row are pair-disjoint. This finishes the two-pair repair obstruction.

## Every surviving pattern needs a nonmatching component

Suppose each component in a proposed sum-thirty-four assignment contains a perfect matching. Select one in each, retaining eighteen missing pairs and dropping the other two. The resulting assignment saturates all four covers, though it need not satisfy the extra literal clauses. Its crossing counts `b'_ij` dominate the proposed counts.

In the retained perfect-matching classification, if m components use ordinary matching types and type t occurs `n_t` times, the two blocks of that type have

\[
b'_t=6+m-3n_t,\qquad \sum_t n_t=m.
\tag{10}
\]

If `m=1`, two complementary blocks have count four; no target here has two blocks at most four. If `m=2`, repeated matching types give a count-two block, while two different types give four blocks of count five; neither can dominate a target here. If `m=3`, any repeated type gives a count at most three. The remaining cases are `m=0`, or `m=3` with all three types different; both have every crossing count six.

Thus the extracted assignment would be an all-six cover assignment with exactly two extra missing pairs restored in the proposed link. The preceding obstruction excludes its literal legality. Every actual target under consideration must therefore have a component with no perfect matching.

## One count four with all surplus in one component

Let pq be the count-four block and `{r,s}` its complement. Suppose the component sizes are `(8,6,6)`. In the eight-edge component, omitted classes p,q have total selected degree three each, and r,s have total degree five each. Let `q_ij` count its missing cells. Incidence counting gives

\[
q_{pq}=q_{rs}+2,\qquad q_{pr}=q_{qs},\qquad q_{ps}=q_{qr}.
\]

Writing `D=(q_rs,q_pr,q_ps)=(x,y,z)`, we have `x+y+z=3`. The two ordinary components contribute, up to opposite-type order, `(2,2,2),(4,1,1),(6,0,0)`, or `(3,3,0)`. Subtracting their contribution from `(3,3,3)` leaves only `D=111` or a permutation of `300`. Since a block has only three cells in a single component, `q_pq=x+2≤3` forces `x≤1`. Hence the latter possibilities are only `030` and `003`.

For `D=030` or `003`, the six cells in the two complementary count-three blocks form an ordinary matching component, and the remaining two cells are in pq. Removing them gives an all-six cover assignment, already excluded above.

It remains to treat `D=111`. The defective component has all three of its pq cells and one cell in every other block. The other two components are stars or complete. Normalize the defective component to zero, and write their centers as `h_1,h_2`, allowing `*`.

### Literal forcing of the ordinary centers

Every component-zero cell contains transformed coordinate zero. If `h_1∈S={0,2,3}` and `h_2≠1`, the old triple (7), with j chosen from `h_1`, is still selected. Its equal-coordinate one pair contains `h_1`, so it is not the component-one zero. A row-one pair with transformed values one and two could be missing only when component two is centered at physical row one. Component zero does not meet the triple. This is a contradiction, including the case `h_2=*`.

It remains to examine inactive centers through the six all-column triples on S. In component zero, a missing unequal pair gives a directed arc `u→v` when row u carries zero and row v carries two. An all-column triple is blocked by this component exactly when that arc is present. The pq block has both orientations; every other block has at most one. Thus on S there are at most four arcs, and only pq can be bidirectional.

If `h_1` is active and `h_2=1`, the second normal component blocks none of these triples. The first blocks two. Covering the other four would require exactly the bidirectional star from `h_1` to the other two rows: its missing two arcs are between those other rows, whose bijections put `h_1` at column one. This requires two bidirectional blocks and is impossible.

If both centers are inactive, the component-zero bound of four arcs is insufficient. Therefore the only remaining possibility is that `h_1` is inactive and `h_2=t∈S`. The two triples blocked by the second component put t at column two. To cover the other four, component zero must have exactly the arcs

\[
p\leftrightarrow q,\qquad t\to p,\qquad t\to q,
\tag{11}
\]

where `S={p,q,t}` and physical row one is the fourth row. In particular, pq lies wholly in S. Rename t as r and physical row one as s for the following component calculation. These names preserve the actual row placements.

### The two possible component completions

Use the graph notation `P_j=(p,j)`, `Q_j=(q,j)`, `R_j=(r,j)`, and `S_j=(s,j)`. All three pq edges are already selected. The two arcs from r to p,q in (11) are respectively

\[
Q_pS_p,\qquad P_qS_q.
\]

The omitted-p and omitted-q cover vertices must each have degree one. The unique rs edge is one of `P_qQ_p`, `P_rQ_r`, `P_sQ_s`. The first would hit the already covered vertices `P_q,Q_p`, so it is impossible.

If the rs edge is `P_sQ_s`, the remaining p-s and q-s edges are forced to be `Q_rR_q` and `P_rR_p`, respectively. This is the ordinary star centered at r with two extra pq edges, and is excluded by the repair obstruction.

If the rs edge is `P_rQ_r`, the remaining p-s and q-s edges are forced to be `Q_sR_s` and `P_sR_s`. There is no further choice: the other cells in each block would hit an omitted-p or omitted-q vertex that already has its required degree one. This component has the following transformed zeros, where `D={p,q}` is now the endpoint set rather than the preceding count vector:

| Block orientation | Component-zero cells |
| --- | --- |
| pq | `(0,0),(0,2),(2,0)` |
| From D to r | `(2,0)` |
| From D to s | `(0,2)` |
| From r to s | `(2,0)` |

This is a genuinely nonmatching component; it is retained explicitly rather than treated as an ordinary cover with two extra zeros.

### The final component violates a physical old triple

Recall that `s=1`, `h_2=r∈S`, and `h_1` is inactive. If `h_1=*`, choose j so that `r∈{0,j}`. The old triple `0_0,1_2,j_0` has transformed values `(0,1,0)`. Its equal-zero pair is not pq because it contains r; neither row-one pair is a component-zero zero. A complete component one contributes only equal-one zeros, and component two contributes no cell using only values zero and one. The triple is selected and old by the red predecessor rule and unequal lowest columns. Hence `h_1=*` is impossible.

The only remaining normal centers are `h_1=1` and `h_2=r`. Incorporating their cells and undoing the row-one shift gives this table in **original physical columns**, not transformed coordinates:

| Physical block orientation | All missing cells |
| --- | --- |
| D to D | `(0,0),(0,2),(2,0),(1,1),(2,2)` |
| From D to r | `(2,0),(1,1),(1,2)` |
| From D to row 1 | `(0,0),(0,2),(2,0)` |
| From r to row 1 | `(2,1),(0,2),(2,2)` |

For `r=0` or `r=2`, the physical old triple `0_1,1_1,2_0` has all three pairs selected. For `r=3`, use `0_1,1_1,3_0`. Explicitly:

| r | Cells in D-r, D-1, r-1 orientation |
| --- | --- |
| 0 | `(0,1),(0,1),(1,1)` |
| 2 or 3 | `(1,0),(1,1),(0,1)` |

Every cell avoids its zero set. Each triple repeats physical column one with highest repeated vertex red row zero, while its singleton lies in predecessor column zero. Its bottom two columns differ. Thus the full literal predicate accepts it, and its selected pairs violate the old-edge link clause.

This closes the last completion. The one-count-four pattern cannot have component sizes `(8,6,6)`.

## Precise remainder

For one count four, write surplus by omitted classes r,s. Component parity and the total `(2,2)` leave exactly

\[
(2,2)+0+0,\qquad
(2,0)+(0,2)+0,\qquad
(1,1)+(1,1)+0.
\]

The first regime is now excluded. The latter two, both with edge counts `(7,7,6)`, remain open. The old near-six graph argument cannot simply remove them: two nonadjacent degree-two configurations with previously incompatible component counts can now contribute compensating counts in different components. A seven-edge component may also contain one degree-three vertex instead of two degree-two vertices.

For adjacent count-five blocks, the surplus vector `(0,1,1,2)` still permits both component-size patterns in (3). For disjoint count-five blocks, every omitted class has surplus one: a single eight-edge component has four degree-two vertices, while the two seven-edge components split the four exceptional omitted classes into pairs. No component-perfect-matching assumption may be imposed on these cases.

The exact remaining problem is to choose twenty graph edges satisfying (1), the relevant block counts and degree-surplus data, and the twenty-four extra clauses (4), (5), and the all-column 023 clauses, with at least one nonmatching component. For the count-four case only the two split-surplus regimes need remain. This representation preserves all physical row orders and is equivalent to crossing-only legality; it is not a realization or an authorized computation.

The investigation stops at this bounded gap. The failed attempt to find a fixture in the single eight-edge count-four mechanism and its surviving literal counteredges are retained above. There was no search execution, failure cost, retry, or discarded runtime artifact. Nothing here establishes a density improvement or closes the remaining fixed-seed route.
