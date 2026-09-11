# Complete sole-type bound for adjacent missing pairs

## Result

Consider a weighted template whose only missing repeated-edge pairs are \(ab,ac\), with \(b\to c\). If every positive-weight label outside \(\{a,b,c\}\) has the same incidence type toward the core, then its density is at most \(5/9\), with no bound on the number of those labels.

The conclusion holds for the entire original assembled relaxation from [adjacent-type-energy.md](adjacent-type-energy.md), for every formal second moment \(0\le Q\le h^2\). It therefore does not require realizability of the prescribed second moment. There is only one partition of a sole positive type, so this also completely settles the sole-type case of the [partition refinement](adjacent-flow-obstacle.md).

All eight bit patterns are covered. An empty tail reduces to the three-label core. This proof uses the original \(I\) bound; it does not depend on a later sharpening of the internal moment or energy inequality. The all-support adjacent-pair problem with two or more positive tail types remains open.

## Scalar reduction

Write the core weights as \(x,y,z\), the sole tail mass as \(h>0\), its second moment as \(Q\), and its type as \(\sigma\in\{0,1\}^3\). A bit equal to one means the corresponding core label points toward every label of this type. Its outgoing core mass is

\[
\ell=x(1-\sigma_a)+y(1-\sigma_b)+z(1-\sigma_c).
\]

Let \(F_4\) be the density numerator of the legal four-label base obtained by replacing the tail by one empty label of weight \(h\), with the same optimal repair. All expressions below are homogeneous; for weights summing to one, a density numerator is the density itself.

The [exact repair formula](missing-pair.md) is

\[
P=
\begin{cases}
6\min\{xyz,xyh,xzh,yzh\},&\sigma=101,\\
0,&\sigma\ne101.
\end{cases}
\]

For any admissible distinct-edge set, saturation followed by the exact minimum-weight repair bounds its density from above, so the argument applies to every legal \(H\).

Directly counting the eligible triples gives

\[
\begin{aligned}
F_4={}&3y^2z+6xyz
+3h\sum_{\sigma_i=1}w_i^2+3h^2\ell\\
&+6h\{xy\,\mathbf1_{\sigma_a\lor\sigma_b}
+xz\,\mathbf1_{\sigma_a\lor\sigma_c}
+yz\,\mathbf1_{\sigma_b=0,\sigma_c=1}\}-P.
\end{aligned}
\]

There is no external type flow. The assembled bound reduces exactly to

\[
B=I(h,Q)+3h\ell^2+3\ell(h^2-Q),
\]

where

\[
I(h,Q)=\max\left\{\frac49h^3,\
\max\left(\frac{Q^2}{h},\frac{3hQ-h^3}{2}\right)
+\frac{3(h^2-Q)^2}{4h}\right\}.
\]

Consequently the relaxed density numerator is

\[
\widehat F=F_4+h^3-I(h,Q)-3\ell(h^2-Q).
\]

Set \(v=Q/h^2\), \(l=\ell/h\), and \(v_0=\sqrt{21}/9=\sqrt{7/27}\). The exact normalized internal bound is

\[
i(v)=\frac{I(h,Q)}{h^3}=
\begin{cases}
\frac74v^2-\frac32v+\frac34,&0\le v\le1/3,\\
\frac49,&1/3\le v\le v_0,\\
\frac14+\frac34v^2,&v_0\le v\le1.
\end{cases}
\]

On the first interval \(1-i(v)-3l(1-v)\) increases with \(v\), and it also increases on the middle interval when \(l>0\). On the last interval its derivative is \(3l-3v/2\). Thus the exact maximum over the formal second moment is

\[
K(l):=\max_{0\le v\le1}\{1-i(v)-3l(1-v)\}
=
\begin{cases}
\frac59-3(1-v_0)l,&0\le l\le v_0/2,\\
3(l-\frac12)^2,&v_0/2\le l\le1/2,\\
0,&l\ge1/2.
\end{cases}
\]

One maximizing choice of \(v\) is respectively \(v_0,2l,1\). At \(l=0\), every \(v\in[1/3,v_0]\) maximizes the expression.

For \(0\le l\le1/2\), use the rational polynomial majorant

\[
K(l)\le G(l):=\frac{(1-2l)(5-2l)}9.
\]

On the first branch,

\[
G(l)-K(l)=\left\{3(1-v_0)-\frac43\right\}l+\frac49l^2\ge0,
\]

because \(v_0<5/9\). On the second,

\[
G(l)-K(l)=\frac{23}{9}\left(\frac12-l\right)
\left(l-\frac7{46}\right)\ge0,
\]

because \(v_0/2>7/46\).

## Previously settled case

If \(\ell\ge h/2\), then \(K(l)=0\), and the [four-label theorem](four-label-bound.md) gives \(\widehat F\le5(x+y+z+h)^3/9\).

Type \(111\) has \(\ell=0\). The bonus is at most \(5h^3/9\), and the tail label is a designated sink in the four-label base. The [marked-sink theorem](sink-template.md) gives the same conclusion.

Type \(000\) was proved in the [one-type subcase of the earlier note](adjacent-flow-obstacle.md#one-type-subcase), including the full scalar region \(0\le Q\le h^2\). Its proof uses \(F_{\rm core}\le4(x+y+z)^3/9\) and three elementary regions of \(i(v)\). These three exclusions, including the boundary cases, remain unchanged.

It remains to consider \(001,010,011,100,101,110\) with \(0\le l\le1/2\). By homogeneity set \(h=1\). It suffices to show

\[
D:=5(1+x+y+z)^3-9F_4-9G(l)\ge0.
\]

## Bernstein certificate

For a polynomial in \(l\in[0,1/2]\) and \(t\in[0,1]\), use the Bernstein basis in \(2l,t\):

\[
\binom ni(2l)^i(1-2l)^{n-i}
\binom mjt^j(1-t)^{m-j}.
\]

Each basis element is nonnegative. The coefficients below are polynomials in an unbounded variable \(r\ge0\), usually

\[
C+r(A+Br+Er^2).
\]

Such a coefficient is nonnegative if \(C\ge0\), \(A,E>0\), and either \(B\ge0\) or \(B^2<4AE\). The [exact checker](adjacent-one-type-check.py) constructs each deficit from the general \(F_4\) formula, converts it to this basis with rational arithmetic, reconstructs the original polynomial, and checks the stated positivity certificate. The complete coefficient arrays are also in the [result](adjacent-one-type-result.json).

### Type 001

Put \(x+y=l\) and \(z=r\). Then

\[
F_4=3r(l^2-x^2)+3r^2+3l+6lr.
\]

At fixed \(l,r\), the maximum is at \(x=0\). The resulting deficit is

\[
D_{001}=11l^2+5l^3
+r(15-24l-12l^2)+r^2(-12+15l)+5r^3.
\]

Its degree-three Bernstein coefficients in \(2l\), in order, are

\[
\begin{aligned}
b_0&=r(15-12r+5r^2),\\
b_1&=r(11-\tfrac{19}{2}r+5r^2),\\
b_2&=\tfrac{11}{12}+r(6-7r+5r^2),\\
b_3&=(r-\tfrac35)^2(5r+\tfrac32)+\tfrac{567}{200}.
\end{aligned}
\]

The first three quadratics have negative discriminant and positive leading coefficient; the last coefficient is explicitly positive. For general \(x\), the deficit increases by \(27rx^2\).

### Type 010

Put \(x=lt,z=l(1-t),y=r\). The deficit is

\[
D=l^2(11+5l)
+r\{15(1+l)^2-54lt(1+l-lt)\}
+r^2\{-12(1+l)+27lt\}+5r^3.
\]

Use Bernstein degree \((3,2)\) in \((2l,t)\). Every coefficient has \(E=5\). The triples \((C,A,B)\), by row and column, are

| \(i\) | \(j=0\) | \(j=1\) | \(j=2\) |
| --- | --- | --- | --- |
| 0 | \((0,15,-12)\) | \((0,15,-12)\) | \((0,15,-12)\) |
| 1 | \((0,20,-14)\) | \((0,31/2,-47/4)\) | \((0,11,-19/2)\) |
| 2 | \((11/12,105/4,-16)\) | \((11/12,15,-23/2)\) | \((11/12,33/4,-7)\) |
| 3 | \((27/8,135/4,-18)\) | \((27/8,27/2,-45/4)\) | \((27/8,27/4,-9/2)\) |

All satisfy \(C\ge0\) and \(B^2<20A\).

### Type 100

Put \(y=lt,z=l(1-t),x=r\). The deficit is

\[
\begin{aligned}
D={}&11l^2+5l^3-27l^3t^2(1-t)\\
&+r\{15-24l+15l^2-54l^2t(1-t)\}
+r^2(-12+15l)+5r^3.
\end{aligned}
\]

Use Bernstein degree \((3,3)\). Again every coefficient has \(E=5\). The \((C,A,B)\) table is

| \(i\) | \(j=0\) | \(j=1\) | \(j=2\) | \(j=3\) |
| --- | --- | --- | --- | --- |
| 0 | \((0,15,-12)\) | \((0,15,-12)\) | \((0,15,-12)\) | \((0,15,-12)\) |
| 1 | \((0,11,-19/2)\) | \((0,11,-19/2)\) | \((0,11,-19/2)\) | \((0,11,-19/2)\) |
| 2 | \((11/12,33/4,-7)\) | \((11/12,27/4,-7)\) | \((11/12,27/4,-7)\) | \((11/12,33/4,-7)\) |
| 3 | \((27/8,27/4,-9/2)\) | \((27/8,9/4,-9/2)\) | \((9/4,9/4,-9/2)\) | \((27/8,27/4,-9/2)\) |

All satisfy the same positivity criterion.

### Type 011

Put \(x=l,y=rt,z=r(1-t)\). Then

\[
\begin{aligned}
D={}&11l^2+5l^3+r(15-24l+15l^2)\\
&+r^2\{-12+15l+54(1-l)t(1-t)\}
+r^3\{5-27t^2(1-t)\}.
\end{aligned}
\]

Use Bernstein degree \((3,3)\) separately on \(t\in[0,1/2]\) and \(t\in[1/2,1]\), with the local interval coordinate. In both tables the row-dependent coefficients are

\[
C=(0,0,11/12,27/8),\qquad
A=(15,11,33/4,27/4).
\]

For the first half, the column-dependent cubic coefficient is

\[
E=(5,5,11/4,13/8),
\]

and the \(B\) matrix is

\[
\begin{pmatrix}
-12&-3&3/2&3/2\\
-19/2&-2&7/4&7/4\\
-7&-1&2&2\\
-9/2&0&9/4&9/4
\end{pmatrix}.
\]

For the second half, \(E=(13/8,1/2,1/2,5)\), and each row of \(B\) is reversed. Every coefficient has \(C\ge0,A,E>0\), with either \(B\ge0\) or \(B^2<4AE\).

### Type 110

Put \(z=l\), \(r=x+y\). Here

\[
F_4=3\{(1+l)r^2+l(1+2x-x^2)\},
\]

so its maximum over \(0\le x\le r\) is at \(x=\min(1,r)\). Let \(C=l^2(11+5l)\).

For \(r\le1\), the minimized deficit is

\[
C+r(A+Br+5r^2),\qquad
A=15-24l+15l^2,\quad B=-12+15l,
\]

and

\[
20A-B^2=75(l-\tfrac45)^2+108>0.
\]

For \(r\ge1\), the minimized deficit is

\[
C-27l+r\{5r^2-12(1+l)r+15(1+l)^2\}.
\]

The expression in braces is

\[
5\{r-\tfrac65(1+l)\}^2+\frac{39}{5}(1+l)^2.
\]

Since \(r\ge1\), the deficit is at least

\[
C+\frac{39-57l+39l^2}{5}\ge C+\frac{81}{20}>0.
\]

The last inequality follows, for \(0\le l\le1/2\), from

\[
\frac{39-57l+39l^2}{5}-\frac{81}{20}
=\left(\frac12-l\right)\left(\frac{15}{2}-\frac{39}{5}l\right)\ge0.
\]

### Type 101

Put \(y=l\), and first write \(x=r,z=s,u=r+s\). The exact repair is

\[
P=\frac{6lrs}{\max(1,r,s)}.
\]

The deficit therefore equals

\[
\begin{aligned}
D={}&11l^2+5l^3+u(15-24l+15l^2)
+u^2(-12+15l)+5u^3\\
&-27l^2s-54lrs\left(1-\frac1{\max(1,r,s)}\right).
\end{aligned}
\]

If \(\max(r,s)\le1\), this is \(D_{001}(l,u)+27l^2r\ge0\).

Otherwise write the larger endpoint as \(1+t\), the smaller as \(v\), and \(w=t+v\). It is enough to work on the larger domain \(t,v\ge0\), dropping the ordering restriction \(v\le1+t\). The degree-three Bernstein coefficients in \(2l\) are

\[
\begin{aligned}
b_0={}&8+6w+3w^2+5w^3,\\
b_1={}&\frac{13}{2}+7w+\frac{11}{2}(t^2+v^2)+2tv+5w^3,\\
b_2={}&c_2+\alpha_2t+\beta_2v+8(t^2+v^2)-2tv+5w^3,\\
b_3={}&c_3+\alpha_3t+\beta_3v+\frac{21}{2}(t^2+v^2)-6tv+5w^3.
\end{aligned}
\]

The remaining coefficients are

| Larger endpoint | \((c_2,\alpha_2,\beta_2)\) | \((c_3,\alpha_3,\beta_3)\) |
| --- | --- | --- |
| \(x\) | \((43/6,37/4,7)\) | \((85/8,51/4,6)\) |
| \(z\) | \((59/12,7,37/4)\) | \((31/8,6,51/4)\) |

All are positive. The only negative mixed monomials are absorbed by

\[
8(t^2+v^2)-2tv=7(t^2+v^2)+(t-v)^2,
\]

\[
\frac{21}{2}(t^2+v^2)-6tv
=\frac{15}{2}(t^2+v^2)+3(t-v)^2.
\]

This completes the final repaired type and the sole-type theorem.

## Verification and scope

The scalar optimization and all six new exclusions passed independent analytic review. A second analyst derived the \(110\) proof independently, and the main reviewer checked it before assembly. The separate [artifact review](adjacent-one-type-review.md) also passed, including an independent exact replay of the complete implementation and a further analytic check of the scalar reduction and branch domains.

The exact checker verifies 72 Bernstein coefficients, including 63 cubic positivity certificates, eight nonnegative monomial remainders after removing squares, and the separate factorization for the last \(001\) coefficient. It reconstructs every Bernstein identity from the original deficit. It also verifies the scalar \(I\) branch formula on 324 rational values, and checks 648 four-label orientation-weight examples using the full-multiset receiver. These examples give 22,680 multiset checks and 3,240 exact comparisons with the frozen assembled-bound implementation.

The finite examples exercise formula extraction and implementation. The universal result follows from the analytic case proof and polynomial identities, not from those examples. No stochastic proposal, external numerical package, or native solver was used.

The result records source and dependency hashes and measured CPU time and peak resident memory. The frozen primary replay used 0.183697 CPU seconds and 25.40625 MiB peak resident memory. This batch stays within its 20-CPU-second, 250-MB allocation.

For the original counterexample search, any counterexample template with exactly two adjacent missing pairs must now have at least two distinct positive tail incidence types. This is a structural condition at arbitrary support, additional to the existing finite-support exclusion. It does not settle two-type or more general overlapping missing graphs.

From the repository root, reproduce the exact record with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-one-type-check.py --output research/weighted-template-counterexample/work/adjacent-one-type-result.json
```
