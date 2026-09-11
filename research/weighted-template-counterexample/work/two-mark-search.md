# Two-mark tournament search

The bounded campaign found no strict counterexample. It completed 384 seeded restarts on tournaments with 7–12 positive labels, converted the 12 retained incumbents into ordinary templates with 8–13 positive labels, and verified all 11,452 four-label multisets of those saved templates. This is a local search result, not an exclusion theorem for the two-mark family.

The source is [two-mark-search.py](two-mark-search.py), and the complete data are [two-mark-search-result.json](two-mark-search-result.json). The separately written [independent review](two-mark-search-review.md) records the final replay. No earlier campaign source or data were modified.

## Exact target

Let a weighted tournament have positive integer weights \(w_i\), total \(N\), outgoing masses \(d_i=\sum_{i\to j}w_j\), and

\[
S=\sum_i w_i^3+3\sum_i w_i d_i^2.
\]

Choose an arc \(M\to c\), and write \(s=w_M\), \(z=w_c\), and \(p=d_M-z\). Splitting \(M\) into \(a,b\) of weights \(x,s-x\), with \(a,b\) inheriting its incidence toward every other tail label, gives a template with core \(a,b,c\), missing pairs \(ab,ac\), and core arc \(b\to c\). The vertex \(c\) retains its original tail arcs. Include \(iij\) precisely when \(i\to j\), and include a distinct triple precisely when none of its vertices has two outgoing arcs in that triple.

Both \(a,b\) have the same incidence toward each tail vertex. Thus the tail types, with a bit indicating a core-to-tail arc in coordinate order \(a,b,c\), are restricted to \(000,001,110,111\). The conflicting type \(101\) is absent, so saturation is legal. The saved templates also undergo a direct full multiset check rather than relying on this structural argument alone.

Their ordered edge numerator is

\[
K=N^3-S+3zx(2p-x).
\]

For example, the split changes the cube sum by \(-3x(s-x)s\), and the score energy by \(-x(2pz+z^2)\). The two missing pairs subtract \(3x(s-x)s+3xz(x+z)\); combining these changes proves the identity. Maximizing over \(0\le x\le s\) gives \(x=\min(p,s)\), and hence

\[
H=9S-4N^3-27z\bigl[p^2-(p-s)_+^2\bigr],
\qquad
9K-5N^3=-H.
\]

The campaign restricts to the interior \(0<p<s\), so its core weights are exactly \((p,s-p,z)\), all positive, and \(H=9S-4N^3-27zp^2\). The endpoint \(p=0\) loses \(a\), and the branch \(p\ge s\) loses \(b\); those reduce to previously excluded template classes. Each state is scored over every eligible oriented pair, and the minimizing pair is reselected after each accepted move. A negative integer \(H\) would give an exact strict counterexample. No floating score is used.

## Exact move

For an arc flip \(i\to j\), the changes are

\[
d_i'=d_i-w_j,
\qquad d_j'=d_j+w_i,
\qquad
\Delta S=3w_iw_j\bigl[2(d_j-d_i)+w_i+w_j\bigr].
\]

For a coordinate transfer \(t\) from label \(v\) to label \(u\), let \(\eta_i=1_{i=u}-1_{i=v}\) and \(\varepsilon_i=1_{i\to u}-1_{i\to v}\). Then \(w_i(t)=w_i+\eta_i t\) and \(d_i(t)=d_i+\varepsilon_i t\). Expanding the cubes gives an integer cubic for \(9S(t)\), and subtracting \(27[w_c+\eta_ct][p+(\varepsilon_M-\eta_c)t]^2\) gives the exact fixed-mark cubic for \(H(t)\).

The coordinate interval imposes \(w_u(t),w_v(t)\ge1\), \(p(t)\ge1\), and \(s(t)-p(t)\ge1\). It contains zero. The code uses exact signed floor and ceiling bounds, then evaluates both endpoints, zero, and integer neighborhoods of all derivative roots. Integer square roots suffice: replacing the square root by its floor changes a cubic critical root by less than one integer. The chosen coordinate exactly minimizes the current marked pair on this interval; it does not claim to optimize every marked pair jointly. Reselecting the pair afterwards can improve the score further.

Calibration, performed before the campaign, checked 612 arc flips against direct energy recomputation, 1,357 coordinate lines at all 6,732 feasible integer points, 300 artificial cubics including either leading sign, and 132 complete template conversions. All passed. A separate analytic audit of the conversion and coefficient expansion also passed before the campaign.

## Campaign scope

The integer total is \(N=720\), and the seed is 20260912027. The 384-restart maximum was fixed before execution, with 512 proposals per restart. All 384 completed: 64 full six-size rounds, 64 restarts at each tournament size. Each size had 22 perturbed balanced-three-cycle seeds, 21 distributed heavy-mark seeds, and 21 random positive-weight seeds. Seven random seeds lacked an eligible pair and fell back to a distributed heavy-mark seed; their restart records identify this explicitly. There were no censored restarts or interrupted proposals.

The perturbation seed has three nearly equal large weights and all other weights one; its three main arcs form a directed cycle. The heavy-mark seed uses weights \(240,120\) followed by an even division of the remaining 360 units. Random weights come from random positive integer compositions of 720, with random tournament arcs. This covers specific seeded states and their local neighborhoods, not all weight compositions or orientations.

Proposals mix fixed-mark exact coordinate minimization, single arc flips, and occasional simultaneous two- or three-arc flips. Worsening eligible arc proposals are accepted with probability \(T/(T+\Delta H)\), implemented by an integer random draw; \(T\) decreases linearly within each restart. All candidate scores remain integers. The run made 196,608 proposals: 98,188 coordinate proposals, 88,668 single-flip proposals, 4,846 double-flip proposals, and 4,906 triple-flip proposals. It accepted 152,101, including 24,954 worsening proposals and the coordinate no-ops. Of the coordinate proposals, 88,995 were no-ops; 29 arc proposals had no eligible marked pair and were rejected.

Besides the best visited point at each size, the program preserves the best visited point satisfying \(\min_i w_i\ge\lfloor720/(4n)\rfloor\). These are the six distributed records. This support condition is an incumbent filter, not an invariant imposed on every search step.

## Retained result

The table gives exact \(H\); the converted strict margin \(9K-5N^3\) is its negative. Every entry is therefore below \(5/9\). Complete arcs, weights, marked pair, scores, template edges, numerator, and exact rational density are in the result file.

| Tournament label count | Best \(H\) | Distributed \(H\) |
| --- | ---: | ---: |
| 7 | 4,677,993 | 202,700,691 |
| 8 | 6,245,613 | 404,777,250 |
| 9 | 7,803,081 | 484,846,047 |
| 10 | 9,380,448 | 657,193,500 |
| 11 | 10,999,071 | 670,464,000 |
| 12 | 12,633,894 | 628,468,254 |

The overall best tournament has weights \((237,238,241,1,1,1,1)\), marked label \(M=2\), target \(c=3\), and \(p=240\). It produces the eight-label template with weights \((240,1,1,237,238,1,1,1)\) and density \(2553583/4608000\). Its margin is \(-4677993\). The best distributed record has tournament weights \((229,155,73,83,37,71,72)\), \(M=0,c=3,p=228\), density \(61612567/124416000\), and margin \(-202700691\). Labels are zero-based in these descriptions and in the JSON.

The concentrated incumbents approach a three-atom boundary but do not attain equality. They remain strictly positive finite templates. The distributed records give separate interior evidence; their poorer scores do not exclude other interior candidates. No theorem, zero-gap boundary, or floating improvement is being substituted for a strict counterexample.

## Resource and reproducibility

The parent observed 8 logical CPUs, 24 GiB physical memory, and load approximately 4.2. Local `uptime` gave load 3.96, 3.99, 4.10; local `ps` and `sysctl` calls were sandbox denied, with no escalation. The campaign used one standard-library Python process and no native solver or installed dependency.

The campaign cap was 20 process-CPU seconds and 45 wall seconds, within a 25-process-CPU-second task allocation. It finished the fixed work count first, using 3.018454 search CPU seconds and 3.120547 search wall seconds. Calibration used 0.045898 CPU seconds. The complete producer, including final exact receivers, recorded 3.071631 CPU seconds, 3.174025 wall seconds, and 23,674,880 peak RSS bytes. There was one producer run and no campaign rerun; independent-review usage is recorded separately in its review artifact.

Run from the repository root with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/two-mark-search.py
```

The source SHA-256 is `395b94aa8268b244c63c4071e2e2b00e1df6945231374de30fb26d7c11d6b5c2`, and the frozen result SHA-256 is `fa2efbd4e4a144efe10d91485c9bc9aff3a768b8819652320ac2f67ee936005f`. Repeating the full fixed count reproduces the mathematical data and restart history; timers and a time-censored replay on a substantially slower machine need not match. The saved source and result were frozen before the independent replay.
