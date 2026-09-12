# Lower three-saturated crossing sum review

## Verdict and reviewed source

**PASS.** The [primary note](row-three-saturated-lower.md) exhausts and excludes every improving three-saturated case with crossing sum below thirty-five. Both lower matrices are positive definite by the displayed exact square identities. Its broader conclusion that an improving link has at most two saturated crossing triangles follows from these new exclusions together with the separately retained sum-thirty-five and fully saturated closures. No substantive issue remains.

The exact reviewed primary SHA-256 is:

```text
555186a0c12761e97e37cd050cd2ab3ab0725d1db01b22b223872d9e7860d01c
```

Lacia independently derived the count alternatives and both quadratic identities by hand, then read the complete final primary. The review also read the complete count-seven center and endpoint proofs, the short exceptional triangle cover, the relevant geometry, pair-lemma, large-cross and saturation-assembly arguments, and the complete current zero-boundary report, its assembly review, and the exact-union execution review. The entry and the complete sum-thirty-five Schur reduction were read during the preceding hand audit, whose independently written review remains retained.

This review uses source reading, hand reasoning, and SHA-256 metadata inspection. It directly checks the new algebra and the assembly of retained premises; it does not claim to rerun the earlier literal proofs or finite experiment. No mathematical program, import, compilation, AST processing, enumeration program, formula generation, solver, proof checker, receiver, or historical arithmetic replay was executed. Only this new review file was written by the reviewer.

## Premise check

The [geometry proof](row-count-geometry.md) explicitly gives the crossing-sum bound eighteen on all four physical three-row supports. Its [short cover proof](row-triple-cover.md) supplies the formerly exceptional support \(023\). Thus a triangle that is not saturated has sum strictly below eighteen, which is needed in the global corollary.

The [large-cross theorem](row-large-cross-four.md) supplies \(b_{ij}\le7\) for improving candidates. The [count-seven endpoint theorem](row-seven-triangle.md) supplies \(a_i,a_j\le2\) in that same improving scope. The [center theorem](row-seven-center.md) supplies \(a_r=0\) whenever \(b_{rs}=b_{rt}=7\) and \(b_{st}=4\), on every actual physical support and center placement, without a score or mass hypothesis. These scopes agree with their uses in the primary.

For direct provenance of the endpoint inequality, the [row-pair lemma](row-mass-mechanism.md) proves \(a_i+b_{ij}\le10\) for either endpoint, either color, and either physical position. The primary's geometry reference retains these same ordered pair bounds. At \(b_{01}=6\), this gives the required \(a_1\le4\) without any additional full-support diagonal theorem.

The checked source pins for the new argument are:

| Source | SHA-256 |
| --- | --- |
| [Triangle cover](row-triple-cover.md) | daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7 |
| [Large-cross reduction](row-large-cross-four.md) | 8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726 |
| [Count-seven endpoint](row-seven-triangle.md) | 303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa |
| [Count-seven center](row-seven-center.md) | f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8 |
| [Count geometry](row-count-geometry.md) | 1e89fa32c3a1c9ec2db0c1ff499108f99a3af5e329eb2d74c39dd81e6ee91547 |
| [Direct row-pair lemma](row-mass-mechanism.md) | c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa |

## Count exhaustion

Any three distinct three-element subsets of four rows have exactly one common row. Naming it zero makes the saturated triples \(012,013,023\). If \(x=b_{01}\), \(y=b_{02}\), \(z=b_{03}\), their three equations give

\[
b_{12}=18-x-y,\qquad b_{13}=18-x-z,\qquad b_{23}=18-y-z.
\]

Writing \(S=x+y+z\) and summing gives \(B=54-S\) and \(T_{123}=54-2S\), as stated. Under \(B<35\), integrality gives \(S\ge20\), while the incident count maximum gives \(S\le21\). Hence no total below thirty-three is possible in this branch.

At \(S=20\), the nonnegative integer deficits from seven sum to one, so the incident multiset is exactly \(\{6,7,7\}\). After naming the count-six neighbor one, the crossing vector is \((6,7,7,5,5,4)\), total thirty-four, with fourth triangle sum fourteen. At \(S=21\), all incident counts are seven, giving vector \((7,7,7,4,4,4)\), total thirty-three, with fourth triangle sum twelve. Both rows of the primary table are therefore exact and exhaustive.

This naming only classifies count matrices. It does not use a permutation symmetry of the physical RBRB predicate; the retained literal theorems already apply to every required assignment of these coordinates to physical rows.

## Lower form check

At total thirty-four, triangle \(023\) is a double-seven triangle with leaf count four, so \(a_0=0\). Its leaves satisfy \(a_2,a_3\le2\), while the count-six endpoint bound gives \(a_1\le4\). Thus the displayed actual-minus-lower matrix is exactly

\[
\operatorname{diag}(0,4-a_1,2-a_2,2-a_3)\succeq0.
\]

For the lower matrix, set \(U=u+v\) and \(D=u-v\). Expanding equation (6) gives

\[
(q-p)^2+2(U-p)^2+D^2+2p^2
=5p^2+q^2+3u^2+3v^2+2uv-2pq-4pu-4pv.
\]

The equality \(2U^2+D^2=3u^2+2uv+3v^2\) checks the entire leaf block, and the remaining coefficients give every entry of \(C_{34}\). Vanishing of the weighted squares forces \(p=0\), then \(q=0\), then \(U=D=0\), hence \(u=v=0\). This is positive definiteness for all real nonzero vectors, not only copositivity.

At total thirty-three, the center theorem gives \(a_0=0\) and each count-seven leaf satisfies \(a_i\le2\). The actual-minus-lower matrix is exactly

\[
\operatorname{diag}(0,2-a_1,2-a_2,2-a_3)\succeq0.
\]

Writing \(U=u+v+w\), expansion of equation (9) gives

\[
(U-2p)^2+p^2+2(u^2+v^2+w^2)
=5p^2+3(u^2+v^2+w^2)+2(uv+uw+vw)-4p(u+v+w).
\]

This is exactly \(C_{33}\). The separate positive multiples of \(p^2,u^2,v^2,w^2\) imply strict positivity for every nonzero real vector. Both actual forms are consequently positive definite, since their differences from these lower forms are nonnegative diagonal matrices. There is no unexamined null case at a zero coordinate or at equality in a diagonal bound.

The two lower-sum exclusions require no unit-score bound, positive-endpoint theorem, singular-face exclusion, or finite C1/C2 result beyond the explicitly retained elementary and endpoint premises.

## Global corollary and historical finite premise

With exactly three saturated triangles, the universal cover bound makes the fourth sum less than eighteen. Since each crossing occurs in two triangle sums,

\[
2B=54+T_{123}<72.
\]

Thus the complete range is \(33\le B\le35\). The new proof closes thirty-three and thirty-four. At thirty-five, the separately complete [Schur reduction](row-three-saturated-boundary.md) places every improving actual link in the twenty-four C1 or twenty-four C2 exact count-matrix placements. Its full independent review retains the singular proper face of C2 and does not assume a two-two-four exclusion.

The complete [execution review](row-zero-anchor-execution-review.md) records **UNSAT_VERIFIED** and independent review **PASS** for precisely that C1/C2 union. It identifies forty-eight exact placements, with C2 retained throughout the executed union, a completed native UNSAT terminal, and a complete independently checked proof. Its scope matches the fixed seed, retained old edges, equal cell masses within each row, one new-label old-pair link, and omitted repeated-new-label edges used here. It is a different experiment from the older forty-eight-profile A0/A1/B union. The [accepted report](../output/row-zero-boundary-report.md) and its [assembly review](row-zero-boundary-report-review.md) explicitly combine this exact finite exclusion with the complete Schur reduction. The new primary preserves that distinction: its global corollary is not claimed to follow from the new hand squares alone or from testing two examples.

For four saturated triangles, the retained [saturation assembly](row-saturation-assembly.md) forces all six crossings to equal six in an improving link. The [all-six literal obstruction](row-all-six-geometry.md) excludes that actual crossing assignment without an internal-count, mass, or score premise. Their combination has precisely the improvement-only scope required for this case. The unnecessary diagonal classification in the assembly is not needed to invoke this implication.

The checked identities for these retained conclusions are:

| Source | SHA-256 |
| --- | --- |
| [Complete Schur reduction](row-three-saturated-boundary.md) | f6d96a6539f7d7bb57f0763856128fd14c8a423a09432e16c49b368a39914c06 |
| [Reduction review](row-three-saturated-boundary-review.md) | ff16f9806905b6f64251f4ca8f8c8724503c9e9c4b56ce0fd54f565a2b48b49e |
| [Exact-union execution review](row-zero-anchor-execution-review.md) | 717a455433ca84d8f3a801c2f37a169f2a1c4509fa0c985c9914b8d831ae9089 |
| [Zero-boundary report](../output/row-zero-boundary-report.md) | 8b2b722d09502203d5319fbdb011426de31ddecac00e0cdf9588ce09e2ef38ad |
| [Report review](row-zero-boundary-report-review.md) | 43c7d6983eb11a9cd587e13c35a18aa1adac0ad1cccc28abb140a0072788c6ac |
| [Saturation assembly](row-saturation-assembly.md) | 415b82e238951906709fe1884511765d793c672e2c2d8ae9da3f89a379854596 |
| [All-six literal obstruction](row-all-six-geometry.md) | 6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe |

Every case with at least three saturated triangles is therefore closed for improvement in the stated route, proving \(N_{\mathrm{sat}}\le2\). The primary correctly leaves zero-, one-, and two-saturated links unclassified, makes no universal illegality claim for three- or four-saturated links, and supplies no actual construction above \(5/9\). The retained finite result was read as historical evidence; no execution was repeated or newly allocated for this deduction.
