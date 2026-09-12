# Saturated four-row assembly review

## Status

**PASS.** Lacia independently read the complete [assembly](row-saturation-assembly.md), checked its argument and arithmetic by hand, and accepted the final explicit route-scope sentence. The reviewed primary SHA-256 is 415b82e238951906709fe1884511765d793c672e2c2d8ae9da3f89a379854596.

The complete [entry](../ENTRY.md), both frozen main premises and their reviews, and the retained unit-score statements were read as source. Their two primary hashes match the assembly's table. A separate analytic subagent independently checked the finite reciprocal table and placement counts by hand. This review used source inspection and hand reasoning only; no mathematical program, import, AST processing, grid, native solver, proof checker, historical arithmetic replay, or external search was executed. Shell activity only read files and calculated metadata hashes. Only this new review is written.

## Premise application

The reviewed [four-triangle classification](row-four-triangle-saturation.md) and improvement-only maximum crossing count seven leave exactly \((6,6,6)\) and \((4,7,7)\). In the latter pattern the count-seven edges form a four-cycle. Each vertex is the center of a \((7,7,4)\) triangle, so the reviewed [center theorem](row-seven-center.md), which covers every physical center and support, forces all four internal counts to zero.

The displayed square decomposition has diagonal coefficients five, cycle coefficients minus two, and opposite-pair coefficients one, exactly as required. Vanishing of the cycle differences makes all coordinates equal; an opposite-pair sum then forces them all to zero. Thus this branch is positive definite and cannot improve. No unit-score premise is needed here, and naming the cycle does not assert a physical row symmetry.

For the all-six branch, the two separate finite dependencies are correctly retained. The [checked unit maximum eighty](row-link.md) gives \(72+\sum a_i\le80\). At equality, the [score-eighty row-mass theorem](../output/row-mass-report.md) makes the actual deficit matrix copositive. Therefore improvement forces \(\sum a_i\le7\). This is an improvement-only deduction, not an unconditional legality cutoff.

## Reciprocal criterion and exhaustion

For every nonempty support, \(\beta_i=6-a_i>0\) and \(C_I=\operatorname{diag}(\beta_i)-J\). Expanding the squares in equation (5) gives \(\sum\beta_i x_i^2-S_I^2/R_I\); adding the last term produces the claimed form. At \(R_I>1\), the positive vector \(x_i=1/\beta_i\) gives \(R_I(1-R_I)<0\). At \(R_I<1\), the form is positive definite. At equality, it is positive semidefinite with precisely the stated reciprocal kernel. The empty support is treated separately.

The hand exhaustion is complete. Maximum count at most two cannot give reciprocal sum above one. With maximum four, the seven listed partitions of the remaining sum are exhaustive, and only \(4000\) is on the nonnegative boundary. With maximum three, separating the second count into three, two, or at most one leaves only \(3310\) strict; \(3300\) and \(3220\) are boundary cases. Hence the seven negative types are exactly

\[
4300,\quad4210,\quad4200,\quad4111,\quad4110,\quad4100,\quad3310.
\]

Every full reciprocal sum, maximal proper-triple sum, and placement count in the table checks by hand. For \(4300\), exactly the two triples containing counts \(4,3,0\) are singular; their reciprocal kernel is proportional to \((3,2,1)\). Its other proper principals, and all proper principals of the other six types, are positive definite. Equality must therefore remain allowed in the proper-face test.

Identical cross counts make diagonal multiplicities sufficient to count distinct aggregate placements. The counts are \(12,24,12,4,12,12,12\), totaling eighty-eight. They assign counts to fixed physical row positions and do not quotient by an assumed legality-preserving row permutation.

## Scope

The final note retains the old seed edges, equal cell masses within each row, one new label, and omission of every \(xxi\) edge. It proves a necessary classification for improvement under saturation of all four crossing triangles. The converse concerns formal matrices and their positive negative-direction witnesses; it supplies no legal Boolean link or literal template certificate.

This hand classification neither enlarges nor authorizes execution of the separately frozen forty-eight-target program. It leaves links with fewer saturated triangles and the ordinary strict-density counterexample objective unresolved. No implementation was changed by this review.
