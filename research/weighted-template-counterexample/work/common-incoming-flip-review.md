# Independent common-incoming flip review

## Conclusion

PASS. The [common-incoming flip theorem](common-incoming-flip.md) proves the stated arbitrary-support designated-arc regions, using the now established [three-type endpoint theorem](triple-endpoint.md). Both actual transformations, the exact variance threshold, their interval union, and the rational condition \(p\le12s/25\) were independently derived and checked analytically. The complete source was reviewed before execution, and the frozen result was inspected afterward without a mathematical replay.

The theorem supplies sufficient conditions. The constant \(12/25\), the simpler large-\(z\) region, and the overlap polynomial are not asserted to describe the optimal remaining region. The unrestricted designated-arc target and the counterexample objective remain open.

## Actual transformation

The original optimizing inverse split has core weights \((p,s-p,z)\). Reversing every \(D\to M\) arc changes only type \(000\) to type \(110\); reversing every \(D\to c\) arc changes it only to type \(001\). Both resulting templates have positive tail types contained in \(\{001,110,111\}\). Eligible saturation is legal because the obstructing type \(101\) is absent. All actual tail weights and tail arcs are retained, and a legal distinct-edge subset is bounded by its saturation.

For the first transformation, the marked score increases by \(v\), and each \(D\)-score decreases by \(s\). This gives exactly

\[
\Delta S=3s\{v(2p+v-s)-2J_D\}.
\]

Keeping the original \(a\)-weight \(p\) increases the inverse correction by \(6pzv\). Hence the numerator gain is

\[
3\{v[s^2-2p(s-z)]-sQ_D+2sA_D\}.
\]

The fixed core weights are necessary: after the flip, \(p+v\) may exceed \(s\), so using a newly optimized bonus \(3z(p+v)^2\) would be unjustified. The proof and source correctly retain the original split in this case.

For the second transformation, the marked outgoing mass \(p\) stays fixed. The score of \(c\) increases by \(v\), and every \(D\)-score decreases by \(z\). Its inverse correction is unchanged. The resulting gain is exactly

\[
3z\{v[2s+z-2(q+r_P)]-Q_D+2A_D\}.
\]

Both formulas use \(e_i\) excluding both endpoints and \(J_D=(v^2-Q_D)/2+A_D\). Their simpler mass conditions follow from \(Q_D\le v^2\) and \(A_D\ge0\), with the correct inequality directions. A nonnegative gain suffices because the reference theorem bounds the complete target family at these unchanged weights. When \(v=0\), the original is already in that family, even if the first mass threshold is negative.

The transformation argument was initially conditional on that family result. Its final statement and applicability were read before the sole execution, and its frozen hash is retained. Its proof covers arbitrary core splits, including the boundary regime reached after the first flip; the present argument does not extend its optimized-split formula outside its domain.

## Variance union

For \(2\le b\le\beta_*\), the existing incoming-score theorem makes

\[
b\frac{sv}{s+v}(s-p+z)^2\ge3z(s-p)^2
\]

a strict sufficient target condition. With \(d=(s-p)/s\), \(r=z/s\), and \(t=v/s\), its denominator after solving for \(t\) is strictly positive:

\[
b(d+r)^2-3rd^2\ge rd(4b-3d)>0.
\]

Thus the stated threshold \(L_b\) has no hidden reversal of an inequality. The first flip covers \(t\le f\), and variance covers \(t\ge L_b\). Their two mass-only intervals cover every nonnegative \(t\) exactly when \(f\ge L_b\), giving equation (6). This equivalence concerns the chosen sufficient intervals only. The actual gain, second flip, and stronger incoming bounds can succeed outside it.

The AM–GM simplification gives equation (7), with positive denominator throughout \(0<d<1\). At the common interval endpoint, the variance condition supplies strictness. At zero common-incoming mass, only the complete reference theorem is needed. The primary statement correctly allows a zero flip gain and claims the density bound without requiring an independent equality classification.

## Rational uniform region

For \(b=2\), the cubic overlap polynomial has the displayed coefficients. The discriminant of its quadratic part is exactly

\[
-d^3K(d),\qquad K(d)=-d^3-8d^2+20d-8.
\]

On \([1/2,1]\), \(C'(d)=9d^2-14d+6>0\), and \(C(1/2)=5/8\). Also \(K'(d)=20-16d-3d^2\ge1\). The rational value \(K(13/25)=1503/15625\) is positive. Therefore the quadratic has positive leading coefficient and negative discriminant on the entire required interval, not just at the rational endpoint. The nonnegative cubic term preserves positivity for \(r\ge0\). This proves the sufficient region \(p\le12s/25\).

When \(r\ge1/2\), the simpler comparison \(f\ge d>3d/(8-3d)\) proves the large-\(z\) region. Neither argument discretizes weights, restricts support, or assumes realizability of optimized scalar summaries. The boundary cases excluded from \(s>p>0,z>0\) are explicitly delegated to the established inverse-split reduction.

## Source and retained data

The first source draft requested a seventh variable from the frozen six-variable polynomial helper. Independent preflight and the root researcher both found this before execution. The producer was corrected by rebinding separate six-variable lists for separate identities. The helper remained unchanged; this was a pre-run source correction, not a failed mathematical invocation.

The corrected source's eight identities match the analytic gain and overlap calculations. Its constructor generates a complete tournament, applies each literal arc reversal, and uses the same original \(p\) in all three inverse splits. Rational input weights are scaled before reception, and the numerator is divided by the cube of that scale. The exporter retains exactly the arc-specified repeated edges and the eligible distinct triples, then calls the full repeated-label receiver. The three direct numerator formulas agree with the respective complete-tournament energies.

The ten retained fixtures match the prescribed source list. They give three receiver objects each. There is one group of three six-label objects, eight groups of three seven-label objects, and one group of three ten-label objects. Thus the manually predicted count is

\[
3\cdot126+8\cdot3\cdot210+3\cdot715=7563
\]

four-label multisets across thirty objects. The record reports exactly these counts; every receiver is valid and every strict counterexample flag is false. These are object counts, without asserting that identical zero-change references are distinct templates.

The named sign assertions were checked before execution and agree with the retained results:

* The first large-\(c\) flip gains \(18\).
* The positive-flow example gains \(144\) despite first mass threshold \(-7/5\).
* The second-flip example has gains \(-9/4\) and \(147/100\), and fails the simple variance screen.
* The example failing both flips has gains \(-9/4\) and \(-153/100\), and also fails that variance screen.
* At the AM–GM overlap boundary, the first gain is zero and the exact variance surplus is \(3/98>0\).
* The crossed-split fixture retains the old core weights when the new outgoing mass is at least \(s\).

All examples remain below \(5/9\). In particular the example failing these three selected screens is not claimed to survive every earlier bound. The finite fixtures check construction and formulas; the analytic proof establishes the continuous conclusion.

## Provenance and resource

The source, result, and all seven retained dependency hashes match the actual files. The dependencies are the frozen polynomial helper, incoming-profile helper, literal receiver, incoming-profile theorem, optimal single-pair theorem, inverse-split theorem, and full three-type theorem.

| Artifact | SHA-256 |
| --- | --- |
| [Primary note](common-incoming-flip.md) | `d0e077be8044354ad732f1ec7e1e2f3b1d7346109ab6e286995d781afee0a363` |
| [Producer](common-incoming-flip.py) | `d926f23f48486fd5b83c047f39f5f66287b2793645a7fda5cbf28efebe039dfa` |
| [Result](common-incoming-flip-result.json) | `6807d293eee67a4c09883af8aba76009ebf57e336b6005861904c6db4c594f59` |
| [Three-type dependency](triple-endpoint.md) | `80116cf229222a5933d1000ccf8c7f427377d25b17815388ea4c5590a591c9a6` |

The first and only producer invocation passed with process CPU 0.044352 seconds through its pre-export snapshot and peak RSS 27,230,208 bytes. It installed a hard five-second CPU limit before local helper imports and checked measured CPU and RSS before marking PASS. The allocation was one worker and 200 MB. Final serialization and teardown lie outside the CPU snapshot. No failed invocation, retry, search, solver call, or package installation occurred.

This review used analytic derivation, full source and proof reads, stored-record inspection, and file-hash bookkeeping. It performed no mathematical execution and did not independently replay the thirty receivers. No earlier source or result was modified, and this reviewer made no commit.
