# Independent exterior-search review

Status: **PASS within the recorded scope. No counterexample was found.** The review checks 27 retained template records, including repeated states, with 25,765 complete four-label multiset checks. The 12 final integer neighborhoods are exact. The 21 older records fall strictly inside the subsequently proved pair-moment exclusion, and the six fresh records are each certified by a positive cubic endpoint bound.

## Artifact

* [Initial, polish, and fractional-descent replay](two-mark-exterior-review.py), with [result](two-mark-exterior-review.json).
* [Fresh pair-moment campaign replay](two-mark-exterior-review-pair.py), with [result](two-mark-exterior-review-pair.json).
* [Retrospective endpoint and classification replay](two-mark-exterior-review-bound.py), with [result](two-mark-exterior-review-bound.json).

The search producers and their results were read without modification. The first two review programs and their results remained frozen while the final retrospective review was added. Each review result records the current producer, input, and relevant dependency hashes. No review reran a search. The neighborhood reviewers use their own score interpolation and literal integer enumeration; they do not import the producer's interval, critical-root, minimization, or neighborhood routines. They reuse the unit's complete template receiver and separately reconstruct the converted weights, repeated edges, and admissible distinct triples.

## Exact replay

For tournament total mass \(N\), outgoing scores \(d_i\), and designated arc \(M\to c\), write \(s=w_M\), \(z=w_c\), \(p=d_M-z\), and

\[
S=\sum_i w_i^3+3\sum_i w_i d_i^2,
\qquad H=9S-4N^3-27zp^2.
\]

Every retained conversion was checked against

\[
K=N^3-S+3zp^2,
\qquad 9K-5N^3=-H,
\]

with positive weights, a complete tournament, \(0<p<s\), and all four-label multisets. The original integer denominator is \(N=720\); the three fractional diagnostics use weights scaled by 120 and total mass 86,400.

| Reviewed collection | Retained template records | Four-label multisets |
|---|---:|---:|
| Initial filtered and raw records | 12 | 11,452 |
| Deterministic polish | 6 | 5,726 |
| Fractional descent diagnostic | 3 | 2,861 |
| Fresh pair-moment campaign | 6 | 5,726 |
| Total | 27 | 25,765 |

The complete neighborhood replay covers all six polished states and all six fresh states. For each transfer of mass from label \(b\) to label \(a\), every integer \(1-w_a\le t\le w_b-1\) was examined. Every possible marked arc was reconsidered, including arcs whose eligibility changes along that line. The receiver reconstructs the full feasible integer set, merges consecutive points into intervals, checks each saved cubic and minimum, and checks every single-arc reversal independently.

| Neighborhood quantity | Polished state | Fresh state | Total |
|---|---:|---:|---:|
| Integer transfers | 36,469 | 36,469 | 72,938 |
| Feasible marked integer points | 158,044 | 108,515 | 266,559 |
| Nonempty marked domains | 2,024 | 1,278 | 3,302 |
| Complete coordinate lines | 251 | 251 | 502 |
| Complete single-arc neighbors | 251 | 251 | 502 |
| Stationary records | 6 | 6 | 12 |

The fresh campaign requires \(3Q_{\mathrm{pair}}>N^2\), where \(Q_{\mathrm{pair}}=\sum_iw_i^2+2sz\). Its integer polynomial cut \(N^2+1-3Q_{\mathrm{pair}}(t)\le0\) is exact. The review identified 77,815 marked integer points admitted by the older screens and removed by this additional condition. The wrapper applies the condition to each marked arc's full old domain and recomputes its minimum; it does not filter only the previously selected minimum.

The initial campaign records 48 seed slots, 43 passing starts, five exhausted seed-attempt caps, and 580 completed sweeps. The deterministic continuation uses the six fixed winners and 43 sweeps. The fresh campaign's counters were checked against its history: six passing starts from 15 seed attempts, 119 complete sweeps, 113 accepted improvements, and 5,219 coordinate lines plus 5,219 single-arc neighbors during the search. Its six final recorded neighborhoods are separate from those search counters.

## Retrospective certificate

The [classification](two-mark-exterior-classify-result.json) was recomputed for all 27 records. Exactly 21 have \(3Q_{\mathrm{pair}}<N^2\), and the six fresh records have \(3Q_{\mathrm{pair}}>N^2\). All three fractional moves preserve the pair moment exactly because the merged endpoint mass \(s+z\) is unchanged. The [pair-moment theorem](quantitative-pair.md) was not an as-run filter in the older campaign; the retrospective classification does not enlarge that campaign's recorded search scope.

For the six fresh records, the endpoint replay reconstructs the tail groups by their two incoming incidence bits, their masses and second moments, and the weighted tail score \(T\). Let \(h=N-s-z\), let \(q\) be the tail second moment, and let \((h_g,q_g)\) be the positive group's moments. Using the [proved third-moment supporting line](tail-moment-bound.md), define

\[
\ell(h,q)=\frac{(2k+1)hq-h^3}{k(k+1)},
\qquad k=\lfloor h^2/q\rfloor,
\qquad L=\max\{\ell(h,q),\sum_g\ell(h_g,q_g)\}.
\]

The independently evaluated lower bound is

\[
B=s^3+z^3+L+3\left(sd_M^2+zd_c^2+\frac{T^2}{h}\right)
\le S.
\]

All six exact differences \(B-(4N^3/9+3zp^2)\) are positive:

| Original label count | Cubic endpoint difference | Incoming predicate |
|---|---:|---|
| 7 | \(85517305/151\) | True |
| 8 | \(18988821/25\) | True |
| 9 | \(424748229/446\) | True |
| 10 | \(505131264/443\) | True |
| 11 | \(335145009/242\) | False |
| 12 | \(388852410/253\) | False |

The incoming predicate counts parts of mass strictly greater than \(N/3\) after merging the marked endpoints, requires at most one such part, and requires \(z(s+u)\le su\), with \(u=N-s-z-p\). Its six classifications were checked directly from the weights and tournament rows. This review does not reprove the separate incoming theorem.

The cubic endpoint certificate already proves the required positive gap for these six points. The all-cut quadratic program was not replayed, and this review does not claim to verify its saved optimizers or dual multipliers. The fact that its feasible-energy lower bound is at least the endpoint Cauchy bound makes its additional strength unnecessary for these six certificates. The supporting-line theorem is an explicit mathematical dependency of the endpoint calculation.

## Resource

| Recorded operation | CPU seconds |
|---|---:|
| Initial producer | 12.752864 |
| Deterministic polish | 1.461456 |
| Fractional diagnostic | 0.007506 |
| Fresh pair-moment producer | 3.678926 |
| Retrospective classification | 0.017102 |
| Retrospective bound producer | 0.005524 |
| Original independent replay | 0.246745 |
| Fresh independent replay | 0.245482 |
| Endpoint/classification independent replay | 0.033550 |
| Total recorded CPU | 18.449155 |

The three independent replays total 0.525777 recorded CPU seconds. These are the program-body timings in the saved artifacts; they do not include interpreter startup, file inspection, or document editing. The named producers each ran in one process; their largest recorded resident set was 32,260,096 bytes. No review used a QP solver or performed numerical search.

To replay the saved checks from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache uv run --no-project python research/weighted-template-counterexample/work/two-mark-exterior-review.py
PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache uv run --no-project python research/weighted-template-counterexample/work/two-mark-exterior-review-pair.py
PYTHONDONTWRITEBYTECODE=1 UV_CACHE_DIR=/tmp/uv-cache uv run --no-project python research/weighted-template-counterexample/work/two-mark-exterior-review-bound.py
```

These commands regenerate their review JSON files and timings.

## Limit

The stationarity result concerns individual integer weight transfers and individual arc reversals inside the specified screened domain. It is not continuous stationarity or a global optimum. The three exact fractional descent examples at original sizes 8, 10, and 11 demonstrate that distinction for the polished campaign.

The independent replay did not rerun calibration or the intermediate search trajectory. The original raw incumbents cover sampled seeds and accepted states; they do not certify every raw point considered inside a neighborhood. The 27 retained records are counted with multiplicity. The finite search and these local certificates do not prove the original conjecture or exclude the whole remaining two-mark family.
