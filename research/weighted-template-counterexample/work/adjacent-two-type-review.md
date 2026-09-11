# Independent review of the two-type reduction

## Verdict

PASS on 2026-09-12. The [final note](adjacent-two-type.md), [checker](adjacent-two-type-check.py), and [result](adjacent-two-type-result.json) establish twelve actual-template exclusions, the stated conditional reductions, and the exact obstruction to the collapsed marked-score estimate. No mathematical or implementation issue remains from this audit.

The unconditional theorem concerns actual legal templates with exactly two adjacent missing pairs and one of the twelve listed pairs of positive tail incidence types. It allows arbitrary finite support and arbitrary orientations within and between the types. It does not assert that the formal partition relaxation excludes those twelve support choices. Sixteen actual two-type families remain outside this unconditional result.

The completion arguments first discard zero-weight labels. If a core label disappears, the positive support already has at most one missing pair. All subsequent divisions and positive-core branch conditions therefore have their stated domains.

## Structural proof

The retained-blocker formula was checked directly: adding \(i\to j\) contributes \(3w_i^2w_j\), while deleting its retained blockers costs \(6w_iw_j\sum_k w_k\). No other new legality condition appears. This proves the eleven safe-addition families and the three weighted completion screens.

For \(000/101\), the optimally repaired objective is symmetric under exchanging \(x,z\), except for \(3y^2z\). Arranging \(z\ge x\) therefore does not decrease density. A shared repair permits \(b\to a\); a private optimum can choose \(ab\) or \(ac\), whose deleted faces are precisely the blockers of the corresponding \(a\)-source addition. The conclusion includes ties and gives the twelfth family.

The five stated shared-repair exclusions were checked with their necessary hypothesis intact. The affine \(a,c\) transfer keeps the shared face deleted throughout the segment; it need not remain the minimum-cost repair at intermediate weights. This is sufficient because that fixed repaired template remains legal. For arbitrary nonsaturated templates with the shared face absent, omitted eligible \(ac\)-tail faces instead make the transfer convex.

The two further swap identities have the correct signs and flow direction. In \(001/101\), \(W\) means \(A_{101,001}\), and the bracket is

\[
y^2+h_{001}(x+z+2y)-Q_{001}-2W.
\]

The code's variable `outward` denotes the opposite flow, so it correctly substitutes \(h_{001}h_{101}-\texttt{outward}\) for \(W\). The private-face and shared-face qualifications in both conditional families are preserved. A second analyst independently confirmed these arguments and the complete list of twelve excluded pairs.

## Collapsed estimate

For \(000/111\), direct counting verifies \(F^*=F_T+3yz(2x+y-2v)\). The AM–GM maximization gives exactly \(4(s-v)_+^3/9\), with the stated maximizing core distribution. The endpoint argument for \(s\le v\) and the weighted completion argument for \(s\ge7v\) follow without a cross-flow assumption.

In the collapsed tournament, the marked label's score is \(v\), and the remaining weighted score sum is \(su+(t^2-q)/2\). Thus conditional Jensen yields the displayed \(S_{\rm cond}\), with the rational moment envelope \(M_*\). Taking its maximum with the separately established stability bound is valid even if the two equality conditions are incompatible. The final note correctly uses the optimal coefficient \(5/4\), cites its separate proof, and identifies \(3/4\) as the baseline used in the diagnostic grid.

The rational envelope \(M_*\) is not generally the exact radical minimum of the third moment. At the retained diagnostic point there are two tail atoms, so the active \(k=1\) support is exact. The final source and result use wording that preserves this distinction.

The added marked-tournament equivalence also passes independent review. Splitting a marked vertex's remaining labels into its in- and outneighbors produces exactly the \(000/111\) incidence groups, and the optimized replacement core gives \(\max F^*=N^3-S+4(s-d_{\rm mark})_+^3/9\). If both groups are positive and \(s>d_{\rm mark}\), the maximizing core has three positive weights, so the converse implication uses the stated two-type family directly. For \(s\le d_{\rm mark}\), the target is the existing tournament bound. A zero-weight marked vertex or an empty group is handled by the existing matching or sole-type result, or by adding vanishing positive weights and taking a finite-dimensional limit. Thus the equivalence includes its boundary cases. The marked inequality itself remains explicitly unproved; this addition establishes a reformulation, not a further exclusion.

### Conditional-moment minimizer

The new three-branch formula for \(q\) was independently derived. Set

\[
\rho=\frac q{t^2},\qquad \alpha=\frac{su}{t^2},\qquad
c=\frac{u^2+v^2}{t^2}\in[1/2,1].
\]

After dividing by \(t^3\), the function being minimized is

\[
f(\rho)=m(\rho)+3\left(\alpha+\frac{1-\rho}{2}\right)^2,
\qquad m(\rho)=\frac{M_*(t,q)}{t^3}.
\]

On the reciprocal interval with active support \(k\), the slope of \(m\) is \(1/k+1/(k+1)\). These slopes increase with \(\rho\), so \(f\) is convex. For \(k\ge3\), its derivative is at most \(-5/12-3\alpha<0\); hence a minimum cannot lie below \(1/3\). On the two remaining intervals,

\[
f'(\rho)=
\begin{cases}
\frac32\rho-\frac23-3\alpha,&1/3<\rho<1/2,\\
\frac32\rho-3\alpha,&1/2<\rho<1.
\end{cases}
\]

The first stationary point is \(4/9+2\alpha\), reaching \(1/2\) at \(\alpha=1/36\). The derivative jump at \(1/2\) gives the middle case until \(\alpha=1/4\). Above that value the stationary point is \(2\alpha\), clipped at \(c\). Since \(c\ge1/2\), no earlier branch needs clipping. This proves the displayed formula for every permitted mass triple, including the branch endpoints.

It minimizes the conditional-moment expression alone. Neither the note nor this review claims that it minimizes the maximum with the stability term.

### Exact diagnostic

Independent fraction arithmetic reproduces the excess \(1/30375\), the equality of the conditional bound and the \(5/4\) stability bound at \(4501/10125\), and the omitted conditional-variance energy \(16/2025\). The latter subtracts from the weak upper value to give the actual density \(16636/30375=5/9-239/30375\).

The saved five-label edge set was checked separately on all 70 four-label multisets. Its exact numerator is 49,908 at denominator 45. The two singleton types have exact individual score energies, so the example is not a false positive of the full singleton partition. It is an obstruction to the explicitly weaker collapsed estimate.

## Implementation and count

The complete source was read, including the general core polynomial, repair selection, completion witnesses, fixed tail-orientation lists, diagnostic minimizer, and provenance record. The final exact replay reproduces every saved field except measured resources. The review also minimized the two relevant convex pieces independently at all 154 diagnostic grid points; each agreed with the chosen \(q\).

| Check | Count |
| --- | ---: |
| Symbolic swap identity | 3 |
| Shared-repair affine identity | 3 |
| Core-optimization identity | 2 |
| Orientation and weight fixture | 1,248 |
| General core-formula comparison | 1,248 |
| Original and completed multiset predicate | 368,256 |
| Safe \(a\)-source addition | 624 |
| Safe \(c\)-source addition | 520 |
| Private \(ab\) completion | 44 |
| Private \(ac\) completion | 26 |
| Shared-face completion | 34 |
| Weight interchange | 26 |

The five completion counts sum to 1,248. The separate realization adds 70 multiset checks. The orientation fixtures are exhaustive only for the stated \(1+1,1+2,2+1\) tail sizes; the \(2+2\) case uses the eight documented codes. The universal exclusions follow from the structural proofs rather than those finite examples.

## Source record

All final producer dependency hashes match the reviewed files. The final note, including the subsequently reviewed marked-tournament equivalence, has SHA-256 `eed24ea99f1e925d4c130d884e767c5b40c64ab9597662a141e04729fc2747ba`; the final result has SHA-256 `dfc0dd4abf80549c3b043e540e5f202afc114ba6218c1717e9037dc1141bdd48`.

| File | SHA-256 |
| --- | --- |
| `adjacent-two-type-check.py` | `e677581e09756f47c3c57e1ae2e41c8edadc4896130eabb1d2a1004c3387d478` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| `missing-pair.md` | `7bdfeeb7b4281321e36d7622504d4c9f874826be6334b8df6bfda5bbe2f23726` |
| `matching-theorem.md` | `5b8eff8b0d7f1e25ceeda1e4236b217944e99481382ff4f5e5a89e0fc0835e74` |
| `tail-moment-bound.md` | `177fc213df55491d449d2c70fabc9bf9a9d16580b53f5378a51f7dff7bd11a73` |
| `adjacent-one-type.md` | `75ef2c2dbfaa64c1654c62a2f7710dbcb9fad1600efce0c54b9c7bd97d3dcc73` |
| `tournament-moment-frontier.md` | `b883f4fa9835461cd3136001d29f5d8e5f1f7d2cef930a1cabdf62ba103de023` |

After the numerical replays, the frontier note received two documentation edits: a durable independent-review link and precise zero-mass API wording. The producing agent inspected both changes; no theorem, formula, or program changed. A documentation-hash reconciliation updated only that dependency hash in the saved result, from `94334333432851f737929a47f7ba92f6375ed35b1ff61311b6538ba27c5469f1` to the value above, and refreshed this review's result hash. All dependency hashes were checked against the current files. The numerical payload and every previously measured resource value were preserved, and no numerical replay was rerun for this reconciliation.

## Resource and reproduction

The initial independent replay used 0.265013 CPU seconds. After the final terminology and stability-reference update, the final replay used 0.270559 CPU seconds and 25.53125 MiB peak resident memory. The additional independent exact minimization and realization checks used 0.007651 CPU seconds and 20.28125 MiB peak resident memory. Their recorded computation totals approximately 0.543223 CPU seconds, within the review allocation. No new campaign, stochastic proposal, native solver, or dependency was used. The reviewer added only this new note and made no commit.

Reproduce the final exact record into a separate temporary file:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-two-type-check.py --output /private/tmp/adjacent-two-type-review-final.json
```

Compare the parsed output with the saved result after omitting only the `resource` field. Those measurements may vary between runs.
