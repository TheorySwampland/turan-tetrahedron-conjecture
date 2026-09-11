# Dominating arc: independent proof review

## Verdict and scope

The three-type domination family satisfies the required bound at arbitrary support. More precisely, in the notation of [the collapse reduction](two-mark-collapse-reduction.md), assume the designated arc is \(M\to c\), no tail label satisfies \(c\to i\to M\), and

\[
s=w_M>p=d_M-z>0,\qquad z=w_c>0.
\]

Then the optimized deficit is strictly positive:

\[
H=S-\frac49N^3-3zp^2>0.
\]

The argument below independently checks both cases of the proof in [dominating-arc.md](dominating-arc.md). It uses the existing matching theorem and the moment calculation from [marked-variance.md](marked-variance.md). This review is analytic only: no numerical search, SAT search, or new native computation was used.

## Notation and exact comparison

Let \(I,P,Q\) be the tail classes \(000,110,111\), with respective masses \(u,r,q\). Thus \(p=r+q\), \(N=s+z+p+u\), every member of \(I\) sends to both marks, and every member of \(Q\) receives from both marks. Put \(\delta=s-p>0\).

Delete \(M\to c\) and saturate the eligible triples. This is a legal template with the single missing pair \(C=\{M,c\}\), and its numerator and deficit satisfy

\[
F_{\rm pair}=N^3-S+3sz(2p-s),\qquad
D_{\rm pair}=\frac59N^3-F_{\rm pair},\qquad
H=D_{\rm pair}-3z\delta^2.
\]

In particular, when varying \(s\) with the tail fixed, the matching theorem gives \(H(p)\ge0\).

## Incoming mass at most the marked mass

For \(i\in I\), let \(e_i\) be its outgoing score in the fixed tail containing \(c\), and set \(B=\sum_{i\in I}w_i e_i\). Domination gives \(B\ge uz\). The exact shift identity from [two-mark-collapse-reduction.md](two-mark-collapse-reduction.md) therefore yields

\[
H(p+\delta)-H(p)\ge\frac\delta3G(u),
\]

where

\[
G(u)=2p^2+2pz+5z^2+(p-4z)\delta+\frac53\delta^2
+u(2p+10z+5\delta)-4u^2.
\]

This polynomial is concave in \(u\). On \(0\le u\le s=p+\delta\), its endpoint values are

\[
G(0)=2p^2+2pz+p\delta+
5\left(z-\frac25\delta\right)^2+\frac{13}{15}\delta^2>0,
\]

\[
G(s)=12pz+5z^2+6z\delta+\frac83\delta^2>0.
\]

Thus \(H(s)>H(p)\ge0\) throughout this case. The calculation only requires the displayed domination inequality for \(B\); it places no restriction on arcs within or between the tail classes.

## Incoming mass at least the marked mass

Work in the template with \(M\to c\) deleted. Its parts are \(C\), of mass \(t=s+z\), and all tail singletons. Let \(a_j\) denote the part masses and define the variance over individual labels by

\[
V=\sum_iw_i(d_i-\mu)^2,\qquad
\mu=\frac{N^2-\sum_j a_j^2}{2N}.
\]

The two scores within \(C\) may differ. The needed estimate is

\[
D_{\rm pair}\ge\frac{15}{8}V.
\]

This is a restricted part version of the marked variance argument, justified here as follows. Normalize \(N=1\), put \(Q_2=\sum_j a_j^2\), \(Q_3=\sum_j a_j^3\), \(C_0=Q_3-Q_2+2/9\), and \(\Delta=Q_2-1/3\). The exact identity is

\[
D_{\rm pair}=C_0+3V+\frac34\Delta^2.
\]

If at most one part has mass greater than \(1/3\), the existing capped-mass moment lemma gives \(C_0\ge0\). If two parts are heavy, write their masses as \(a=1/3+x\), \(b=1/3+y\), with \(h=x+y>0\) and remaining mass \(c_0=1/3-h\). The moment calculation gives

\[
C_0\ge-3xyh\ge-\frac14h^2,
\qquad \Delta\le2h^2,
\qquad \mu-c_0\ge h-h^2\ge\frac23h.
\]

The orientation condition needed for the variance step holds in this family. Indeed, \(u\ge s>p\) implies \(N>3p\); consequently every heavy tail singleton belongs to \(I\). Two heavy parts therefore have a uniform cross orientation: either they are two singletons in \(I\), or they are \(C\) and a singleton in \(I\) that sends to both members of \(C\). Choose \(b\) to be the losing heavy part. Every individual label in that part has outgoing score at most \(c_0\). Conditional Jensen, applied to the whole losing part and its complement, gives

\[
V\ge\frac{b}{1-b}(\mu-\bar d_b)^2
\ge\frac{b}{1-b}(\mu-c_0)^2
>\frac29h^2.
\]

Hence \(C_0+9V/8>0\), which proves the required variance estimate. Homogeneity restores general \(N\). This proof does not assert the estimate for arbitrary matching templates: the uniform orientation between heavy parts is essential to this application.

Finally, the scores in \(C\) are \(p,q\le p\), whereas every score in \(I\) is at least \(t\). Jensen on these two groups gives

\[
V\ge\frac{tu}{t+u}(t-p)^2
\ge\frac{ts}{t+s}(\delta+z)^2
\ge\frac{4st}{s+t}\delta z
>2z\delta^2.
\]

The last strict inequality uses \(t>s>\delta>0\), so \(2st/(s+t)>s>\delta\). Therefore

\[
H=D_{\rm pair}-3z\delta^2
>\frac34z\delta^2>0.
\]

## Consequence for the original template

The two cases cover every \(u\ge0\) in the substantive regime. The original split into \(a,b\) has numerator at most the optimized collapsed numerator, so it also lies strictly below \(5N^3/9\) there. For \(p\ge s\), the established optimization places the maximum at the one-missing-pair endpoint; \(p=0\) or \(z=0\) is covered by the ordinary tournament bound. Thus the entire \(000/110/111\) family is excluded, including nonnegative-weight boundary cases. The full-family conclusion does not extend to the fourth type \(001\).

## Near-domination corollary and coefficient check

The final producer note's quantitative extension also passes the analytic audit. Retain \(s>p>0\), \(z>0\), let \(u\) now denote the full incoming mass at \(M\), and let \(v\) be the mass satisfying \(c\to i\to M\). Then \(B\ge z(u-v)\). The same exact shift gives

\[
H(s)-H(p)\ge\frac{\delta}{3}\{G(u)-18zv\}.
\]

The matching endpoint \(H(p)\ge0\) remains valid without domination. For \(u\le s\), the condition \(18zv\le G(u)\) therefore suffices for the target, with strictness when the condition is strict. Concavity also validates the stronger sufficient condition \(18zv\le\min\{G(0),G(s)\}\). This is a sufficient screen for some positive cyclic incoming mass, rather than an exclusion of the full four-type family.

Source inspection of [dominating-arc-check.py](dominating-arc-check.py), its imported polynomial operations, and the [retained result](dominating-arc-result.json) confirms the stated check coverage: six identities compare every exact rational coefficient in six independent variables; the fixed four-label example checks its endpoint gap and three distinct positive increments. The identities cover both shift formulas, both endpoint simplifications, and the two elementary variance comparisons. The result reports all checks passed, source SHA-256 b1415388c13a271187173b89f33b03de891a1a2dde9ceffc353dcf0d251adeeb, 0.022365 process CPU seconds before export, and 21,987,328 bytes peak RSS. This audit inspected the source and report without rerunning the checker; the arbitrary-support conclusion rests on the analytic argument above.
