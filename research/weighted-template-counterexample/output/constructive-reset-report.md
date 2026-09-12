# Complete designated-arc bound and constructive reset

## Status

The strict counterexample objective remains unresolved. The best verified limiting density is \(5/9\). This continuation closes the entire designated-arc construction route, proves an actual two-atom block replacement, and excludes a specific two-distinct-insertion mechanism. It also redirects effort toward two new constructive pilots after assessing the risk of remaining within already productive exclusion methods.

The [entry](../ENTRY.md) and [exact statement](../input/statement.md) retain the unrestricted objective. The [strategy reassessment](../work/strategy-reassessment.md) records the evidence, independent route selection, early model rejections, bounded resource decisions, and team-health repair. The [assembly review](../work/constructive-reset-review.md) checks this report against its frozen sources without rerunning the experiments. The [previous report](tail-collapse-report.md) remains a historical record through commit `98f6feb`.

## Complete designated-arc theorem

For any finite complete tournament with nonnegative real weights, total mass \(N\), and outgoing scores \(d_i\), set

\[
S_T=\sum_iw_i^3+3\sum_iw_i d_i^2.
\]

Let a designated arc have endpoint weights \(s,z\), and let \(p\) be the outgoing mass of its source excluding its target. The [complete theorem](../work/endpoint-cube.md), with [external review](../work/endpoint-cube-external-review.md), proves

\[
S_T\ge\frac49N^3+3zp^2
\qquad(0\le p\le s).
\]

The optimizing inverse split has ordered numerator \(N^3-S_T+3zp^2\). Consequently the entire adjacent-missing-pair family with tail types \(\{000,001,110,111\}\) has density at most \(5/9\), for arbitrary finite support, nonnegative real weights, and all tail orientations. Nonoptimal splits are no larger; boundary splits reduce to the matching theorem. This supersedes every earlier sufficient region and search within the designated-arc route.

The proof retains the actual internal group energies. The three scalar flow and incidence coordinates project exactly to a hexagon. A complete minimum classification covers incoming mass \(u\le s\); a threshold correction keeps the comparison valid below the outgoing group's atom threshold. Two exact scalar certificates cover the remaining compact mass regions after earlier incoming bounds apply. The middle box has 125 nonnegative tensor Bernstein coefficients; the large box has 100 positive coefficients and retains the required stability penalty. Its homogeneous scalar gap is at least \(1474634s^3/2657205\). The proof does not assume a simultaneous realization of independently optimized group moments.

Equivalently, for a template whose repeated-edge orientation has exactly one missing pair with endpoint weights \(s,z\), let \(p\) be the first endpoint's outgoing score in that partial orientation. Its ordered numerator obeys

\[
\frac59N^3-F\ge3z(s-p)_+^2.
\]

Exchanging the endpoints gives a second valid bound. Their right sides may be maximized, not added. This is an unconditional quantitative improvement within the single-missing-pair class; it does not settle general missing graphs.

All two-type subsets of the newly closed four-type family were already among the twenty-two excluded pairs. The count remains **22 of 28**, with

\[
011/100,\quad011/101,\quad011/110,\quad011/111,
\quad100/111,\quad101/110
\]

still open as complete arbitrary-support families. Other multiple-type families also remain open.

## Actual block replacement and partial majority bound

The [block theorem](../work/majority-extension.md), with [independent review](../work/majority-extension-review.md), applies to a tournament block of total mass \(h\). Every pair from the block to an outside label must be oriented, uniformly toward that fixed outside label. If its outgoing outside mass is \(\lambda\ge h/3\), an actual tournament with at most two positive atoms replaces it without lowering the saturated numerator. A block with at least three positive atoms is strictly improved. Uniformly absent outside pairs are outside the premise.

The exact block dependence is \(F_T+3\lambda Q_T\). The optimal moment stability bound and the high-moment frontier produce the replacement, with an explicit larger-atom weight

\[
a_*=
\begin{cases}
\bigl(h+2\lambda+\sqrt{h^2-2h\lambda+4\lambda^2}\bigr)/3,
&h/3\le\lambda<h/2,\\
h,&\lambda\ge h/2.
\end{cases}
\]

For tail types \(U=111,V=100\), put \(u=w(U),v=w(V),s=y+z\), where \(y,z\) are the core-leaf weights. When every cross arc points \(U\to V\), the family is excluded in either of the regions

\[
u\le3v,\quad v\le3s,
\qquad\text{or}\qquad
u\ge2v,\quad v\ge2s.
\]

The first permits two successive actual block replacements and the existing seven-label theorem. A positive polynomial remainder proves the second, with deficit at least \(977s^3/45\) when \(s>0\). The uncovered positive-mass uniform-cross regions are \(u>3v,v<2s\) and \(v>3s,u<2v\). Mixed cross directions remain outside this argument. The full \(100/111\) pair remains open.

An exact diagnostic distinguishes merging two core labels from the four earlier direct arc completions. The merged optimal-variance estimate works for a prescribed atomic block but fails for a prescribed cyclic block; both source templates lie in the new excluded rectangle. Thus this diagnostic concerns a particular bound, not impossibility of actual block improvement.

## Two cross-class distinct insertions

Starting from the cyclic macrotypes \(AAB,BBC,CCA,ABC\), insert exactly \(ade\) and \(abc\), where \(a,d\in A\), \(b,c\in B\), and \(e\in C\) are five distinct labels. Allow arbitrary nonnegative weights, residual mass in every macroclass, and any deletion repair of old edges retaining both insertions.

The [complete repair theorem](../work/cross-class-pair-insertion.md), with [independent review](../work/cross-class-pair-insertion-review.md), proves that this entire specified family stays at or below \(5/9\). Every new forbidden multiset is enumerated analytically; three clauses share their deletion edges. The exact minimum repair permits two convex weight transfers, leaving a single insertion or an actual legal template on at most six positive groups. Both boundaries are already excluded.

This is a two-edge family theorem, not an arbitrary distinct-insertion theorem. One retained unbalanced fixture improves its baseline numerator by 90 but has negative absolute margin \(9K-5N^3=-5206\); local gain alone is not a counterexample.

## Constructive pilot

The [mixed-insertion pilot](../work/constructive-mixed.md) protects nine repeated and distinct edges on nine groups. It uses shared repairs across all three macroclasses and an exact formula independent of a greedy repair rule. The first proposal was discarded analytically before execution because convex transfers reduced it to six groups. The revised model completed all 166,375 positive integer states at macroclass totals \((12,12,12)\). Its best change was \(-279\), with

\[
Q=36,\qquad K=25641,\qquad K/Q^3=2849/5184,
\qquad9K-5Q^3=-2511.
\]

No strict improvement occurred on this prescribed grid. This does not exclude other rational weights. Independent analytic preflight checked the complete repair formula before execution; the subsequent [replay](../work/constructive-mixed-preflight.md) received all ten retained certificate occurrences and 4,950 four-label multisets without importing the producer. It did not rerun the grid or independently certify its optimum. The retained formula and literal templates provide a concrete construction mechanism, but the pilot gives no positive evidence for expanding its denominator.

The [group-action pilot](../work/constructive-cayley.md) chooses all repeated-edge and distinct-triple orbits jointly. It fixes no missing graph and imposes no neighborhood of the equality template. Full translation symmetry on twelve labels was rejected before a solver run because its objective lattice skips beyond the existing finite upper bound. The replacement diagonal \(C_3\) action on four three-label rows has 120 edge variables and a first strict target \(K\ge963\), with complete repeated-label legality.

Its first and only native SAT search returned **UNKNOWN** at the solver's six-second wall cap. It produced no candidate and no complete proof. Thus this pilot does not exclude even the fixed uniform group-action model. The exact CNF, fixed seed, partial trace, logs, independent source audit, and known equality controls are retained. No second seed or larger time cap was run.

## Verification and resource

The three proof batches are separately frozen and committed as `3904703`, `1ab4d40`, and `1838981`. Their source notes and reviews retain exact hashes, commands, complete fixture templates, and mathematical scope.

| Proof batch | Successful runs | Recorded process CPU before export | Largest retained successful RSS |
| --- | ---: | ---: | ---: |
| Complete designated arc | 4 | 0.149706 s | 24,854,528 bytes |
| Two cross-class insertions | 2 | 0.135283 s | 27,934,720 bytes |
| Majority block extension | 3 | 0.108313 s | 24,100,864 bytes |

The nine successful proof-check invocations total 0.393302 recorded CPU seconds. The designated-arc calibration also had one failed invocation caused by a transcribed score-conservation assertion, before any fixture. Its CPU and memory samples were not retained. The full four-second hard CPU limit is charged conservatively, giving 4.393302 seconds of measured-plus-conservative accounting across these batches; this is not a measurement of the failed run. The initial source and traceback remain archived. No other mathematical invocation in these three batches failed.

Continuous conclusions rest on complete analytic reductions and exact polynomial certificates. Fixed receiver checks calibrate their implementation: 21 objects and 11,508 multisets for the designated-arc conversion, 60 receiver occurrences and 17,134 multisets for the cross-class review, and 15 objects with 4,793 multisets for each majority verification pass. These are different scoped checks, not a new exhaustive search of template space.

The mixed pilot and its one independent certificate replay used 0.682361 recorded process CPU seconds before export, with no failure, censorship, or repeated pilot. Their largest external RSS observation was 37,437,440 bytes.

The corrected group-action invocation recorded 6.357841 aggregate CPU seconds through its measurement, including producer and reaped child work, and a combined peak-RSS upper sum of 124,190,720 bytes. An earlier launch failed before native execution because macOS rejected an advisory RSS limit. Its source and failure remain archived. The corrected launch removed that unsupported call, retained RSS monitoring, and kept one native solver worker with six CPU seconds and a possible one-second proof check. The corrected invocation had a separate ten-second budget; the route's local allocation was revised to twenty seconds before it ran. Earlier setup and resource-diagnostic CPU was not completely retained, so the total route CPU is unknown. A guessed historical charge is not added to the measured subtotal. No proof checker ran after UNKNOWN.

The [group-action ledger](../work/constructive-cayley-ledger.json) also counts six producer preflights, three full independent mathematical audits, two resource-only audits, two delegated mathematical diagnostics, and two dedicated resource probes. These are distinct from the single native search. The final source comparison avoided another mathematical replay after the launcher correction. The reassessment records how to reduce this repeated preparation in future work.

Historical wrapper timings, process snapshots, conservative failure charges, and metadata-only review are distinguished rather than added across incompatible intervals. In particular, the group-action preparation gap prevents an exact all-work CPU total for this continuation.

## Remaining objective

No new artifact satisfies the strict certificate criterion. Earlier necessary conditions still require at least seven positive labels, at least four missing pairs at support seven, and primitive rational denominator at least twelve under the recorded finite-bound premises. These are lower bounds on a possible template, not an existence argument.

The complete designated-arc route is now retired from counterexample search. The unclosed majority regions are preserved without immediately launching another exclusion campaign. For the global action, the next useful decision is whether its necessary count structure permits a substantially smaller exact encoding that preserves every strict candidate; the current timeout alone does not justify a larger run. Further constructive effort should be motivated by a mechanism or candidate that survives the current bounds, with an independent exact receiver and an explicit connection to ordinary blow-ups.
