# Three saturated triangle boundary review

## Verdict and source identity

**PASS.** The [primary note](row-three-saturated-boundary.md) gives a complete necessary reduction of the crossing-sum-thirty-five branch with exactly three saturated triangles to the two stated aggregate matrices C1 and C2, under its retained premises. Every new quadratic identity, endpoint and leaf case, determinant, formal negative vector, and placement count checks by hand. No substantive issue remains in the reviewed bytes.

The reviewed primary SHA-256 is:

```text
f6d96a6539f7d7bb57f0763856128fd14c8a423a09432e16c49b368a39914c06
```

Lacia independently read the complete primary, the complete new literal face proof and its independent review, the positive-endpoint proof, and the relevant proper-support and full-support arguments. The entry and the crossing-sum proof had also been read during the preceding hand audit. This review directly rederives the new reduction and its arithmetic; it uses the retained literal and proper-support theorems as proved inputs rather than claiming a fresh derivation of their full legality catalogues.

A missing addition sign in the draft's equation (6) was reported during review and corrected by the primary author. The hash above pins the corrected expression, which was reread before this verdict. Only this new review file was written by this reviewer. The review used source reads, hand reasoning, and SHA-256 metadata inspection, with no mathematical program, import, compilation, AST processing, enumeration program, native execution, or arithmetic replay.

## Premise and scope check

The current primary and review hashes of the three new input proofs agree with the primary note's pins:

| Input | Primary SHA-256 | Review SHA-256 |
| --- | --- | --- |
| [Crossing sum thirty-five](row-cross-sum-thirty-five.md) | 482d5034bb2db1eadc6322bca12d70c785a50ca69b6277e2cdaa84ff66d1f759 | b2f7598a7889da0c87929cb20388834de613ef1b3d4430497b5e2f88cb22b60c |
| [Positive endpoint](row-seven-wedge.md) | 19b2e1902208e6a91759ee53e76c84aed93a7014a3a920a8d7e6bf13c1cca414 | b8bc2d19be2845576425976328d427ed1b8cec16aa8a3579a676aca9df4a7486 |
| [Singular proper face](row-boundary-face.md) | f44f9e9d050ec85ee1c4b72350e11c4c17c3a4bcbd3151c085739cc80b14fe9c | 0dee71a9848e4e6f3b7ec4bd9053164d49ae3f4bc4767e0d6e93248b653ca062 |

The retained source hashes also agree:

* [Count-three endpoint](row-seven-triangle.md): `303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa`.
* [Proper-support closure](row-triple-closure.md): `a679369b2a48d31491eba0410831a56bfcf1f85696d015835973b33a244c982d`.
* [Full-support consequence](row-four-support.md): `b84a480ce7ccb25998e4d43e2d64f7baf1e6169bc15f40f4dfe93c4edc60022b`.

The crossing-sum theorem supplies the unique surviving crossing vector in this branch. The endpoint inputs supply the internal bounds at its count-seven edge and the fact that at least one of those endpoints has zero internal count. Proper-support closure supplies copositivity on every proper face; its full-support consequence applies only under the assumed full improvement and permits singular proper triples while forcing strict pair minors.

The new literal face theorem excludes internal-count multiset \((0,3,4)\) with all three crossing counts six on every physical three-row support and every assignment of these counts. That quantified scope is sufficient for the one use made here. No exclusion of \((2,2,4)\), and no general exclusion of singular proper faces, is assumed. Naming matrix coordinates and exchanging the two leaf names do not assert a physical symmetry of the ordered RBRB seed.

## Quadratic and equality check

Writing \(d_i=5-a_i\) gives the displayed deficit matrix with off-diagonal entries \((-2,-1,-1,0,0,-1)\). The retained bounds give \(1\le d_i\le5\), \(d_0,d_1\in\{3,4,5\}\), and \(d_0=5\) or \(d_1=5\).

The leaf matrix \(L\) is positive definite. Independently of the retained strict pair condition, its only possible singular integer case is \(d_2=d_3=1\), in which case the proper face \(023\) at \((s,1,1)\) has value \(d_0s^2-4s<0\) for small positive \(s\). Thus the use of \(L^{-1}\) loses no allowed boundary case.

Eliminating coordinate one leaves coefficient \(\eta=d_0-4/d_1\) on \(x_0^2\). Completing the leaf square subtracts

\[
R=\mathbf1^{\mathsf T}L^{-1}\mathbf1
=\frac{d_2+d_3+2}{d_2d_3-1},
\qquad
L^{-1}\mathbf1=\frac{(d_3+1,d_2+1)^{\mathsf T}}{d_2d_3-1}>0.
\]

Expanding the corrected equation (6) gives exactly the original form: the first square supplies \(-4x_0x_1\), the leaf square supplies \(-2x_0(x_2+x_3)\), and the three coefficients of \(x_0^2\) sum to \(d_0\). The leaf block supplies the remaining term \(-2x_2x_3\).

Consequently \(\eta<R\) is equivalent to noncopositivity, since the simultaneous square minimizer \((1,2/d_1,L^{-1}\mathbf1)\) is strictly positive. When \(\eta=R\), the entire form is positive semidefinite and has this positive null vector; when \(\eta>R\), it is positive definite. This establishes the relevant distinction between strict improvement and a null direction without treating general copositivity as positive semidefiniteness.

The same calculation on face \(023\) requires \(d_0\ge R\). Its equality case is allowed and has a positive null vector. Both occurrences of equality in the primary are handled correctly.

## Exhaustion check

The endpoint alternatives give \(\eta\ge11/5\). If both leaf deficits are at least two, substitution \(d_2=2+s\), \(d_3=2+t\) yields the numerator \(3s+3t+2st\) in equation (10), so \(R\le2\). This excludes that whole case. Naming the deficit-one leaf two leaves \(d_3=k\in\{2,3,4,5\}\), with \(R=5,3,7/3,2\), respectively.

The endpoint cases are exhaustive:

* If \(a_0=0\), then \(d_0=5\) and \(\eta\ge11/3>3\), so only \(k=2\) could improve. The face condition is then equality, not a contradiction. The actual face has counts \((0,4,3)\), all crossings six, and null vector \((1,3,2)\). The accepted literal face theorem excludes it in every placement. This includes the case where both count-seven endpoints have zero internal count.
* If \(a_0>0\), then \(a_1=0\) and \(d_1=5\). For \(a_0=1\), \(\eta=16/5>3\), so only \(k=2\) could improve, but \(d_0=4<R=5\) violates proper copositivity.
* For \(a_0=2\), \(\eta=11/5\). The four leaf cases give: \(k=2\) violates the proper-face condition; \(k=3\) has a singular proper face and a negative full form; \(k=4\) has a positive definite proper face and a negative full form; \(k=5\) has a positive definite full form.

Thus only \(k=4,3\), equivalently \(h=1,2\), survives. No endpoint possibility, integer leaf deficit, singular leaf, or proper-face equality case has been dropped.

## Survivor arithmetic check

For the surviving deficits \((3,5,1,k)\), direct determinant expansion gives pair minors

\[
(11,2,3k-1,5,5k,k-1)
\]

in order \(01,02,03,12,13,23\), and triple minors

\[
(6,11k-5,2k-6,5(k-1))
\]

in order \(012,013,023,123\). The complete numerical check is:

| Case | Pair minor | Triple minor | Full determinant |
| --- | --- | --- | --- |
| C1, \(k=4\) | \((11,2,11,5,20,3)\) | \((6,39,2,15)\) | \(-2\) |
| C2, \(k=3\) | \((11,2,8,5,15,2)\) | \((6,28,0,10)\) | \(-8\) |

The full determinant is also independently \(5(k-1)(\eta-R)=6k-26\), agreeing with both entries. All pair submatrices are positive definite. Every proper principal submatrix of C1 is positive definite. In C2 only the proper triple \(023\) is singular; its leaf completion has zero residual coefficient and a positive definite leaf block, proving positive semidefiniteness. Its one-dimensional kernel is spanned by \((1,2,1)\). The other proper triples are positive definite.

The positive formal vectors are the square minimizers:

\[
q_{\mathrm{C1}}(1,2/5,5/3,2/3)=\frac{11}{5}-\frac73=-\frac2{15},
\qquad
q_{\mathrm{C2}}(1,2/5,2,1)=\frac{11}{5}-3=-\frac45.
\]

Their internal-count sums are seven and eight. Adding twice the crossing sum gives the stated unit scores seventy-seven and seventy-eight. These arithmetic controls establish formal negativity, not realization by legal Boolean old-pair links.

## Placement and conclusion

The crossing pattern distinguishes vertex zero by incident counts \((7,6,6)\), vertex one by \((7,5,5)\), and the two leaves by their common incident multiset \((6,6,5)\). Hence a crossing-pattern automorphism fixes zero and one and can only exchange the leaves. Their distinct internal counts four and \(h<4\) prohibit that exchange in the full matrix. The simultaneous row-column automorphism group is therefore trivial, giving twenty-four distinct placements for each case. The two diagonal multisets differ, so the families are disjoint and the total is forty-eight.

The final statement has the correct necessary scope: every improving actual link in this branch must have one of those labeled aggregates, while every placement still requires literal legality. The primary does not claim that a survivor exists, that a solver ran, that the two-saturated or lower-crossing boundary is closed, or that the verified density exceeds \(5/9\). C2's singular proper face remains explicitly within the boundary. The reviewed reduction is complete within its stated branch.
