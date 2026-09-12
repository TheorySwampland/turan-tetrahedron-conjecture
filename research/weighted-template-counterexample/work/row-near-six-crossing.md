# Five-six one-five crossing obstruction

## Result

No actual legal old-pair link on the fixed ordered RBRB seed has five crossing counts equal to six and the remaining crossing count equal to five.

The contradiction uses only old triples on three distinct rows. It is independent of internal loops and ordinary within-row pairs, row masses, unit-score bounds, and improvement. It covers every physical placement of the count-five block. In particular, setting every internal pair absent cannot realize this crossing pattern.

This closes the crossing-only possibility `(6,6,6,6,6,5)` in the [current boundary report](../output/row-zero-boundary-report.md). It does not close every other crossing-sum-thirty-five pattern, lower crossing sums, or the full four-row route. The ordinary counterexample objective remains unresolved, with best actual verified density `5/9`.

## Method and retained premise

Lacia read the complete entry, current report, [four-cover graph proof](row-four-triangle-saturation.md), [all-six crossing obstruction](row-all-six-geometry.md), and the literal `present()` predicate in [row-link-model.py](row-link-model.py) as text. Separate hand analysts independently checked the exceptional graph component, its count classification, the one-pair repair obstruction, and its literal physical-row contradiction. This complete note receives a separate [full independent review](row-near-six-crossing-review.md).

No mathematical program, source import, AST processing, model generation, program enumeration, native solver, proof checker, or historical replay was used. Only this new note and its authorized review are written. No resource allocation for mathematical execution is made. An initial possibility that every near-six cover assignment was an all-six assignment with one extra zero proved false: an exceptional component survives that reduction and is treated explicitly below.

Write physical rows `0,1,2,3` with colors RBRB, and columns in `F_3`. The retained cover level on the triangle omitting row i is

\[
(t_0,t_1,t_2,t_3)=(0,2,0,0).
\]

Its nine old cover triples have column sum `t_i`. This includes the separately checked exceptional RRB predecessor cover on rows `023`. Each cover partitions its twenty-seven crossing pairs. Set `y_i=c_i+t_i`. A cover triple has transformed-column multiset `{a,a,a−1}` for one component index a.

The retained graph has one vertex for each cover triple and one edge for each crossing pair, joining the two covers containing that pair. Component a has twelve vertices `(u,v)`, where u is the omitted row and v the row carrying the minority value `a−1`. Its edges are

\[
(u,v)(w,v)\quad(w\ne u,v),
\qquad (u,v)(v,u).
\tag{1}
\]

The first edges form four triangles, indexed by minority row v; the second are exchange edges. A selected graph edge means a missing crossing pair. Its physical block is complementary to its two omitted-row indices. Every cover vertex has selected degree at least one by literal legality.

This graph is available without assuming saturation of all four covers. Only the selected degrees below encode which covers are saturated.

## The unique defective component

Let pq be the physical count-five block and let `{r,s}` be its complementary row pair. The covers omitting p and q are saturated, with crossing sum eighteen. Each has nine missing pairs and every vertex selected degree one. The covers omitting r and s have sum seventeen and ten missing pairs each. Each therefore has exactly one selected-degree-two vertex and all other vertices of degree one.

There are exactly two degree-two vertices in the whole graph, one with omitted row r and one with omitted row s. They lie in the same component: otherwise a twelve-vertex component would have selected degree sum thirteen, contradicting the even degree sum of a graph. The other two components are ordinary perfect matchings.

Let `q_ij` count missing cells of block ij inside the defective component. Summing selected degrees over the three vertices with each omitted row gives total four for omitted r and s, and three for omitted p and q. Consequently

\[
q_{pq}=q_{rs}+1,\qquad q_{pr}=q_{qs},\qquad q_{ps}=q_{qr}.
\]

Write

\[
D=(x,y,z)=(q_{rs},q_{pr},q_{ps}),\qquad x+y+z=3.
\tag{2}
\]

These identities count selected graph incidences; they do not impose equality at the deficient covers.

An ordinary perfect-matching component is described by an exchange graph H on the four row indices, with every H-degree one or three. Thus H is one of three ordinary matchings, four stars, or the complete graph. In opposite-pair block counts, an ordinary matching contributes a permutation of `(3,0,0)` and a star or complete H contributes `(1,1,1)`.

The two ordinary components together therefore contribute, up to a permutation of opposite-pair types,

\[
(2,2,2),\quad(4,1,1),\quad(6,0,0),\quad(3,3,0).
\]

The desired total counts are three in every block except four in pq. Subtracting the ordinary contribution from `(3,3,3)` in (2), with nonnegative coordinates, leaves only

\[
D=(1,1,1)\quad\text{or a permutation of }(3,0,0).
\tag{3}
\]

In the first case both ordinary components are stars or complete; in the second they are two different ordinary matching types.

## Complete local graph classification

If the two degree-two vertices are joined by a selected edge, removing that edge restores a perfect matching in the defective component. The edge joins omitted rows r,s, so it corresponds to a missing cell of pq. Thus the full assignment is an all-six cover assignment with one additional missing pair.

We classify the alternatives without that selected edge. A minority triangle containing one degree-two vertex has a useful exact rule:

* If that vertex's exchange edge is absent, both other exchange edges at the triangle are absent, and both internal edges incident to the degree-two vertex are selected.
* If its exchange is selected, exactly one of the two other exchanges is selected, and its unique internal edge joins the remaining vertex.

A triangle without a degree-two vertex has exchange degree one or three, with the usual uniquely determined internal matching.

There are nine placements of the two degree-two vertices: three possible minority rows for each omitted row. In two placements they share minority p or q. Their common internal edge must be selected, since otherwise both would need an internal edge to the third triangle vertex, making its selected degree at least two. One placement is the exchange pair `(r,s),(s,r)`. If their exchange is absent, the local rule forces all exchanges incident to r or s absent. Normality of the remaining two minority triangles then forces

\[
H=\{pq\}.
\tag{4}
\]

This is an exceptional configuration with `D=(1,1,1)`. It is not a perfect matching plus one selected edge.

The remaining six placements have no edge between the two degree-two vertices in the underlying graph. They have two forms under exchanges of the index names p,q and r,s. This naming only describes the explicit component graph and does not permute the physical seed. Let Boolean variables

\[
(a,b,c,d,e,f)=(pq,pr,ps,qr,qs,rs)
\]

indicate membership in H.

For form I, with degree-two vertices `(r,p),(s,q)`, the local rule gives

\[
\begin{aligned}
b=0&\Rightarrow a=c=0,& b=1&\Rightarrow a+c=1,\\
e=0&\Rightarrow a=d=0,& e=1&\Rightarrow a+d=1,
\end{aligned}
\]

and the normality conditions make `b+d+f` and `c+e+f` odd. If a is one these conditions give the single path in the final table row; if a is zero the four choices of b,e give the first four rows. The internal edges are uniquely fixed by the local rule.

| H in form I | D |
| --- | --- |
| `{rs}` | `(2,0,1)` |
| `{qr,qs}` | `(0,1,2)` |
| `{pr,ps}` | `(0,1,2)` |
| `K4` without `pq` | `(0,1,2)` |
| `{pq,pr,qs}` | `(1,2,0)` |

For form II, with degree-two vertices `(r,p),(s,r)`, retain the b constraints and use

\[
f=0\Rightarrow b=d=0,
\qquad f=1\Rightarrow b+d=1,
\]

while `a+d+e` and `c+e+f` are odd. Splitting b into zero and one gives the following four possibilities.

| H in form II | D |
| --- | --- |
| `{qs}` | `(0,2,1)` |
| `{qr,rs}` | `(1,0,2)` |
| `{pq,pr,rs}` | `(2,1,0)` |
| `{pr,ps,qs,rs}` | `(0,2,1)` |

Each D is obtained by counting the selected exchange and internal edges in the block complementary to their omitted indices. In every row its coordinate multiset is `{0,1,2}`, contradicting (3). The Boolean conditions and their small case split establish completeness by hand; no assignment program was run.

Every surviving cover assignment is therefore either an all-six cover assignment with one additional missing pair, or the exceptional configuration (4) together with two star-or-complete components.

## One missing pair cannot repair an all-six cover assignment

The [all-six proof](row-all-six-geometry.md) classifies its cover assignments into two regimes. We strengthen its literal contradiction just enough to exclude a one-pair repair.

In the distinct-matching regime, let `f(ij)` be the component carrying the matching type of block ij. Complementary blocks have the same f-value, and the three types have different values. Its missing cells are

\[
(f,f),\quad(f-1,f),\quad(f,f-1).
\]

Set `α=f(23)`, `β=f(03)`, and `γ=f(02)`. The two triples on physical rows `023` with columns

\[
(\alpha,\beta,\gamma)
\quad\text{and}\quad
(\alpha-1,\beta-1,\gamma-1)
\]

are both all-column old triples and both have every crossing pair selected. In the first triple neither endpoint of a block has its f-value. In the second, its two endpoint values are f and `f+1`, also outside the displayed missing cells. The two triples share no crossing pair, so one new missing pair cannot block both.

In the star-or-complete regime let `h_a` be the star center in component a, or `*` for complete. For an all-column triple on physical rows `S={0,2,3}`, write `p(a)` for the row carrying column a. Its pair with columns `a,a−1` is missing exactly when `h_a=p(a)`. An active choice `h_a∈S` covers two of the six bijections p; an inactive choice covers none.

At most two active choices cover at most four bijections. With three active choices, if exactly two different centers occur the three conditions have two pair overlaps and no triple overlap, so their union has size four. If all three centers differ, they have three pair overlaps and one triple overlap, again giving size four. Thus every pattern except a common active center leaves at least two all-column old triples unblocked. Distinct all-column triples on these same rows share no crossing pair, since two columns determine the third.

For the remaining common center `h∈{0,2,3}`, the all-six proof gives the following old counteredge and transformed coordinates:

| h | Counteredge in physical row order | Transformed y-values |
| --- | --- | --- |
| 0 | `0_1,1_0,2_1` | `(1,2,1)` |
| 2 | `0_0,1_2,2_0` | `(0,1,0)` |
| 3 | `0_0,1_2,3_0` | `(0,1,0)` |

Its three uniform column rotations are old counteredges with pairwise disjoint crossing pairs. The common-star assignment is invariant under this rotation. Hence one additional missing pair cannot block them all. This completes the one-pair repair obstruction in both regimes.

## The exceptional component is also illegal

Normalize its component index to zero by uniform cyclic column rotation. This preserves the physical predicate and does not permute rows. Write `D={p,q}` for the endpoints of the deficient block and `F={r,s}` for the other rows. The exceptional configuration (4) has the following missing cells in transformed coordinates:

| Block orientation | Missing transformed cells in component zero |
| --- | --- |
| pq | `(2,0)` and `(0,2)` |
| rs | `(0,0)` |
| From D to F | `(0,2)` |

The first two cells are the internal matching contributions from minority p and q. The rs cell is the exchange pq. The four D-to-F cells come from the internal two-edge stars at minorities r and s. This accounts for all seven selected graph edges and gives two missing cells in pq and one elsewhere. The two normal components are stars or complete by (3); name their centers `h_1,h_2`, again allowing `*`.

Consider the six all-column old triples on the actual physical rows `S={0,2,3}`. Their transformed coordinates equal their physical columns. In the exceptional component, such a triple contains a missing pair exactly when its row p(0) carrying column zero belongs to D. If the zero is on D, either the other D endpoint has column two, or an F endpoint has column two, supplying one of the displayed zeros. If the zero is on F, no displayed zero is present.

The two ordinary components can block such a triple only by `h_1=p(1)` or `h_2=p(2)`.

If `|D∩S|=2`, the exceptional component covers four bijections and leaves the two with the sole F row at column zero. Their two remaining D rows occupy columns one and two in opposite orders. Covering both requires

\[
h_1=h_2=h\in D\cap S.
\tag{5}
\]

If `|D∩S|=1`, the exceptional component covers only two bijections. Each normal condition covers at most two, so covering the four remaining bijections requires two active conditions with disjoint two-element sets. Different centers overlap in one bijection; hence the centers must coincide. Their uncovered pair of bijections puts that common center at column zero, so it must be the unique row in `D∩S`. This gives (5) again. These two cases cover all six actual placements of D, since S omits only row one.

Compare the resulting assignment with the common-star all-six cover assignment centered at h. Components one and two are already identical. Let k be the other endpoint in D. In component zero the common-star assignment has:

* On hk, the zero `(h=0,k=2)`; the exception adds `(h=2,k=0)`.
* On a block from h to F, the same zero `(h=0,F=2)` as the exception.
* On a block from k to F, zero `(k=0,F=0)`; the exception replaces it by `(k=0,F=2)`.
* On the F-to-F block, the same zero `(0,0)`.

Thus every newly missing pair has transformed endpoint-value set `{0,2}`. The three retained common-star counteredges in the preceding table have transformed values `(1,2,1)` or `(0,1,0)`; none contains both zero and two. Their selected pairs therefore remain selected after the exceptional modification. Each counteredge is still old by the literal check below, contradicting legality for every h permitted by (5).

For h zero, its counteredge repeats column one with a highest red vertex and predecessor singleton at column zero. For h two or three, it repeats column zero with a highest red vertex and predecessor singleton at column two. In every case the two lowest positions have different columns, so the final blue-left/red-right deletion exception does not apply. These checks use the actual physical row order; the bottom blue color in the h-three case does not change the highest repeated-column color.

Both cover mechanisms are impossible under literal legality. This proves the stated crossing obstruction for every deficient-block placement, independently of internal completion or weights.

## Scope of the conclusion

The proof keeps the two deficient covers at selected degree at least one, with their precise one-unit surplus; it does not impose the all-six exact-one system on those covers. The exceptional mechanism is why the distinction matters. No legal fixture survives, and no native search or finite placement test is used to infer the result.

The conclusion excludes every actual crossing skeleton of this exact five-six/one-five pattern, including non-improving links with all internal pairs absent. Other crossing patterns remain subject to their own literal constraints. This is a structural exclusion in the fixed seed, not a resolution of the ordinary Turán conjecture or an actual density improvement.
