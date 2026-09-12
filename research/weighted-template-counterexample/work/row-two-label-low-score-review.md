# Independent review of the two-label bound

**PASS.** Lacia independently reviewed the complete [primary note](row-two-label-low-score.md), including its final clarification about nonempty deletions. The reviewed primary SHA-256 is f5c533c61bc31e94b639826e47775afd04b978c6d85ecff437f34cafafcf5dbf.

The review used source inspection, hand algebra, and file-hash metadata only. No mathematical program, import, AST evaluation, enumeration, native solver, proof checker, literal receiver, or historical replay was run. Only this new review file was written.

## Mathematical check

The triple partition in (1) has the correct coefficients for ordinary old pairs, old loops, repeated new labels, mixed triples, and new-only triples. The stated multiset consequences include repeated old labels; legality also gives \(p+q\le1\). The argument starts with a fully legal template and does not claim that arbitrary coefficient values are realizable.

Under (2), the bounds \(T\le3S\) and \(ab\le(a+b)^2/4\) give the quadratic upper bound \(-9S(a+b)^2/2\). The displayed square identity bounds the optional new-only contribution by \(4(a+b)^3\). Thus (4) is strictly negative for positive new masses. Its converse implication to an improving one-label old-pair link, including rational approximation and denominator clearing, is valid.

The clone calculation correctly differentiates the unrestricted cell-mass polynomial before restricting to homogeneous row masses. Cyclic column invariance equates the three cell partials in each row, so \(3W_v=15S^2\). Sublinks therefore satisfy the required weighted inequalities for every positive homogeneous mass vector. Nonempty deletion is exactly the condition for a strict score decrease, including the unit-score assertion.

The normalized polynomial (6), the bound \(1\le G_\theta\le5\), and criterion (7) follow by exact substitution and quadratic maximization. The rational choice \(t=H_\theta/(2G_\theta)\) supplies a strict witness whenever (7) holds for rational data and an actual pattern. The individual tests (8) are also necessary and sufficient under nonnegative deficits; they correctly distinguish nonpositive initial derivatives from nonimprovement at every positive individual mass.

## Scope and provenance

The result closes omitted-outgoing two-label cooperation under the pointwise deficit assumptions, including arbitrary deleted-clone sublinks. Unit scores below 80 alone are explicitly insufficient to establish those assumptions after changing old masses. An actual outgoing pattern satisfying (7) and both tests (8) remains unresolved; no candidate or general outgoing closure is claimed.

All seven retained-file hashes in the primary note match the inspected files. The historical paired native exclusion is not used as a mathematical premise. The scope remains the fixed old RBRB edge set with positive homogeneous row masses and two new labels; it does not extend to three-label insertions or changes to the old edge set.
