# Small incoming group audit

## Verdict

**Pass.** An independent analyst read the unit's `ENTRY.md` in full and audited the [proof](alternating-closure-small.md), [checker](alternating-closure-small-check.py), and [coefficient record](alternating-closure-small-result.json). The stated atom-relaxation proposition follows on the entire domain \(0<u\leq p<s\), \(0\leq z\leq p/2\). This audit does not supply the additional comparison from a tournament with nontrivial groups to the atom relaxation.

## Analytic check

Completion of the square gives the displayed \(A_*\), \(B_*\), and residual \(3(u+p)(A-A_*)^2/(up)\). Thus the direct polynomial numerator in the checker is exactly \(9(u+p)(B_*-4N^3/9-3zp^2)\).

For \(A_*\geq0\), the definitions \(r=s-p\), \(v=p-u\), \(q=z-r-v\), and \(e=p-2z\) are nonnegative and reconstruct every point of the stated domain in this case. Allowing \(r=0\) additionally includes its boundary. Since \(A_*/(up)=q/(u+p)\leq z/(u+p)\leq p/[2(u+p)]<1\), the upper flow endpoint is never the constrained minimizer.

The audit independently expanded the direct numerator by powers of \(z\) after setting \(s=p+r\), \(u=p-v\), and matched each of the checker's supplied coefficients. Substituting \(z=r+v+q\), \(p=2z+e\) then gives exactly the proof's \(Q_0+eQ_1+9e^2(2r+q)^2\). All 15 coefficients of \(Q_0\), all 10 coefficients of \(Q_1\), and the three expanded coefficients of the \(e^2\) term were checked by hand against the JSON record. All 28 are positive. The bound \(H\geq196r^4>0\) is valid when \(r>0\).

For \(A_*<0\), convexity gives \(B(A)\geq B(0)\). The endpoint has the actual four-label tournament with \(P\to I\). Its optimized split has at most five positive labels, is admissible by the [split construction](two-mark-collapse-reduction.md), and has numerator \(N^3-B(0)+3zp^2\). The [five-label theorem](five-label-bound.md) therefore provides precisely the endpoint inequality used in the proof. The argument correctly accounts for the extra label introduced by splitting.

## Source and resource record

The five-variable integer polynomial implementation was inspected for addition, multiplication, subtraction, exponentiation, and removal of zero coefficients. The checker constructs its numerator from the direct definition and verifies equality with the supplied expansion before serializing its coefficients.

This was an analytic and source audit with no independent mathematical execution, numerical fixture, or search. Additional mathematical CPU usage was zero. Read operations and SHA-256 calculation were the only executable checks; the checker and result were not regenerated.

| File | SHA-256 |
| --- | --- |
| `alternating-closure-small.md` | `b26fffd10cb50bca7d355d267097115ea7e8cbd6e18712a68414bf5d8a17a7c0` |
| `alternating-closure-small-check.py` | `b86f08eea5a0c0384963bf2d832ca3b9210689a75ddd99609df982c1451133ac` |
| `alternating-closure-small-result.json` | `016cffa232755aa63dbfb9d67ff0aa59293b50babad28fc9da0ee41d6d524c92` |
| `alternating-group-hard-check.py` | `e20b1d779062f396bf53aaf0e3e42b5da48a00f2c68737fde025fe02bddb9457` |
