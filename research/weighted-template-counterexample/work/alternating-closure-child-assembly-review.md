# Independent review of alternating-family closure

## Verdict and scope

The complete case division in [alternating-closure.md](alternating-closure.md) passes this analytic review. Together with the retained exact auxiliary certificates, it excludes the full \(001/110\) family at arbitrary support and arbitrary nonnegative real weights. The previously established strict private-cover reduction then excludes \(010/101\) as well.

This review checks the logical assembly and analytic inequalities, rather than rerunning the exact coefficient producers. It read the main artifact in full, the small-incoming auxiliary note, and the private-repair frontier. The dominant-group lower bound and coefficients have their own [auxiliary proof and exact checker](alternating-closure-child.md); an additional analytic subagent independently reviewed that lower-bound chain. The external exact-certificate audit is separate.

No mathematical execution was used for this assembly review. The earlier child algebra's 0.073835 recorded process CPU seconds belongs to its separate certificate ledger.

## Boundary and reduction

Deleting a zero core label leaves at most one missing pair, so the matching theorem applies. For positive core weights, the inverse-split numerator is

\[
F=N^3-S+3xz(2p-x),\qquad x+y=s.
\]

The \(p\ge s\) regime has its maximum at \(x=s,y=0\), again reducing to matching. The cases \(p=0\) or \(z=0\) have no positive optimized gain beyond the ordinary tournament bound. Thus the substantive target is

\[
S-\frac49N^3-3zp^2\ge0,
\qquad s>p>0,\quad z>0.
\]

If \(u=0\), the marked vertex \(M\) is a source and the established source theorem already proves the target. Consequently every group formula containing \(1/u\) may be restricted to \(u>0\). The final main artifact incorporates this source boundary before the displayed definitions involving \(A/u\).

Every original unsaturated legal template is dominated by its legal saturation. No maximizer on an unrestricted support space is assumed: the optimal split is a finite explicit one-variable comparison at fixed collapsed data.

## Atom and internal-energy comparison

For actual nonnegative group weights, \(h^3-3hQ+2R\ge0\) follows by expanding the sum over unordered distinct triples. The displayed moment identity and Jensen therefore justify comparison to an atom when the actual external mean contribution satisfies \(b\ge h/2\).

In particular,

\[
b_I=s+A/u,\qquad b_P=z+u-A/p.
\]

The actual condition \(A\le p(u+z-p/2)\) is exactly \(b_P\ge p/2\). It must be checked before replacing the \(P\)-energy by its atom lower bound. The main case division does so.

When \(u\le2p\), one also has \(b_I\ge s>p\ge u/2\). The two atom bounds therefore apply once the crossflow condition has been checked. For \(p\le u\le2p\), the earlier ternary-gap identity supplies the result. For \(u<p\), the main small-group note separates the constrained endpoint \(A=0\) from the cone \(A_*\ge0\); its variable substitution and endpoint interpretation are valid. Independently, the small-\(u\) identity in the child certificate proves the unconstrained atom minimum on all \(0\le u\le p\), so the same branch conclusion follows by a second analytic route.

For dominant \(u\), the incoming internal stability argument discards only nonnegative correlations and squares. The actual \(P\)-mean hypothesis remains present. The final inequality is

\[
S\ge B(A)-\frac{u(5u-9s)^2}{45}.
\]

The subsequent unconstrained minimization in \(A\) is legitimate even if its formal optimizer violates the original flow interval or mean hypothesis: those constraints were already used to establish the lower bound at the actual \(A\), and minimizing its right side over a larger set can only weaken that bound. The dominant certificate covers exactly the required cone \(u\ge\max(2p,2s-p)\), \(z\ge5p/12\), \(s\ge p>0\).

## Matching-boundary shift

The shift holds with the tail weights and directions fixed. At \(s=p\), the optimized split has a zero \(b\)-weight, so \(H(p)\ge0\) is a genuine matching boundary. The tail score sum is

\[
J_I=(u^2-Q_I)/2+A\ge A,
\]

because \(I\) has no outgoing arc to \(c\). Thus the coefficients retained in the shift have the stated signs.

For \(0\le u,z\le p/2\), let \(b=p+5u-4z\) and let \(c\) be the displayed quadratic coefficient bound. Concavity in \(u\) reduces positivity of \(c\) to

\[
2p^2+2pz+5z^2>0,\qquad 2p^2-2pz+5z^2>0.
\]

If \(b<0\), then \(u<p/5\), and the exact identity

\[
5c-b^2=9((p+z)^2-5u^2)>0
\]

makes \(5\delta^2+2b\delta+c\) positive by completion of the square. If \(b\ge0\), its positivity for \(\delta\ge0\) is immediate. Therefore the derivative, not merely an individual quadratic coefficient of the shift, is positive. This proves the small-incoming branch for all crossflows.

For \(p/2\le u\le4p\), \(z\le p/2\), and \(A>p(u+z-p/2)\), the shift's linear coefficient obeys \(3C>f(u)\). Its concave endpoint values are

\[
f(p/2)=2p^2+16pz+5z^2>0,
\qquad f(4p)=9p^2-12pz+5z^2>0.
\]

The second is at least \(3p^2\) before its last positive term is included. Also \(b\ge3p/2>0\). Hence the whole shift increment is strictly positive for \(s>p\). Both shift arguments use actual flows and preserve the same fixed tail at their matching endpoint.

## Complete coverage

If \(z\ge p/2\), the earlier combined compression/atom strip covers \(u\le\max(2p,2s-p)\). Above that threshold, the dominant certificate applies because \(b_P\ge z\ge p/2\). This covers all incoming masses in the large-\(z\) half-plane.

Now let \(0<z<p/2\). The established \(15/8\) single-pair variance theorem covers

\[
z\le\frac{5su}{8(s+u)}.
\]

Outside it,

\[
5su<4p(s+u),\qquad
u<\frac{4sp}{5s-4p}<4p.
\]

Every denominator is positive because \(s>p\). The remaining cases are exhaustive:

* If \(u\le p/2\), the small-incoming shift applies.
* If \(p/2<u<4p\) and \(A>p(u+z-p/2)\), the large-crossflow shift applies.
* Otherwise \(b_P\ge p/2\). If \(u\le2p\), both groups meet their atom-comparison conditions and the appropriate atom bound applies.
* If instead \(u>2p\), the reverse variance inequality implies \(z>5p/12\), since \(su/(s+u)\) is increasing in both positive variables. Combining \(u>2p\) with its preceding upper bound gives \(s<4p/3\), hence \(2s-p<5p/3<2p<u\). The dominant certificate therefore applies.

The equality boundary \(z=p/2\) belongs to the first half-plane; \(u=p/2\) belongs to the first shift branch; \(u=2p\) belongs to the atom branch; equality in the crossflow threshold belongs to the mean-comparison branch. No boundary gap remains.

The argument uses only the established \(15/8\) variance coefficient. The concurrently improved coefficient \(2\) is unnecessary for this closure.

## Consequence for 010/101

The private-repair frontier already excludes every shared-cover branch and every private branch admitting a cheapest \(ab\) or \(ac\) face. A surviving hypothetical counterexample must therefore lie in the private-\(bc\) branch with positive core weights and \(y<2h_{010}\).

In that branch, the established operation reverses \(b\to c\), resaturates, and exchanges \(b,c\). It produces a legal \(001/110\) template and changes the numerator by

\[
3yz(z-y+2h_{010})>0.
\]

The sign follows from \(y<2h_{010}\) and \(z>0\). The target family is now excluded, so this remaining branch is impossible. The reduction is applied only under its reviewed private-cover hypotheses; no general monotonicity of arc reversal is asserted.

## Final source consistency

The final [main artifact](alternating-closure.md) was read in full and its SHA-256 was independently confirmed as `4882e45eac8cbb8dbd1eb565cad81e791ed4e66104d83405b218d05761091129`. The final revision incorporates the explicit source boundary above and finalizes the review links and resource ledger; it makes no other mathematical change to the reviewed proof. The verdict remains PASS. This review and the child certificate files are frozen for the coordinated commit.
