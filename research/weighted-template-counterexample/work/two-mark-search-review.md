# Two-mark search review

## Result

**PASS within the finite diagnostic scope.** The [search source](two-mark-search.py), [frozen result](two-mark-search-result.json), and [campaign note](two-mark-search.md) agree. All twelve retained tournaments and independently reconstructed inverse splits pass exact checks. Every retained strict margin is negative. The [review program](two-mark-search-review.py) and [review record](two-mark-search-review.json) include separate objective and move calibrations without rerunning the search trajectory.

This does not prove the general two-mark inequality, exclude all tournaments at the tested sizes or denominator, or certify a local or global optimum. The existing source-family theorem and small-support exclusion remain separate analytic inputs.

## Objective and inverse split

Let \(M\to c\) be the designated arc, \(s=w_M\), \(z=w_c\), and \(p=d_M-z\). The [collapse identity](two-mark-collapse-reduction.md) gives, after splitting \(M\) into weights \(x,s-x\),

\[
K=N^3-S+3zx(2p-x).
\]

The maximizing split is \(x=\min(p,s)\), so the exact general objective is

\[
H=9S-4N^3-27z\{p^2-(p-s)_+^2\},
\qquad 9K-5N^3=-H.
\]

The campaign deliberately keeps \(0<p<s\). Consequently its stored polynomial is \(H=9S-4N^3-27zp^2\), and its split weights \((p,s-p,z)\) are positive integers. The omitted endpoint cases are already covered by the established tournament or matching reductions; they are not falsely counted as searched points.

The reviewer reconstructs the split by mapping the first two new labels back to \(M\), the third to \(c\), and every other label to its original vertex. It transfers each remaining pair orientation under this map, except for the two deliberately missing pairs. This is independent of the producer's procedural conversion. Eligible distinct triples and repeated edges are reconstructed, then passed through the existing full-multiset receiver. Every split has exactly the missing pairs \(ab,ac\), and positive tail types are contained in \(\{000,001,110,111\}\).

General-hinge calibration includes both interior and zero-weight boundary splits. The direct receiver confirms the numerator identity and the sign relation \(9K-5N^3=-H\) on all of them. No floating density comparison is used.

## Move and pair selection

The arc-flip score update is exact: reversing \(i\to j\) changes only the two endpoint scores and gives

\[
\Delta S=3w_iw_j\{2(d_j-d_i)+w_i+w_j\}.
\]

For a weight transfer from \(b\) to \(a\), define \(\eta_i=1_{i=a}-1_{i=b}\) and \(\varepsilon_i=1_{i\to a}-1_{i\to b}\). The producer's expansion of \(w_i+\eta_i t\) and \(d_i+\varepsilon_i t\) yields the correct integer cubic for the currently selected marked pair. The total mass remains fixed, so its \(-4N^3\) term is constant.

For each affine constraint \(\alpha+\beta t\ge1\), the exact integer bounds are \(t\ge\lceil(1-\alpha)/\beta\rceil\) when \(\beta>0\), and \(t\le\lfloor(1-\alpha)/\beta\rfloor\) when \(\beta<0\). The implemented interval enforces positive donor and recipient weights, \(p(t)\ge1\), and \(s(t)-p(t)\ge1\). A zero slope requires the original inequality. The current state makes zero feasible.

For a cubic \(at^3+bt^2+ct+d\), nonzero integer \(a\) gives derivative roots \((-b\pm\sqrt{b^2-3ac})/(3a)\), when real. Replacing the square root by its integer floor changes a root by less than \(1/(3|a|)\le1/3\). The tested two-integer neighborhoods therefore contain the floor and ceiling of every real critical point, including when the denominator is negative. An interior integer minimizer lies within one unit of a derivative root by the mean value theorem; interval endpoints cover the remaining possibilities. The quadratic, linear, constant, and negative-discriminant cases are handled correctly. Thus `integer_minimum` is exact for the fixed cubic on its stated interval.

At the resulting weight vector, `best_pair` independently scans every admissible ordered arc and chooses the minimum tuple, including deterministic label tie-breaking. Hence

\[
H_{\rm reselected}\le
\min_{t\text{ feasible for old pair}}H_{\rm old\ pair}(t)
\le H_{\rm old\ pair}(0).
\]

This does not minimize the lower envelope of all marked pairs along the coordinate line. It also omits points where the old pair becomes inadmissible although another pair might work. Randomly selected coordinates, finitely many moves, and accepted worsening arc proposals imply no final coordinatewise optimality guarantee. A separate analytic reader independently checked this interval, critical-point argument, and optimization scope without executing a program.

## Exact retained result

The reviewer verifies positive integer weights totaling 720, complete tournament orientation, every saved score and energy, the globally best admissible pair at each retained point, and the exact split edges and numerator. All twelve marked vertices are nonsources. Every concentrated best has tail types \(001,110,111\), so these records are not confined to the analytically excluded \(110/111\) source family.

| Collapsed label count | Best \(H\) | Distributed \(H\) |
| --- | ---: | ---: |
| 7 | 4,677,993 | 202,700,691 |
| 8 | 6,245,613 | 404,777,250 |
| 9 | 7,803,081 | 484,846,047 |
| 10 | 9,380,448 | 657,193,500 |
| 11 | 10,999,071 | 670,464,000 |
| 12 | 12,633,894 | 628,468,254 |

The saved templates have 8–13 positive labels. Their twelve full-multiset domains contain 11,452 multisets in total. The receiver checks both the independently reconstructed object and the saved object, giving two passes over that domain. In particular, the overall best split has weights \((240,1,1,237,238,1,1,1)\), numerator 206,840,223, density \(2553583/4608000\), and strict margin \(-4,677,993\).

The distributed predicate is checked on the collapsed tournament: every weight is at least \(\lfloor720/(4n)\rfloor\). It is a retained-point filter, not a constraint on all visited states or on the new split weights.

## Independent calibration and accounting

The review uses separately chosen small tournaments and weight lists, not the primary calibration seed or fixture generator. It checks the source helpers against direct atom-level recomputation and brute evaluation of each retained coordinate interval.

| Independent check | Count |
| --- | ---: |
| Actual tournament fixture | 85 |
| Arc-flip check | 563 |
| General optimized split | 408 |
| Interior split | 134 |
| Boundary split | 274 |
| General-split multiset check | 27,720 |
| Coordinate interval | 1,331 |
| Feasible integer coordinate point | 9,510 |
| Coordinate update followed by pair reselection | 441 |
| General integer cubic | 729 |

The coordinate totals include additional lines at the saved incumbents. All feasible points are independently identified by positive integer weights and marked-pair conditions; their list agrees exactly with the computed interval. Each cubic minimum agrees with brute force. These are calibration tests, not an optimization campaign.

All 384 restart accounting rows match the declared size and regime schedule, have 512 completed proposals, and sum to 196,608 proposals and 152,101 accepted moves. Proposal-type totals, no-op counts, ineligible counts, saved-record origins, and all source/result hashes reconcile. The complete trajectory and every visited state were not replayed, so the review distinguishes source and accounting validation from a rerun of the producer's stochastic work.

The primary run recorded 3.018454 search CPU seconds and 3.071631 total producer CPU seconds, including its 0.045898-second calibration and final saved-template checks. Its peak resident memory was 23,674,880 bytes. The fixed work count finished before either time cap; no censored restart is reported. The primary calibration's 132 conversion calls are additional to its twelve saved certificates; its reported 11,452 multiset total refers only to the latter.

The independent checker completed once in **0.212439 CPU seconds**, with **28,868,608 bytes** peak resident memory, within its eight-second and 200 MB allocation. There was no failed attempt, search rerun, native solver, or new dependency. The process timer covers computation before final serialization; import, source-reading, and documentation overhead are separate. Resource metadata are reconciled with the recorded producer run, not presented as an independent machine-state measurement.

The reviewed source SHA-256 is `395b94aa8268b244c63c4071e2e2b00e1df6945231374de30fb26d7c11d6b5c2`, and the result SHA-256 is `fa2efbd4e4a144efe10d91485c9bc9aff3a768b8819652320ac2f67ee936005f`. The campaign note was read in full and agrees with the reviewed data, formulas, resource limits, and finite scope. No producer file was changed.

From the repository root, reproduce the independent checks into a fresh record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/two-mark-search-review.py --cpu-limit 7 --output <fresh-review-json>
```
