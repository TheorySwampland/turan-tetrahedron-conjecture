# External review of alternating closure

## Verdict

The complete [alternating-family proof](alternating-closure.md) passes independent analytic review. It proves that every legal template in the full $001/110$ incidence family has density at most $5/9$, with arbitrary finite support, nonnegative real weights, and arbitrary orientations within and between the groups. Its consequence excluding the entire $010/101$ family also follows correctly from the established private-cover reversal.

The review covers the actual group-energy comparison, the internal stability loss, feasible and relaxed crossflow minimization, both matching-boundary shifts, the complete high- and low-$z$ case division, and the stronger dominant-group certificate at $z\geq5p/12$. It does not infer a universal inequality from a finite set of templates. No conclusion about all designated arcs, the remaining $001/111$ family, or the unrestricted counterexample task follows.

The initially reviewed dominant-group certificate covered only $z\geq p/2$. The final stronger certificate was separately read and checked; it supersedes that provisional scope. The negative coefficients in exploratory expansions are correctly retained as failed direct monomial tests, not used as proof certificates.

## Actual scores and atom relaxation

For positive group masses, the actual external mean-score contributions are

$$
b_I=s+A/u,\qquad b_P=z+u-A/p,\qquad0\leq A\leq up.
$$

Group Jensen is applied to full actual scores before the moment identity is used. The identity's three remainder terms are nonnegative when $b\geq h/2$, because $Q\leq h^2$ and $h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\geq0$. This verifies the direction of the comparison to $B(A)$. It does not create an actual two-atom tournament with an intermediate crossflow.

The two-group quadratic has

$$
A_* =\frac{up(z+u-s)}{u+p},\qquad
B(A)-B_*=\frac{3(u+p)}{up}(A-A_*)^2.
$$

The smaller-group proof correctly retains the lower feasibility boundary. Under $0<u\leq p<s$ and $z\leq p/2$, one has $A_*<up$. If $A_*<0$, the minimum over actual flow values is $B(0)$, corresponding to a genuine four-label tournament with cross arc $P\to I$. Its inverse split has at most five labels, so the established finite continuous theorem applies. If $A_*\geq0$, then $z\geq s-u$, exactly the condition needed for

$$
r=s-p\geq0,\quad v=p-u\geq0,\quad q=z-r-v\geq0,\quad e=p-2z\geq0.
$$

Thus the 28-term coefficient certificate in [the small-group note](alternating-closure-small.md) is used only on its complete stated cone. No assumption $A_*\geq0$ is silently imposed on all actual templates. The auxiliary dominant-group note also gives a broader small-$u$ atom identity; its sign proof is valid, although the assembly does not need that strengthening.

For the large incoming group, writing $d_i=s+e_i+a_i$ gives a nonnegative discarded correlation $6\sum_iw_i e_i a_i$. Jensen on the cross-score square gives $\sum_iw_i a_i^2\geq A^2/u$. The established internal $5/4$ stability theorem then permits the square completion centered at $Q_I=u^2/3+6su/5$. Discarding that square is valid even when its center is not a feasible moment. The resulting bound is exactly

$$
S\geq B(A)-\frac{u(5u-9s)^2}{45},
$$

provided the actual outgoing group satisfies $b_P\geq p/2$. The full square is intentional; no sign assumption on $5u-9s$ is needed. Minimizing $B(A)$ over all real $A$ after deriving this inequality at the actual flow weakens the lower bound safely. The formal minimizer need not itself satisfy the outgoing-group hypothesis.

## Matching-boundary shifts

The tail quantity $J_I=(u^2-Q_I)/2+A$ is fixed when the weight at $M$ varies, and $J_I\geq A$. The shift endpoint $H(p)\geq0$ follows from the matching theorem at the changed total mass, with all tail data unchanged. It does not require atomization or a condition on $A_*$.

For $0\leq u,z\leq p/2$, the derivative comparison is

$$
3H'(p+\delta)\geq5\delta^2+2b\delta+c,
\quad b=p+5u-4z.
$$

The claimed endpoint values of the concave polynomial $c(u)$ are positive. If $b<0$, then $u<(4z-p)/5\leq p/5$ and the checked identity

$$
5c-b^2=9\{(p+z)^2-5u^2\}>0
$$

makes the completed square positive. If $b\geq0$, positivity is immediate. Hence the small-incoming shift is strict for $s>p$. It includes $u=0$ without dividing by that mass.

For $p/2\leq u\leq4p$ and $A>p(u+z-p/2)$, the lower bound on the linear shift coefficient is the stated concave quadratic $f(u)$. Its endpoint values are

$$
2p^2+16pz+5z^2,
\qquad9p^2-12pz+5z^2,
$$

both positive when $0\leq z\leq p/2$. Also $b\geq3p/2>0$. Every increment term is therefore positive. This argument uses the strict high-flow hypothesis; equality belongs to the low-flow branch, where $b_P=p/2$ is permitted.

## Dominant-group certificate

The two substitutions in [the final auxiliary note](alternating-closure-child.md) cover exactly

$$
s\geq p>0,\qquad u\geq\max(2p,2s-p),\qquad z\geq5p/12.
$$

In the first cone, $r=s-p\leq p/2$, $b=p/2-r$, $t=u-2p$, and $q=z-5p/12$ are nonnegative. In the second, $a=p/2$, $v=s-3p/2$, $t=u-(2s-p)$, and the same $q$ are nonnegative. The shared boundary is covered by both.

The first decomposition leaves 22 positive monomial coefficients and uses two positive-definite quadratic forms. Direct determinant arithmetic confirms their leading minors

$$
(4800,6720000,117960000),\qquad
(3600,5180400,269244000).
$$

The third quadratic has negative discriminant and positive leading coefficient. The second cone's two weighted-square cubic expressions reproduce its terms linear and constant in $a$, leaving ten positive monomials of degree at least two in $a$. All prefactors are nonnegative on the corresponding cones.

The integer checker evaluates the quartic at six times the cone weights, so homogeneity gives factor $6^4=1296$. Its first residual is divided by 2592 after doubling the decomposition. Its second residual is divided by 12960: the coefficients 27 and 2592 correctly clear the cubic denominators 480 and 5. These scaling factors, the incoming stability square completion, and the additional small-$u$ atom identity were independently checked from the displayed expressions and source. The retained integer polynomial implementation uses exact addition and convolution and discards only zero coefficients.

This certificate proves the required polynomial inequality on whole real cones. Its application still requires actual $b_P\geq p/2$, which the main proof supplies in every invocation.

## Complete coverage and consequence

For $z\geq p/2$, the earlier strip and sequential-compression results cover $u\leq\max(2p,2s-p)$. Above that threshold, $A\leq up$ gives $b_P\geq z\geq p/2$, and the dominant-group certificate applies.

For $0<z<p/2$, the previously certified single-missing-pair variance theorem covers $z\leq5su/[8(s+u)]$. Outside that region, the denominator $5s-4p$ is positive and

$$
u<\frac{4sp}{5s-4p}<4p.
$$

The small-incoming shift covers $u\leq p/2$. For the remaining masses, the high-flow shift applies unless $A\leq p(u+z-p/2)$, which is exactly the condition $b_P\geq p/2$. If also $u\leq2p$, then $b_I\geq s>p\geq u/2$ and both actual atom comparisons apply. The old strip and the feasible small-group certificate cover this entire interval.

If instead $u>2p$, monotonicity of $su/(s+u)$ gives $z>5p/12$, and the strict upper bound on $u$ implies $s<4p/3$. Hence $u>\max(2p,2s-p)$, completing the dominant-group hypotheses. Equality boundaries are assigned to valid neighboring branches. Group-denominator formulas are invoked only at positive group mass; zero $p$, zero core weights, and $p\geq s$ have the stated ordinary or matching reductions.

For $010/101$, the [existing private-cover reduction](private-repair-frontier.md) first removes the shared cover and all branches allowing a cheapest private pair $ab$ or $ac$. A hypothetical remaining counterexample has the private-$bc$ cover and $y<2h_{010}$. Reversal of the core arc followed by relabeling changes the types to $001/110$, removes the repair-causing type, and increases the numerator by $3yz(z-y+2h_{010})>0$. The newly proved bound for that target family gives the contradiction. All repair assumptions are retained.

## Artifact and resource scope

The reviewed final assembly has SHA256 `4882e45eac8cbb8dbd1eb565cad81e791ed4e66104d83405b218d05761091129`. Its explicit $u=0$ source-case reduction removes the empty-group issue before the group formulas. The final dominant checker has SHA256 `14378b8ac0c533ffb6e75c826fe0887c5029c91444829060b3e1fc0ae7954d5c`; the smaller-group checker has SHA256 `b86f08eea5a0c0384963bf2d832ca3b9210689a75ddd99609df982c1451133ac`. Their recorded dependency hashes match the source files read during review. The producer's four successful mathematical invocations total 0.094771 process CPU seconds before export, with maximum recorded RSS 22,626,304 bytes; the ledger excludes final serialization and teardown as stated.

This external review and its independent analytic subreview executed no mathematical helper, solver, grid, optimization, or certificate replay. They used proof, source, and retained coefficient inspection. No additional computation is represented as a fresh independent replay. The review changed only this new review note and made no commit.
