# Crossing sum thirty-five review

## Result and frozen source

Lacia independently read the complete final [primary note](row-cross-sum-thirty-five.md) and the full exploration [entry](../ENTRY.md). The full mathematical review is **PASS**, with no outstanding correction. The reviewed primary SHA-256 is:

```text
482d5034bb2db1eadc6322bca12d70c785a50ca69b6277e2cdaa84ff66d1f759
```

The new result is an improvement-only bound on the sum of six crossing counts, followed by a complete five-pattern necessary classification at equality. The proof removes three of the eight aggregate possibilities by positive definite lower matrices. It does not establish a legal realization of any survivor.

This review used hand algebra and source reading. A separate hand analyst independently checked every displayed square identity, its positive definiteness, and its diagonal comparison. There are three such identities in the primary, equations (6), (10), and (12), each containing four positive-coefficient square terms. No mathematical program, import, enumeration execution, native solver, proof checker, or historical arithmetic replay was used. Only this new review is written.

## Retained premise and scope

The application keeps the fixed ordered RBRB seed, retains its old edges, gives equal masses to the three cells of each row, adds one new label, and omits every outgoing repeated-new-label edge. The conclusions concern an actual legal link that could improve within this route.

The retained premises used in the new deductions have the required scopes:

* The [triangle cover](row-triple-cover.md) bounds each physical three-row crossing sum by eighteen.
* The [proper-support closure](row-triple-closure.md) makes every principal restriction of order at most three copositive. Under an improvement assumption, a count-five row would have a nonnegative deficit row and could be removed while preserving a negative value on a proper support. Thus every internal count is at most four. The [full-support criterion](row-four-support.md) gives the same strict diagonal consequence.
* The [large-cross theorem](row-large-cross-four.md) excludes every count-eight or count-nine block for improvement and requires each remaining count-seven block to belong to a saturated triangle.
* Equation (2) of the older [count-three endpoint theorem](row-seven-triangle.md) then gives internal count at most two at either endpoint of every count-seven block in an improving link. Its proof combines that saturated-triangle requirement with the exclusion of a count-three endpoint unless another crossing count reaches eight. This review does not use a newer proposed restriction on positive internal endpoints.
* The [double-seven center theorem](row-seven-center.md) is an unconditional literal-link implication: incident crossing counts seven and seven, with leaf crossing count four, force the center's internal count to be zero. Its stated coverage includes every physical three-row support and every choice of center.

The relevant frozen endpoint and center primary hashes are respectively 303b7975aef9f4a509c6f59653f3c65a1e00b48e3da73bdbfe6f2c4cb8e661aa and f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8. I checked the new applications against these retained results and their actual scope; this is not a new execution or replay of their proof history.

Naming matrix indices is harmless because these necessary statements cover every physical placement. The primary correctly refrains from treating arbitrary row permutations as symmetries of the literal old predicate.

## Global crossing bound

Let B be the sum of the six crossing counts, and let T_i be the triangle sum omitting index i. Every crossing pair belongs to exactly two of these triangles. Consequently

\[
\sum_i(18-T_i)=72-2B.
\]

The four nonnegative integer deficits therefore give B at most thirty-six. At thirty-six all four triangles are saturated. The retained [saturation assembly](row-saturation-assembly.md), with primary hash 415b82e238951906709fe1884511765d793c672e2c2d8ae9da3f89a379854596, then makes every crossing count six under the improvement assumption. The [all-six geometry theorem](row-all-six-geometry.md), with primary hash 6e79976e797ebb6403d5de1bdd9e5e4be3c79b9bc4655d9aa73da93d58c4febe, excludes such an actual crossing assignment regardless of internal counts or weights.

Thus an improving actual link has B at most thirty-five. The primary correctly preserves the improvement premise in this conclusion; it does not infer a universal legality bound of thirty-five from the all-six exclusion alone.

## Complete equality classification

At B equal to thirty-five the deficit sum is two. The only unordered nonnegative integer deficit patterns are therefore (2,0,0,0) and (1,1,0,0). This classification has no missing positive-deficit case.

For the first pattern, the counts incident to index zero sum to nineteen. Since each is at most seven, their deficits from seven sum to two. The two unordered possibilities are exactly 577 and 766. Writing those incident counts as x,y,z, the three saturated triangle equations give

\[
b_{23}=x-1,\qquad b_{13}=y-1,\qquad b_{12}=z-1.
\]

These also give the required deficient triangle sum sixteen. For 577, choose x equal to five and y,z equal to seven. The triangle on indices 0,2,3 has leaf count four, so its center has internal count zero. The other two count-seven endpoints have internal counts at most two; the unused row has count at most four. These are precisely the diagonal bounds used in matrix (5). The surviving 766 assignment gives crossing vector (7,6,6,5,5,6) in the stated edge order.

For the second deficit pattern, the equations T_0=T_1=17 and T_2=T_3=18 imply

\[
b_{02}=b_{13}=x,\qquad b_{03}=b_{12}=y,\qquad
b_{23}=z,\qquad b_{01}=z+1,\qquad x+y+z=17.
\]

For example, subtracting the first two triangle equations and the last two gives the two opposite-pair equalities; then a difference between a saturated and an unsaturated triangle gives the one-unit offset. Interchanging only the analysis names 2 and 3 orders x at most y. The bounds x,y at most seven and z at most six force z at least three. For z equal to six, five, four, or three, the permitted ordered pairs are respectively (4,7),(5,6); (5,7),(6,6); (6,7); and (7,7). This proves all six entries of equation (8).

For (z;x,y)=(6;4,7), the count-seven edges are 01,03,12. Triangles 013 and 012 have centers 0 and 1 and leaf counts four, exactly as stated. For (3;7,7), the four count-seven edges join the two index pairs, while edge 01 has count four. Thus triangles 012 and 013 force the centers 2 and 3 to have internal count zero. The remaining endpoint bounds in both cases are the older count-at-most-two consequences already identified.

Deleting these two patterns and the preceding 577 pattern leaves exactly the five rows in the primary table. Substitution into the opposite-pair formulas independently reproduces every displayed six-entry vector. Every vector sums to thirty-five and has the stated triangle deficits. The table is a complete necessary aggregate list under the retained premises; no surviving placement has been certified legal.

## Square identity and diagonal comparison

All off-diagonal entries of matrices (5), (9), and (11) equal five minus the corresponding crossing count. The actual deficit matrices differ from these displayed lower matrices only by the following nonnegative diagonals, in their displayed coordinate orders:

\[
\begin{aligned}
(5):\;&(0,\ 4-a_1,\ 2-a_2,\ 2-a_3),\\
(9):\;&(0,\ 0,\ 2-a_2,\ 2-a_3),\\
(11):\;&(2-a_0,\ 2-a_1,\ 0,\ 0).
\end{aligned}
\]

This comparison is valid on all real vectors, rather than only on nonnegative masses.

For equation (6), direct expansion gives

\[
5x^2+z^2+2S^2+D^2-4xS-2zS.
\]

The mixed xz terms from the first and third squares cancel. With \(S=u+v\) and \(D=u-v\), the leaf block of matrix (5) is indeed \(2S^2+D^2\), and its two remaining mixed terms are exactly the displayed ones. Vanishing of all square terms first forces x to zero, then z to zero, and then S=D=0. The invertible leaf sum-and-difference transformation forces u=v=0.

For equation (10), use \(U=w_0+w_1\), \(P=w_0-w_1\), \(V=w_2+w_3\), and \(Q=w_2-w_3\). The expanded form is

\[
\frac32U^2+\frac72P^2+V^2+2Q^2-UV+3PQ.
\]

The first pair block gives the two terms in U,P, the second pair block gives the terms in V,Q, and the mixed block gives precisely minus UV plus 3PQ. In particular, the last coefficient 19/8 combines with twice (3/4) squared, which is 9/8, to give 7/2 on P squared. The separate positive U-squared and P-squared terms force U=P=0 at a zero, followed by V=Q=0.

For equation (12), expansion gives

\[
2U^2+P^2+\frac72V^2+\frac32Q^2-4UV.
\]

The pair blocks of matrix (11) give exactly those diagonal terms, while its four cross entries minus two produce minus 4UV. A zero forces V=P=Q=0 from the separate positive square terms, then U=0. The full sum-and-difference coordinate change is invertible in both cases.

All three lower matrices are therefore positive definite. Adding the actual nonnegative diagonal difference preserves positive definiteness and hence copositivity. Each excluded case contradicts the assumed possibility of improvement. Neither these comparisons nor the square arguments require a unit-score calculation.

## Internal count and final scope

The retained internal-total bound eleven comes from the [fourth-loss theorem](row-fourth-loss-four.md) and is a necessary condition for improvement. At B equal to thirty-five the primary derives the stronger bound independently: the [checked unit maximum eighty](row-link.md) bounds the integral score, and the separate [score-eighty row-mass theorem](../output/row-mass-report.md) excludes improvement when equality holds. Therefore

\[
W(\mathbf1)=2B+\sum_i a_i=70+\sum_i a_i\le79,
\qquad
\sum_i a_i\le9.
\]

The two finite score premises remain explicit; neither was rerun for this hand review. The sum-nine condition is confined to improving links at crossing sum thirty-five.

The first surviving vector matches the crossings of the earlier formal B target, but other internal assignments remain a separate question. Excluding one exact target does not exclude that whole crossing pattern. The reviewed note makes no such extension, claims no actual strict-density construction, and closes no case below this crossing boundary. The ordinary counterexample objective remains unresolved.
