# Review of the common-outgoing family closure

## Finding

PASS by analytic derivation and complete source/result inspection. The [primary note](sink-closure.md) proves the full \(001/111\) adjacent-missing-pair family exclusion for arbitrary finite support, nonnegative real weights, and arbitrary orientations within and between its tail groups. Its cases cover all admissible masses. The theorem supplies one new complete family exclusion, increasing the existing eighteen-family count to nineteen of twenty-eight; the earlier count is inherited from the unit's established results, not recomputed by this review.

This reviewer independently derived the atom decomposition during the investigation, checked the threshold comparison and the other analytic branches, and reconciled the main 23-term remainder by hand. The final audit read the complete primary note, all five new Python sources, and all five results. It executed no mathematical source, verifier, optimizer, or search. File reads and SHA-256 reconciliation are the only executed inspection operations. The [separate external review](sink-closure-external-review.md) addresses the complete assembly independently of the atom-decomposition author.

## Analytic coverage

The inverse split gives \(F=N^3-S+3xz(2p-x)\), with \(x+y=s\). Saturation is legal for the two specified types and dominates every legal distinct-edge subset. Zero core weights reduce to matching. For \(p\ge s\), maximizing over the split reaches \(y=0\), again a matching case. For \(p=0\) or \(z=0\), the correction vanishes or is nonpositive, so the ordinary tournament theorem suffices. The remaining target is

\[
H(s)=S-\frac49N^3-3zp^2\ge0,
\qquad s>p>0,\quad z>0.
\]

The following three ranges cover every \(u\ge0\), including their shared boundaries.

* For \(0\le u\le p/2\), the matching-boundary shift has the stated coefficients. Completing the constant term gives \(c>0\). If its quadratic coefficient \(b\) is negative, the displayed discriminant estimate makes \(5\delta^2+2b\delta+c\) positive for every \(\delta\ge0\). Thus the shift is strict for \(s>p\). This branch includes \(u=0\) before any group denominator is used.
* For \(p/2\le u\le2s\), the \(I\)-group always satisfies its atom comparison. The outgoing-group threshold argument replaces either the actual flow or a larger flow by a valid atom lower bound, as checked below. The feasible minimum for \(u\le s\) is an actual four-label tournament; after inverse splitting it has at most five labels and is covered by the established finite weighted theorem. For \(u\ge s\), the new ternary-plus-squares identity proves the unconstrained atom minimum bound.
* For \(u\ge2s\) and \(z\ge p\), the two separate group energy estimates give the certified quartic lower bound. For \(z<p\), the existing conditioned-endpoint theorem applies directly: \(u\ge2s>2(s-p)\) and \(z<p<s<5s/3\). The final proof therefore needs no alternating-family comparison in this branch.

The sharper unused shift range \(u/p\le(1+\sqrt5)/4\) also checks. Its completed constant term is nonnegative. In the negative-\(b\) case, \(25+50r-55r^2>0\) for \(0\le r\le(1+\sqrt5)/4<1\), for example by concavity on \([0,1]\). At the exceptional zero constant term, \(z=(4u-p)/5\) and \(b=9(p+u)/5>0\), so the increment remains strict for positive \(\delta\). The note correctly describes this as a limit of that particular constant-term argument, not a template obstruction outside it.

## Threshold comparison

The exact group identity retains the nonnegative terms

\[
\frac12(h^3-3hQ+2R),\qquad
\frac3{4h}(h^2-Q)^2.
\]

When the external mean \(b<h/2\), multiplying \(h^2-Q\le h^2\) by \(3(b-h/2)<0\) reverses the comparison in the required direction. This proves the weaker group lower bound used in \(L(A)\).

For \(A_0=p(u-p/2)\), the middle range ensures \(0\le A_0\le up\). The formulas

\[
L(A_0)=B(A_0),\quad
L''(A)=6(1/u+1/p)>0,\quad
L'(A_0)=6s-\frac{3p^2}{u}\ge0
\]

are exact. Hence \(A>A_0\) is bounded below by \(B(A_0)\), while \(A\le A_0\) uses \(B(A)\) directly. All arguments of \(B\) used here are nonnegative. If \(u\le s\), \(B\) is increasing on that half-line and its minimum is \(B(0)\). If \(u\ge s\), the unconstrained minimum \(B_*\) is a lower bound regardless of whether its real flow is realizable.

This argument compares lower bounds. It does not replace the actual outgoing group by a module or assume uniform cross orientation.

## Polynomial and energy check

The polynomial called \(\mathcal P\) is exactly nine times the cyclic three-label tournament deficit, with the orientation matching the displayed formula. Its nonnegativity is an existing tournament theorem. The parameterization \(p=a,s=a+b,u=a+b+c,z=d\) covers all \(u\ge s\ge p\).

The recorded atom identity agrees with the independently derived decomposition. Its \(k,Q,C\) have respectively three, six, and seven nonzero coefficients; every coefficient of \(Q,C\) is positive. The remaining terms are nonnegative squared forms with nonnegative prefactors. Degenerate parameters cause no division in this identity.

For the large-group estimate, expansion of the \(I\)-scores drops only nonnegative internal/external correlation and uses Jensen for the actual crossflow. The internal stability coefficient \(5/4\) multiplies the squared moment deviation, as required by its source theorem. Completing that moment square loses exactly \(u(5u-9s)^2/45\).

The \(P\)-group independently satisfies

\[
S_{P,\mathrm{full}}\ge S_P+\frac{3(up-A)^2}{p}
\ge\frac49p^3+\frac{3(up-A)^2}{p}.
\]

Relative to its atom term, this loses \(5p^3/9\). The losses concern disjoint groups and are not overlapping variance estimates. Multiplication by \(45(u+p)>0\) gives exactly the stated \(\mathcal R\).

For the main cone, the three nonnegative absorbing forms cancel all six negative raw coefficients and all three cubic-in-\(d\) terms. The nine remaining coefficients linear in \(d\), in monomial order \(c^3,bc^2,b^2c,ac^2,abc,ab^2,a^2c,a^2b,a^3\), are

\[
39,\quad132,\quad351/4,\quad288,\quad1047,\quad2373/4,\quad759,\quad1473,\quad738.
\]

The only changed \(d\)-free coefficient is that of \(b^4\), namely \(266-216/5=1114/5\). The other thirteen \(d\)-free coefficients remain positive. These are exactly the 23 coefficients recorded in the refinement result.

The unused \(u\ge2s-p,z\ge p\) extension has 24 positive remainder coefficients and also checks by subtraction: its changed \(ac^2d,abcd,ab^2d\) coefficients are \(339/2,633,711/2\); the unchanged positive \(a^2d^2\) term accounts for the extra monomial. The final theorem does not rely on this extension or on any unresolved diagnostic.

## Source and result

Each source uses the frozen sparse rational polynomial helper. The final checker also uses its direct score construction and four-label-multiset receiver. That helper's main routine is protected by its module guard and is not invoked by import.

| Artifact pair | Recorded scope checked by this review |
| --- | --- |
| [Expansion source](sink-closure-expansion.py) and [result](sink-closure-expansion-result.json) | Four exact cone expansions; negative counts \(8,9,0,6\). |
| [Refinement source](sink-closure-refinement.py) and [result](sink-closure-refinement-result.json) | Main 23-term positive remainder; broader diagnostic with seven negative coefficients. |
| [Boundary source](sink-closure-boundary.py) and [result](sink-closure-boundary-result.json) | Two retained diagnostics with five and six negative coefficients. |
| [Certificate source](sink-closure-certificate.py) and [result](sink-closure-certificate-result.json) | Exact atom identity; unused 24-term extension; two further diagnostics with zero and eight negative coefficients. |
| [Final checker](sink-closure-check.py) and [result](sink-closure-check-result.json) | Six symbolic identities and five deliberately constructed inverse-split templates. |

The final checker's six identities match the reversal, two shift calculations, threshold derivative, flow completion, and group-moment formula. Its inverse-split map retains the core arc \(b\to c\), duplicates the collapsed vertex's tail incidence, and leaves precisely the two prescribed missing core pairs. Direct eligible-edge construction and ordered multiplicities are used for every fixture.

The five examples have original support sizes \(7,7,7,8,8\). Their multiset counts are \(210,210,210,330,330\), totaling 1,290. Their original ordered numerators are \(11352,21255,23754,33672,25380\), and their target gaps are respectively \(19777/9,61970/9,60574/9,122872/9,91580/9\). The recorded scores, masses, crossflows, and inverse-split identities agree with these values. The two middle fixtures have \(u<s\) and \(u>s\); the latter has mixed cross incidence and an external \(P\)-mean \(5/3<3\), so it really exercises the failed atom hypothesis addressed by the threshold argument.

These are source and recorded-result checks, not an independent replay of 1,290 tests. The universal conclusion rests on the analytic case division and polynomial certificates, not on the fixtures.

The five recorded process CPU intervals are \(0.025336,0.022966,0.023986,0.024948,0.024248\) seconds, summing to \(0.121484\) seconds. Their maximum reported RSS is 22,298,624 bytes. The note correctly excludes final serialization and teardown from those measured intervals and distinguishes the historical per-process guards from aggregate accounting. This reviewer did not independently measure the producer runs. Negative diagnostic coefficients are retained mathematical outcomes, not failed program invocations.

## Version

All five source hashes match their result records. Every result names the same frozen dependency hash. The reviewed final note includes the explicit \(u>0\) qualification and the five historical CPU-limit wrapper commands.

| Artifact | SHA-256 |
| --- | --- |
| [Primary note](sink-closure.md) | ab12a1891e4f005658b0ec941ffc573f295dc257310720464573f5ea4043e776 |
| [Expansion source](sink-closure-expansion.py) | f3676baff41b883c9b60f30e59d2bcbaec806d7f7ec50ff13ae94c825576b9a1 |
| [Expansion result](sink-closure-expansion-result.json) | 4ad8c95579d27441eaaf807d9c63416e1f719b6981c75e8b565439dcdc03154b |
| [Refinement source](sink-closure-refinement.py) | 126a6936bbb01452bb3d73cef6a0fa38b14b08d9323bf0c219b458755be3d2db |
| [Refinement result](sink-closure-refinement-result.json) | c013e3caf4ee6b3ad09550acb3f45cee863116d36310827c84595e8c768245e5 |
| [Boundary source](sink-closure-boundary.py) | cb7ead8971ae25bf75a2d2ee13ff117041885b9ca6cd12061ade1c28fd53f894 |
| [Boundary result](sink-closure-boundary-result.json) | c6231c0a6d21ecebf5ad7da22660514b7865c1c49e5a5037295ca81b6fce5860 |
| [Certificate source](sink-closure-certificate.py) | 6747fe004d8dffbfa4e9b123cc13f561710a8730fa13935613d413f6c9bee63f |
| [Certificate result](sink-closure-certificate-result.json) | 85f0140992c5c63fde7197843cd742c5db3247b65af96fee2c212b67d0ba0afc |
| [Final checker](sink-closure-check.py) | 02be5c906987957b5d2da94974109d81f39724cf4e7b687b0b9eb14573d2cad6 |
| [Final result](sink-closure-check-result.json) | d84f37949cecb9b9f422013ce8bae912ac07bd63024ea3516c34d65098428045 |
| [Frozen helper](quantitative-pair-check.py) | 19be901e7f383737a1be3559fa05c93d5c1e3e5bbc40a3e6e524f3bad8b5b797 |

Only this new review note was written by the reviewer. No prior source or result was edited, and no commit was made. The restricted-family theorem does not settle the remaining type pairs or the unrestricted counterexample objective.
