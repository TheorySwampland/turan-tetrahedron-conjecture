# Joint tail-type review

Independent analytic and implementation review passed [the joint tail-type criterion](adjacent-type-bound.md). For feasible incidence data with positive tail mass, the finite real-weight second moments are exactly \(0<Q\le U\). The implementation computes the exact upper endpoint \(U\). This result concerns joint incidence masses and the tail weight second moment; it does not decide the tail cubic moment, score energy, optimal template density, or the unrestricted adjacent-pair problem.

The independent exact-arithmetic audit is recorded in [adjacent-type-review-result.json](adjacent-type-review-result.json). It compared complete vertex sets and their maximum squared norms in 398 cases, using integer determinant expansions and Cramer's rule instead of the producer's Gauss–Jordan inverses. All cases passed in 0.344 CPU seconds under a three-second CPU cap. No native solver or other experiment was run.

## Analytic verification

Fixing \(h_{101}=T\) leaves a four-row matrix on seven free type masses. The columns of types \(000,100,010,001\) already have rank four. At a vertex, the columns supporting positive free coordinates must be independent: a nonzero kernel vector would allow a small perturbation in both directions, contradicting extremality. Their support extends to a four-column basis, so enumerating every nonsingular four-column selection covers every vertex, including degenerate vertices and the all-zero vector.

There are 35 column selections, of which 29 are nonsingular. A vertex has at most four positive free masses, plus the fixed type when \(T>0\). The audit explicitly checked a five-positive-type vertex with \(h_{000}=h_{001}=h_{010}=h_{100}=h_{101}=1/10\). The implementation includes the fixed contribution \(T^2\) in every objective value.

The incidence polytope is bounded by its fixed nonnegative total mass. Every point is a convex combination of vertices, and convexity of the squared norm bounds its value by the largest vertex value. Thus the finite maximum is exact. If no nonnegative basic solution exists, the polytope is empty.

For the real-weight sufficiency claim, let \(h\) maximize the squared norm and put \(r=Q/U\in(0,1]\). Choose a finite integer \(N\ge1/r\). The segment between the uniform probability vector on \(N\) coordinates and a vector concentrated at one coordinate realizes every squared norm between \(1/N\) and one. Splitting every type atom by the same probability vector therefore preserves all marginals and \(T\), while multiplying the squared norm by \(r\). At most \(5N\) positive tail labels suffice. If \(r=1\), a single-coordinate probability vector works directly.

The lower endpoint zero is excluded when \(t>0\), because finitely many nonnegative weights with positive sum cannot all have square zero. When \(t=0\), feasibility forces all marginal masses, \(T\), and \(Q\) to vanish. The splitting proof uses real weights and supplies no separately prescribed cubic moment or score-energy realization; no rational-realization claim follows from it.

For the exact relaxation obstruction, \(p_a+p_c-t=4/25\) forces the intersection of the first and third outgoing sets to have mass at least \(4/25\). Since \(T=0\), that intersection lies in the second set, whose mass is exactly \(4/25\). All inequalities are therefore equalities, forcing exactly the three nonzero types \(111,100,001\), each of mass \(4/25\). Their squared norm is \(48/625\), which excludes the requested \(80/625\). Changing \(T\) to \(8/25\) instead admits the two types \(101,010\) of masses \(8/25,4/25\), giving squared norm \(80/625\). Both calculations agree with the stored vertices.

## Implementation verification

The source [adjacent-type-bound.py](adjacent-type-bound.py) uses the documented bit order, removes only type \(101\), solves the correct residual right side, checks nonnegativity, restores the fixed mass, and verifies the original equations. Singular selections are skipped, duplicate vertices are removed, and every reported maximum is attained by a retained vertex. Exact rational conversion and comparison are used throughout. Invalid marginal length raises an explicit error; negative or inconsistent mass data return infeasibility.

The independent audit covered:

* All 256 combinations of marginals and conflict mass in \(\{0,1,2,3\}\), with total mass three, comparing the entire vertex set and maximum.
* Nine negative or out-of-range mass fixtures and the zero-tail fixture.
* The producer's 128 seeded actual finite tails, using independent incidence-bit construction and checking both vertex equality and the actual second-moment bound.
* Three rational special cases: the false relaxation point, its corrected repair mass, and the five-positive-type vertex.
* The actual strongest search incumbent, decoded independently from multiplicities of repeated-label edges.

The independent implementation found 180 infeasible cases. Every such result agreed with the producer. It also found exactly 29 nonsingular selections without using the producer's column or inversion helpers.

For the incumbent, repeated-edge multiplicities recover exactly the missing pairs \(01,02\), and the directed leaf edge gives core order \((0,2,1)\). Direct incidence aggregation reproduces total tail mass 2396, marginals \((1201,1195,1195)\), and \(T=0\). Its actual second moment is 2,865,652, while the independent maximum is 2,870,426; all four stored vertices agree. This is a necessary-data check on the previously validated incumbent, not a new full-template reception certificate.

The frozen producer SHA-256 is `a4145e21439d536eb5a5c66489263641d01145a0048f23c3a64d5c27268fdf79`. The saved search record SHA-256 is `2f0a0d45c4acf2e7ce398c184add2eb3e695cc39322e1baa25c02173e692a9d2`. Both were checked against the primary result before the independent comparisons.

## Independent reproduction

The following smaller standalone replay reproduces the complete determinant-based comparison on the 256-case integer grid, the exact obstruction, its corrected repair mass, the zero boundary, and the five-positive-type fixture. Run from the repository root. It does not overwrite retained results or invoke a native solver.

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python - <<'PY'
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import lcm
from pathlib import Path
import importlib.util
import resource

resource.setrlimit(resource.RLIMIT_CPU, (3, 3))
source = Path('research/weighted-template-counterexample/work/adjacent-type-bound.py')
spec = importlib.util.spec_from_file_location('type_primary', source)
primary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(primary)
bits = [tuple(map(int, format(k, '03b'))) for k in range(8)]

def determinant(matrix):
    n = len(matrix)
    result = 0
    for permutation in permutations(range(n)):
        term = (-1) ** sum(permutation[i] > permutation[j]
                          for i in range(n) for j in range(i + 1, n))
        for i, j in enumerate(permutation):
            term *= matrix[i][j]
        result += term
    return result

bases = []
for chosen in combinations([0, 1, 2, 3, 4, 6, 7], 4):
    matrix = [[1] * 4] + [[bits[k][i] for k in chosen] for i in range(3)]
    denominator = determinant(matrix)
    if denominator == 0:
        continue
    cofactors = [[(-1) ** (i + j) * determinant(
        [[matrix[r][c] for c in range(4) if c != j]
         for r in range(4) if r != i]) for j in range(4)] for i in range(4)]
    bases.append((chosen, denominator, cofactors))
assert len(bases) == 29

def compare(total, marginals, conflict):
    data = list(map(F, [total, *marginals, conflict]))
    scale = lcm(*(q.denominator for q in data))
    total, pa, pb, pc, conflict = [int(q * scale) for q in data]
    rhs = [total - conflict, pa - conflict, pb, pc - conflict]
    vertices = set()
    for chosen, denominator, cofactors in bases:
        values = [F(sum(cofactors[j][i] * rhs[j] for j in range(4)),
                    denominator * scale) for i in range(4)]
        if conflict < 0 or any(value < 0 for value in values):
            continue
        vertex = [F(0)] * 8
        vertex[5] = F(conflict, scale)
        for kind, value in zip(chosen, values):
            vertex[kind] = value
        vertices.add(tuple(vertex))
    result = primary.joint_bound(data[0], data[1:4], data[4])
    assert vertices == set(result['vertices'])
    assert bool(vertices) == result['feasible']
    if vertices:
        assert max(sum(x * x for x in v) for v in vertices) == result['upper_second_moment']
    return result

for pa, pb, pc, conflict in product(range(4), repeat=4):
    compare(3, (pa, pb, pc), conflict)
assert compare(0, (0, 0, 0), 0)['upper_second_moment'] == 0
assert compare(F(12, 25), (F(8, 25), F(4, 25), F(8, 25)), 0)['upper_second_moment'] == F(48, 625)
assert compare(F(12, 25), (F(8, 25), F(4, 25), F(8, 25)), F(8, 25))['upper_second_moment'] == F(80, 625)
fixture = compare(F(1, 2), (F(1, 5), F(1, 10), F(1, 5)), F(1, 10))
expected = tuple(F(1, 10) if k in (0, 1, 2, 4, 5) else F(0) for k in range(8))
assert expected in fixture['vertices']
print('Passed 260 independent exact vertex and maximum comparisons.')
PY
```

The displayed reproduction command was also executed successfully after the note was written. Its 260 comparisons used 0.186 CPU seconds, bringing total review computation to 0.530 CPU seconds. The larger recorded audit additionally includes the seeded actual tails, invalid-input fixtures, and independent incumbent reconstruction described above. The producer's persistent calibration and exact example data provide the complementary reproducible record. The universal theorem rests on the analytic argument, not on the number of checked fixtures.
