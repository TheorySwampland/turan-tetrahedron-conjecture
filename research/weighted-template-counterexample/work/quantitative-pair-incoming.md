# Incoming variance for a missing pair

## Theorem

Let a legal weighted template have exactly one missing pair \(\{M,c\}\), with positive endpoint weights \(s,z\) and total mass \(N>0\). Let \(p<s\) be the outgoing score of \(M\), and let

\[
u=N-s-z-p
\]

be the mass of the tail labels pointing toward \(M\). Group \(M,c\) into one part and leave every other label in a singleton part. Write \(Q_{\rm part}\) for the squared moment of these part masses.

If at most one positive part has mass greater than \(N/3\), then the ordered numerator satisfies

\[
\boxed{
\frac59N^3-F
\ge\frac{3su}{s+u}(s-p)^2
+\frac{3}{4N}\left(Q_{\rm part}-\frac{N^2}{3}\right)^2.
}
\]

In particular, the additional condition

\[
z\le\frac{su}{s+u}
\]

proves the strict quantitative target

\[
\frac59N^3-F>3z(s-p)^2.
\]

The weights may be arbitrary nonnegative real numbers outside the stated positive endpoints, and the support is unrestricted. This adds a sufficient region with \(Q_{\rm part}>N^2/3\) to the separately proved [small-part-moment theorem](quantitative-pair.md). It does not cover two heavy parts or every one-heavy-part template.

## Proof

Normalize \(N=1\), and let \(q,r\) be the squared and cubed part moments. Saturation is legal for a single missing pair and dominates any original distinct-edge subset. The [matching identity](matching-theorem.md) gives

\[
F_{\rm sat}=1-r-3E,
\qquad E=\sum_iw_id_i^2,
\qquad\mu=\sum_iw_id_i=\frac{1-q}{2}.
\]

For \(V=\sum_iw_i(d_i-\mu)^2=E-\mu^2\), the exact deficit decomposition is

\[
\frac59-F_{\rm sat}
=\left(r-q+\frac29\right)
+\frac34\left(q-\frac13\right)^2+3V.
\]

The capped-mass lemma from the matching proof gives \(r-q+2/9\ge0\) whenever at most one part exceeds \(1/3\).

If \(u>0\), let \(m_I\) be the weighted mean full outgoing score of the incoming group. Every label in that group points toward \(M\), hence \(m_I\ge s>p\). Jensen inside the group and the two-group square identity give

\[
\begin{aligned}
V&\ge s(p-\mu)^2+u(m_I-\mu)^2\\
&=\frac{su}{s+u}(m_I-p)^2
+(s+u)\left(\frac{sp+um_I}{s+u}-\mu\right)^2\\
&\ge\frac{su}{s+u}(s-p)^2.
\end{aligned}
\]

If \(u=0\), the same lower bound is zero and follows directly. Substitution into the deficit decomposition proves the normalized boxed inequality, and homogeneity restores its stated form.

If \(z\le su/(s+u)\), the desired nonstrict comparison follows immediately. It is strict when \(q\ne1/3\), because the moment square is then positive. At \(q=1/3\), strictness follows from the small-part-moment theorem under the same positive-endpoint and \(p<s\) hypotheses. Thus the entire stated sufficient region is strict. For positive \(z\), the additional mass condition automatically excludes \(u=0\).

## Designated-arc consequence

For a complete tournament with designated arc \(M\to c\), put \(s=w_M,z=w_c,p=d_M-z\), and \(Q_T=\sum_iw_i^2\). Delete only that arc. The missing-pair part masses are \(s+z\) and the other individual weights, so

\[
Q_{\rm part}=Q_T+2sz.
\]

The [optimized inverse-split identity](two-mark-collapse-reduction.md) shows that the preceding conditions imply

\[
S_T>\frac49N^3+3zp^2.
\]

Consequently a designated-arc counterexample must have \(Q_T+2sz>N^2/3\), and must either have two parts heavier than \(N/3\) or satisfy \(z>su/(s+u)\). These are necessary conditions only; their remaining intersection is not asserted empty or realizable.

## Review and scope

An independent analyst checked the deficit decomposition, capped-mass hypothesis, incoming-score bound, two-group variance identity, zero incoming mass, homogeneity, and strictness. No numerical execution or search was needed. The new conclusion is a composition of exact identities and established arbitrary-support theorems, rather than an inference from retained finite examples.

The part restriction is essential to this proof: the capped-mass term can be negative when two parts are heavier than \(N/3\). No global matching variance inequality with that term discarded is claimed. The condition counts the paired mass \(s+z\), rather than treating its two endpoints as separate parts.
