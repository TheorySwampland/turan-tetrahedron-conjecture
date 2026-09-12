# Negative crossing four-cycle review

## Verdict

Status: **PASS** for the complete [primary note](row-negative-cycle.md), SHA-256 `a82578e88a833b058e7363a4a0712e514fef6a5529b4e683db632e2ac6d37e44`.

The note proves copositivity for every chordless negative four-cycle under the explicitly retained improving-candidate premises, including `B≤33`. The all-six and every seven-containing cycle case are covered. The exact two-part criterion retains endpoint minima and equality. No correction to the pinned primary source is necessary.

This verdict is limited to the chordless four-cycle theorem. It does not close graphs containing a negative triangle, the complete fixed-seed route, or the ordinary Turán counterexample objective.

## Review record

Lacia read the complete exploration [entry](../ENTRY.md), the current [structural report](../output/row-structural-extension-report.md), and the entire frozen primary note. The cited proper-support, full-support, large-cross, seven-endpoint, triangle-cover, and centered statements were checked at their stated interfaces. Every displayed new identity and every case division was checked by hand. Earlier work on the all-six branch was followed by a complete review of the final note, including the new seven-containing branch. A separate hand analyst also read and hash-checked the complete primary source, independently expanded equations (12)–(18), and checked the capacity criterion and its boundary cases.

The retained source identities checked for this review are:

| Source | SHA-256 |
| --- | --- |
| [Structural report](../output/row-structural-extension-report.md) | `44615eb5033b5602a07816a0c86248b0d6b88197fd993fa5f2060127ac88b2f7` |
| [Proper-support closure](row-triple-closure.md) | `a679369b2a48d31491eba0410831a56bfcf1f85696d015835973b33a244c982d` |
| [Full-support criterion](row-four-support.md) | `b84a480ce7ccb25998e4d43e2d64f7baf1e6169bc15f40f4dfe93c4edc60022b` |
| [Large-cross reduction](row-large-cross-four.md) | `8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726` |
| [Seven positive endpoint](row-seven-wedge.md) | `19b2e1902208e6a91759ee53e76c84aed93a7014a3a920a8d7e6bf13c1cca414` |
| [Seven count-three endpoint](row-seven-triangle.md) | `303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa` |
| [Crossing cover and pair geometry](row-count-geometry.md) | `1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547` |
| [Count-three centered implication](row-low-centered-equality.md) | `9bf94bb41be322cf8005c96c668bba84bdac274935d4938ec74b71a8665addae` |

Only text reading, source hashing, and hand derivation were performed. No mathematical program, enumeration, source import, AST processing, compilation, formula generation, solver, proof checker, candidate receiver, or historical replay was used. This review writes only the new review file and changes no primary source or retained evidence.

## Premise and scope check

The distinction between actual legality and improving-candidate conditions is correct. Proper-support copositivity is available for every actual link in the fixed route. Positive semidefiniteness of proper principal matrices and strict pair determinants are used only within the retained improving-candidate reduction supplied by the full-support theorem. The primary does not assert these stronger principal conditions for every legal matrix.

The maximum crossing count seven restricts each negative cycle coefficient to minus one or minus two. A count-seven pair has one internal count zero and the other at most two, so its endpoint deficits are five and at least three. The proof uses this stronger endpoint statement, rather than merely a bound on the sum of the endpoint counts.

For k seven edges, the crossing sum is exactly

\[
B=34+k-u-v.
\]

Thus the retained `B≤33` gives `u+v≥k+1`. The triangle cover also gives the stated chord inequality `u≥e+f−1` for the endpoints of a length-two path. In particular, adjacent seven edges force the intervening chord coefficient to be at least one. Both calculations have the correct signs.

Every comparison is valid on the nonnegative orthant. Lowering a positive chord or diagonal, or lowering a six-edge coefficient from minus one to minus two, need not preserve positive semidefiniteness of the actual matrix. The primary invokes no such preservation. The diagonal-sum bound is recorded among the retained conditions but is not needed by the cycle proof.

## All-six check

The cycle Laplacian in equation (5) has diagonal two and exactly the four required negative entries. It therefore closes every case with all diagonal deficits at least two.

Otherwise a deficit-one coordinate can be named x in the bipartition order. The two strict crossing-pair determinants through it give `r,s≥2`. For `u≥1`, equation (6) is exact: the cross-part terms depend only on `x+y`, and the remaining difference is `(q−1)y²+2(u−1)xy`. The reduced form is the original proper principal form evaluated at `(x+y,z,w)`. No proper-principal assertion about a lowered matrix enters this step.

For `u=0`, the crossing sum supplies `v≥1`. Equation (7) expands to diagonal `(1,2,2,2)`, all four cross-part coefficients minus one, and chords `(0,1)`. If `q=1`, a deficit two at either opposite vertex would be the exact count-three centered configuration with two count-four leaves. The accepted literal implication would require `u≥1`; hence both opposite deficits are at least three. Equation (8) then has precisely diagonal `(1,1,3,3)` and the same chords. These cases exhaust the positive integral diagonals.

The two lower forms can be singular: their positive null rays are `(2,1,1,1)` and `(2,2,1,1)`, respectively. Their nonnegativity is sufficient, and neither equality case is discarded. Only the count-three centered implication is used; the proof does not strengthen the separate `224` implication from a nonnegative coefficient to a positive one.

## Capacity criterion check

For `c<min(a,b)`, the constrained quadratic in equation (9) has positive second derivative, an interior minimizer, and the displayed value `(ab−c²)/(a+b−2c)`. Its denominator and numerator are positive. For `c≥min(a,b)`, lowering c to the smaller diagonal makes that diagonal a lower bound for the form at total mass one, attained at its corresponding endpoint. This also handles equal diagonals and a possible constant minimum without dividing by zero.

The two part minimizations are independent because every cross-part coefficient is minus one. Their exact reduced form is therefore equation (10), with positive coefficients `m_A,m_B`. Completing the square proves copositivity when `m_A m_B≥1`. Conversely, at `Y=m_A X>0`, its value is

\[
m_A X^2(m_A m_B-1),
\]

which is negative when the product is below one. The minimizing splits are nonnegative, including endpoints, so this is a valid converse on the orthant. Equality remains copositive even if its zero lies on a proper support. No inverse-sign assumption or equivalence with positive semidefiniteness of a general positive-chord matrix is asserted.

## Seven-containing check

The cycle has one, two, three, or four seven edges. At two, their incidence is either adjacent or disjoint. This is the complete incidence division, and the primary states its change from bipartition order to cyclic order before using it.

For three or four sevens, every vertex is incident with seven and has deficit at least three. Each chord is spanned by an adjacent pair of sevens, so both chords are at least one. Equation (12) expands to diagonal three, cycle coefficients minus two, and chord coefficients one. Lowering the remaining six when k is three is valid on the orthant.

For two disjoint sevens, each vertex has weighted cycle degree three and deficit at least three. Equation (13) is exactly the weighted cycle Laplacian after both nonnegative chords are deleted.

For two adjacent sevens at xy and yz, either the shared endpoint y has deficit five or both other endpoints x,z have deficit five. This disjunction follows directly from the endpoint theorem and is exhaustive. The forced chord xz is at least one. Equations (14) and (15) expand respectively to diagonals `(3,5,3,1)` and `(5,3,5,1)`, cycle weights `(2,2,1,1)`, and chords `(1,0)`. The explicit y-square, followed by the other squares, forces every coordinate to vanish at a common zero, verifying both positive-definiteness claims.

For a sole seven, orient its deficit-five endpoint as x. Its neighbor y has deficit at least three. The opposite six edge zw has a strict pair determinant, so its positive integer deficits cannot both be one. If both are at least two, equation (16) expands to diagonal `(5,3,2,2)` with the exact sole-seven cycle and zero chords.

If exactly one of z,w has deficit one, the crossing-sum identity supplies `u+v≥2`, hence a positive integral chord. Retaining one such chord at one gives exactly the four choices in equation (18). Direct expansion verifies their full coefficient data:

| Form | Diagonal | Cycle coefficients xy,yz,zw,wx | Chords xz,yw |
| --- | --- | --- | --- |
| `Q_(1,2)^(1,0)` | `(5,3,1,2)` | `(-2,-1,-1,-1)` | `(1,0)` |
| `Q_(1,2)^(0,1)` | `(5,3,1,2)` | `(-2,-1,-1,-1)` | `(0,1)` |
| `Q_(2,1)^(1,0)` | `(5,3,2,1)` | `(-2,-1,-1,-1)` | `(1,0)` |
| `Q_(2,1)^(0,1)` | `(5,3,2,1)` | `(-2,-1,-1,-1)` | `(0,1)` |

In each displayed sum of squares, its positive pure x-square first forces x to vanish, and the remaining squares then force y,z,w to vanish. Thus all four forms are positive definite. Restoring larger diagonals or nonnegative chords proves the required orthant comparison without an inherited principal-minor test on the lower form. The proof explicitly supplies the positive chord before this comparison; it does not infer closure from the seven-endpoint condition alone.

## Final scope

The primary exhausts all chordless four-cycle edge patterns under its premises and establishes copositivity in each. It preserves semidefinite boundaries, uses the original proper form in the sole contraction step, and supplies every positive chord it retains. Matrix relabeling is used for analysis only; the literal centered theorem already covers every physical placement.

The complete frozen note passes. The conclusion excludes this structural family from strict improvement within the retained fixed-seed region. It supplies no legal improving template, no new finite execution result, and no closure of the negative-triangle family or the full research objective.
