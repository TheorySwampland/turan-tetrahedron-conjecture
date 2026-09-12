# Review of coefficient two for single-pair variance

## Result

PASS. Two independent analytic reads pass the [coefficient-two theorem](pair-variance-coefficient.md). The [independent verifier](pair-variance-coefficient-review.py) also passes the complete geometric cover and every selected quartic coefficient. Its [result](pair-variance-coefficient-review.json) records the exact counts, scalar checks, hashes, and resources.

Consequently every legal template with exactly one missing pair, nonnegative weights of total \(N>0\), paired-part second moment \(Q\), and unnormalized outgoing-score variance \(V\) satisfies

\[
\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2+2V.
\]

This covers arbitrary finite support and real weights under the stated nonnegativity condition. It neither asserts optimality of the coefficient nor extends the statement to arbitrary missing matchings. The unrestricted quantitative designated-arc target remains open.

## Analytic bridge

Normalize total mass to one. The prior saturation identity reduces the theorem to \(C+V\ge0\), with \(C=r-q+2/9\). At most one heavy part gives \(C\ge0\). For two heavy parts \(a=1/3+x\), \(b=1/3+y\), put \(\tau=x+y\) and retain arbitrary splitting of the light mass. The established moment estimate gives \(C\ge-3xy\tau\).

For uniform heavy incidence, conditional Jensen gives \(V\ge4\tau^2b/[9(1-b)]\). Independently expanding the primary square identity gives

\[
4\tau b-27xy(1-b)
=18y^2-14\tau y+\frac43\tau+27xy^2.
\]

Its square decomposition and \(\tau\le1/3\) imply the positive remainder \(23\tau/54\). Since \(\tau>0\), this proves \(V>3xy\tau\). The verifier checks both the decomposition and its endpoint remainder by exact polynomial coefficients.

For mixed incidence, the three score intervals and the weighted pair-variance identity give \(V\ge\mathcal Q/W\). Centering just the two missing endpoints independently gives \(V\ge szG^2/a\). Hence either

\[
P_0=9\mathcal Q-27Wxy\tau\ge0
\quad\text{or}\quad
P_1=szG^2-3axy\tau\ge0
\]

proves \(V\ge3xy\tau\). These two lower bounds are never added. The denominators satisfy \(a\ge1/3\), \(W\ge2/3\) on the closed certificate domain, including zero endpoints and zero heavy excess. The variance argument, the light-moment estimate, and the coefficient signs therefore combine with no boundary gap. Saturation dominates every legal distinct-edge subset, and homogeneity gives the stated factors of \(N\).

The incoming estimate gives coefficient \(2su/(s+u)\), so the sufficient threshold is exactly \(z\le2su/[3(s+u)]\). Positive \(z\) excludes \(u=0\) there. The moment-square term gives strictness when \(Q\ne N^2/3\); at equality the preceding strict small-part-moment theorem applies. No heavy-part restriction is needed for this corollary. The earlier coefficient-three incoming theorem remains stronger on its own domain.

## Independent certificate

The verifier imports no producer module. It explicitly reuses the geometric functions of the earlier [independent verifier](pair-variance-extension-review.py), whose hash is pinned in the new result. Those functions reconstruct the four sign-cell vertices by Cramer's rule, the facet boundaries by planar convex hulls, and a covering fan through interior cell and facet centers.

The new verifier reconstructs longest-edge bisection trees from those roots. It allows either longest edge when lengths tie, checks positive volumes and exact half-volume children, and consumes every stored terminal leaf once. The geometry establishes disjoint interiors and complete coverage; a volume sum alone is not used to infer coverage. All four sign choices must be present, with no pending or unresolved leaf.

Each leaf's selected polynomial is independently expanded as products of four affine forms in barycentric coordinates. A positive common denominator, including the constant \(1/3\), is cleared to its fourth power. Every ordinary degree-four monomial coefficient is checked, including zeros. Their signs agree with normalized Bernstein coefficient signs because the intervening multinomial factors are positive.

| Cell | Root | Final leaf | \(P_0\) leaf | \(P_1\) leaf | Volume |
| --- | ---: | ---: | ---: | ---: | --- |
| \(s\le h,\ s\le G\) | 16 | 34 | 27 | 7 | \(5/972\) |
| \(s\le h,\ s\ge G\) | 12 | 12 | 10 | 2 | \(1/972\) |
| \(s\ge h,\ s\le G\) | 24 | 49 | 36 | 13 | \(23/1944\) |
| \(s\ge h,\ s\ge G\) | 22 | 22 | 20 | 2 | \(13/1944\) |
| Total | 74 | 117 | 93 | 24 | \(2/81\) |

There are 43 binary subdivision nodes, so \(74+43=117\) terminal leaves and \(43+117=160\) checked nodes, matching the producer. The 117 selected quartics have 4,095 coefficients: 3,881 positive and 214 zero. The total volume agrees with the independently integrated domain. Coverage includes all dividing planes and the boundaries \(x+y=0\), \(x+y=1/3\), \(s=0\), and \(s=a\).

## Scalar obstruction

The initial unsuccessful shortcut is preserved separately from the complete certificate. At

\[
(x,y,s)=(11/96,1/16,19/96),
\]

the independent rational calculation reproduces

\[
P_0=-\frac{2639}{4718592}<0,
\qquad
P_1=\frac{16081}{14155776}>0.
\]

Thus the second bound covers this obstruction to the first sufficient quartic. Both positive gaps involving the heavy singleton are \(4/96\); attaining their separate interval minima would require its score to equal both \(s\) and \(s+h\), with \(h=15/96>0\). The discarded estimate loses that compatibility. This is not an actual template, an execution failure, or a counterexample to the theorem. The initial incomplete geometry is not used to establish the refined cover.

## Resource and provenance

The first and only independent execution passed in 0.098963 total process CPU seconds with 27,607,040 bytes peak RSS, within the allocated five CPU seconds and 200 MB. The timer includes interpreter startup and imports; final JSON export and subsequent metadata work are outside its measurement. There were no failed or discarded runs, theorem searches, native solvers, or additional numerical probes. The two analytic reads required no execution. No producer artifact was modified. The final primary note was read after its status update and agrees with this review, including the aggregate producer-and-verifier measurement of 0.667279 CPU seconds.

| Artifact | SHA-256 |
| --- | --- |
| [Final primary proof](pair-variance-coefficient.md) | `e6f97de3e308a75b03e0d309dee56fe795c9f22502237c0e1c1145206b277fae` |
| [Independent verifier](pair-variance-coefficient-review.py) | `994b6eea6657323d86c22b7556b580c5ecfac2ee34b4f75083a23bddb4dc3588` |
| [Independent result](pair-variance-coefficient-review.json) | `1c13f1f11113223b99d632eb651b249f7b5b60425c744b4bf1b41db0423bc6e3` |
| [Initial producer](pair-variance-coefficient.py) | `4255a1d0806f90fb32862bdac6be3c743b992e59a6db9ce342b41f4bc8493ffd` |
| [Initial record](pair-variance-coefficient.json) | `1152b29884c80a80ff4adc572b8a0fec720b1e3f38aedaaa606ba206d37ef5b8` |
| [Refined producer](pair-variance-coefficient-refined.py) | `9ed7cabec465cfeafe234f2bd82361f9407eff4e15e6f20d8d189afdf5b03f42` |
| [Refined record](pair-variance-coefficient-refined.json) | `318e3d18995b40b3eac1533e1022d39d9356d30e405ff2b015a5df159ad421e8` |

The result additionally pins the earlier geometric producer and independent geometry helper. All producer source references agree with their records, and every input hash was rechecked after verification. Only the independent geometry helper is imported.

From the repository root, replay into a fresh path to preserve every frozen record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-coefficient-review.py --output <fresh-review-json>
```
