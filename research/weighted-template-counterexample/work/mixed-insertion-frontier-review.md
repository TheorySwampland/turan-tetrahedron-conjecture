# Independent review of the mixed-insertion frontier

The three continuous exclusions in [mixed-insertion-frontier.md](mixed-insertion-frontier.md) pass independent review in their stated balanced, repeated-only scope: the one-third target-mass cap, the incoming common-mass criterion, and the three-common-center chain theorem. The exact quantitative cap bound is attained. The examples with positive reassigned common contribution do not improve the full density.

This review was completed on 2026-09-12 by `/root/enumeration/common_branch_review`. The unit's [ENTRY.md](../ENTRY.md) was read in full. The review independently checked the analytic reductions and verifier source before the producer's sole run, then inspected the final note, source, stored result, and hashes. A further analytic reviewer checked the reverse-target bound and branch convention; the chain derivation also received a separate audit. No mathematical verifier was rerun and no additional fixture, search, or numerical experiment was introduced by this review.

## Setup and branch convention

The argument uses the exact [multiple-center repair formula](multi-center.md), with equal positive macroclass totals \(s\). Labels of weight zero may be removed when considering the optimum over repairs. On positive support every active center has target mass \(t>0\). Common centers use \(m=x\); genuinely cheaper spoke centers use \(m=2t<x\).

The tie convention is correct. When \(u=s\), no surviving successor star remains, so that center can be classified common even if \(2t<x\). Its own cost and its credit as a reverse target must both use \(m=x\). The total formula is invariant under this consistent reclassification because the cost change and incoming-credit change cancel. The source implements this convention before computing any redistributed reward.

With these coefficients, \(m_b\le x_b\) at every target. Consequently every spoke satisfies

\[
R_p\le\sum_bx_b^2\le z_p^2,
\qquad
g_p\le-x_pt_p(2s-x_p)<0.
\]

The second inequality uses \(x_p\le s\) and \(t_p>0\). Its negative right-hand side does not imply strict inequality between its two sides: equality is possible and is retained by the sharp fixtures.

## One-third cap

Under \(t_p\le x_p/3\), a spoke target of weight \(w\) contributes credit at most \(2w^2/3\). For common-target mass \(q\), other-target mass \(r\), and largest available common weight \(M\), the credit bound \(Mq+2r^2/3\) includes arbitrary passive-target weights. At fixed total mass \(z=q+r\), convexity in \(q\) gives the two endpoint bounds, and scalar maximization yields

\[
\mathcal R(x)\le\max\left\{\frac{x(x+M)^2}{4},\frac{3x^3}{4}\right\}.
\]

The sharper bound \(\mathcal R(x)\le x^2M\) for \(x\le4M/3\) is valid. For a maximizing subset containing a common target \(v\), deletion optimality bounds its remaining mass by \(x/2\). Replacing \(v\) by an available largest common target \(M\) has nonnegative increment \((M-v)(x-2q)\) in reward divided by \(x\). After replacement, the remaining credit is at most \(q^2\), giving the required bound. A subset without a common target instead satisfies \(3x^3/4\le x^2M\).

This is a pointwise relaxation with actual target credits fixed. It does not require that the replacement preserve a globally consistent insertion pattern or the source's branch. At the endpoint \(x=4M/3\), equality may also use a single spoke target of weight \(2M\), with target coefficient \(m=2w/3\). The proof correctly avoids assuming a unique common target there. Below that endpoint, positive sharp equality requires a singleton common target of weight \(M\); positive passive targets cannot tie.

The internal-orientation bound remains valid with spoke centers present. Allowing a common source to target every noncommon label only enlarges the objective; an opposite protected spoke insertion can prevent an actual choice but cannot invalidate the upper bound. Sorting common weights therefore gives the same inclusive-prefix cost \(-\sum_jx_j^2P_j\) as in the earlier all-common proof.

The regular and heavy class bounds follow. The heavy coefficient is \(15/64\): when \(x>4M/3\), the universal reverse estimate is at most \(49x^3/64\). Other common centers in that class have nonpositive terms. The regular tail estimate telescopes because

\[
\frac{R^3-(R-x)^3}{6}-x^2(R-x)
=\frac{x(3R^2-9Rx+7x^2)}6\ge0.
\]

The same estimate gives the positive-part bound \(M^3/6\), including empty common classes.

The cyclic summation is exhaustive. If every class is regular, the exact cyclic cubic identity and its gap bound give nonpositivity. If the global maximum \(H\) is heavy, either its predecessor class is nonpositive or the two other class bounds total at most

\[
H^3\max_{0\le j\le1}\left(\frac16-\frac j2+\frac{3j^2}{2}-j^3\right)
=H^3\left(\frac16+\frac1{12\sqrt3}\right)
<\frac{15H^3}{64}.
\]

The maximum and strict comparison in the note are correct. If only the predecessor ratio fails, the factorization

\[
1-g+\frac{15g^3}{64}-\frac{15}{64}
=(1-g)\left[1-\frac{15}{64}(1+g+g^2)\right]\ge0
\]

pays the remaining positive class, since \(15/64>1/6\). Thus the common part is nonpositive under the cap, and

\[
\Delta K\le-3\sum_{p\in P}x_pt_p(2s-x_p).
\]

The right-hand side is negative when \(P\) is nonempty. When \(P\) is empty, the all-common equality family is still possible. A sole internal spoke attains the quantitative bound exactly. In particular, at positive integer macro totals \((4,4,4)\), strict spoke pairs are only \((x,t)=(3,1),(4,1)\), so every repair with a strict spoke loses at least 45 numerator units; the \(3\to1\) example attains that loss. This is an analytic corollary, not an additional enumeration.

## Incoming common mass

The comparison correctly recomputes the legal all-common repair of the retained common-source insertions from the original baseline. It does not merely remove spoke insertions from the final repaired template.

Deleting spoke sources from this comparison turns them into passive reverse targets. The common part consequently loses exactly \(2x_pt_pU_C(p)\) for each spoke. The redistributed rewards of spoke sources remain in \(R_p\). This proves the stated exact identity and, using \(R_p\le z_p^2\) and \(\Delta K_C\le0\), the bound

\[
\Delta K\le-3\sum_{p\in P}x_pt_p\left[2(s-U_C(p))-x_p\right].
\]

The criterion \(U_C(p)\le s-x_p/2\) for every spoke is sufficient. It forces strict loss for a nonempty positive spoke set: either the common-only repair already loses, or equality makes its common sources empty or the canonical three-center switch. In the equality case no common reverse insertion targets a spoke, so all \(U_C(p)=0\) and the remaining loss is strict.

The two resulting necessary conditions for an improvement can be witnessed by different spokes. The note correctly states this limitation instead of combining them into a stronger same-spoke condition.

## Three-common-center chain

The chain theorem assumes exactly three common centers, one in each class, exactly one spoke, and precisely the common reverse singletons \(c\to b\to a\to p\). It allows arbitrary passive support and legal internal and spoke-target choices. These restrictions are sufficient for the displayed bound: each common internal term is at most its negative weight cube, the three reverse rewards are as stated, and the universal spoke bound supplies the remaining term. Discarding protected-opposite restrictions only enlarges this upper bound.

The scalar eliminations are correct. Maximizing \(c^2b-c^3\) gives \(4b^3/27\), and maximizing \(ab^2-23b^3/27\) gives \(108a^3/529\). Thus \(k=421/529\). For \(H=p+2a-2s\le0\), the remaining quadratic factor is positive because \(k>1/4\). For \(H>0\), the strict inequality \(t<p/2\), together with \(p\le s\), gives

\[
\frac{\Delta K}{3}
<-ka^3+a^2p-\frac{p^3}{2}
\le\left(\frac4{27k^2}-\frac12\right)p^3<0.
\]

These bounds exclude the whole stated chain family, including examples outside both scalar sufficient conditions. They do not exclude arbitrary common reverse graphs or multiple spokes.

## Source and recorded fixture

The final source contains exactly five predetermined fixtures. The pre-run source review checked their class totals, active sets, reverse directions, and chain constraints. The final source additionally asserts the named sharp losses and positive-common-part outcomes. It computes all coefficients as integers or exact fractions and records rational bounds as exact strings when needed.

For each fixture, the source invokes the earlier exact repair implementation twice: once for the optimal full insertion repair, and once for the common-only insertions with common branches prescribed. Both complete certificates pass through the full four-label-multiset receiver. The source reconciles the score with the redistributed terms, checks the common-only incoming-credit identity, and evaluates the applicable class and chain inequalities. The imported repair and receiver are separately hashed dependencies; this review did not independently execute or replace them.

Read-only extraction of the stored result confirmed the following values:

| Fixture | \(\Delta K\) | Common part in units of \(\Delta K/3\) | Cap sufficient | Incoming mass sufficient |
| --- | ---: | ---: | --- | --- |
| Sole internal spoke | \(-45\) | \(0\) | Yes | Yes |
| Q12 mixed attainer | \(-45\) | \(0\) | Yes | Yes |
| Heterogeneous capped chain | \(-17205\) | \(-935\) | Yes | Yes |
| Positive common part at \(3/8\) | \(-1056\) | \(8\) | No | Yes |
| Beyond both scalar exclusions | \(-143655\) | \(8275\) | No | No |

The final three fixtures have the asserted chain structure and negative exact chain bounds. All ten stored receiver inspections report validity and zero violations, with 1,582 four-label multisets checked in total.

The last fixture disproves the unrestricted assertion that the reassigned common part of a mixed repair is always nonpositive. Its common part is \(8275\), but its spoke part is \(-56160\), giving \(\Delta K=-143655\). Its full numerator is \(1731345\) at \(Q=150\), with margin \(9K-5Q^3=-1292895\). It is a legal counterexample to that intermediate common-part assertion, not a counterexample to the density conjecture, and its family is already excluded by the chain theorem. Passing the two scalar necessary screens is not a claim about any other residual criterion in the unit.

## Record and scope

The producer record reports one complete invocation, five fixtures, no search, process-CPU snapshot 0.161286 seconds, and peak RSS 37,109,760 bytes. Export and shutdown occur after that CPU snapshot. These are inspected producer measurements; this review adds no mathematical invocation. The source records a one-second invocation guard, a five-second route allocation, a 200-MB resource allocation, and one worker.

The final proof has no unresolved gap within the stated hypotheses. The unrestricted balanced mixed-repair problem remains open outside the cap, incoming-mass criterion, and chain family. Unbalanced macroclass totals, insertions of distinct triples, and other baselines remain outside this review's exclusions.

## Reviewed version

These SHA-256 values were checked directly against the final files. The source and dependency hashes embedded in the result agree with the corresponding files.

| Artifact | SHA-256 |
| --- | --- |
| [mixed-insertion-frontier.md](mixed-insertion-frontier.md) | `42910523f79d50b778f416ee5c2559e4671770c3e379abd488021ef1ac295ac9` |
| [mixed-insertion-frontier-check.py](mixed-insertion-frontier-check.py) | `59651cb57637b48a0af1668e33bec0dbdb33d469e68bd87103f1e9c12ad6454d` |
| [mixed-insertion-frontier-result.json](mixed-insertion-frontier-result.json) | `60ea7e99c827c855f1a69f775ef11c0cd490e0693a7aefb2ea2fd1cfe660f3eb` |
| [multi-center-check.py](multi-center-check.py) | `63c235d7da29d262fca26397b44f8053d8102def05868c7396549f1d39362c7a` |
| [template.py](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |

Only this review document was created during the final review task. No prior artifact, mathematical result, or commit was changed by this review branch.
