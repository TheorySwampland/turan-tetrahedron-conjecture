# Correlated cyclic lift preflight

Status: elementary analytic preflight, followed by the single authorized independent literal receiver replay recorded at the end. No literature search was used. The full `ENTRY.md` and `input/statement.md` were read. This note concerns a restricted construction mechanism and does not settle the Turán conjecture.

## Model

Let three macroclasses have masses \(a,b,c\), with \(a+b+c=1\), and orient them \(A\to B\to C\to A\). Include every triple meeting all three macroclasses. Include no cross triple of type \(XXZ\) unless \(Z\) is the successor of \(X\). For each outside color \(y\) in the successor of \(X\), choose a pair graph \(L_y\) on the normalized probability space of \(X\), and include \(x_1x_2y\) precisely when \(x_1x_2\in L_y\). Let \(H_X\) be the internal 3-graph in \(X\).

For finite weighted templates, use the corresponding blow-up probability space. A graph may be constant on each pair of label cells, including within a single cell. All densities below are probabilities for independent ordered samples; diagonals of individual ordinary vertices have measure zero.

The exact tetrahedron condition is:

* Each \(H_X\) is \(K_4^{(3)}\)-free.
* Every edge of \(H_X\) contains a missing pair of every \(L_y\) for \(y\) in the successor class.

To see sufficiency, a four-set wholly in one macroclass uses the first condition; a distribution \(3+1\) in an allowed direction uses the second. In the reverse direction all triples with two vertices in the majority class and one in the minority class are absent. A distribution \(2+2\) has an absent cross direction. In a distribution \(2+1+1\), one of the two triples using the doubled class has the forbidden cross direction.

## Outside-color averaging

Fix the internal \(H_X\), its vertex weights, and the macroclass masses. Every \(L_y\) belongs to the same feasible set

\[
\mathcal L(H_X)=\{L: E(H_X)\cap K_3(L)=\varnothing\}.
\]

The cross-edge contribution is linear in the weighted average of the pair densities of \(L_y\). Therefore a graph maximizing pair density in \(\mathcal L(H_X)\) can replace all the \(L_y\) simultaneously without decreasing density or changing any other tetrahedron condition. For finite color sets the maximum exists; the same assertion holds with a supremum in a general measurable setting.

Thus correlation between outside color and pair graph adds no extremal power within this cyclic-only scheme. This conclusion does not require symmetrizing the vertices inside \(X\).

Write \(h_X\) for the internal triple density, and \(\delta_X=1-\ell_X\) for the missing-pair density of a common graph. The total density is

\[
d=6abc+3\sum_{\mathrm{cyc}}a^2b(1-\delta_A)+\sum_{\mathrm{cyc}}a^3h_A.
\]

Relative to the cyclic construction with full pair links and empty internal hypergraphs, the change is

\[
\Delta d=\sum_{\mathrm{cyc}}a^2(ah_A-3b\delta_A).
\]

## Internal tradeoff

Consider one normalized macroclass, and write \(D=L^c\), \(\delta=\mathbb E D_{12}\), and \(h=\mathbb E H_{123}\). Let

\[
d_D(x)=\int D(x,y)\,dy,
\qquad r=\mathbb E d_D(x)^2,
\qquad t=\mathbb E[D_{12}D_{13}D_{23}].
\]

The support condition says that \(H_{123}=1\) implies at least one of \(D_{12},D_{13},D_{23}\) is 1. Inclusion-exclusion consequently gives

\[
h\le 3\delta-3r+t\le3\delta-2r\le3\delta-2\delta^2.
\]

The first simplification uses \(t\le r\); the second is Jensen's inequality. In particular, \(h\le3\delta\).

### Sharp linear coefficient

No universal bound \(h\le c\delta\) with \(c<3\) is possible. Take a subpart \(S\) of mass \(s\), let \(D\) consist of all pairs inside \(S\), and let \(H\) consist of triples with exactly two vertices in \(S\). Then

\[
\delta=s^2,
\qquad h=3s^2(1-s)=3\delta-3\delta^{3/2}.
\]

This \(H\) is tetrahedron-free: a four-set with respectively \(0,1,2,3,4\) vertices in \(S\) has respectively \(0,0,2,3,0\) edges. In particular \(h>2\delta\) for \(s<1/3\). The linear coefficient 3 is sharp as \(s\to0\); this example does not establish the optimal coefficient of \(\delta^{3/2}\).

## Consequence and limitation

At equal macroclass weights,

\[
d=\frac59+\frac1{27}\sum_X(h_X-3\delta_X)
\le\frac59-\frac2{27}\sum_X\delta_X^2.
\]

Thus any positive deletion strictly lowers density in the equal-weight scheme, and allowing outside-color correlation does not change this exclusion.

For unequal macroclass weights, the tradeoff gives the explicit bound

\[
\Delta d\le\sum_{\mathrm{cyc}}a^2
\left(3(a-b)\delta_A-2a\delta_A^2\right).
\]

Any class with \(a\le b\) has nonpositive local change. A positive total change therefore requires at least one descending step around the cycle, with its gain paying for the loss caused by unequal macroclass masses.

There is no justified reduction to at most six labels merely from replacing the outside-color-dependent pair graphs by common graphs. The internal \(H_X\) and common pair graphs can still have arbitrarily many colors and arbitrary internal structure.

More fundamentally, if internal \(H_X\) are unrestricted tetrahedron-free hypergraphs, excluding this entire scheme at density \(5/9\) would imply the original conjecture: set \(a=1\), \(b=c=0\), and choose \(L_A\) empty to embed any internal \(H_A\). If strictly positive macroclass masses are required, the same implication follows by taking \(a\to1\). This is a scope limitation, not evidence for a counterexample. A useful finite exclusion needs a specified restricted family of internal objects or an additional structural reduction.

## Coupled shift check

This addendum verifies one concrete bidirectional construction analytically. It is separate from the cyclic-only averaging argument above. Each macroclass has three colors in \(\mathbb Z/3\mathbb Z\), with internal template

\[
T_3=\{012,001,112,220\}.
\]

Let \(L_s\) contain the loop \(ss\) and every off-diagonal pair except \(\{s,s+1\}\). The directed link from a doubled class \(X\) to outside color \(y\in Y\) is \(L_{y+s_{XY}}\). Fix

\[
s_{AB}=s_{BC}=0,\qquad s_{CA}=t,
\qquad s_{YX}=1-s_{XY},\qquad t\in\{1,2\}.
\]

The reverse-shift relation makes every two-macroclass rectangular condition valid. Indeed, for shifts \(u,v\), a repeated/repeated rectangle exists exactly when \(u+v=0\); a distinct/distinct rectangle exists exactly when \(u+v=2\); and a mixed repeated/distinct rectangle is impossible by injectivity of the shifts. Thus the complete condition is \(u+v=1\).

Represent an \(ABC\) triple \((A_i,B_j,C_k)\) by its relative type \((x,y)=(j-i,k-i)\). Each type has three simultaneous translates. Repeated doubled-label tetrahedra forbid the following three types:

\[
(0,t-1),\qquad (1,1),\qquad (t-1,t),
\]

coming respectively from doubled \(A\), \(B\), and \(C\). For either \(t=1\) or \(t=2\), these are distinct and remove nine actual triples. The remaining types are

\[
\begin{aligned}
S_1&=\{(0,2),(1,0),(1,2),(2,0),(2,1),(2,2)\},\\
S_2&=\{(0,0),(0,2),(1,0),(2,0),(2,1),(2,2)\}.
\end{aligned}
\]

It remains to check doubled distinct labels. Orient every distinct color pair as \(\{q,q+1\}\), which is unambiguous modulo 3. The full conflict rules are:

| Doubled class | Condition for the two fixed cross edges | Connected relative types |
| --- | --- | --- |
| \(A\), pair \(\{i,i+1\}\) | \(x\ne0\), \(y\ne t-1\) | \((x,y)\), \((x-1,y-1)\) |
| \(B\), pair \(\{j,j+1\}\) | \(x\ne1\), \(y\ne x\) | \((x,y)\), \((x+1,y)\) |
| \(C\), pair \(\{k,k+1\}\) | \(y\ne t\), \(y\ne x+1\) | \((x,y)\), \((x,y+1)\) |

Restricting both endpoints to the appropriate allowed set gives exactly:

| \(t\) | Doubled \(A\) | Doubled \(B\) | Doubled \(C\) |
| --- | --- | --- | --- |
| 1 | \((1,0)\leftrightarrow(2,1)\) | \((0,2)\leftrightarrow(1,2)\) | \((2,2)\leftrightarrow(2,0)\) |
| 2 | \((0,2)\leftrightarrow(1,0)\) | \((2,0)\leftrightarrow(0,0)\) | \((2,1)\leftrightarrow(2,2)\) |

The displayed relative-type maps preserve the actual two shared labels. Consequently each type pairing lifts to a bijection between its three translated triples. Every allowed type appears in exactly one pairing, so the conflict graph on the 18 actual triples is exactly nine disjoint edges. Its independence number is 9.

This list is complete: internal four-sets are controlled by \(T_3\); every internal edge contains a missing pair of each \(L_s\), handling \(3+1\); the reverse-shift condition handles \(2+2\); and the forbidden types together with the matching handle all repeated and distinct doubled-label instances of \(2+1+1\).

For arbitrary nonnegative label weights, write \(p(T)=w_{A_i}w_{B_j}w_{C_k}\) for an actual triple \(T\). The maximum weighted \(ABC\) contribution before the usual factor 6 is exactly

\[
\sum_{\{T,T'\}\text{ in the matching}}\max\{p(T),p(T')\}.
\]

For uniform weights on the nine labels, the three internal templates contribute numerator \(3\cdot15=45\), the six directed link families contribute \(6\cdot45=270\), and nine selected \(ABC\) triples contribute \(9\cdot6=54\). Hence the maximum uniform density in either fixed shift pattern is

\[
\frac{45+270+54}{9^3}=\frac{41}{81}
=\frac59-\frac4{81}.
\]

No mathematical execution was used in this check. The weighted formula remains an optimization objective; the uniform gap alone does not bound all nonuniform weights.

## Final receiver review

The producer's fixed 486-direction run reported zero positive linear margins, 90 flat linear margins, and maximum quadratic margin \(-36\) among the flat cases. Its recorded process CPU time before export was 0.018885 seconds. The independent replay below does not rerun or independently certify those 486 directional calculations.

On 2026-09-12, one separately authorized invocation of `uv run --no-project work/correlated-lift-replay.py` consumed only the six serialized fixture edge lists and weights in [correlated-lift-result.json](correlated-lift-result.json). The receiver imported no producer or model module and reconstructed no shift model. It validated the literal edge format, checked all 495 four-label multisets for each fixture, and independently evaluated the exact numerator using the multinomial coefficient of every edge. Zero-weight labels remained included in the legality check.

All six fixtures passed: 2,970 four-label multiset checks, zero tetrahedra, and zero discrepancies with the six claimed receiver fields \(K,Q,9K-5Q^3\), support, weight gcd, and multiset count. For each of phases 1 and 2, the exact results were:

| Weight vector | \(K\) | \(Q\) | \(9K-5Q^3\) | Support |
| --- | --- | --- | --- | --- |
| \((1,1,1,1,1,1,1,1,1)\) | 369 | 9 | -324 | 9 |
| \((4,1,1,1,1,1,1,1,1)\) | 837 | 12 | -1107 | 9 |
| \((2,2,2,2,2,2,1,0,0)\) | 1188 | 13 | -293 | 7 |

The replay used one worker, one mathematical invocation, and a one-second process CPU limit. Its measured process CPU time before export was 0.008153 seconds; wall time before export was 0.008404708001762629 seconds. No direction calculation was repeated.

The source and literal input were automatically archived before fixture calculation in [correlated-lift-replay-archive/20260912T065104.518867Z](correlated-lift-replay-archive/20260912T065104.518867Z). The archive also contains the replay result and a manifest. The hashes are:

* Executed [correlated-lift-replay.py](correlated-lift-replay.py): SHA-256 `b5a6aa77ef06308e186ec6f4a476eeb20a0fd4cace7a017033c2db74f673a77f`.
* Consumed `correlated-lift-result.json`: SHA-256 `0b5e498ec4a0790fe11f85fadf5ce95162e6376a974c3251e0f102179f00bd59`.

The complete independent output is [correlated-lift-replay-result.json](correlated-lift-replay-result.json). This receiver review certifies the six literal finite templates and their exact density calculations. It does not establish a global weighted bound for the family or resolve the original conjecture.
