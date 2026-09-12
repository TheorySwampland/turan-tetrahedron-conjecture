# Independent review of the complete outgoing closure

**PASS.** Lacia independently read and checked the complete [primary note](row-two-label-outgoing-relaxation.md), including its final justification that \(H>0\) implies \(r>0\). The reviewed primary SHA-256 is 1e77b12ff797c3d09accde07d687d089f746e56bf170ce60005db736e47b3555.

This review used source inspection, hand algebra, and file-hash metadata only. A child independently checked the upper-ratio case without tools or writes; the full written argument was checked directly. No mathematical program, import, AST evaluation, enumeration, native solver, proof checker, receiver, or historical replay was run. Only this new review file was written.

## Verification

The normalization has the correct degrees: outgoing and mixed masses scale by \(S\), deficits by \(S^2\), and the exact margin by \(S^3\). The retained literal results imply every condition in (1). Nonnegative deficits and positive ratio weights make all divisions by \(\sqrt r\) valid when \(H>0\). The interpolation inequality (4) follows from monotonicity of \(H/(A+H)\), with positive denominators in every application.

For \(p=q=0\), the mass-cap bounds and weighted Cauchy expansion are correct. Dualizing the Euclidean norm gives exactly the displayed coefficient norm; \(s+1-s^2\le5/4\) bounds it by \(3/2\). Thus (5) is strict whenever \(H>0\).

For \(p=1\), both substitutions using \(D_x+T\le3\) have the correct direction and coefficients. In the upper interval, the affine bound, raw cap, interpolation factor, and identity \(G-3c^2=3\theta^3-3\theta+2>0\) all check. The endpoint \(\theta=2/3\) has \(H\le0\).

In the middle interval, the derivative sign and algebraic threshold \(\rho\) justify the exact coefficient bound (7). Both expansions of \(P\) are correct. Its negative-shift lower bound is \(3/16\); its positive-shift lower bound is exactly \(61/16-9/4-25/48=25/24\). Thus this entire interval has the required strict inequality.

In the small interval, Cauchy gives the stated rational expression for \(c^2\). The expansion of \(f\) around \(1/8\), lower bounds \(29/512\) and \(41/512\), and coefficient bound \(125/12\) are exact. The intervals cover all required shifts. Finally, \(\rho(1-\rho)=1/5\) and \(\rho<5/18\) give \(G>7/2\), so \(H^2<(729/2)r<108Gr\). Exchanging labels correctly covers \(q=1\).

The separate individual-extension argument also gives strict nonimprovement at every positive individual mass. Consequently the actual-template corollary follows from necessary coefficient conditions alone, without assuming coefficient realizability.

## Scope and provenance

All four retained-file hashes match the inspected files. The proof uses neither the stronger additive deletion-cost bound nor the deficit upper bounds. It therefore closes the stated weaker coefficient relaxation and every actual two-label extension whose two old-pair links are sublinks of the same top-red clone, including arbitrary legal outgoing and new-only edges.

The old RBRB edge set and positive homogeneous row masses remain part of the hypothesis. Different clone images, links outside this containing graph, and the broader counterexample objective remain unresolved. No actual improving pattern, general Turán conclusion, or historical native replay is claimed.
