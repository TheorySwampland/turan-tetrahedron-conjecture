# Eleven-label structure review

## Outcome

The reduction in [eleven-label-structure.md](eleven-label-structure.md) passed independent mathematical and implementation review. Its twelve missing graphs exhaust the possible graph shapes in the residual uniform eleven-label branch, and the 64 recorded exceptional-vertex representatives cover every possible position of the outdegree-three label. No gap or counterexample was found.

This is a necessary-condition theorem. It does not show that any of the shapes admits a suitable orientation, or that all orientations are impossible. It inherits the published ordinary bounds \(T_{10}\le75\) and \(T_{11}\le102\) through [the finite-bound transfer](finite-bound-transfer.md). The original finite ordinary computations were not reproduced in this review.

The review read [ENTRY.md](../ENTRY.md) in full, checked the preceding transfer, and examined [the shape generator](eleven_label_structure.py) and [its exact output](eleven-label-shape.json). It used only the Python standard library and performed no native SAT search.

## Link count and missing degree

The preceding count reduction gives \(A=43\), \(T=102\), one outgoing degree equal to three, and ten outgoing degrees equal to four. Its star count is exactly the number of absent distinct triples, so the distinct-edge set is saturated: it contains every triple without an outgoing two-star.

Every absent triple containing \(v\) has a unique star center. If the center is \(v\), it contributes to \(\binom{d_v^+}{2}\). Otherwise its center \(u\) sends an arc to \(v\), and its remaining leaf has exactly \(d_u^+-1\) choices. Distinct star centers cannot describe the same triple, because that would require opposite arcs. Consequently

\[
t_v=45-\binom{d_v^+}{2}-\sum_{u\to v}(d_u^+-1)
\]

is exact. Deleting \(v\) leaves an ordinary ten-vertex tetrahedron-free hypergraph with \(102-t_v\) edges, giving \(t_v\ge27\).

For the unique exceptional label \(s\), this yields \(42-3r_s\ge27\), hence \(r_s\le5\). For every other label, it gives \(39-3r_v+\mathbf1_{s\to v}\ge27\); integrality is essential and gives \(r_v\le4\) in either case. Thus every missing degree is at least two. Since the missing graph has twelve edges on eleven vertices, its total degree excess above two is exactly two. These deductions require no assumption that the missing graph is connected.

As a separate implementation check, direct enumeration of all 729 partial orientations on four labels compared the general formula

\[
t_v=\binom{m-1}{2}-\binom{d_v^+}{2}-\sum_{u\to v}(d_u^+-1)
\]

with direct counting of eligible triples at every label. All 2,916 checks passed. This checks the counting identity; the eleven-label degree conclusions follow from the argument above.

## Short cycle and connectedness

The triangle argument is valid even if additional missing edges meet its vertices. With three mutually missing pairs, no triangle label can be the center of a two-star in a quartet formed by adding one outside label. Saturation and legality therefore force each of the eight outside labels to send at least two arcs into the missing triangle. The resulting total indegree is at least sixteen, while the three individual indegree bounds give at most thirteen. This excludes every triangle.

A missing four-cycle excludes its four perimeter pairs, leaving at most the two disjoint diagonals in the orientation. This includes a four-cycle with additional missing diagonals. Every induced outdegree is at most one, so all four triples would be eligible and present. Thus every four-cycle is excluded and the missing graph has girth at least five.

Every connected component has nonnegative even degree excess. Exactly one component has excess two and is bicyclic; every other component would be a cycle. Suppressing degree-two paths in the exceptional component gives either a single degree-four vertex with two loops, two degree-three vertices joined by three edges, or two degree-three vertices each carrying a loop and joined by one edge. These yield respectively a figure-eight, theta, or barbell. The suppressed multigraph may have loops or parallel edges; the original missing graph remains simple.

For girth at least five, those three forms require at least nine, seven, and ten vertices respectively. In the theta case, each pair of path lengths has sum at least five, so the sum of all three lengths is at least eight and the vertex count is at least seven. A separate cycle would require at least five more vertices. Hence a disconnected graph would have at least twelve vertices, contrary to the eleven-label premise. This proves connectedness without assuming it during classification.

## Shape and symmetry

After connectedness is established, every form has twelve total edges. The two figure-eight cycle lengths therefore sum to twelve; the three theta path lengths sum to twelve; and the barbell's two cycle lengths plus its joining-path length sum to twelve. Applying the girth restrictions and sorting interchangeable lengths gives precisely the listed twelve possibilities.

The independent check reconstructed these lengths from each stored edge list by following maximal degree-two paths between the vertices of degree greater than two. It did not call the primary graph constructor or its isomorphism routine. Every edge was covered by those reconstructed paths, and all twelve recovered structural signatures were distinct and matched the complete parameter list. Different signatures cannot be isomorphic: an isomorphism preserves the branch vertices, the loop/connecting-path pattern of the suppressed graph, and every path length.

Connectedness, simplicity, degrees, and edge count passed direct checks. An independent edge-removal breadth-first search computed each girth, agreeing with both the structural formula and stored value.

Every stored automorphism was independently checked to be a distinct bijection preserving the entire missing-edge set. Their counts also agree with the structural formulas. A theta has two choices for the branch-vertex image and arbitrary permutations of paths of equal length, giving \(2\prod_\ell m_\ell!\) automorphisms. A figure-eight or barbell has independent reflections of its two anchored cycles, with an additional cycle interchange exactly when their lengths agree, giving four or eight automorphisms. These formulas account for the whole group, not merely a subgroup.

| Shape | Girth | Automorphisms | Exceptional-vertex orbits |
| --- | ---: | ---: | ---: |
| Figure-eight \((5,7)\) | 5 | 4 | 6 |
| Figure-eight \((6,6)\) | 6 | 8 | 4 |
| Theta \((1,4,7)\) | 5 | 2 | 6 |
| Theta \((1,5,6)\) | 6 | 2 | 6 |
| Theta \((2,3,7)\) | 5 | 2 | 6 |
| Theta \((2,4,6)\) | 6 | 2 | 7 |
| Theta \((2,5,5)\) | 7 | 4 | 4 |
| Theta \((3,3,6)\) | 6 | 4 | 5 |
| Theta \((3,4,5)\) | 7 | 2 | 6 |
| Theta \((4,4,4)\) | 8 | 12 | 3 |
| Barbell \((5,5,2)\) | 5 | 8 | 4 |
| Barbell \((5,6,1)\) | 5 | 4 | 7 |
| Total | | 54 | 64 |

The stored orbit lists partition all eleven labels in each shape. For each orbit, the images of its least vertex under the verified automorphisms are exactly that orbit. Therefore any orientation can be relabeled to put its exceptional vertex at one of the 64 recorded representatives. This coverage would already be sufficient even without knowing the entire automorphism group; the stronger complete-group claim also passed review.

## Implementation and reproduction

The primary backtracking algorithm only prunes by isomorphism invariants and adjacency comparisons with already assigned vertices. Its candidate image loop covers every remaining vertex of the appropriate signature. A completed map is therefore a bijective exact isomorphism, and every compatible map is considered. The early-exit mode is used only for detecting an isomorphism between distinct shapes; complete enumeration is used for automorphisms.

The following independent replay checks the path signatures and the symmetry certificate without importing the generator. Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv uv run --no-project python - <<'PY'
from collections import Counter
from math import factorial
from pathlib import Path
import json

record = json.loads(Path('research/weighted-template-counterexample/work/eleven-label-shape.json').read_text())
expected = {('figure-eight', (5, 7)), ('figure-eight', (6, 6)),
            ('barbell', (5, 5, 2)), ('barbell', (5, 6, 1))}
expected |= {('theta', p) for p in ((1, 4, 7), (1, 5, 6), (2, 3, 7),
            (2, 4, 6), (2, 5, 5), (3, 3, 6), (3, 4, 5), (4, 4, 4))}
found = set()
total_orbits = total_automorphisms = 0
for row in record['shape']:
    edges = {tuple(e) for e in row['missing_edges']}
    assert len(edges) == len(row['missing_edges']) == 12
    assert all(0 <= a < b < 11 for a, b in edges)
    adjacent = [set() for _ in range(11)]
    for a, b in edges:
        adjacent[a].add(b)
        adjacent[b].add(a)
    degrees = [len(a) for a in adjacent]
    assert min(degrees) >= 2 and sum(d - 2 for d in degrees) == 2
    assert row['missing_degrees'] == degrees
    branch = {i for i, d in enumerate(degrees) if d > 2}
    paths = set()
    for start in branch:
        for neighbor in adjacent[start]:
            chain = [start, neighbor]
            while chain[-1] not in branch:
                following = adjacent[chain[-1]] - {chain[-2]}
                assert len(following) == 1
                chain.append(next(iter(following)))
                assert len(chain) <= 13
            paths.add(min(tuple(chain), tuple(reversed(chain))))
    assert {tuple(sorted((a, b))) for p in paths for a, b in zip(p, p[1:])} == edges
    loops = [len(p) - 1 for p in paths if p[0] == p[-1]]
    joining = [len(p) - 1 for p in paths if p[0] != p[-1]]
    if len(branch) == 1:
        assert len(loops) == 2 and not joining
        kind, lengths = 'figure-eight', tuple(sorted(loops))
        auto_count = 4 * (2 if lengths[0] == lengths[1] else 1)
        girth = min(lengths)
    elif not loops:
        assert len(branch) == 2 and len(joining) == 3
        kind, lengths = 'theta', tuple(sorted(joining))
        auto_count = 2
        for multiplicity in Counter(lengths).values():
            auto_count *= factorial(multiplicity)
        girth = lengths[0] + lengths[1]
    else:
        assert len(branch) == 2 and len(loops) == 2 and len(joining) == 1
        kind, lengths = 'barbell', tuple(sorted(loops)) + tuple(joining)
        auto_count = 4 * (2 if lengths[0] == lengths[1] else 1)
        girth = min(lengths[:2])
    assert (kind, list(lengths)) == (row['kind'], row['lengths'])
    assert (kind, lengths) not in found
    found.add((kind, lengths))
    assert girth == row['girth'] and girth >= 5
    automorphisms = {tuple(p) for p in row['automorphisms']}
    assert len(automorphisms) == len(row['automorphisms']) == row['automorphism_count'] == auto_count
    for p in automorphisms:
        assert set(p) == set(range(11)) and len(p) == 11
        assert {tuple(sorted((p[a], p[b]))) for a, b in edges} == edges
    assert sorted(v for orbit in row['vertex_orbits'] for v in orbit) == list(range(11))
    assert row['exceptional_vertex_representatives'] == [min(o) for o in row['vertex_orbits']]
    for orbit in row['vertex_orbits']:
        assert {p[min(orbit)] for p in automorphisms} == set(orbit)
    total_orbits += len(row['vertex_orbits'])
    total_automorphisms += auto_count
assert found == expected and record['shape_count'] == 12
assert total_orbits == record['exceptional_vertex_orbit_count'] == 64
assert total_automorphisms == 54
print({'status': 'passed', 'shapes': 12, 'automorphisms': 54, 'exceptional_orbits': 64})
PY
```

The reviewed shape file has SHA-256 `a7aac886c6a6e37f8cbf946441d725cedf01ea3f1096100152295a89f62a8fd1`; its recorded generator hash is `9dbd935cb0523900f7b80b5b4e94eac53a16576870b10c2c21d0e5bc201af890`. The separate orientation decision must still enforce the required outgoing degrees and full tetrahedron condition; the graph classification alone supplies neither a counterexample nor an eleven-label exclusion.
