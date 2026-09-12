# Lower flow face analytic review

**Verdict: PASS for the stated scalar theorem.** The complete final [proof note](triple-endpoint-lower.md), [exact checker source](triple-endpoint-lower-check.py), and [recorded result](triple-endpoint-lower-check-result.json) were read in full. The proof establishes the strict inequality for every real mass tuple satisfying its hypotheses. The reduction from an actual template to the displayed face energy and face condition remains a separate parent-owned argument.

## Scope and contribution

The reviewer read the unit's root [entry document](../ENTRY.md) in full before the analytic task. The reviewer independently developed the branch below the seam, including the derivative endpoint argument and the final square bound, and supplied it to the note author. Accordingly, that branch is a proof contribution, rather than a wholly independent review of someone else's derivation. The note author separately checked this contribution.

The boundary polynomial and the extension above the boundary were derived by the note author. The reviewer independently expanded their coefficients, checked their sign estimates and case split, and then read the complete assembled document. No mathematical process was executed by the reviewer. The review used analytic derivation, source and result inspection, document writing, and metadata checks.

## Domain and normalization

The original hypotheses are \(p,z>0\), \(s\ge p\), \(u\ge p/2\), and \(s\ge u+zp/(p+z)\). Every term in the target difference has degree three, so division by \(p^3\) is valid. After normalization, \(g=1+z>1\), \(h=z/g\), \(s\ge1\), \(u\ge1/2\), and \(s\ge u+h\). No support restriction enters the proof.

The identity

\[
G=T+3z(2u-g-1/g)
\]

has the stated sign and normalization. The cyclic rotation used to make \(u\) a minimum preserves \(T\). Its displayed expansion in \(A=s-u\) and \(B=g-u\), followed by the derivative square completion for the cubic numerator, proves \(T\ge0\), with equality only when its three masses are equal. At \(u=(g+1/g)/2\), the inequality \(u<g\) supplies strictness. This justifies disposing of the entire upper range before the remaining split.

## Branch below the seam

For \(1/2\le u\le1/g\), the polynomial \(D=3G_s\) is concave in \(u\). Both endpoint identities in the note are correct. At \(u=1/g\), the split at \(g=3/2\) is sufficient: below it, \(D\) increases in \(s\ge1\) from a positive endpoint value; above it, \(g^4>5\) makes the displayed square completion positive. Hence \(G\) increases in \(s\), and \(s=1\) is feasible throughout this branch.

The seam value and derivative are

\[
G_0=\frac{z^4(5g^2+8g+5)}{9g^3},\qquad
G_u(1,1/g,g)=\frac{z^2(5+2g-4g^2)}{3g^2}.
\]

The bound \(G_{uu}\ge7/3\) holds on the entire segment between \(u\) and \(1/g\), so the Taylor lower bound is valid even when the seam derivative changes sign. Its completed square leaves the positive remainder

\[
\frac{z^4[14g(5g^2+8g+5)-27]}{126g^4}.
\]

This proves strictness, including \(s=1\), \(u=1/2\), and the seam endpoint when these are feasible.

## Independent boundary audit

On the complementary interval, \(u\ge1/g\) makes \(s_0=u+h\ge1\). The coordinate

\[
t=\frac{2g(u-1/g)}{g^2-1}
\]

has a positive denominator and ranges over \([0,1]\). Starting from the stated boundary cubic in \(w=u-1/g\), the reviewer independently expanded all coefficients of \(P(z,t)\). The coefficients of \(1,t,t^2,t^3\) at each power of \(z\) agree with the note.

The estimates using \(t^2\le t\) are valid. In particular, the coefficient of \(z^4\) is at least \(10\), while all other coefficient polynomials are nonnegative. Thus

\[
G_b\ge\frac{5z^6}{36g^3}>0.
\]

This argument does not presume positivity of the boundary cubic's quadratic coefficient.

## Independent extension audit

For \(r=s-s_0\ge0\), the exact cubic Taylor expansion and both displayed derivative formulas are correct. If \(B_0<0\), then \(u<2g/5\), and the remainder in the derivative square completion obeys

\[
\frac95g^2-9u^2>\frac{9}{25}g^2>0.
\]

Thus this case reduces to the positive boundary value. If \(B_0,D_0\ge0\), the Taylor expansion is immediately positive.

For the remaining case, the reviewer independently expanded \(g^2D_0\) using \(gu=1+zt+z^2t/2\). Its coefficient table agrees with the note. The \(z^2\) coefficient has discriminant \(-51\); the \(z^3\) coefficient is \(11(t-1)^2+1\). The final coefficient is

\[
\frac{(11t-10)(t-2)}4\ge-\frac14
\]

on \([0,1]\), and it is negative only for \(t>10/11\). Therefore \(D_0<0\) forces the claimed bounds

\[
\frac{D_0}{3}\ge-\frac{z^4}{12g^2},\qquad
B_0\ge\frac{z^2}{6g}.
\]

The resulting quadratic loss is exactly \(z^6/(96g^3)\). Subtracting it from the boundary lower bound gives

\[
\frac{5z^6}{36g^3}-\frac{z^6}{96g^3}
=\frac{37z^6}{288g^3}>0.
\]

The three extension cases exhaust all signs of \(B_0,D_0\). Together with the earlier intervals, they cover every tuple in the normalized statement. All denominators used in this argument are positive under the stated hypotheses.

## Exact record and limitation

The parent-owned checker records one successful invocation checking 12 rational polynomial identities, with 0.026856 process CPU seconds and 22,069,248 bytes peak resident memory. Its source clears denominators using the degree-four expression \(9(p+z)G\); the seam and boundary substitutions scale all masses consistently. The derivative, Taylor, endpoint, seam, boundary cubic, and boundary polynomial identities correspond to the formulas in the proof. The sign estimates and case coverage are established analytically, rather than inferred from those identity checks.

Metadata hashes were checked against the recorded result:

* Checker SHA-256: `1073e2cedbf15fc38338b40f80376bfe147334cfd941de1f5356dff52193cbc6`.
* Read-only polynomial helper SHA-256: `19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797`.

The six earlier CPU values retained in the result concern other parent-owned calculations. They do not describe repeated executions of this lower-face checker. The reviewer performed zero independent mathematical executions and no fixture or support enumeration. One attempted read used the nonexistent shortened filename `triple-endpoint-lower-result.json`; reading the actual checker output path corrected that file-read error without a mathematical run.

This review certifies the lower-face scalar theorem and its stated strictness. It does not independently certify the parent template reduction, exclude the full three-type family by itself, or resolve the unrestricted counterexample objective.
