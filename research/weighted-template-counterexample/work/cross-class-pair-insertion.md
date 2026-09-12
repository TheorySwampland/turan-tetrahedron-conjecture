# Two reverse distinct insertions across classes

## Result

The two-edge insertion family considered here cannot exceed density \(5/9\), at arbitrary finite nonnegative weights and under any old-edge deletion repair. The result applies to the cyclic baseline with exactly the new distinct triples

\[
ade\quad(AAC),\qquad abc\quad(ABB),
\]

where \(a,d\in\mathcal A\), \(b,c\in\mathcal B\), and \(e\in\mathcal C\) are five distinct labels. Cyclic relabeling and exchanging the two inserted edges cover the corresponding placements in the other macroclasses.

The two new edges share only one vertex, so the [common-pair theorem](distinct-insertion-frontier.md) does not directly cover their union. Their repairs do share old \(ABC\) edges. An exact cost formula nevertheless has two convex weight directions that reduce the family to single insertions or at most six positive groups. This is a complete family exclusion, not a failed weight search. It does not cover additional inserted edges or every two-edge pattern.

The [independent review](cross-class-pair-insertion-review.md) verifies the full obstruction list and both convex reductions; a second analyst independently challenged the argument. The [program](cross-class-pair-insertion.py) and [result](cross-class-pair-insertion-result.json) retain six fixed examples, their minimum repairs, complete group maps, and exact three-leaf convex certificates. No strict counterexample was found or claimed.

## Weight and group

Use the cyclic baseline with macrotypes \(AAB,BBC,CCA,ABC\). Let the distinguished weights be

\[
w_a=x,\quad w_d=y,\quad w_b=u,\quad w_c=v,\quad w_e=z.
\]

Write the residual class masses as \(\alpha,\beta,\gamma\). Thus

\[
A=x+y+\alpha,\qquad B=u+v+\beta,\qquad C=z+\gamma.
\]

The baseline numerator and total weight are

\[
K_0=3A^2B+3B^2C+3C^2A+6ABC,\qquad N=A+B+C.
\]

The [three-label bound](structure.md) gives \(K_0\le5N^3/9\). A positive change from an unbalanced baseline does not by itself exceed this threshold.

An optimal uniform repair has the eight groups, in the program's order,

\[
(a,d,\mathcal A_{\rm res},b,c,\mathcal B_{\rm res},e,\mathcal C_{\rm res}).
\]

The two protected group triples are \(016\) and \(034\). Every distinguished group is a singleton. Labels within a residual class have identical repaired incidence, including repeated-label edges; the stated optimal uniform repair deletes no edge containing two residual labels from the same group. Consequently the fine template is a genuine pullback and its density polynomial is preserved.

## Complete repair clause

No four-position multiset contains both new triples: their union has five labels. Every new violation therefore contains exactly one of them.

The insertion \(ade\) gives:

* For every \(q\in\mathcal B\), the old-edge clause \(\{adq,aeq,deq\}\).
* On the repeated quartet \(adee\), the clause \(\{aee,dee\}\).

The insertion \(abc\) gives:

* For every \(r\in\mathcal C\), the clause \(\{bcr,abr,acr\}\).
* On the repeated quartet \(aabc\), the clause \(\{aab,aac\}\).

For either inserted edge, a fourth label in its doubled macroclass leaves an absent internal face. A different label in its opposite macroclass leaves the corresponding uninserted reverse triple absent. Repeating an endpoint in the doubled class leaves an absent internal or reverse repeated face. Repeating the opposite-class endpoint is exactly the listed reciprocal clause. These cases exhaust all four-position multisets.

Only three clauses share deletion variables:

\[
\{adb,aeb,deb\},\quad
\{adc,aec,dec\},\quad
\{bce,aeb,aec\}.
\]

They arise from \(q=b,c\) and \(r=e\). The shared old edges are \(aeb\) and \(aec\).

Put

\[
L=y\min(x,z),\qquad V=xz,\qquad
k=\min(L,V),\qquad \ell=\min(uv,xu,xv).
\]

After dividing the distinct-edge weights by six, the two private choices in the first two clauses cost \(uL,vL\); the shared choices cost \(uV,vV\); and the remaining edge \(bce\) costs \(uvz\). The exact coupled minimum is

\[
\boxed{\quad
M=\min\{uvz+(u+v)L,\ uV+vL,\ vV+uL,\ (u+v)V\}.
\quad}
\]

These four possibilities correspond to choosing \(bce\) and both private edges, one shared edge and the other private edge, or both shared edges. Equivalently,

\[
M=(u+v)k+
\min\{uvz,(V-L)_+\min(u,v)\}.
\]

The residual successor clauses cost \(6\beta k\) and \(6\gamma\ell\). The reciprocal clauses cost \(3z^2\min(x,y)\) and \(3x^2\min(u,v)\). All these old-edge sets are disjoint from one another and from the coupled component. A uniform minimizing choice in each residual class is possible because every label contributes its weight times the same coefficient comparison.

Hence the exact optimal numerator change is

\[
\boxed{
\begin{aligned}
\Delta={}&6xyz+6xuv-6\beta k-6\gamma\ell\\
&-3z^2\min(x,y)-3x^2\min(u,v)-6M.
\end{aligned}}
\]

The literal clauses also prove that this repair is sufficient: they remove every newly complete four-multiset, while deletions cannot introduce another violation. Every other old-edge repair has numerator at most \(K_*=K_0+\Delta\).

## Convex reduction

Fix all weights except \(y,\alpha\), and write \(Y=y+\alpha\). Vary \(y\) in \([0,Y]\), setting \(\alpha=Y-y\). Macroclass totals remain fixed, so \(K_0\), \(N\), and the target threshold are constant.

The gain is affine in \(y\). The costs \(k=\min(y\min(x,z),xz)\) and \(\min(x,y)\) are concave. Each of the four expressions defining \(M\) is affine in \(y\), so their minimum is concave too. The other costs are constant. Therefore \(K_*\) is convex on this whole segment.

At \(y=0\), only the insertion \(abc\) has positive weight. Here

\[
M=z\ell,
\]

and the formula is exactly its single-insertion optimum with successor mass \(z+\gamma\). It is excluded by the preceding fixed-pair theorem; alternatively its uniform repair compresses directly to six groups. The other endpoint has \(\alpha=0\).

At that endpoint, fix every weight except \(u,\beta\), and put \(U=u+\beta\), \(\beta=U-u\). The gain and the term \(-6\beta k\) are affine in \(u\). Each remaining variable cost,

\[
\ell=\min(uv,xu,xv),\qquad
\min(u,v),\qquad M,
\]

is a minimum of affine functions of \(u\). Hence \(K_*\) is convex on \([0,U]\) as well.

At \(u=0\), only \(ade\) remains on positive support; now \(M=vk\), and its full successor cost is \(6(U+v)k\). This is again the exact single-insertion optimum. At \(\beta=0\), only

\[
a,d,b,c,e,\mathcal C_{\rm res}
\]

can have positive weight. The [complete six-label theorem](six-label-complete.md) applies. Both endpoints lie at or below \(5N^3/9\), so both convex segments do as well.

More explicitly, when \(Y,U>0\), the initial optimum is bounded by three boundary numerators with coefficients

\[
\lambda_0=\frac{\alpha}{Y},\qquad
\lambda_1=\frac{y}{Y}\frac{\beta}{U},\qquad
\lambda_2=\frac{y}{Y}\frac{u}{U}.
\]

The coefficients are nonnegative and sum to one. The boundary states are

\[
\begin{aligned}
P_0&=(x,0,Y,u,v,\beta,z,\gamma),\\
P_1&=(x,Y,0,0,v,U,z,\gamma),\\
P_2&=(x,Y,0,U,v,0,z,\gamma),
\end{aligned}
\]

in the eight-group program order. Thus

\[
K_*\le\lambda_0K_*(P_0)+\lambda_1K_*(P_1)
+\lambda_2K_*(P_2)\le\frac59N^3.
\]

The first two boundary repairs have equal-score compressed single-insertion certificates on six and five groups; the last has at most six positive groups. If \(Y=0\) or \(U=0\), one insertion is already zero-weight and the single-insertion bound applies directly. Zero-weight repair obligations cannot raise the optimized numerator. No existence of a global maximizing weight vector is assumed.

## Exact fixture

Six predetermined weighted examples exercise every coupled branch, a tie, and a nonuniform eleven-label pullback. Each minimum repair is compared with the frozen literal four-multiset hitting-set routine. The largest cache has 13 states. This is not a scan of independent weights.

| Fixture | Optimal \(\Delta K\) | Final \(9K-5N^3\) | Three-leaf convex slack |
| --- | ---: | ---: | ---: |
| Private choices and \(bce\) | \(-36\) | \(-1373\) | \(0\) |
| Shared \(aeb\) | \(-48\) | \(-675\) | \(0\) |
| Shared \(aec\) | \(-48\) | \(-675\) | \(3\) |
| Both shared edges | \(90\) | \(-5206\) | \(44/3\) |
| Coupled branch tie | \(-36\) | \(-779\) | \(4\) |
| Balanced nonuniform pullback | \(-108\) | \(-972\) | \(87/2\) |

The positive local change \(90\) does not pay the initial baseline deficit. All six final absolute margins are strictly negative. Every record retains the original and grouped certificates, all repair clauses and deletions, the chosen core option and its four costs, the intermediate transfer, all three boundary certificates, reduced certificates on at most six labels, exact convex coefficients, and the final convex slack.

The eleven-label example groups as

\[
(0,1,2,2,3,4,5,5,6,7,7)
\]

with weights \((2,1,1,2,1,2,1,2,2,1,3)\). Each macroclass has total weight six. The fine and grouped repaired edge sets have exactly the same numerator and pass the full repeated-position receiver.

The analytic proof establishes the arbitrary-weight bound for this specified family. The fixed examples validate the implementation, literal clauses, and concrete boundary certificates; they are not exhaustive evidence over weights.

## Review and resource

The [independent review](cross-class-pair-insertion-review.md) covers the complete proof and the separate retained-state replay. It distinguishes formula verification from any rerun of the producer's hitting-set calculation. The two analytic reviewers used no mathematical execution.

The producer passed on its first invocation. It recorded 0.061328 process CPU seconds before export and 26,673,152 bytes peak RSS. The full external command report gave 0.06 user plus 0.01 system seconds at hundredth-second precision, with 28,000,256 bytes maximum RSS. The internal counter includes process startup through its measurement, excluding subsequent JSON export and teardown; the external timing includes the `uv` wrapper.

The independent replay also passed on its first invocation. It checked 60 receiver occurrences covering 17,134 four-multisets, or 48 distinct weight-and-edge certificates covering 12,763 multisets after exact deduplication. These include all six originals, all 24 intermediate and boundary points, 12 reduced single-insertion leaves, and six positive-support reductions. It independently verified the 210 grouped clauses, six convex certificates, and all dependency hashes without rerunning the producer or hitting-set optimizer.

The review recorded 0.073955 process CPU seconds before export and 27,934,720 bytes peak RSS. Its external command reported 0.07 user plus 0.02 system seconds, with 28,016,640 bytes maximum RSS. The available internal CPU subtotal is 0.135283 seconds before the two exports and teardowns. External wrapper times measure a different interval and are not added to that subtotal.

The producer installs a two-second soft CPU guard and three-second hard limit before substantive local imports; the reviewer installs a one-second hard limit before substantive imports. Their configured hard-limit sum is four seconds within the five-CPU-second, 200 MB, single-worker allocation. Memory is checked against observed peak RSS rather than enforced by a memory resource limit. The producer's error recorder covers the main invocation after imports and state initialization; it is not claimed to catch earlier import failures. The reviewer records failures from its local helper import onward, after initial standard-library imports. Both first invocations passed, with no failed, repeated, or censored mathematical runs. The [resource ledger](cross-class-pair-insertion-ledger.json) retains the exact commands, timers, and hashes. There was no parameter campaign, external solver, dependency installation, or edit to an earlier source/result.

From the repository root, reproduce the fixed producer with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/cross-class-pair-insertion.py
```

This overwrites only the new result JSON. No numerical weight reoptimization remains necessary for this family: the convex reduction closes it. The full strict-counterexample objective remains open beyond the specified insertion pattern.
