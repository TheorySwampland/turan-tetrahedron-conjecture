# Review of conditioning a missing pair

## Finding

PASS by independent analytic derivation and final source/result inspection. The [primary note](pair-conditioned.md), [checker](pair-conditioned-check.py), and [record](pair-conditioned-check.json) agree on the endpoint conditioning formula, the three-group sufficient region, and the actual obstruction to using the fixed-coefficient joint formula alone.

This review executed no mathematical program, verifier, optimization, or search. It read the source and complete recorded result, checked the displayed algebra independently, and reconciled file hashes. The six coefficient identities and 322 multiset checks are the producer's recorded execution, not a second execution by this reviewer. The separately verified [coefficient-two theorem](pair-variance-coefficient.md) is an established dependency; its certificate audit is not duplicated here.

## Analytic check

Let the missing endpoint weights be \(s,z>0\), let \(a=s+z\), and let the four tail masses be \(h_{\alpha\gamma}\ge0\), where the indicators describe a tail label pointing toward \(M,c\), respectively. Then the endpoint scores are correctly

\[
p=h_{00}+h_{01},\qquad r=h_{00}+h_{10}.
\]

For \(t=\sum h_{\alpha\gamma}>0\), \(N=a+t\), \(m=(sp+zr)/a\), and \(W_0=sz(p-r)^2/a\), centering the endpoints internally and applying Jensen to the remaining mass gives

\[
V\ge W_0+\frac{aN}{t}(m-\mu)^2.
\]

The part moment is \(Q=a^2+\sum Q_{\alpha\gamma}\), with \(0\le Q_{\alpha\gamma}\le h_{\alpha\gamma}^2\). Consequently the note's closed interval for \(\mu=(N^2-Q)/(2N)\) is necessary. Including its possibly unattainable upper endpoint only weakens the lower bound.

For an available joint coefficient \(\beta>0\), put \(A=3N\) and \(B=\beta aN/t\). The square-completion identity

\[
A(\mu-N/3)^2+B(\mu-m)^2
=\frac{AB}{A+B}(m-N/3)^2+(A+B)(\mu-\mu_*)^2
\]

has exactly the note's center, curvature, and constant:

\[
\mu_*=\frac{tN+\beta am}{3t+\beta a},\qquad
A+B=\frac{N(3t+\beta a)}t,\qquad
\frac{AB}{A+B}=\frac{3\beta aN}{3t+\beta a}.
\]

Minimizing the last square over the necessary mean interval proves the distance term. The algebra works for positive \(\beta\); a numerical value supplied to the helper still needs the corresponding joint theorem. No theorem for arbitrary \(\beta>2\) is inferred. The case \(t=0\) is correctly treated separately without division.

For the \(001/111\) family, the endpoint scores are \(p,p+u\), and the incoming group has mean at least \(s\). Minimizing the endpoint and incoming-group contribution over its common center gives

\[
V\ge V_3=\frac{sz}{a}u^2+
\frac{au}{a+u}\left(s-p-\frac{zu}{a}\right)_+^2.
\]

This is the exact minimum for those relaxed score constraints, with the terminal group's scores otherwise unconstrained; it is not a claim that every minimizing score configuration is realized by a tournament. It dominates the endpoint-only and incoming-only bounds without adding overlapping estimates. The formula also handles \(u=0\) directly.

With \(\beta=2\), \(V_3\ge3z(s-p)^2/2\) pays the required correction. Writing \(d=s-p>0\), the simple region follows from

\[
2V\ge\frac{2sz}{a}u^2\ge\frac{8sz}{a}d^2\ge3zd^2
\]

when \(u\ge2d\) and \(z\le5s/3\). The generic threshold \(z\le(4\beta/3-1)s\) and the \(15/8\) fallback are correct. Strictness comes from the positive moment square unless \(Q=N^2/3\); the [small-part-moment theorem](quantitative-pair.md) supplies strictness at that boundary. No internal or cross orientation assumption enters this argument.

## Obstruction and scope

For the actual weights \((10,10,11,1)\), direct score arithmetic gives \(N=32\), \(Q=522\), \(R=9332\), \(E=2781\), \(V=25991/32\), and saturated numerator \(15093\). Its true target gap is \(6133/9>0\), while the joint formula with exact variance falls short by \(109117/768\) for coefficient \(15/8\), and by \(3893/96\) for coefficient two.

Replacing the terminal label by any tournament of mass one preserves the core contributions. The identities \(Q=521+Q_P\), \(E=2781+E_P\), and \(F_{\mathrm{pair}}=15094-S_P\) give the note's actual gap \(6124/9+S_P\ge6128/9\). The derivative

\[
\frac{\partial J_\beta}{\partial Q}
=\frac{(3-\beta)Q+(\beta-1)N^2}{2N}
\]

is positive for both coefficients in use. Together with \(Q_P\le1\) and \(E_P\le1/3\), this proves the uniform joint-formula gap bounds \(-108637/768\) and \(-3829/96\). The mass-one three-cycle fixture attains the lower bound for the actual target gap.

The limitation therefore concerns the stated joint formula even with exact actual variance. A method using only a lower bound for that variance cannot repair its deficit on these templates. It does not obstruct a stronger method retaining additional cubic information.

The primary note explicitly places this family inside the earlier uniform \(I\to P\) compression region, since \(11\le2(10+1)\). It makes no claim that the obstruction survives every earlier exclusion. Nor does the mixed-cross illustration establish novelty beyond the union of all prior regions. The unrestricted quantitative target and the original counterexample problem remain unresolved.

## Source and record

The six symbolic identities implement endpoint variance, three-group centering, two mean completions, and two expanded joint formulas. The mass-bound helper converts its inputs to exact fractions, checks the positive endpoint/tail domain, clips the optimizing mean to the interval, and checks its completed-square value against direct evaluation. The variance helper implements \(V_3\).

The four constructed fixtures have respectively \(35,35,126,126\) four-label multisets, totaling 322. Inspection of their arc lists, score construction, part moments, direct numerator calculations, and scaling agrees with the result. For the three-cycle fixture, the target gaps are divided by the scale cubed, while its raw weights, moments, variance, and joint values remain at scale three; this explains the recorded units. The mixed-cross fixture has part moment 3700, two heavy parts, and the advertised masses \(s=20,z=25,u=45,p=10\).

The imported frozen helper constructs all eligible triples, checks every four-label multiset, and computes ordered monomial multiplicities directly. Its main routine is protected by its module guard and is not invoked by import. These finite checks calibrate the formulas and examples; the universal region and arbitrary-support obstruction follow from the analytic arguments above.

The producer record reports one successful execution, six coefficient identities, four fixtures, 0.029083 total process CPU seconds, 22,740,992 bytes peak RSS, and no failed or discarded executions. This review found no discrepancy with that reported scope; it does not independently measure those execution resources.

The source and dependency hashes match the record, and the coefficient-two dependency matches the frozen version supplied for this review:

| Artifact | SHA-256 |
| --- | --- |
| [Conditioned checker](pair-conditioned-check.py) | 1e4b82f89628c2b391e0e6448b47e728ef2b78faefc7ea753f926d68fdbdc6f1 |
| [Conditioned result](pair-conditioned-check.json) | 1c4521b1c618cdb1d59f45b1faca5d97ab4e07bc35c636ded9c691e5f60e9cac |
| [Frozen arithmetic helper](quantitative-pair-check.py) | 19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797 |
| [Coefficient-two theorem](pair-variance-coefficient.md) | e6f97de3e308a75b03e0d309dee56fe795c9f22502237c0e1c1145206b277fae |

Only this review note was created by the reviewer. No producer source, result, or earlier artifact was changed.
