# Conditioning a missing pair on both endpoints

## Result

This note gives a new sufficient region for the adjacent-pair family \(001/111\), with arbitrary internal tournaments and arbitrary directions between its two tail groups. It also gives an actual arbitrary-support family on which the joint variance formula cannot pay the full target, even if supplied with the exact variance.

The stronger statements below use coefficient \(2\) in the separately proved and independently verified [single-pair joint theorem](pair-variance-coefficient.md). The formulas are established here for any available joint coefficient \(\beta>0\); the earlier coefficient \(15/8\) from [the preceding theorem](pair-variance-extension.md) supplies the corresponding weaker region.

For \(001/111\), remove the designated arc \(M\to c\). The missing endpoints have weights \(s,z>0\). The tail consists of groups \(I,P\), of masses \(u,p\), with

\[
c\to I\to M,\qquad M,c\to P.
\]

Put \(N=s+z+u+p\), \(a=s+z\), and \(d=s-p>0\). The endpoint scores in this one-missing-pair template are exactly \(p,p+u\), regardless of all directions inside or between the tail groups. Define

\[
V_3=\frac{sz}{a}u^2+
\frac{au}{a+u}\left(d-\frac{zu}{a}\right)_+^2.
\]

**Theorem.** Every such template has score variance \(V\ge V_3\). With joint coefficient \(2\), the sufficient condition

\[
\boxed{V_3\ge\frac32z(s-p)^2}
\]

proves the strict quantitative target

\[
\frac59N^3-F_{\rm pair}>3z(s-p)^2.
\]

In particular, the simple mass region

\[
\boxed{u\ge2(s-p),\qquad z\le\frac53s}
\]

is excluded for all cross orientations. The corresponding region using only coefficient \(15/8\) is \(u\ge2(s-p),\ z\le3s/2\). Neither statement excludes the entire \(001/111\) family. The [optimized split identity](two-mark-collapse-reduction.md) transfers each target inequality to the original adjacent-missing-pair templates.

## Endpoint and incoming group

Let \(\mu\) be the global mean score and \(m_I\) the mean score in the incoming group. Every label in \(I\) points toward \(M\), so \(m_I\ge s\) whenever \(u>0\). The two endpoints have combined mean and internal variance

\[
m=\frac{sp+z(p+u)}a=p+\frac{zu}{a},
\qquad W_0=\frac{sz}{a}u^2.
\]

Jensen inside \(I\), followed by weighted square completion, gives

\[
\begin{aligned}
V&\ge s(p-\mu)^2+z(p+u-\mu)^2+u(m_I-\mu)^2\\
&=W_0+a(m-\mu)^2+u(m_I-\mu)^2\\
&\ge W_0+\frac{au}{a+u}(m_I-m)^2\\
&\ge W_0+\frac{au}{a+u}(s-m)_+^2=V_3.
\end{aligned}
\]

For \(u=0\), the expression reduces directly to zero. There is no assumption about the scores or orientations inside \(P\), whose contribution to variance was dropped. The two square completions avoid adding overlapping variance lower bounds as if they were independent contributions.

In fact \(V_3\) is the exact minimum variance for the endpoint scores \(p,p+u\) and an incoming-group mean at least \(s\), with the common center and the \(P\)-group scores otherwise unconstrained. It therefore dominates both separate mean-free estimates

\[
\frac{sz}{a}u^2,
\qquad
\frac{su}{s+u}(s-p)^2.
\]

The joint theorem supplies \(5N^3/9-F\ge\text{moment term}+\beta V\). Thus \(\beta V_3\ge3zd^2\) pays the target. It is strict when the actual part second moment differs from \(N^2/3\); at equality of those moments, the [small-part-moment theorem](quantitative-pair.md) gives strictness under \(s,z>0\), \(p<s\).

For the simple region with \(\beta=2\),

\[
2V\ge\frac{2sz}{s+z}u^2
\ge\frac{8sz}{s+z}d^2\ge3zd^2,
\]

using \(u\ge2d\) and \(s+z\le8s/3\). More generally the same argument works when \(u\ge2d\) and \(z\le(4\beta/3-1)s\). This proves the stated \(15/8\) fallback as well.

## Four-group mean conditioning

A related bound uses both endpoints in a general one-missing-pair orientation. Partition the tail by

\[
\alpha_i=\mathbf1_{i\to M},\qquad
\gamma_i=\mathbf1_{i\to c},
\]

and let \(h_{00},h_{01},h_{10},h_{11}\) be the four masses. Write

\[
a=s+z>0,\quad t=\sum h_{\alpha\gamma}>0,\quad N=a+t,
\]

\[
p=h_{00}+h_{01},\qquad r=h_{00}+h_{10},\qquad
m=\frac{sp+zr}{a},\qquad W_0=\frac{sz}{a}(p-r)^2.
\]

The endpoint scores are \(p,r\). Retaining their internal variance and then applying Jensen to the tail gives

\[
V\ge W_0+\frac{aN}{t}(m-\mu)^2.
\]

If \(Q\) is the actual part second moment, then \(\mu=(N^2-Q)/(2N)\). Each tail group's second moment is at most its squared mass, so the actual mean lies in the necessary interval

\[
\mathcal I=
\left[
\frac{N^2-a^2-\sum h_{\alpha\gamma}^2}{2N},
\frac{N^2-a^2}{2N}
\right].
\]

The upper endpoint can be only a limiting moment value for a positive finite tail. Including it enlarges the relaxation and remains valid for a lower bound.

Since the joint moment term equals \(3N(\mu-N/3)^2\), completing its square together with the endpoint contribution gives the entirely mass-based bound

\[
\boxed{
\begin{aligned}
\frac59N^3-F\ge{}&\beta W_0+
\frac{3\beta aN}{3t+\beta a}(m-N/3)^2\\
&+\frac{N(3t+\beta a)}{t}
\operatorname{dist}(\mu_*,\mathcal I)^2,\\
\mu_*={}&\frac{tN+\beta am}{3t+\beta a}.
\end{aligned}
}
\]

This is a valid sufficient bound whenever the underlying joint theorem holds with coefficient \(\beta\). It does not assert that an optimized mean in \(\mathcal I\) is realizable by actual tournament atoms. The checker evaluates the interval projection with exact fractions. If the actual \(Q\) is available, retaining its actual \(\mu\) can only strengthen this bound.

When \(t=0\), the template has only the missing endpoints on positive support and its numerator is zero; the displayed formula with divisions by \(t\) is not used. For \(001/111\), the four masses reduce to \(h_{00}=p,h_{10}=u\), with the other two zero. This mean bound and the preceding \(V_3\) bound retain different information; their resulting deficit lower bounds may be maximized, without adding overlapping contributions.

## Actual obstruction to a variance-only proof

The preceding refinements do not make the joint formula sufficient throughout the family. This limitation persists even if all endpoint, group, and internal score information is supplied and the exact actual variance is used.

Take the one-missing-pair template on labels \((M,c,I,P)\) with integer weights

\[
(10,10,11,1),
\]

arcs \(c\to I\to M\), and all three core labels pointing toward \(P\). The pair \(Mc\) is missing; retain every eligible distinct triple. The data are

\[
N=32,\quad (d_M,d_c,d_I,d_P)=(1,12,11,0),
\]

\[
Q=522,\quad R=9332,\quad E=2781,\quad
V=\frac{25991}{32},\quad
C=R-NQ+\frac29N^3=-\frac{812}{9}.
\]

The paired part has weight \(20>N/3\), and the singleton \(I\) has weight \(11>N/3\). Thus this is an actual mixed two-heavy-part configuration with both missing endpoints individually below \(N/3\).

The direct saturated numerator is \(F_{\mathrm{pair}}=15093\). Its actual quantitative target gap is positive:

\[
\frac59N^3-F_{\mathrm{pair}}-3z(s-p)^2=\frac{6133}{9}>0.
\]

However, the required correction is \(3z(s-p)^2=2430\), while the joint formula with exact variance has gaps

\[
\frac{3}{4N}(Q-N^2/3)^2+\frac{15}{8}V-2430
=-\frac{109117}{768}<0,
\]

\[
\frac{3}{4N}(Q-N^2/3)^2+2V-2430
=-\frac{3893}{96}<0.
\]

Any procedure that replaces \(V\) in either formula solely by a lower bound \(L\le V\) produces an estimate no larger than these failing values. Thus no refinement of variance conditioning alone can make either fixed-coefficient joint formula prove the target for every template. This is a limitation of that precise formula, not a counterexample to the target, and does not obstruct direct cubic-energy bounds retaining more of \(C\).

### Arbitrary terminal tournament

The same obstruction has arbitrary support. Keep the core weights \((10,10,11)\), replace \(P\) by any finite tournament of total mass \(1\), and direct every core arc toward it. Let its internal quantities be \(Q_P,R_P,E_P\), and \(S_P=R_P+3E_P\). Then

\[
Q=521+Q_P\le522,\qquad E=2781+E_P\le2781+\frac13.
\]

The second inequality follows from \(S_P\le1\), because its eligible tournament numerator \(1-S_P\) is nonnegative. The ordinary tournament theorem also gives \(S_P\ge4/9\).

For fixed total \(N\), define the exact-variance joint formula

\[
J_\beta(Q,E)=\frac{3}{4N}(Q-N^2/3)^2+
\beta\left(E-\frac{(N^2-Q)^2}{4N}\right).
\]

Its derivative with respect to \(Q\) is

\[
\frac{(3-\beta)Q+(\beta-1)N^2}{2N}>0
\]

for \(\beta\in\{15/8,2\}\) and the present positive data. It is also increasing in \(E\). Therefore every terminal tournament satisfies

\[
J_{15/8}-2430\le-\frac{109117}{768}+\frac58
=-\frac{108637}{768}<0,
\]

\[
J_2-2430\le-\frac{3893}{96}+\frac23
=-\frac{3829}{96}<0.
\]

In contrast, its actual target gap is

\[
\frac{6124}{9}+S_P\ge\frac{6128}{9}>0.
\]

All weights, scores, and flows in this family are jointly realizable. It is already inside the proved uniform-cross \(I\to P\) compression region, since \(u=11\le2(s+p)=22\). It is therefore not presented as a seed outside the combined earlier exclusions. Its role is the exact, persistent obstruction to a proof strategy that only improves a variance lower bound inside the joint formula.

## Check and review

The [checker](pair-conditioned-check.py) and [result](pair-conditioned-check.json) verify six identities by exact polynomial coefficient comparison: endpoint variance, three-group centering, mean square completion for the two coefficients, and the two expanded joint formulas. The public mass-bound helper coerces its inputs to fractions and evaluates the exact clipped mean. The variance helper evaluates \(V_3\) directly.

Four deliberately constructed examples are retained. The initial \((10,10,10,1)\) illustration showed failure of the \(15/8\) formula in a one-heavy-part case. The \((10,10,11,1)\) example moves the same mechanism into the mixed two-heavy-part case above. A balanced three-cycle terminal \(P\) checks the arbitrary-support identity at its sharp internal tournament boundary. Finally, weights \((20,25,40,5,5,5)\) give a mixed-cross \(001/111\) example satisfying the new simple region with \(u=45,p=10\); its part moment is \(3700>10000/3\) and it has two heavy parts. These examples calibrate formulas and exhibit the stated phenomena; they are not an optimization campaign or a proof by finite sampling.

The script constructs the complete eligible distinct-edge set for each example, checks all 322 four-label multisets in total, and recomputes the ordered numerators directly. Sparse polynomial arithmetic, score construction, and the multiset receiver are imported read-only from the frozen [earlier checker](quantitative-pair-check.py). No earlier main routine is executed.

The [independent review](pair-conditioned-review.md) passes the three-group variance bound, general mean elimination, strictness, arbitrary-terminal obstruction, and alignment of the complete note, source, and result. The analyst independently derived the three-group bound and used no additional execution. The coefficient-\(2\) dependency passed its separate complete analytic and certificate audit.

There was one successful exact execution, using 0.029083 total process CPU seconds and 22,740,992 bytes maximum RSS on macOS. There were no failed or discarded runs, orientation or weight searches, solver calls, or prior artifact changes. The analytic reviewer used no execution.

From the repository root, reproduce the check with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/pair-conditioned-check.py",run_name="__main__")'
```

The command overwrites only this batch's result JSON and performs no search.
