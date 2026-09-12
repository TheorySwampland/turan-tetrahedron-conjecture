# Independent incoming-profile review

## Conclusion

PASS. The [incoming-profile theorem](incoming-profile.md) proves its two arbitrary-incidence sufficient conditions, their boundary conventions, the exact fixed-tail comparison criteria, and the stated sharpness of the uniform shift constant. The [producer](incoming-profile.py) and [retained record](incoming-profile-result.json) agree with these claims. This is an analytic and source review followed by retained-data inspection; the reviewer did not execute the producer, another receiver, or a separate numerical check.

The result covers all four tail incidence types of the designated-arc representation. It does not prove the unrestricted target, exclude a whole previously open family, or assert that a negative shift relative to the matching boundary gives a counterexample. The variance regions are sufficient and are not claimed optimal.

## Shift proof

The score convention is essential: \(e_i\) excludes \(M\) and includes \(c\). Thus

\[
B=(u^2-Q_I)/2+A+zv,\qquad W=u^2-2B
\]

holds for every actual tail tournament, including arbitrary directions between its groups. Varying only \(s\) gives the stated cubic and

\[
H(p+\delta)-H(p)
=\frac{\delta}{9}(5\delta^2+3b\delta+3a).
\]

The two square identities have the correct factors \(5\) and \(9\). If \(W\le h^2/5\), then \(a\ge0\). For \(b\ge0\), the derivative is strictly positive at every \(\delta>0\). For \(b<0\), one has \(p+z>5h/4\), so \(5a-b^2>0\); the derivative quadratic is strictly positive at its unconstrained minimum. This proves strict increase above the matching boundary.

That boundary itself is strict. Matching equality would require the positive \(M\)-endpoint score \(p\) and its missing-part mass \(p+z\) to equal the same one-third total. Since \(z>0\), this is impossible. The argument uses the established matching equality classification and does not infer strictness merely from a nonnegative shift.

The two exact all-shift criteria are distinct. Minimizing \(5\delta^2+2b\delta+a\) on \(\delta\ge0\) gives monotonicity exactly when \(a\ge b_-^2/5\). Minimizing \(5\delta^2+3b\delta+3a\) gives domination of the boundary value exactly when \(a\ge3b_-^2/20\). When \(b\ge0\), both reduce to \(a\ge0\). Neither equivalence asserts that failure makes the target gap negative.

The sharpness family is actual and rationally approximable: at \(p=u=1,z=3/5\), let both incoming atoms lose to \(c,P\). Then \(W=Q_I\) and \(a=9(4/5-Q_I)\). Positive rational splits can make \(Q_I\) approach \(4/5\) from above. Consequently every larger proposed constant fails even the boundary-domination implication for sufficiently small positive shifts. The target itself need not fail. The second diagnostic has exactly \(a=97/80,b=-14/5\), with residuals \(73/2000\) and \(-711/2000\), separating the two criteria.

## Two-level variance proof

After deleting the designated arc, the marked score is \(p\), the cyclic incoming group has scores at least \(s\), and the common incoming group has scores at least \(s+z\). Dropping other nonnegative squares and setting \(x=\mu-p\) gives the valid objective

\[
s x^2+q(\delta-x)_+^2+v(\delta+z-x)_+^2.
\]

Its minimum lies between \(0\) and \(\delta+z\). Below the first threshold, the minimizer is \((u\delta+vz)/(s+u)\), and it belongs to that interval exactly when \(vz\le s\delta\). Above the first threshold, it is \(v(\delta+z)/(s+v)\), feasible exactly when \(vz\ge s\delta\). Substitution gives the two displayed formulas; they agree at equality. Empty incoming mass, an absent cyclic group, and an absent common group are covered. This is one joint minimization, not an addition of overlapping variance estimates, and the relaxed optimizer is not assumed realizable.

The inequality \(\beta_*V_{\rm in}\ge3z\delta^2\) gives strictness even at its own boundary. If the part moment differs from \(N^2/3\), the moment square is positive. At equality of the moment, Cauchy gives \(R\ge N^3/9\), while the successful screen implies \(V>0\). The original exact coefficient \(3\) then exceeds \(\beta_*<3\). No additional classification of equality in the optimal-coefficient theorem is needed.

The common-incoming mass thresholds follow by dropping the cyclic group and using \((\delta+z)^2\ge4\delta z\). Their denominators are positive. The rational threshold \(v\ge25s/44\) follows in the correct direction from \(\beta_*>207/100\). These mass screens may be combined with the shift criterion by taking either certificate; no proof adds their overlapping lower bounds.

## Source and retained fixture

The complete source was reviewed before its sole execution. Its nine polynomial identities match the analytic expansions and square completions. The final pre-run changes only add measured CPU/RSS assertions and clarify the prior-failure metadata name; they change no mathematics.

The source constructs each actual complete tournament and verifies one orientation per unordered pair. Its receiver exporter inserts exactly the repeated edges specified by arcs and every distinct triple without an outgoing two-arc fan. The one-pair reference deletes only \(M\to c\). The inverse split duplicates the marked tail incidence at weights \(p,s-p\), retains the core arc, and leaves every other arc fixed. The index shift and all numerator scale factors are correct. Each resulting edge relation receives the full literal repeated-label check.

The record contains all thirteen predetermined fixtures and all nine named identities. Each fixture has a one-pair reference and an inverse split. Their counts can be checked without running a receiver:

| Tournament labels | Number of fixtures | Multisets per pair of receiver objects |
| ---: | ---: | ---: |
| 3 | 1 | \(15+35\) |
| 4 | 2 | \(35+70\) |
| 5 | 7 | \(70+126\) |
| 6 | 1 | \(126+210\) |
| 8 | 1 | \(330+495\) |
| 9 | 1 | \(495+715\) |

Thus the thirteen fixtures yield 26 objects and 4,003 four-label multisets, matching the count predicted before execution. Every stored receiver is valid, with no violation or strict counterexample. All recorded target gaps and matching-boundary gaps are positive.

The fixture set includes both variance branches and their transition, no incoming mass, a \(W=h^2/5\) boundary, flow corrections to concentrated moments, and both shift diagnostics. The below-transition fixture has floor \(258/5\), while the unconditioned incoming estimate is \(192/5\), against target \(96\). The source correctly uses the lower coefficient \(207/100\) for the new sufficient check and the upper enclosure \(208/100\) when demonstrating failure of the weaker estimate. This comparison concerns those two estimates only.

The four subset fixtures reproduce energies \(365,323,347,329\), as derived separately in [the subset note](incoming-subset.md). The best intermediate choice has inverse numerator \(192\), density \(3/8\), and margin \(-832\). That note's structural proof is analytic; this fixture list does not claim an exhaustive test of subset minimizers or transitive-tail inequalities. The root researcher independently checked the complete subset derivation and required the explicit nonempty-\(D\) qualification on its first-atom bound.

## Provenance and resource

The retained record and actual files agree on the producer hash and all five dependency hashes. The final proof and subset-note snapshots reviewed here are also pinned below.

| Artifact | SHA-256 |
| --- | --- |
| [Producer](incoming-profile.py) | `a0589032a6ae144ec7c77d13c6a7600c876329f987ea488c1275796a9fe58ebb` |
| [Result](incoming-profile-result.json) | `55ac91be7ea7f5a5cc9ea362a42c2cacb71eb0a0dc3fb989eb2f0b041734e93a` |
| [Primary proof](incoming-profile.md) | `80e0970c730dd9e6efd52ec3da843893c5ac8028d6ff9375f9867ad977f79bda` |
| [Subset proof](incoming-subset.md) | `972e39618b1c4c59f2f233f4d391efa994fc4b52d800852572c9306eb9cd9872` |

The five dependencies are the frozen polynomial helper, literal receiver, optimal single-pair theorem, matching theorem, and inverse-split theorem. No source or prior result was changed by the review.

The producer's first and only invocation passed with a recorded process-CPU snapshot of 0.038170 seconds and peak RSS 26,394,624 bytes. Its five-second hard CPU limit precedes substantive imports; measured CPU and RSS are checked before marking the result PASS. The final CPU snapshot precedes JSON export and teardown, so it is not a complete runtime measurement. The allocation was one worker and 200 MB. No failed invocation or numerical search occurred.

This independent review added no mathematical execution and did not replay any of the 26 receivers. It used analytic derivation, source inspection, retained-data reads, and file-hash bookkeeping. The continuous theorem follows from the proof; the fixed successful fixtures validate its implementation and calibrate the stated comparisons.
