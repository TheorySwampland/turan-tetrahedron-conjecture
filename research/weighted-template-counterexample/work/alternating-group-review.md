# Independent alternating-group review

## Verdict

**PASS.** The [overview](alternating-group-bound.md), [analytic derivation](alternating-group-hard.md), three retained polynomial identities, and exact mean-loss fixture support the stated conditional results. No mathematical correction is required.

The arbitrary-support theorem for \(001/110\) holds in the region

\[
0<p\le s,\qquad p\le u\le2p,\qquad z\ge p/2.
\]

The two uniform-cross module regions are valid as stated. Neither this region nor the orientation screens exclude an entire previously open type pair. The strict counterexample objective and the full \(001/110\), \(001/111\) bounds remain open.

This was an independent analytic and source/record audit. It did not rerun either aggregate diagnostic or the template receiver. A second analyst independently checked the module reductions, directly expanded the atom-strip identity, and checked the moment argument and its boundary cases. No new numerical experiment was performed.

## Strip argument

The prescribed incidence is \(c\to I\to M\to P\to c\), with internal and cross-group tail arcs otherwise unrestricted. Consequently the two endpoint scores are \(z+p\) and \(u\). If \(A\) is the weighted flow \(I\to P\), the actual tail score sums are

\[
J_I=\frac{u^2-Q_I}{2}+A,
\qquad J_P=\frac{p^2-Q_P}{2}+up-A.
\]

The displayed exact energy decomposition follows by expanding the fixed offsets \(s\) on \(I\) and \(z\) on \(P\). Jensen within these actual groups therefore has the stated direction, even when their cross arcs have mixed orientations.

For a group of mass \(h\), the atomization identity is exact. Its three remainder terms are nonnegative because

\[
h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\ge0,
\quad Q\le h^2,
\quad b\ge h/2.
\]

In the claimed region, the external mean offsets satisfy

\[
b_I=s+A/u\ge s\ge p\ge u/2,
\qquad b_P=z+(up-A)/p\ge z\ge p/2.
\]

Replacing each group expression by its atom value consequently lowers the bound. This is an inequality between expressions at the same weighted flow; it does not posit a tournament realizing that flow between two single atoms.

The completed-square minimization of the atom expression uses an unconstrained real flow and therefore gives a valid further lower bound. Its denominator \(u+p\), as well as the group denominators \(u,p\), is positive throughout the strip.

For the final polynomial, let \(r=s-p\), \(v=u-p\), and \(L=r+v+z\). The cyclic tournament \(r\to z\to v\to r\) has saturated numerator

\[
F_C=3(r^2z+rv^2+vz^2)+6rvz.
\]

Thus the polynomial used in the proof is exactly

\[
P_3=5L^3-9F_C\ge0
\]

by the established ordinary three-cycle bound. There is no dependence on the new strip theorem in this step. The independently checked quartic identity then has nonnegative summands because \(p>0\), \(r,z\ge0\), and \(0\le v\le p\).

The endpoints \(s=p\), \(u=p\), \(u=2p\), and \(z=p/2\) preserve all required signs. No strict inequality is silently assumed there. Zero-weight labels within either positive group can be deleted, and arbitrary finite support remains allowed.

## Module and orientation comparison

Under uniform \(P\to I\), the union \(P\cup\{c\}\) is a module receiving all arcs from \(M\) and sending all arcs to \(I\). Its external outgoing mass is \(u\), and its internal energy includes the correct offset \(z\) for every \(P\)-label. The module residual in the note is exact. Combining it with the coefficientwise estimate

\[
0\le F_P\le\frac32p(p^2-Q_P)
\]

gives nonnegative coefficients when \(u\ge p\).

Under uniform \(I\to P\), the union \(\{M\}\cup P\) is a module receiving all arcs from \(I\) and sending all arcs to \(c\). Its external outgoing mass is \(z\). The residual is again exact. For \(0<p<s\), the threshold \(z\ge s^2/(2s-p)\) has a positive denominator and implies \(z>p/2\), proving both required nonnegative terms.

The coefficientwise bound on \(F_P\) is valid: its comparison polynomial contains both repeated-label monomials for every pair and coefficient nine on every distinct triple; the actual tournament numerator contains one repeated orientation and coefficient six precisely on cyclic triples. The difference has nonnegative coefficients.

The changes obtained by reversing all \(c\)-tail arcs, or only the \(c\)-\(I\) arcs, independently agree with direct score changes. Their destinations are the stated already excluded type families. The split gain is unchanged because the \(M\)-tail incidence is unchanged. The positive and negative sign examples in the note are consistent; only the nonnegative-change regions are excluded by these comparisons.

## Exact identities and fixture

The [identity checker](alternating-group-hard-check.py) uses integer polynomial arithmetic throughout. Its completed-square identity is the displayed energy identity multiplied by \(up(u+p)/3\); its strip expression is exactly \(9(u+p)\) times the target gap; its moment comparison is the displayed identity multiplied by \(4h\). The recorded three zero residuals therefore verify precisely the identities used in the proof, rather than a different normalization. The [result](alternating-group-hard-result.json) pins the audited source.

The [fixture source](alternating-group-obstruction.py) constructs an actual complete six-label tournament with weights \((2,1,450,450,100,1)\). The declared arcs give the full scores \((2,1000,453,103,453,1)\). Direct arithmetic confirms the recorded total energy, target, group-Jensen value, and lost within-group variance.

The group \((450,450,100)\) really attains the sharp third-moment minimum at mass \(1000\) and second moment \(415000\): the moment formula has \(k=2\) and radical parameter \(350\), giving exactly those two equal larger atoms and one smaller atom. Thus the example defeats the sharp-moment group-mean method, not merely a weaker moment supporting line.

The loss \(S-B_J=90,956,250\) is three times the exact within-group score variance omitted by Jensen. The stronger expanded bound \(461,073,287\) is consistent with the imported internal-energy estimate and the fixed crossflow. It exceeds the target by \(101,467,300/9\). The comparison therefore does not show failure of the combined bound or of the present [two-endpoint cut method](two-endpoint-bound.md).

The source reconstructs the optimized split with weights \((1,1,1,450,450,100,1)\), missing only \(ab,ac\). It uses the correct repeated edges and saturates exactly the triples without an outgoing fan. The [record](alternating-group-obstruction.json) reports valid receivers on all 126 collapsed and 210 split four-label multisets. Its split numerator \(472,881,030\), rational density, and strict margin \(-804,311,050\) agree with the conversion identity. Both objects were already inside the established finite-support exclusion; this is calibration of a method, not new finite-search evidence.

The paired second moment is \(415010\), exceeding \(1004^2/3\) by \(237014/3\), so the separate small-part-moment theorem does not apply to this fixture. This does not make that sufficient theorem a necessary condition.

## Resource and provenance

The two aggregate records report 4,847 and 8,796 tested summaries, of which 4,520 and 7,646 pass the separate exact two-group flow criterion. Their finite successes are not described as a universal theorem or as enumeration of actual templates. The overview's recorded process-CPU total reconciles:

\[
1.111556+2.612736+0.015024+0.000551+0.009772
=3.749639.
\]

The primary RSS figures are at most 25,509,888 bytes, and the source distinguishes child helper CPU measurements from parent RSS measurements. The failed default-cache invocation stopped before Python and is identified separately. This audit added no proof, diagnostic, or receiver execution; only source reading and file-hash inspection were performed.

The following hashes pin the reviewed primary artifacts.

| Artifact | SHA256 |
| --- | --- |
| `alternating-group-bound.md` | `331979158f6b02d3f0e96267a4449de1588596fc49d6a39c628cd7d0afe4d67f` |
| `alternating-group-hard.md` | `f98e7b2d4fad87f39c67e6430910ac30d61a22ed7acde59d742130e9e197ceb5` |
| `alternating-group-hard-check.py` | `e20b1d779062f396bf53aaf0e3e42b5da48a00f2c68737fde025fe02bddb9457` |
| `alternating-group-hard-result.json` | `08e85d6b4838dc135eb9c194eb6eb330e5aae2389397ced9bd01fdbeaa67b0e3` |
| `alternating-group-obstruction.py` | `ffaee8ae2e06219ac9aa7756c2b372cda4ef1ac07c52a4d89895657dda76510a` |
| `alternating-group-obstruction.json` | `0164e4f693afa39aa3dd918408301ff5b6bc7a893780168daa1084825385ee9a` |
