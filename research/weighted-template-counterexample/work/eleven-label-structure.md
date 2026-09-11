# Eleven-label missing graph

The [finite-bound transfer](finite-bound-transfer.md) leaves only one uniform eleven-label count pair above the required density: 43 repeated edges and 102 distinct edges, giving \(K=741\). The necessary graph structure below reduces that branch to twelve missing-pair graphs and 64 positions for one exceptional label up to symmetry. The [independent structure review](eleven-label-structure-review.md) verifies the derivation, explicit graphs and orbit coverage. This structural calculation does not itself construct or exclude an orientation of those graphs.

## Saturation and link degree

Let \(D\) orient \(i\to j\) when the repeated edge \(iij\) is present. In the residual branch, one label \(s\) has outdegree three and all other labels have outdegree four. Every absent distinct triple is an outgoing two-star, so the distinct-edge set is exactly the set of eligible triples. The missing graph \(M\) has an edge on a pair carrying neither orientation. It has eleven vertices and \(55-43=12\) edges.

Write \(r_v\) for the indegree of \(v\) in \(D\), and \(t_v\) for the number of distinct hyperedges containing it. Counting the absent triples containing \(v\) by their unique two-star center gives

\[
t_v=\binom{10}{2}-\binom{d_v^+}{2}
-\sum_{u\to v}(d_u^+-1).
\]

The published ordinary ten-vertex bound is 75. Deleting \(v\) leaves \(102-t_v\) distinct edges, hence \(t_v\ge27\). At an ordinary label \(v\ne s\), and at the exceptional label, respectively,

\[
t_v=39-3r_v+\mathbf1_{s\to v},
\qquad t_s=42-3r_s.
\]

The integrality of the degrees implies \(r_v\le4\) for \(v\ne s\) and \(r_s\le5\). Therefore

\[
\deg_M(v)=10-d_v^+-r_v\ge2,
\qquad \sum_v(\deg_M(v)-2)=24-22=2.
\]

The degree sequence of \(M\) thus has either one degree-four vertex and all remaining degrees two, or two degree-three vertices and all remaining degrees two.

## Short cycle exclusion

There is no triangle in \(M\). Suppose its three vertices form \(B\). For any of the eight labels \(v\notin B\), the orientation on \(B\cup\{v\}\) has no arcs inside \(B\). The saturated hypergraph is legal only if that four-set contains an outgoing two-star. Its center must be \(v\), so \(v\) sends at least two arcs into \(B\). The total indegree of the three labels in \(B\) is then at least sixteen. The indegree bounds above give an upper bound of thirteen even when \(s\in B\), a contradiction.

There is also no four-cycle in \(M\), whether induced or accompanied by a diagonal. On its four vertices the underlying graph of \(D\) is a subgraph of two disjoint edges. It cannot contain an outgoing two-star in any orientation. All four triples would therefore be eligible and present, contradicting full legality. Consequently \(M\) has girth at least five.

## Connected component and shape

A connected component with every vertex of degree two is a cycle. All components have minimum degree two. The total degree excess is two, and the excess in each component is an even nonnegative integer. Thus exactly one component has excess two; it has one more edge than vertex and is bicyclic. Every other component is a cycle.

Suppress degree-two vertices in the bicyclic component, retaining path lengths. If there is one degree-four vertex, the component consists of two cycles meeting at that vertex, a figure-eight. If there are two degree-three vertices, their suppressed connected multigraph has either three parallel edges, giving a theta graph, or one edge joining two vertices each carrying a loop, giving a barbell. These exhaust the possibilities by the degree condition.

A figure-eight of girth at least five has at least nine vertices. A barbell has at least ten. A theta graph with path lengths \(a\le b\le c\) has \(a+b\ge5\), hence \(a+b+c\ge8\), and at least seven vertices. A separate cycle would have at least five vertices. Since \(7+5>11\), no separate component is possible: \(M\) is connected.

The three forms have the following complete parameter lists on eleven vertices.

| Form | Parameter meaning | Allowed parameter |
| --- | --- | --- |
| Figure-eight | Lengths of the two cycles, sharing one vertex | \((5,7),(6,6)\) |
| Theta | Lengths of three internally disjoint paths between the branch vertices | \((1,4,7),(1,5,6),(2,3,7),(2,4,6),(2,5,5),(3,3,6),(3,4,5),(4,4,4)\) |
| Barbell | Two cycle lengths and the length of their joining path | \((5,5,2),(5,6,1)\) |

For the figure-eight the cycle lengths sum to twelve; for the theta the three path lengths sum to twelve; for the barbell the two cycle lengths and joining-path length sum to twelve. The girth condition gives precisely the restrictions used in the table. In a theta graph the length-one path is a direct edge, and at most one such path occurs in the list, so the constructed graphs are simple.

## Exact construction and orbit

[eleven_label_structure.py](eleven_label_structure.py) constructs all twelve graphs and checks connectedness, degree, edge count and girth. Exact adjacency-preserving backtracking verifies that the shapes are pairwise nonisomorphic and enumerates every automorphism of each shape. Its preliminary degree and distance signatures only prune impossible isomorphisms; every compatible permutation is still examined.

The [shape record](eleven-label-shape.json) lists every missing edge and all vertex orbits. An orientation with one exceptional outdegree-three label can be relabeled by a missing-graph automorphism to put that label at the least vertex in its orbit. Testing these representatives is therefore sufficient to cover every possible position. This reduction makes no assertion that two different orbits are equivalent.

The mathematical classification is the completeness proof for the graph family. The program checks the explicit realization and the symmetry reduction; checking twelve examples alone would not establish completeness. All conclusions inherit the stated ordinary finite bounds through [the transfer note](finite-bound-transfer.md).

## Reproduction

From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-pycache uv run --no-project python research/weighted-template-counterexample/work/eleven_label_structure.py --output research/weighted-template-counterexample/work/eleven-label-shape.json
```

The script uses only the Python standard library. A separate [orientation SAT certificate](eleven-label-sat.md) now excludes the entire saturated degree branch, without requiring this missing-graph classification. The twelve shapes remain a verified description of the necessary graph structure that was developed alongside that certificate.
