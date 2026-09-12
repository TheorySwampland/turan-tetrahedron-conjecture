# Crossing sum thirty-four with a seven review

## Decision and source

**PASS.** The complete [primary](row-crossing-34-seven.md), frozen at SHA-256 `572a2ae854d1d349e3b0a62c844b283f87cae27320d0620164c9d0357d18c5ea`, gives exactly twelve crossing orbits under its stated hypotheses. Its seven multiple-seven cases have valid positive definite lower matrices, leaving precisely the five single-seven crossing vectors stated there. This review makes no claim about the actual realization of the five survivors.

Lacia read the complete [ENTRY.md](../ENTRY.md), the complete [canonical crossing-sum-thirty-five report](../output/row-crossing-35-report.md), the final primary, the retained center theorem's scope, and the Markdown style skill. The canonical report has SHA-256 `ed4520cba309d780ea524e9adb00e670e43ab8f4b4a22013fae539d2367f783c`; the [center theorem](row-seven-center.md) has SHA-256 `f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8`. These retained results are premises, not newly reproved literal theorems.

The reviewer independently derived the zero/one-seven crossing cases, personally checked the primary's complete triangle-deficit classification and every square identity, and delegated a separate hand classification by the graph of multiple-seven edges. Only reading, metadata hashing, hand reasoning, and writing this review occurred. No mathematical program, import, AST processing, compilation, formula generation, solver, proof checker, enumeration program, or historical replay was executed.

## Complete crossing classification

Every edge belongs to two triangles, so at `B=34` the four nonnegative triangle deficits sum to four. A seven requires at least one zero deficit, while the retained saturation bound permits at most two. The three possible deficit multisets are therefore exactly `(3,1,0,0)`, `(2,2,0,0)`, and `(2,1,1,0)`. The partition `(4,0,0,0)` violates the saturation bound, and `(1,1,1,1)` cannot support a seven under the retained necessary-saturation rule.

The incident count sum at row i is `16+δ_i`. Adding the incident sums at i and j counts their shared edge twice and their opposite edge zero times, giving exactly `b_ij−b_kℓ=δ_i+δ_j−2`. Thus the primary's two parameterizations follow from actual equality identities; they introduce no extra symmetry of the physical seed.

For deficits `(p,q,0,0)`, `p+q=4`, the crossing vector is

\[
(z+2,x,y,y-(p-2),x-(p-2),z),
\qquad x+y+z=14+p.
\]

The crossing maximum gives `z≤5` and `x,y≤7`; exchanging the zero-deficit rows permits `x≤y`. For p equal to three, the bound `z≥3` and fixed sums give precisely the four listed pairs. For p equal to two, `z≥2` gives precisely the six listed pairs. The sole no-seven vector among these is the omitted B4 case `(6,6,6,6,6,4)`. Every seven in the remaining nine cases belongs to triangle `012` or `013`, as required.

The positive-deficit index set and zero-deficit index set are invariant under any crossing-pattern isomorphism. Their induced edge value z is therefore invariant. The only effect of their allowed internal swaps on the other parameters is exchanging x and y. Hence the listed values of z and `{x,y}` separate the orbits within each deficit group, including the case with two equal positive deficits.

For `(2,1,1,0)`, the unique saturated triangle is `012`. The exact parameterization is `(x,y,z,z,y−1,x−1)` with `x+y+z=18`. Its outside edge `03` cannot be seven, forcing `z≤6`. At least one of x,y is seven; after their allowed exchange the possibilities are exactly `(z;x,y)=(6;5,7),(5;6,7),(4;7,7)`. The unique deficit-two and deficit-zero indices are fixed, so the permitted exchange introduces no duplicate. Every seven lies in the required triangle. Distinct deficit multisets separate the three groups.

This proves the primary's total `9+3=12` crossing orbits, comprising five single-seven and seven multiple-seven cases. No lower or negative crossing count is hidden in the parameter bounds: all twelve displayed vectors have nonnegative entries, maximum seven, sum 34, the required triangle deficits, and the required saturation of each seven.

## Independent graph cross-check

The independent child classified the multiple-seven branch using `h_ij=7−b_ij`, whose total is eight. The graph of zero h entries is triangle-free. A three-edge star would require three opposite deficits at least three, exceeding total eight. The remaining graphs are an adjacent pair, a matching, a three-edge path, and a four-cycle. Triangle saturation and the total deficit give respectively three, two, one, and one orbits.

The following table explicitly maps that independent list to every multiple-seven row of the primary. A permutation tuple means that each new row uses the corresponding old index from the independently displayed vector.

| Independent crossing vector | Permutation | Primary tag |
| --- | --- | --- |
| `(7,7,5,4,6,5)` | `(0,1,3,2)` | A1 |
| `(7,7,5,3,6,6)` | `(0,3,1,2)` | A4 |
| `(7,4,5,7,4,7)` | `(1,2,3,0)` | B1 |
| `(7,6,5,5,4,7)` | `(0,2,3,1)` | B3 |
| `(7,5,6,6,3,7)` | `(0,2,3,1)` | B5 |
| `(7,4,7,7,2,7)` | `(0,2,1,3)` | B6 |
| `(7,7,4,4,6,6)` | `(0,1,2,3)` | C3 |

All seven transformations were checked directly. The graph derivation agrees with the complete triangle-deficit parameterization and does not add a physical row-permutation premise.

## Lower matrix and square identity

The stated improving-link premises give every deficit at least one and every seven endpoint deficit at least three. The exact `774` center theorem applies in all rows where the primary uses a deficit five:

* A1: row 0 is the center of triangle `013`.
* B1: rows 0 and 1 are the respective centers of `013` and `012`.
* B6: rows 2 and 3 are the respective centers of `012` and `013`.
* C3: row 0 is the center of `012`.

The other two edges in each cited triangle are sevens, and its leaf edge is exactly four. The diagonal lower matrices are consequently valid componentwise bounds. No bound on the internal total or unit score is used. Their off-diagonal entries are identical to the actual C, so the difference is a nonnegative diagonal matrix, which is positive semidefinite on all real vectors.

Personal expansion of each of equations (10), (11), and (12) agrees with its entire lower matrix. In particular, A1 gives diagonal `(5,3,1,3)` and off-diagonal vector `(-2,0,-2,-1,1,0)`; A4 gives `(3,1,3,3)` and `(0,-2,-2,-1,-1,2)`; C3 gives `(5,3,3,1)` and `(-2,-2,1,1,-1,-1)`. Thus all positive off-diagonal terms, including those from crossing counts below five, have the correct signs. Every displayed coefficient of a square is positive, and simultaneous vanishing forces all four original coordinates to zero.

For B1, B3, B5, and B6, the paired coordinates `(U,P,V,Q)` are an invertible linear change of variables. Direct expansion gives exactly the primary's coefficients of `U²,P²,V²,Q²,UV,PQ`:

| Tag | Square coefficients on `U²,P²,V²,Q²` | Coefficient of UV | Coefficient of PQ |
| --- | --- | ---: | ---: |
| B1 | `(3/2,7/2,3/2,3/2)` | −1 | 3 |
| B3 | `(1,2,2,1)` | −2 | 2 |
| B5 | `(3/2,3/2,5/2,1/2)` | −3 | 1 |
| B6 | `(2,1,4,1)` | −4 | 0 |

Each subsequent square completion in equation (14) expands back to these coefficients. Its positive coefficients and zero-set conditions force `U=P=V=Q=0`. Thus all four paired-row lower matrices are positive definite, completing the seven cases. The independent child also supplied copositivity certificates from weaker diagonal bounds; the primary's stronger center bounds correctly establish the stated positive definiteness, including B6.

## Scope and handoff

The primary proves that every improving actual link at `B=34` with a seven must have exactly one seven and one of the five stated aggregate crossing vectors. The exclusion holds uniformly over all internal assignments and physical placements obeying the retained endpoint and center theorems. It excludes improvement for the seven multiple-seven patterns; it does not assert that their crossing patterns are literally illegal.

The no-seven part of `B=34`, the five single-seven internal-matrix questions, all lower crossing sums, and changes to the fixed seed remain outside this primary. No native result, counterexample certificate, or stronger global crossing bound follows from this note alone. The ordinary objective remains unresolved. No mathematical execution or allocation is authorized by this review.
