# Independent review of the outgoing clone bound

**PASS.** Lacia independently read and checked the complete [primary note](row-two-label-outgoing.md), including its final explicit cell-mass definition and induced-score wording. The reviewed primary SHA-256 is d9fb594270a9c04027b42550002f659e640d6e0845114be75ae35e15c687a198.

This review used source inspection, hand reasoning, and file-hash metadata only. A child contributed a separate hand check of common-clone deletion requirements without tools or writes; the full proof below was checked directly. No mathematical program, import, AST evaluation, enumeration, native solver, proof checker, receiver, or historical replay was run. Only this new review file was written.

## Verification

The six-row pair table agrees with the literal old predicate, including loops, repeated occurrences of the top clone label, and the final exclusion. In particular, column two is independent, its pairs with columns zero and one are complete, and the two remaining within-column relations have the stated complementary upper-color rules. This geometry is tied to the top red clone and assumes no symmetry between arbitrary clone images.

The induced-score proof is correct. Doubled rows contribute ordered weight \(d^2\), including exactly one loop per doubled row and one same-column pair between any two such rows. Together with the complete join, this proves (3). The three subsequent cases prove (2), including all boundary cases.

The outgoing square restrictions and mixed common-edge restriction follow from the stated four-label multisets. They give (1) with the correct ordered coefficients. If \(p=1\), legality gives \(R_x\cap C=\varnothing\); the pair positions in \(R_x^2\) and \(C^2\) are therefore disjoint. Their required deletions add within \(\delta_x+\delta_y\), proving (4). The exchanged assertion for \(q=1\) is valid.

The exact polynomial (5) and bounds (6)–(7) check algebraically. In the positive-\(H_\theta\) case, \(\Delta\le2S\) forces \(u>1/6\), hence \(m>1/5\). The resulting strict bound on \(\delta_\theta\), together with \(G_\theta\ge1\), makes the discriminant negative. Both cases give strict negative margin for every positive pair of new masses. The individual restrictions are also strictly nonimproving under \(D_x,D_y\le S\).

The complete pullback control is fully specified and legal by mapping every four-label multiset to an old multiset with an absent face. Its outgoing and mixed supports are exactly column two, its new-only flags vanish, and its margin is \(-18S(a+b)^2-5(a+b)^3\). This establishes an actual nonempty family retaining outgoing edges.

## Scope and provenance

All five retained-file hashes match the inspected files. The theorem permits arbitrary legal mixed and new-only choices, but requires both old-pair links to lie in this same top clone and both outgoing weighted masses to be at most \(S\). The deletion bounds remain necessary filters outside that range; they are not sufficient legality conditions. Larger outgoing supports, other clone images, and an improving actual pattern remain unresolved. No historical native exclusion is used as a premise.
