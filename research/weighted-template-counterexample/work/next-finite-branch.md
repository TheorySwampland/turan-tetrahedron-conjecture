# Next finite branch

This calculation assumes that the independently reviewed [eleven-label saturated certificate](eleven-label/eleven-sym.json) excludes the sole \(W=247\) branch, giving \(W_{11}\le246\). The script records this as an explicit input and does not replay that certificate. It does not assume the stronger bound \(W_{11}\le244\).

The new [script](next_finite_branch.py) and [result](next-finite-branch-result.json) preserve the earlier [finite-bound transfer](finite-bound-transfer.md) unchanged. They supply exact count restrictions, every remaining sorted degree profile, and the corresponding number of additional missing distinct triples. No solver is run by this calculation.

## Strategic reduction

Write \(W=A+2T=K/3\), where \(A\) counts repeated-label edges and \(T\) counts distinct-label edges. The ordinary bound \(T_{11}\le102\), the two-star inequality, and the exclusion of \(W=247\) leave exactly three count pairs with \(W\ge245\):

| \(A\) | \(T\) | \(W\) | Degree profile count before filter | After filter |
| ---: | ---: | ---: | ---: | ---: |
| 42 | 102 | 246 | 8 | 8 |
| 43 | 101 | 245 | 2 | 2 |
| 41 | 102 | 245 | 31 | 30 |

These are branches toward the exact finite optimum; their densities already lie below \(5/9\). The cyclic eleven-label template with class sizes \((4,4,3)\) has \(K=732\), or \(W=244\). Finding a template in a remaining branch would improve this finite lower bound without constituting a counterexample to the asymptotic conjecture.

If all eight \(W=246\) profiles are excluded, one obtains \(W_{11}\le245\). If the other 32 surviving profiles are also excluded, one obtains \(W_{11}\le244\), matching the cyclic construction. Summing eleven-label restrictions of a twelve-label template gives

\[
9W+A\le12W_{11}^{\mathrm{upper}}.
\]

At \(W_{11}^{\mathrm{upper}}=246\), the three twelve-label improving count pairs are

\[
(A,T,W)=(49,136,321),\quad(50,136,322),\quad(51,135,321).
\]

The older pair \((51,136,323)\) is excluded because \(9\cdot323+51=2958>12\cdot246\). At the intermediate bound \(W_{11}\le245\), the middle improving pair is excluded as well. At \(W_{11}\le244\), all three pairs are excluded: their values of \(9W+A\) are respectively 2938, 2948, and 2940, all greater than \(12\cdot244=2928\). The resulting twelve-label bound is \(W\le320\), attained by the cyclic template with three classes of four labels. Thus a successful eleven-label finite-optimum proof would extend the rational-denominator exclusion through twelve by cloning. This conclusion remains conditional on excluding the residual branches.

## Degree and defect

An arc \(a\to b\) denotes the repeated edge \(aab\). For a sorted outgoing degree vector \(d\), put

\[
S(d)=\sum_v\binom{d_v}{2},
\qquad \delta=\binom n3-T-S(d).
\]

Each outgoing two-star forces a distinct triple to be absent, and different stars force different triples because reciprocal arcs are forbidden. Hence \(\delta\) is exactly the number of additional absent triples that are not already forced by an outgoing two-star. The selected distinct edges are the star-free triples after these additional deletions. A profile with \(\delta=0\) is therefore saturated and can be represented entirely by its pair orientations.

The profile enumeration lists all nondecreasing sequences \(0\le d_1\le\cdots\le d_n\le n-1\) with sum \(A\) and \(S(d)\le\binom n3-T\). It prunes a recursion branch only if the remaining degree sum is impossible or its balanced-degree minimum already exceeds the star budget. Thus every potential template's degree multiset is included. The enumeration does not assert that a listed degree vector is realizable by an orientation or by a legal template.

After the vertex filter below, the 40 eleven-label profiles have defect histogram

\[
\delta=0,1,2,3,4,5,6:
\qquad 12,9,8,6,2,2,1.
\]

The smallest two-profile family, \((A,T)=(43,101)\), is explicit:

| Degree multiset | \(S\) | \(\delta\) |
| --- | ---: | ---: |
| \(3^2,4^8,5^1\) | 64 | 0 |
| \(3^1,4^{10}\) | 63 | 1 |

Here an exponent denotes multiplicity. The second profile has the same degrees as the excluded \(W=247\) branch, but permits one additional missing triple; its exclusion does not follow from the saturated certificate alone.

The JSON orders the eleven-label families as \((42,102)\), \((43,101)\), and \((41,102)\). Every profile contains `outdegrees`, `star_count`, `extra_missing_triples`, exact score counts, and `ready_for_solver`. A solver may require exactly \(\delta\) additional deletions or search with at most \(\delta\): a legal solution with fewer deletions can be reduced to the exact target \(T\) by deleting more distinct edges while preserving the outgoing degrees and legality.

## Vertex restriction

The following necessary restriction removes three degree profiles across the eleven-, twelve-, and thirteen-label families. It was independently reviewed before being used as a filter.

For a vertex \(v\), let \(c_v\) be its incoming degree, and define

\[
h_v=\binom{d_v}{2}+\sum_{u\to v}(d_u-1).
\]

This is the number of forced missing triples incident with \(v\): stars centered at \(v\), and stars where \(v\) is a leaf. Let \(e_v\) count the additional missing triples incident with \(v\). Then

\[
t_v=\binom{n-1}{2}-h_v-e_v,
\quad 0\le e_v\le\delta,
\quad \sum_v e_v=3\delta,
\quad \sum_v c_v=A.
\]

If the ordinary and full bounds at \(n-1\) are \(b\) and \(U\), deleting \(v\) gives

\[
h_v+e_v\le L:=\binom{n-1}{2}-T+b,
\]

\[
2(h_v+e_v)-(d_v+c_v)\le F:=2\binom{n-1}{2}-W+U.
\]

For a possible incoming degree \(c\le n-1-d_v\), the script lower-bounds \(h_v\) by adding \(\binom{d_v}{2}\) to the sum of the \(c\) smallest values \(d_u-1\) among other vertices with positive outgoing degree. Call this lower bound \(h_{\min}(v,c)\). Every actual additional incidence satisfies

\[
e_v\le e_{\max}(v,c):=
\min\left\{\delta,\ L-h_{\min},\
\left\lfloor\frac{F+d_v+c}{2}\right\rfloor-h_{\min}\right\}.
\]

Local states with \(e_{\max}<0\) are forbidden. A small dynamic program maximizes \(\sum_v e_{\max}(v,c_v)\) subject to \(\sum_v c_v=A\). If no allocation exists, or if its maximum is below \(3\delta\), the profile is impossible. This is a sound relaxation: any actual template supplies an allowed incoming-degree allocation, and its \(e_v\) values sum to \(3\delta\). Incoming-source choices at different vertices are not required to be mutually consistent, so surviving profiles need not be realizable.

The three exclusions also have short direct explanations:

* For eleven labels with \((A,T)=(41,102)\), the profile \(3^6,4^4,7^1\) is impossible because every vertex must lie in at least \(102-75=27\) selected triples. Degree seven already forces 21 incident triples absent, leaving at most \(45-21=24\).
* For twelve labels with \((A,T)=(50,136)\), the profile \(3^1,4^{10},7^1\) is impossible. At its degree-seven vertex, the ordinary deletion bound forces \(h=21\), incoming degree zero, and \(e=0\). Then \(2(h+e)-(d+c)=35\), exceeding the full bound \(F=34\).
* For thirteen labels with \((A,T)=(59,174)\), the profile \(4^9,5^3,8^1\) similarly forces \(h=28,c=e=0\) at its degree-eight vertex, giving 48 where \(F=47\).

## Pair restriction

Deleting two vertices gives additional necessary inequalities that have not been used in the recorded profile filter or solver campaign. For distinct labels \(u,v\), the number of forced missing triples containing both is

\[
h_{uv}=(d_u-1)\mathbf1_{u\to v}
+(d_v-1)\mathbf1_{v\to u}
+\sum_{i\notin\{u,v\}}\mathbf1_{i\to u}\mathbf1_{i\to v}.
\]

The three terms count stars centered at \(u\), at \(v\), and at a third label. They do not overlap because each triple supports at most one outgoing two-star. Let \(e_{uv}\) count additional missing triples containing both labels. The selected distinct-triple codegree is \(n-2-h_{uv}-e_{uv}\), and the number of missing triples meeting at least one of the two labels is

\[
B_{uv}=h_u+h_v-h_{uv}+e_u+e_v-e_{uv}.
\]

Put \(J_n=2\binom{n-1}{2}-(n-2)\), the number of potential distinct triples meeting the pair. After deleting \(u,v\), the distinct-edge count is exactly \(T-J_n+B_{uv}\). Thus an ordinary bound \(b_{n-2}\) gives

\[
B_{uv}\le J_n-T+b_{n-2}.
\]

Write \(a_v=d_v+c_v\) for the number of oriented pairs incident with \(v\), and let \(q_{uv}=1\) if their pair is oriented and zero otherwise. Deleting both labels removes exactly \(a_u+a_v-q_{uv}\) repeated edges. A full bound \(U_{n-2}\) therefore gives

\[
2B_{uv}-(a_u+a_v-q_{uv})\le2J_n-W+U_{n-2}.
\]

For eleven labels, \(J_{11}=81\), \(b_9=54\), and \(U_9=135\), so the three residual families satisfy:

| \((A,T,W)\) | Upper bound on \(B_{uv}\) | Upper bound on \(2B_{uv}-(a_u+a_v-q_{uv})\) |
| --- | ---: | ---: |
| \((42,102,246)\) | 33 | 51 |
| \((43,101,245)\) | 34 | 52 |
| \((41,102,245)\) | 33 | 52 |

These identities and inequalities were independently checked algebraically. They provide concrete additional constraints for future runs on the unresolved profiles; their derivation supplies no further profile exclusion by itself.

## Twelve- and thirteen-label branch

The recorded profiles and defect distributions after filtering are:

| \(n\) | \(A\) | \(T\) | \(W\) | Profile count | Defect histogram \(\delta:\text{count}\) |
| ---: | ---: | ---: | ---: | ---: | --- |
| 12 | 49 | 136 | 321 | 50 | \(0:13,1:11,2:9,3:6,4:4,5:3,6:2,7:1,8:1\) |
| 12 | 50 | 136 | 322 | 13 | \(0:5,1:3,2:2,3:2,4:1\) |
| 12 | 51 | 135 | 321 | 3 | \(0:2,1:1\) |
| 13 | 59 | 174 | 407 | 40 | \(0:13,1:8,2:7,3:6,4:3,5:2,6:1\) |
| 13 | 60 | 174 | 408 | 6 | \(0:3,1:2,2:1\) |

The three profiles for \((n,A,T)=(12,51,135)\) are \(3^1,4^7,5^4\) and \(4^{10},5^1,6^1\), both saturated with \(S=85\), and \(4^9,5^3\), with \(S=84\) and one additional missing triple.

## Updated scan

With \(W_{11}\le246\), the full integer relaxation gives \(W_{12}\le322\). Its bounds for thirteen through twenty labels remain, respectively,

\[
408,\ 512,\ 632,\ 770,\ 926,\ 1102,\ 1300,\ 1520.
\]

None of these bounds excludes a strict improvement beyond eleven labels. The script includes every smaller ordinary restriction and every earlier full restriction, exactly as in the historical scan, and separately records the unproved stronger scenarios \(W_{11}\le245\) and \(W_{11}\le244\). The ordinary finite inputs remain literature dependent.

## Reproduction

From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project research/weighted-template-counterexample/work/next_finite_branch.py --output research/weighted-template-counterexample/work/next-finite-branch-result.json
```

The recorded generation took 0.10 seconds using the Python standard library. No native solver, certificate checker, or historical-file modification is performed. All branch lists and inequalities are necessary restrictions, and all stronger finite bounds are explicitly conditional on successful future branch exclusions.
