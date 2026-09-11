# Designated arc and private repair

## Status

The strict counterexample objective remains open on 2026-09-12. This continuation completely excludes the arbitrary-support \(110/111\) adjacent-pair family, raising the two-type exclusions to fourteen of twenty-eight. A separate exact orientation change reduces every hypothetical \(010/101\) counterexample to a strictly better \(001/110\) counterexample. The general designated-arc construction is also excluded in an explicit neighborhood of every balanced directed three-cycle, at arbitrary finite support. The best verified limiting density remains \(5/9\).

The [entry](../ENTRY.md) retains the complete objective. The [preceding report](marked-report.md) records the optimal marked theorem and the thirteenth exclusion. The present finite search and structural exclusions do not constitute a counterexample or a proof of the unrestricted conjecture.

## Complete source family exclusion

Take the adjacent missing pairs \(ab,ac\), with \(b\to c\). In the \(110/111\) family, \(a,b\) point toward every positive tail label. Collapse them to a source \(M\) in a complete tournament. Write \(s=w_M\), \(z=w_c\), and \(p=d_M-z\). Splitting \(M\) back into weights \(x,y\) with \(x+y=s\) gives the exact saturated numerator

\[
F=N^3-S+3xz(2p-x),
\qquad
S=\sum_iw_i^3+3\sum_iw_id_i^2.
\]

The [optimized collapse](../work/two-mark-collapse-reduction.md) has maximizing split \(x=\min(p,s)\). If \(p\ge s\), the maximum has \(y=0\), leaving at most one missing pair. If \(p<s\), the required tournament inequality is

\[
S\ge\frac49N^3+3zp^2.
\]

For a source \(M\), put \(t=z+p\). The ordinary tournament theorem on the tail gives \(S\ge s^3+3st^2+4t^3/9\). After subtracting the target and multiplying by nine, its lower bound is

\[
f(s)-27zp^2,
\qquad f(s)=5s^3-12s^2t+15st^2.
\]

The polynomial \(f\) is increasing, and

\[
f(p)-27zp^2=p(15z^2-9zp+8p^2)\ge0.
\]

This proves the source case at arbitrary support. Together with the matching boundary, it excludes the entire \(110/111\) family. Positive weights at both \(b,c\) give strict density below \(5/9\). The [independent review](../work/two-mark-review.md) checks the proof, strictness, inverse-split legality, and exact identities.

## General arc target

For an arbitrary designated arc \(M\to c\), the inverse split has tail types contained in \(\{000,001,110,111\}\). Its exact optimum is

\[
F_{\rm opt}=N^3-S+3z\{p^2-(p-s)_+^2\}.
\]

The source theorem does not settle the larger family. In the remaining regime \(s>p>0,z>0\), the target is equivalent to a quantitative one-missing-pair inequality. Delete \(M\to c\) and saturate to obtain numerator \(F_{\rm pair}\). Then

\[
F_{\rm opt}=F_{\rm pair}+3z(s-p)^2.
\]

The ordinary matching theorem supplies a nonnegative deficit below \(5N^3/9\), while this comparison needs a deficit of at least \(3z(s-p)^2\). Matching equality cannot occur in this regime, but that strictness alone does not supply the required quantitative bound. An actual four-label calibration also shows that the target deficit can initially decrease when the marked weight grows from the matching boundary.

Reversing the designated arc and applying the marked theorem supplies an additional sufficient condition. If \(r=d_c\), then

\[
S-\frac49N^3-3zp^2
\ge\frac59(s-p)^3
+3z\{s(z-2r)-(s-p)^2\}.
\]

The [review](../work/two-mark-review.md) further proves that a normalized violation must lie in the intermediate region

\[
\frac{9-4\sqrt2}{21}<\sum_iw_i^2<\frac35,
\qquad S<\frac59.
\]

It must have a nonsource \(M\) and fail the nonnegative reversal screen. Existing seven-label certificates imply at least seven positive labels before splitting, and at least eight afterward. These conditions do not prove the remaining intersection empty.

## Local exclusion around the balanced cycle

The [local theorem](../work/two-mark-local.md), with [independent review](../work/two-mark-local-review.md), proves the full optimized designated-arc target whenever some directed three-cycle \(C\) satisfies

\[
\sum_{i\in C}\left|w_i-\frac N3\right|
+\sum_{i\notin C}w_i\le\frac N{30}.
\]

All other labels and their orientations are unrestricted. The constant \(1/30\) is sufficient; optimality is not claimed.

Normalize \(N=1\), let \(v\) be the balanced cycle vector, and put \(\eta=\|w-v\|_1\). At \(v\), each cycle coordinate has energy derivative \(4/3\), while every outside coordinate has derivative at least \(5/3\). Every energy Hessian entry lies in \([0,6]\); the zero-sum weight displacement therefore changes an individual gradient coordinate by at most \(3\eta\). The energy derivative gap for moving an outside weight into the cycle remains at least \(1/3-6\eta\).

A prospective counterexample lies in \(0<p<s,z>0\). Preserve the target label \(c\) and transfer another outside weight into any cycle label. The outside mass is at most \(\eta/2\), which bounds the corresponding derivative difference of the gain \(3zp^2\) by \(3\eta\). The total objective thus increases at rate at least \(1/3-9\eta\ge1/30\), and the distance from \(v\) cannot increase. Continuing these transfers either reaches an already excluded matching boundary or leaves at most four positive tournament labels, hence at most five labels after splitting. Both outcomes contradict a strict counterexample.

The rational checker exercises 1,280 designated-arc paths on 80 actual tournaments, including vectors on the stated radius boundary. It also computes every retained search point's closest balanced directed triangle. The concentrated best points at collapsed sizes 7 through 11 lie in the proven neighborhood; the size-12 best and all six distributed records lie outside it. The proof covers the entire neighborhood independently of these finite checks.

## Private repair and orientation change

For \(001/101\) and \(010/101\), all repair covers other than the private \(bc\) cover admit already established reductions. A prospective counterexample therefore requires \(x>\max(y,z)\) and \(v<x<2v\), where \(v=h_{101}\).

The [new private-repair frontier](../work/private-repair-frontier.md) preserves the entire actual weighted tail and optimizes only the three core weights at a fixed sum. For \(010/101\), completing a square reduces this to a strictly concave cubic in one core coordinate; an interior optimum satisfies a quadratic equation. For \(001/101\), the corresponding scalar rational function has an explicit quartic stationary equation. These are exact reductions, with all clipping and boundary conditions retained. They do not treat independently selected tail moments and flows as actual tournaments.

Changing the core direction yields a separate structural advance. Put \(u=h_{010}\) in the first family. Reverse \(b\to c\), resaturate, and exchange the names \(b,c\). In the only remaining private branch,

\[
F_{\rm reversed}-F_{bc}=3yz(z-y+2u)>0,
\]

because an earlier screen already excludes \(y\ge2u\). The new type pair is \(001/110\), with no repair required. Hence a counterexample in \(010/101\) would produce one of strictly larger density in \(001/110\). This is a dominance reduction, not a complete exclusion of either pair.

For \(001/101\), putting \(u=h_{001}\) gives the change \(3yz(z-y-2u)\). The resulting pair is \(010/110\), already excluded. Thus \(z\ge y+2u\) is a new sufficient exclusion in that family. The proof note gives the general reversal formula, including changes in the optimal repair.

An exact legal fixture demonstrates why weight changes alone do not replace this orientation step. Its weights are

\[
(a,b,c;010;101,101)=(17,4,1;4;7,7),
\]

with both type-\(101\) labels pointing toward the type-\(010\) label and one directed arc between them. At fixed tail and core mass \(22\), the split \((17,4,1)\) is the unique global maximum over all real core weights and all four repair covers. Its numerator is \(31893\); the best core-boundary numerator is \(191215/6\), smaller by \(143/6\). Its density is nevertheless only \(31893/64000<5/9\). Reversing the core arc increases its numerator by \(60\), producing a legal \(001/110\) template. The analytic optimization and complete multiset checks are independently reviewed in the linked artifact.

## Actual tournament diagnostic

The [bounded search](../work/two-mark-search.md) tested the exact integer gap

\[
H=9S-4N^3-27zp^2
\]

on actual complete tournaments with \(0<p<s\), seven through twelve positive labels, and total integer weight \(N=720\). A negative gap would immediately yield an inverse-split template with exact margin \(9K-5N^3=-H>0\).

All 384 planned restarts completed, in 64 rounds covering all six sizes. There were 196,608 proposals combining arc changes and exact integer cubic coordinate optimization. The latter minimizes along the chosen weight-transfer line for a fixed designated pair, then reselects the best eligible pair; it does not globally minimize the combined pair-and-weight problem.

No negative gap was found. Twelve retained templates, including one ordinary best and one best encountered under a stated weight-distribution filter at each size, passed 11,452 direct four-label multiset checks and the exact conversion identity. The best overall retained density is

\[
\frac{2553583}{4608000}
=\frac59-\frac{713}{512000}.
\]

It has eight positive labels after splitting. The unrestricted best points concentrate most mass on three labels; several distributed records occur near their initial seeds. The distributed records are observations under a filter, not optima from a separate constrained search. The [independent audit](../work/two-mark-search-review.md) checks the source, coordinate arithmetic, saved certificates, and recorded scope without replaying the campaign.

## Resource and remaining frontier

The designated-arc proof review used nine polynomial identities and one actual-tournament calibration, requiring 0.001371 process CPU seconds and about 23.2 MB resident memory. The local theorem's rational checks used 0.536027 CPU seconds and about 23.4 MB; its independent proof review required no execution. The private-repair checks and independent replay used 0.134103 measured successful CPU seconds. That sum excludes one failed preliminary module-import startup whose CPU time was not retained; no fixture was checked in that failed invocation.

The search completed in 3.018454 search CPU seconds; its calibration, search, and final producer checks together used 3.071631 seconds and about 23.7 MB resident memory. It stayed within its 25-second allocation and did not trigger its search cutoff. The independent search audit used 0.212439 CPU seconds and about 28.9 MB, bringing the producer and audit total to 3.284070 measured CPU seconds. The linked notes retain measurement scopes, hashes, and reproduction commands. No native solver or new dependency was used.

The fourteen still-unexcluded unordered type pairs are

\[
\begin{gathered}
001/100,\quad001/101,\quad001/110,\quad001/111,\\
010/101,\quad010/111,\quad011/100,\quad011/101,\\
011/110,\quad011/111,\quad100/101,\quad100/111,\\
101/110,\quad101/111.
\end{gathered}
\]

The \(010/101\) branch can now be replaced by \(001/110\) when searching for any counterexample. Proving the general designated-arc target would also exclude \(001/110\), \(001/111\), and every larger support of types inside its four-type set. Its remaining region must satisfy the moment and reversal screens and lie outside the \(1/30\) neighborhood of every balanced directed three-cycle. The present search does not prove that intersection empty. The \(001/101\) scalar frontier and its compatible tail score energy remain another concrete route.

The global requirements are unchanged: any counterexample needs at least seven positive labels, at least four missing pairs if it has exactly seven labels, and primitive denominator at least twelve when rational, under the earlier finite-bound premises. A successful continuation must still provide a strict legal counterexample with the full ordinary blow-up argument, or another complete construction meeting the entry's objective.
