# Weighted four-label exclusion

**Theorem.** Every admissible template with at most four positive-weight labels has density at most \(5/9\), for arbitrary nonnegative real weights of total one. The bound is attained by the equal-weight three-cycle template and by class 2033 at weights \((1/3,1/3,1/6,1/6)\), which split one of that template's labels. In particular, a counterexample in the finite-template model must use at least five positive-weight labels.

This is a restricted-support theorem, not a resolution of the Turán conjecture. The proof uses the support-at-most-three and arbitrary-weight tournament theorems in [the structural note](structure.md), an exhaustive classification on four labels, and exact polynomial certificates below. It does not use numerical optimization.

## Classification

There are 16 allowed edge positions on labels \(0,1,2,3\): lexicographically ordered nonconstant triples from `combinations_with_replacement(range(4), 3)`. Encode an edge set by the sum of \(2^j\) over its positions \(j\). The canonical mask is the minimum mask over all 24 label permutations.

Literal checking of all \(2^{16}=65536\) edge sets against every four-label multiset gives 5689 admissible labeled templates. Exactly 224 are inclusion-maximal, forming 13 isomorphism classes. Their full edge lists and orbit sizes are stored in [the enumeration result](uniform-result.json), under the four-label result's `independent_direct_edge_subset_audit.inclusion_maximal_isomorphism_representatives` key. Every admissible template is contained in a maximal one, and adding edges cannot decrease the density at fixed nonnegative weights. It therefore suffices to bound these 13 representatives.

| Canonical mask | Certificate | Density bound |
| --- | --- | --- |
| 504 | Merge labels 1 and 2 | \(5/9\) |
| 1992 | Merge labels 2 and 3 | \(5/9\) |
| 2033 | Merge labels 2 and 3 | \(5/9\) |
| 5089 | Degree 13 coefficient certificate | \(79/143<5/9\) |
| 5096 | Degree 12 coefficient certificate | \(6/11<5/9\) |
| 7578 | Strengthened three-cycle inequality | \(5/9\) |
| 7624 | Degree 12 coefficient certificate | \(6/11<5/9\) |
| 7649 | Subtract a minimum weight | \(5/9\) |
| 14785 | Merge labels 2 and 3 | \(5/9\) |
| 17927 | Complete pair orientation | \(5/9\) |
| 18005 | Complete pair orientation | \(5/9\) |
| 18289 | Complete pair orientation | \(5/9\) |
| 18314 | Complete pair orientation | \(5/9\) |

The four complete-pair classes are covered directly by the weighted tournament theorem. The remaining certificates are given next.

## Weight merging

Suppose neither \(iij\) nor \(ijj\) is an edge. Fix all other weights and \(w_i+w_j=s\), and vary \(w_i=t\), \(w_j=s-t\) on \([0,s]\). The density is quadratic in \(t\), with leading coefficient

\[
3\sum_{k\notin\{i,j\}}w_k\bigl(\mathbf 1_{iik\in E}+\mathbf 1_{jjk\in E}-2\mathbf 1_{ijk\in E}\bigr).
\]

For each pair listed in the table, every summand's integer factor is nonnegative. Thus the quadratic is convex, and one endpoint has density at least the original density. At that endpoint one label has weight zero. The resulting support has size at most three and remains admissible, so its density is at most \(5/9\). The checker verifies the integer factors for all four listed pairs.

## Coefficient certificate

For a degree \(n\geq3\) and a nonnegative integer vector \(\alpha\) of total \(n\), define

\[
N_E(\alpha)=6\sum_{ijk\in E\atop i<j<k}\alpha_i\alpha_j\alpha_k
+3\sum_{iij\in E}\alpha_i(\alpha_i-1)\alpha_j.
\]

Let \(B^n_\alpha(w)=\binom n\alpha\prod_iw_i^{\alpha_i}\). For nonnegative weights of total one, these polynomials are nonnegative and sum to one. Direct multinomial expansion, or the factorial moments of the multinomial distribution, gives the exact identity

\[
F_E(w)=\sum_{|\alpha|=n}\frac{N_E(\alpha)}{n(n-1)(n-2)}B^n_\alpha(w).
\]

Consequently, the largest coefficient bounds the density globally on the simplex. Exhaustive integer evaluation gives:

| Mask | Degree \(n\) | Number of coefficients | Maximum \(N_E\) | Resulting bound |
| --- | --- | --- | --- | --- |
| 5089 | 13 | 560 | 948 | \(948/1716=79/143\) |
| 5096 | 12 | 455 | 720 | \(720/1320=6/11\) |
| 7624 | 12 | 455 | 720 | \(720/1320=6/11\) |

These are exact certificates over all real weights, not checks of a finite weight grid.

Direct degree elevation cannot by itself certify the sharp \(5/9\) bound for a template that attains equality. Indeed, the coefficient with \(\alpha_i=n\) and all other entries zero is zero because \(iii\) is forbidden. At any weight vector with \(w_i>0\), its Bernstein basis value \(w_i^n\) is positive. If every coefficient were at most \(5/9\), the resulting weighted average would therefore be strictly less than \(5/9\). This explains the need for merging or algebraic certificates in the equality classes; increasing the degree cannot remove this obstruction.

## Class 7578

Write \((a,b,c,d)=(w_0,w_1,w_2,w_3)\), and define the three-cycle polynomial

\[
T(s,b,c)=3(s^2c+sb^2+bc^2+2sbc),\qquad P(s,b,c)=5(s+b+c)^3-9T(s,b,c).
\]

The template has the exact identity

\[
F_{7578}(a,b,c,d)=T(a+d,b,c)+3d^2(a-c).
\]

If \(a\leq c\), the support-three bound immediately proves the claim. If \(a>c\), put \(t=a-c>0\). The strengthening

\[
P(s,b,c)\geq4(s-c)^3\qquad(s\geq c)
\]

then gives

\[
\begin{aligned}
5(a+b+c+d)^3-9F_{7578}
&=P(a+d,b,c)-27d^2t\\
&\geq4(t+d)^3-27d^2t\\
&=(2t-d)^2(t+4d)\geq0.
\end{aligned}
\]

For completeness, the strengthening follows from two exact identities. Write \(s=c+u\), with \(u\geq0\). If \(b=c+v\), \(v\geq0\), then

\[
P(c+u,c+v,c)-4u^3
=18c(u^2-uv+v^2)+u^3+v(15u^2-12uv+5v^2)\geq0.
\]

The last quadratic equals \(15(u-2v/5)^2+13v^2/5\). If \(c=b+v\), \(v\geq0\), then

\[
P(b+v+u,b,b+v)-4u^3
=18b(u^2+uv+v^2)+u^3+3u^2v+6uv^2+13v^3\geq0.
\]

All identities are checked by integer polynomial expansion. A separate derivation is in [the hard-class note](four-label-hard-bound.md).

## Class 7649

The representative has edges

\[
001,\ 013,\ 022,\ 023,\ 033,\ 113,\ 122,\ 123.
\]

Let \(r\) be a minimum of the four weights, attained at label \(k\). Subtract \(r\) from all four weights. In the remaining labels' increasing order, call their differences \(x,y,z\), all nonnegative; the difference at label \(k\) is zero. Let \(P_k(x,y,z)\) be the homogeneous density deficit \(5(x+y+z)^3-9F\) of that three-label restriction. It is nonnegative by the support-three theorem, regardless of which minimum is chosen.

Direct expansion gives

\[
5\left(\sum_iw_i\right)^3-9F_{7649}(w)=P_k(x,y,z)+rR_k(r,x,y,z).
\]

For \(k=0\) and \(k=1\), the remainder is the same polynomial:

\[
R_0=R_1=23r^2+24r(x+y)-3rz+33x^2+6y^2+33z^2+12xy-42xz+12yz.
\]

Its nonnegativity follows from

\[
\begin{aligned}
4R_0={}&84(x-z)^2+48x^2+24y^2+48xy+48yz\\
&+(6r-z)^2+56r^2+47z^2+96r(x+y).
\end{aligned}
\]

For \(k=2\),

\[
R_2=23r^2+24r(x+y)-3rz+33(x^2+y^2+z^2)+12xy-42z(x+y),
\]

and

\[
\begin{aligned}
52R_2={}&702(x-y)^2+6(13x+13y-14z)^2\\
&+13(6r-z)^2+728r^2+527z^2+1248r(x+y)\geq0.
\end{aligned}
\]

Finally,

\[
R_3=23r^2+24r(x+y+z)+33x^2+33y^2+6z^2+12(xy+xz+yz)\geq0.
\]

This covers every choice of minimum and proves the bound for class 7649.

## Reproduction and scope

From the repository root, run:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run --no-project research/weighted-template-counterexample/work/four-label-certificate.py
```

The [standard-library certificate checker](four-label-certificate.py) regenerates the full four-label classification, compares its representatives with the stored data, verifies the merging conditions and complete pair orientations, exhaustively checks the three coefficient certificates, and checks all twelve exceptional-class polynomial identities. Its classification step uses the established literal edge-subset enumerator from [enumerate_uniform.py](enumerate_uniform.py); the support-three and weighted-tournament theorems remain explicit analytic dependencies. The separate [hard-class checker](four-label-hard-check.py) supplies the class 7578 expansion checks.

Every one of the 13 maximal classes is covered. The theorem permits zero weights and arbitrary real weights; rational certificates are a subset. It imposes no bound on the denominator. It does not cover templates with five or more positive-weight labels and does not establish the conjecture itself.
