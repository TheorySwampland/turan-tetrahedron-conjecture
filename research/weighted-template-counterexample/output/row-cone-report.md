# Certified row-count pilot and equality component

## Result

No counterexample has been found; the best actual verified limiting density remains exactly \(5/9\). This continuation implemented a compact complete representation of the remaining weighted row-link target and processed 128 legal count matrices with independently checked exact rejection certificates. The pilot stopped at its prescribed profile limit. It did not decide the strengthened remainder.

A separate hand proof identifies the positive homogeneous-row cone as an entire connected component of the old seed's positive equality locus. This blocks continuous positive equality deformations into nonuniform weights within a row, while leaving remote weights and disconnected equality components unresolved.

## Certified count model

The [new model](../work/row-cone.md) replaces the preceding determinant circuit with ten row counts and 74 shared threshold literals. It has **1,188 variables and 3,963 clauses**, compared with 12,478 variables and 42,117 clauses in the [preceding cofactor pilot](row-cofactor-report.md). It retains the same complete constructive scope: arbitrary positive row masses, equal weights within each of four RBRB rows, fixed old edges, one arbitrary old-pair link, and omitted outgoing repeated edges \(xxi\).

Every returned link is checked against all original and added clauses. Its five principal-support records are computed by exact Leibniz/Cramer arithmetic and independently checked using Gaussian elimination and transposed cofactor minors. Once a legal matrix \(A^*\) is certified non-improving, every entrywise smaller matrix is safe. The clause

\[
\bigvee_{r\le s}(A_{rs}>A^*_{rs})
\]

removes that entire region. Each certificate and clause is saved before the clause is added. A final exclusion would require all these arithmetic premises plus a checked proof for the strengthened CNF. The [certificate specification](../work/row-cone-certificate.md) and [source review](../work/row-cone-source-review.md) establish that contract.

All prescribed preflight controls passed, including the independent old-edge predicate on all 364 repeated old triples, count thresholds and bounds, safe and corrupted certificates, singular Gaussian arithmetic, and four tiny incremental solver calls. The pilot then returned 128 distinct matrices and certified all 128 as non-improving. The controller rechecked every saved certificate and verified the exact added clause. The 128th clause was added after the last SAT call, so the 4,091-clause final formula has no terminal SAT or UNSAT result. There was no counterexample certificate, final native proof, or proof-checker invocation.

## Equality component

For the old twelve-label seed, write

\[
F(x)=K(x)-\frac59Q(x)^3,
\qquad x_{r,c}=z_r>0.
\]

The [equality-space proof](../work/row-equality-space.md), with [independent review](../work/row-equality-space-review.md), gives an exact Fourier factorization of the transverse Hessian:

\[
D(z)=T^*\operatorname{diag}(z)T,
\qquad
\det D(z)=27z_0z_1z_2z_3>0.
\]

Thus the Hessian kernel consists exactly of the four homogeneous-row directions, or three after fixing total mass. Near every positive homogeneous equality point, a nonzero transverse perturbation strictly lowers density. The cubic remainder and a connected-component argument show that every continuous path of positive equality weights beginning there remains homogeneous within rows. This is not a global bound on every positive weight vector of the old seed and does not decide the new-label link problem.

## Resource and evidence

| Complete command | CPU second |
| --- | ---: |
| New-model preflight | 0.73 |
| 128-profile pilot, including controller audit | 1.50 |
| Mathematical total | **2.23** |

The total is within the forty-second allocation. Environment setup separately used 0.28 CPU second. The largest recorded combined peak-RSS upper bound was 71,434,240 bytes, within 200,000,000 bytes. The overlapping invocation-body total was 2.055552 seconds and is not additional cost.

Two MiniSat instances made 132 completed calls in total: four tiny preflight calls and 128 row-model calls. There was one external worker process, zero proof-checker calls, and no retry. The positive template decoder and literal receiver were not executed because no positive support was obtained. The analytic equality-component result required no mathematical program. The [execution review](../work/row-cone-execution-review.md), [artifact ledger](../work/row-cone-ledger.json), and [report review](../work/row-cone-report-review.md) retain the detailed evidence, source identities, and scope audit.

## Next decision

The representation now produces auditable legal matrices efficiently, but 128 safe regions do not decide its remaining feasibility. The saved unit scores range from 45 to 65; these scores alone say neither that the links are maximal nor that they cannot improve after reweighting.

An independently reviewed refinement is to greedily add legal pairs while preserving every count bound, including unit score at most 79, then certify the completed anchor. Row counts only increase, so strict weighted witnesses survive, existing threshold clauses remain satisfied, and a certified safe completion removes at least the original anchor's whole region. The final independent certificate needs no maximality assumption. This refinement is unimplemented; it does not guarantee a strict score increase or lower runtime and calls for a bounded calibration before a larger campaign. Simply raising the profile limit has not been assigned in this batch.

The full ordinary tetrahedron-free density counterexample remains the objective. Neither the profile sample nor the equality-component theorem completes it.
