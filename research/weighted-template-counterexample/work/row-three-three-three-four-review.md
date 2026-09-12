# Last diagonal-thirteen stratum review

## Verdict

**PASS** for the complete [3334 proof](row-three-three-three-four.md), frozen at SHA-256 `590723ed91b121389acd47c1056e7a48d965884ced605b8511571d13704fd743`. The negative-graph cases are exhaustive, all displayed square identities are correct, and the unit-score argument has the stated scope. Together with the earlier exclusions, the result lowers the necessary total internal count of an improving fixed-RBRB link to twelve. It does not close the full four-row route.

Lacia read the full [entry](../ENTRY.md), the complete primary, and the complete new [high-centered literal proof](row-high-centered-equality.md) and [independent review](row-high-centered-equality-review.md). The proper-support and preceding diagonal-loss results were already fully read and reviewed. A separate bounded hand reviewer independently checked every degree case, square identity, and parity step, also returning PASS. No mathematical program, model import, enumeration, solver, proof checker, or old arithmetic replay was executed. Only this new review was written.

## Premise and graph coverage

The deficits are `1,2,2,2`. Every cross count is at most six: the endpoint bound applies at the count-four row, and the joint pair bounds exclude counts at least seven between two count-three rows. Thus negative coefficients are exactly minus one and nonedges have nonnegative coefficients.

The frozen literal theorem supplies precisely the needed implication: two count-six blocks from the count-four row to count-three leaves force their mutual cross count at most four, hence leaf deficit at least one. Its P/E center and L/Q leaf cases cover every physical support and center placement. This is stronger than the previous three-row copositivity statement and is not inferred from that statement. No stronger literal implication is used below.

Different negative-graph components interact nonnegatively. Every disconnected four-vertex graph has components of at most three vertices, so proper-support copositivity handles it. The proof does not assume that the entire negative graph is triangle-free: the low-row triangle is retained and treated separately.

## Degree and identity check

* At high-row degree zero, dropping the nonnegative incident terms leaves a copositive low triple and the high coordinate's square.
* At degree two, the leaf coefficient is at least one. Equation (3) expands exactly to the stated diagonal and mixed terms. Replacing either remaining low-to-low coefficient by minus one remains a valid lower bound even when the corresponding graph edge is absent. This covers both possible connected shapes.
* At degree three, the literal implication applies to all three low pairs. Equation (4) is exactly the resulting square plus three coordinate squares.
* At degree one in a connected graph, the low subgraph must have at least two edges. Exactly two give either the low-centered star or a path with the high row as endpoint. Equations (5) and (6) have the correct diagonal multiplicities and precisely their three negative adjacent products.
* Three low edges give the sole remaining shape, a low triangle with the high row attached to one vertex. Equation (8) expands exactly to its four negative products plus the indicated positive high nonedge. No other connected degree-one shape is omitted.

For the last case, write the two high nonedge deficits as nonnegative integers u,v. The diagonal contribution is seven and the four negative edges contribute minus eight, giving

\[
\mathbf1^{\mathsf T}C\mathbf1=-1+2(u+v)=80-W(1).
\]

The internal-count sum thirteen makes W odd. The retained legal-link maximum eighty therefore implies `W≤79`, so the displayed value is at least one and `u+v≥1`. Integrality supplies `u≥1` or `v≥1`; renaming the two otherwise interchangeable low variables justifies equation (8). This renaming is not a permutation of physical seed rows. The score-80 copositivity theorem is unnecessary for this odd-score stratum, as the final wording now states.

## Consequence and limit

The prior improvement bound was thirteen with each count at most four. Its complete boundary list is `1444`, `2344`, and `3334`. The [third-loss proof](row-third-loss-four.md) excludes the first two, and the reviewed argument excludes the last. Thus the global improvement bound becomes twelve, retaining the earlier premises used to establish the preceding bound. It is not an inequality imposed on every legal non-improving link.

The at-most-six crossing argument is specific to this diagonal stratum. It does not exclude larger crossing counts on lower-diagonal four-row profiles. In particular, the formal `3031` profile with a crossing count seven lies outside this result. Smaller sums, their realizability, and the full determinant/cofactor construction question remain open. No candidate, encoded cutoff, or mathematical execution follows from this review.

## Premise pin

| File | SHA-256 |
| --- | --- |
| [High-centered literal proof](row-high-centered-equality.md) | `537ce33727be00bf3f5269ea21ff7865843e02a6eb4872ce57b639adc10e407b` |
| [High-centered review](row-high-centered-equality-review.md) | `c0e798dfab0bcbbd13993bbd08ac8160c7ce961648b57a34d491b775ba42e504` |
| [Previous third-loss proof](row-third-loss-four.md) | `b863df44afb5ab8b7591737d8fe00418395a611b0f31b5b1a7cc58ce117f5c2f` |
| [Previous third-loss review](row-third-loss-four-review.md) | `7af947c4661919e51a21b836d521a03c8a5911644b5a378e86ed91c1c6bc98df` |
| [Retained unit-maximum note](row-link.md) | `04a0d3ba51fa22234ae3eaf37a4fef97dc4a9cb2d910389440765a143dcece55` |
