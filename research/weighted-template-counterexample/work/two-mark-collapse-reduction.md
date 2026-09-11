# Optimized two-label collapse

## Status

**Theorem.** The entire adjacent-missing-pair family with positive tail types restricted to \(110\) and \(111\) has density at most \(5/9\), for arbitrary support and nonnegative real weights. If the weights at \(b,c\) are both positive, the density is strictly smaller than \(5/9\).

The optimized collapse from [the marked transfer note](marked-transfer-frontier.md) reduces its larger four-type family to a quantitative tournament inequality with a designated arc. This note proves that inequality when the first endpoint is a source, which gives the stated complete \(110/111\) exclusion. It also records an equivalent quantitative one-missing-pair target and shows why ordinary matching monotonicity does not finish the general case.

The unrestricted inequality below remains unproved here. No counterexample, search, or new finite fixture campaign is reported. All calculations are analytic. An independent analyst checked the source proof, the matching comparison, the shift identity, and its negative-derivative example.

## Optimized split

Let a complete weighted tournament have a designated arc \(M\to c\), with endpoint weights \(s,z\geq0\). Write

\[
p=d_M-z,
\]

the total weight of the other outneighbors of \(M\). Its total mass is \(N\), its energy is \(S\), and its saturated numerator is \(F_T=N^3-S\).

Split \(M\) into labels \(a,b\) of weights \(x,y\), with \(x+y=s\). They inherit its tail incidence. Retain \(b\to c\), leave \(ab,ac\) missing, and saturate eligible triples. Every tail type lies in \(\{000,001,110,111\}\), so no tetrahedron repair is needed. The exact numerator is

\[
F=F_T+3xz(2p-x).
\]

Consequently,

\[
\max_{0\leq x\leq s}3xz(2p-x)
=3z\{p^2-(p-s)_+^2\},
\qquad x=\min(p,s).
\]

If \(p\geq s\), the maximum occurs at \(y=0\). Removing that zero-weight label leaves at most one missing pair, so the matching theorem excludes the entire split family in this regime. If \(p<s\), the optimum has \(x=p\), \(y=s-p\), and the remaining target is exactly

\[
\boxed{\quad
S\geq\frac49N^3+3zp^2\qquad(p<s).
\quad}
\]

The cases \(p=0\) or \(z=0\) reduce to the ordinary weighted-tournament inequality. The substantive case has \(s>p>0\) and \(z>0\).

## Source case

**Proposition.** The target holds whenever \(M\) is a source on positive support, and it is strict if \(s>p\).

Put \(t=N-s=z+p\). Source incidence leaves every tail score unchanged and gives \(d_M=t\). The ordinary theorem on the tail gives

\[
S=s^3+3st^2+S_{\rm tail}
\geq s^3+3st^2+\frac49t^3.
\]

Define

\[
f(s)=5s^3-12s^2t+15st^2.
\]

Then

\[
9\left(S-\frac49N^3-3zp^2\right)
\geq f(s)-27zp^2.
\]

Because

\[
f'(s)=15\left(s-\frac45t\right)^2+\frac{27}{5}t^2\geq0,
\]

the hypothesis \(s\geq p\) gives

\[
f(s)-27zp^2
\geq f(p)-27zp^2
=p(15z^2-9zp+8p^2)\geq0.
\]

The last quadratic is positive away from \((z,p)=(0,0)\), since its discriminant is \(81-480<0\). Strictness for \(s>p\) follows from the derivative, including the zero-tail case directly. The proof is independent of every orientation inside the tail.

**Corollary.** The entire \(110/111\) adjacent-pair family is excluded at arbitrary support.

Indeed, in this family both \(a,b\) point toward every tail label. Their collapsed label \(M\) also points toward \(c\), so it is a source and \(p\) is the entire tail mass. If \(p<s\), the preceding source proposition bounds even the optimized split strictly below \(5/9\). If \(p\geq s\), the endpoint \(y=0\) was already excluded by matching. For any original split with \(y,z>0\), its numerator is strictly smaller than that endpoint numerator, since

\[
3sz(2p-s)-3xz(2p-x)
=3zy(2p-2s+y)>0.
\]

Thus positive \(y,z\) imply strictness in both regimes. Zero core weights and empty tail groups are included by these comparisons or by deleting zero-weight labels. This closes one additional entire pair after the earlier \(000/111\) exclusion; the other two previously remaining pairs within \(\{000,001,110,111\}\), namely \(001/110\) and \(001/111\), are not universally excluded by this source argument.

## Matching comparison

Delete the arc \(M\to c\) from the collapsed tournament, retaining all other arcs and saturating eligible triples. This gives a legal template with one missing pair. Write its numerator as \(F_{\rm pair}\). Removing the repeated edge costs \(3s^2z\), and precisely the previously blocked triples \(Mck\), with \(k\) another outneighbor of \(M\), become eligible, contributing \(6szp\). Thus

\[
F_{\rm pair}=F_T+3sz(2p-s).
\]

For the optimized split with \(p<s\),

\[
\boxed{\quad
F_{\rm opt}=F_{\rm pair}+3z(s-p)^2.
\quad}
\]

The target is therefore equivalent to the quantitative matching assertion

\[
\frac59N^3-F_{\rm pair}\geq3z(s-p)^2,
\]

where \(s\) is the weight of one endpoint of the missing pair and \(p<s\) is its outgoing score after the arc is removed. The [ordinary matching theorem](matching-theorem.md) supplies a nonnegative deficit but does not supply this cubic lower bound. The optimized split strictly increases the numerator relative to this missing-pair template when \(z>0\) and \(s>p\); it is not a density-decreasing reduction.

Matching equality is impossible in that substantive regime. Equality would force the missing part \(\{M,c\}\) to have mass \(N/3=s+z\) and the score of \(M\) to be \(p=N/3\), contradicting \(p<s\). This proves strictness of the matching deficit, but strictness alone gives no uniform lower bound of the required size.

## Shift from the matching endpoint

Fix the weighted tail and all of its orientations. Let \(u\) be the incoming mass at \(M\), and let \(e_i\) be a tail label's score within the tail. Put

\[
B=\sum_{i\to M}w_i e_i\geq0.
\]

As the marked weight varies,

\[
S(s)=s^3+3us^2+3\{(z+p)^2+2B\}s+C,
\]

where \(C\) is independent of \(s\). Define

\[
H(s)=S(s)-\frac49(s+u+z+p)^3-3zp^2.
\]

The endpoint \(H(p)\geq0\) follows from matching: the optimizing split there has \(y=0\). However, increasing \(s\) need not increase \(H\). For \(\delta=s-p\), exact expansion gives

\[
H(p+\delta)=H(p)+A\delta+
\frac{p+5u-4z}{3}\delta^2+\frac59\delta^3,
\]

where

\[
A=\frac{2p^2+2p(z+u)+5z^2-4u^2-8uz}{3}+6B.
\]

For an explicit realizable example, use tail labels \(c,P,I\) of weights \(3/5,1,1\), with arcs

\[
M\to c,\quad M\to P,\quad I\to M,
\quad P\to c,\quad P\to I,\quad c\to I.
\]

The incoming label \(I\) has no outgoing tail arc, so \(p=u=1\), \(z=3/5\), and \(B=0\). The displayed shift becomes

\[
H(1+\delta)-H(1)
=-\frac35\delta+\frac65\delta^2+\frac59\delta^3.
\]

Thus \(H\) decreases immediately to the right of the matching endpoint. This is not a target counterexample: at the endpoint, direct arithmetic gives \(H(1)=21/25>0\). It shows that the sign of the endpoint deficit cannot be propagated by a general monotonicity claim.

## Arc reversal

There is also an exact conditional comparison from reversing just the designated arc. Let \(q=d_c\) before reversal, and write \(S'\) for the energy after replacing \(M\to c\) by \(c\to M\). Both objects are complete tournaments. Only the two endpoint scores change, so

\[
S'-S=3sz\{s-z+2(q-p)\}.
\]

After reversal, \(M\)'s score is \(p\). Applying the marked theorem there, with \(y=s-p>0\), gives

\[
S-\frac49N^3-3zp^2
\geq\frac59y^3+3z\{s(z-2q)-y^2\}.
\]

Nonnegativity of the right side is another sufficient screen. Its sign is not universal, so this direct use of one arc reversal does not prove the entire target. No assertion is made that all possible reversal or weight-transfer arguments fail.

## Existing finite scope and limit

The target already holds for every collapsed tournament with at most six positive labels. The optimized split adds at most one positive label and gives a legal template with at most two missing pairs, so the [seven-label adjacent-pair theorem](seven-label-adjacent.md), together with the smaller-support and matching results, applies. This is a consequence of existing continuous certificates, not new numerical evidence.

Any disproof of the target must consequently use at least seven positive labels before splitting and at least eight afterward. The source case above has arbitrary support. Outside that case and the stated sufficient screens, the unrestricted target remains open in this analysis. The quantitative missing-pair formulation identifies the additional deficit that a general proof must recover.
