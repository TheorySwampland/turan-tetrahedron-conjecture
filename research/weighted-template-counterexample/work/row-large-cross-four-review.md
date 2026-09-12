# Four-row large cross count review

## Status

Lacia independently read the full exploration entry and [primary note](row-large-cross-four.md), then checked its algebra and exact control by hand. The reviewed final primary SHA256 is `8855b4ce96ba55878943b4738efaa03061d0c64c9ab4de10d72e3843e986c726`. The review is PASS, with no outstanding mathematical or transcription blocker.

The argument uses the retained [proper-support closure](row-triple-closure.md), endpoint and triangle bounds from the [pair geometry](row-count-geometry.md), and the reviewed [four-support construction identity](row-four-support.md). It does not claim a new verification of those dependencies. No mathematical program, import, enumeration program, native solver, proof checker, or old arithmetic replay was executed. Only this new review was written; no commit was made.

## Contraction

The displayed difference in equation (2) is exact. A second derivation makes its scope explicit: under equation (1), put `h=e_i+e_j`. Its endpoint coordinates in Ch are `d_i-p` and `d_j-p`; its other coordinates are the stated neighbor sums. Thus Ch is entrywise nonnegative.

For any nonnegative vector x, let `m=min(x_i,x_j)` and `u=x-mh`. The vector u is nonnegative and has proper support, while

\[
x^{\mathsf T}Cx=u^{\mathsf T}Cu+2m\,u^{\mathsf T}Ch+m^2h^{\mathsf T}Ch\ge0.
\]

This retains every other mixed entry inside the proper-support form. Negative entries elsewhere therefore cause no omitted term or sign assumption.

For an actual link, the endpoint bounds give both deficit diagonals at least p, and the triangle bound gives every outside neighbor sum at least `p-3`. Hence every count-eight or count-nine pair satisfies the lemma. The result requires neither a unit-score cutoff nor positive semidefinite proper principals, strict pair minors, the stronger joint pair cuts, or a diagonal-sum restriction.

For a count-seven pair in an improving candidate, failure of contraction forces at least one outside neighbor sum to be negative. Its integer lower bound is minus one, so the corresponding triangle has cross sum eighteen. Since all remaining cross counts are at most seven, the other two counts are exactly the unordered pair `{5,6}` or `{4,7}`. This is correctly stated as a necessary condition for improvement, not as a property of every legal count-seven link.

## Formal control

The displayed matrices satisfy `C=5J-A`. Their diagonal counts sum to seven and their cross counts sum to thirty-six, giving unit score seventy-nine and unit quadratic value one. All endpoint sums are at most ten; the two count-seven pairs have endpoint diagonal sums three and four, so the joint bound holds. Every triangle has cross sum eighteen. No row has count four, so the retained count-four star implications have no applicable premise.

The six pair determinants are exactly `(6,4,7,9,20,4)`, and the four triple determinants are `(10,19,6,16)` in the stated orders. Together with positive diagonals, these make every proper principal matrix positive definite. They therefore cover all six prescribed mass tests on each of the four three-row supports, as well as arbitrary proper-support masses. The final wording correctly distinguishes the six tests from the four supports.

Eliminating the `diag(5,4)` block gives the exact Schur matrix in equation (10). Its determinant is minus one twentieth, so the full determinant is minus one. Direct multiplication confirms

\[
C(57,35,62,45)^{\mathsf T}=-\mathbf1,
\qquad C(5,3,5,4)^{\mathsf T}=(0,0,-1,1)^{\mathsf T}.
\]

The first vector is consequently `adj(C)1`, has sum 199, and has quadratic value minus 199. The smaller vector has value minus one. Thus full-support noncopositivity is proved, while every proper-support form is positive definite.

## Placement and conditional construction

The unique count-zero and count-one coordinates must be fixed by any matrix automorphism. The two count-three coordinates have different entries to the count-zero coordinate, so they cannot be exchanged. The automorphism group is trivial, giving twenty-four distinct assignments to four physical rows. This counting does not assume physical row permutations preserve RBRB legality.

For the canonical cofactor vector, `S=199` gives `W(v)=5S²+S=198204`. Conditional on an actual legal realization, multiplier two gives the four row cell masses `(114,70,124,90)`, each repeated in three columns, and new-label mass one. The construction identity yields

\[
Q=6\cdot199+1=1195,
\qquad K=120\cdot199^3+12\cdot198204=948050328.
\]

Its exact excess is `18·199-5=3577`, agreeing with `9K-5Q³`. These numerical data are conditional on the missing literal link. No actual realization, complete legality certificate, solver outcome, or counterexample to the original conjecture is supplied.

The count-eight and count-nine exclusion is established throughout the stated actual fixed-seed scope. Count seven survives the recorded aggregate conditions, and the formal target requires additional literal analysis. No execution or resource allocation follows from this hand review.
