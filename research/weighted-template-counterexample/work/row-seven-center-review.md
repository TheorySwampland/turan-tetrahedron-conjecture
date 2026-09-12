# Count-seven center review

## Result

**PASS.** Lacia read the complete exploration entry, the complete [primary note](row-seven-center.md), and the literal `present()` source, then checked the proof by hand. The implication `b_rs=b_rt=7`, `b_st=4` implies `a_r=0` holds for every center on every physical three-row support of the fixed RBRB seed. Both fixture tables are correct. No soundness blocker was found.

The reviewed primary SHA256 is `f2e8163d9887fcc1472b03b1218061bee25e5669bdf7d450bb91813a624d15d8`.

## Proof check

The exact fifteen crossing triples for each normalized color type follow from the literal repeated-column rule and its final exception. The nine sum-zero or sum-two triples partition all twenty-seven cross pairs. Nine total omitted pairs therefore give exactly one zero in each covering triple. The complete old-center lookup, all four ordinary-pair zero rules, and every loop rule agree with the predicate, including the dependence of a lower ordinary pair on the upper row's color.

For the usual highest center, the five ordered possibilities in (5) exhaust the ordinary-pair cases, and both loop alternatives are correctly rejected. For the middle center, the two loop alternatives are exhaustive; the ordinary-pair argument correctly forces `Z_AB={10,21}` and `Z_BC={00,12}` before obtaining an unblocked old completion. For the RBR bottom center, both loop alternatives fail, and the forced ordinary-pair sets `Z_AC={10,21}`, `Z_BC={01,20}` double-cover `(1,2,0)`.

The RBB interchange of its two blue rows is valid even for triples with repeated rows or labels. With one A vertex, the two lower positions may exchange order, but their column equality and the highest color in each occupied column are unchanged. With two A vertices, their order remains above the blue vertex. Without A, all colors are blue and the final exception cannot occur. Thus this restricted interchange correctly transfers the middle-center proof to the bottom center.

For exceptional RRB, transposing the lower-pair constraints gives the stated common ordinary-pair supports for all three centers. The forced loop cell is correctly `02` for either red center and `00` for the blue bottom center. Both branches yield precisely the stated double-cover or unblocked-completion contradiction. Cyclic rotation and the BRB reflection normalization complete all twelve physical support-and-center choices.

## Fixture check and scope

Lacia checked every displayed zero set in both three-row fixture tables. An independent analytic subagent also checked the old-center lookup, every fixture cell, and the exact map `(a,b,c) -> (2-a,-b,-c)`. That map bijects the crossing relations and produces the usual table exactly; it is not used to transfer an internal-pair argument. The RRB row-role permutations require only its symmetric crossing relation. Omitting every internal pair and every pair incident to the unused fourth row completes all old-triple link clauses, including repeated-label clauses.

The fixtures establish legal cross counts `(7,7,4)` with center score zero. They assert neither improving weights nor a counterexample. The theorem needs no unit-score or matrix-positivity premise and makes no additional four-row copositivity claim.

This review used source reading, hand reasoning, and SHA256 metadata only. No mathematical program, enumeration execution, model import, native solver, proof checker, formula generation, or arithmetic replay was run. Only this authorized new review file was written; no older file, implementation, or commit was changed.
