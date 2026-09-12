# Large incoming scalar box

## Scalar theorem

Let \(s>0\), and suppose

\[
2s\le u\le3s,\qquad
\frac49s\le z\le\frac12s,\qquad
\frac{12}{25}s\le p\le s.
\]

Put \(D=u+p+z\), \(N=s+D\), and define

\[
B_{**}=s^3+z^3+u^3+p^3+3s(z+p)^2
+\frac{3[z(u+p)+u(s+p)]^2}{D},
\]

\[
\Phi=\frac{u(5u-9s)^2}{45}.
\]

Then the entire closed box satisfies the strict quantitative inequality

\[
\boxed{B_{**}-\Phi-\frac49N^3-3zp^2
\ge\frac{1474634}{2657205}s^3>0.}
\]

This is a scalar theorem. Applying it to an actual tournament additionally requires a valid lower bound \(S\ge B_{**}-\Phi\), such as the separate actual-group argument in [the endpoint hexagon note](endpoint-hexagon.md). No independent realization of the scalar minimum is asserted, and this note alone is not a full designated-arc theorem or a counterexample.

## Exact polynomial certificate

By homogeneity, normalize \(s=1\). Multiplying the desired scalar gap by \(45D>0\) gives the polynomial

\[
\begin{aligned}
G(u,z,p)={}&45D[1+z^3+u^3+p^3+3(z+p)^2]\\
&+135[z(u+p)+u(1+p)]^2\\
&-uD(5u-9)^2-20D(1+D)^3-135Dzp^2.
\end{aligned}
\]

Map the complete box to \([0,1]^3\) by

\[
u=2+x,\qquad z=\frac49+\frac{y}{18},\qquad
p=\frac{12}{25}+\frac{13t}{25}.
\]

The mapped polynomial has tensor degree \((3,4,4)\). Its tensor Bernstein expansion is

\[
G(2+x,4/9+y/18,12/25+13t/25)
=\sum_{i=0}^{3}\sum_{j=0}^{4}\sum_{k=0}^{4}
b_{ijk}B_i^3(x)B_j^4(y)B_k^4(t),
\]

where \(B_i^n(x)=\binom ni x^i(1-x)^{n-i}\). The [exact record](endpoint-cube-large-result.json) retains all one hundred rational coefficients. Every one is strictly positive, and their minimum is exactly

\[
\min b_{ijk}=\frac{737317}{6561}.
\]

Each tensor basis function is nonnegative on the closed cube, and their sum is one. Therefore \(G\ge737317/6561\) everywhere in the stated domain. Since \(D\le9/2\),

\[
B_{**}-\Phi-\frac49N^3-3zp^2
=\frac{G}{45D}
\ge\frac{2}{405}\frac{737317}{6561}
=\frac{1474634}{2657205}
\]

at \(s=1\). Homogeneity restores the factor \(s^3\). This is a complete continuous positivity certificate, not a sampled grid.

## Exact implementation and review

The [producer](endpoint-cube-large.py) imports only the Python standard library. It constructs the displayed polynomial directly in three independent variables, performs the rational affine substitution, and converts the power coefficients to tensor Bernstein coefficients. If the mapped power polynomial is \(\sum_\alpha c_\alpha X^\alpha\), the conversion is

\[
b_i=\sum_{\alpha\le i}c_\alpha
\prod_{j=1}^{3}\frac{\binom{i_j}{\alpha_j}}{\binom{n_j}{\alpha_j}}.
\]

The program separately reconstructs every tensor power coefficient by the inverse formula

\[
c_\alpha=\sum_{i\le\alpha}b_i
\prod_{j=1}^{3}\binom{n_j}{\alpha_j}\binom{\alpha_j}{i_j}
(-1)^{\alpha_j-i_j},
\]

and requires exact equality with the mapped polynomial, including all zero coefficients. The one successful conversion is recorded. The planned fallback to the eight midpoint subboxes was not needed and was not executed.

An independent analyst checked the denominator-cleared expression before the run. The [independent review](endpoint-cube-large-review.md) then inspected the producer, complete coefficient record, affine domain map, conversion and inverse conversion, and the final gap scaling without running a mathematical process. The actual-energy bridge and its full-family assembly remain separately reviewed dependencies; the coefficient certificate establishes precisely the scalar statement above.

## Resource and provenance

The first and only producer invocation passed on the unsplit full box. It recorded one certificate with 100 positive coefficients, no zero or negative Bernstein coefficient, and no subdivision. Its process-CPU snapshot was 0.046914 seconds and peak RSS was 24,854,528 bytes. The predeclared allowance was five CPU seconds, 200 MB, one worker. The source installs a hard CPU limit and checks measured CPU and RSS before completion.

The CPU measurement includes startup and imports through the snapshot, and excludes final JSON export and teardown. There were no failed invocations, discarded mathematical runs, numerical samples, searches, optimizers, new dependencies, or native solver calls. Source and result are frozen:

* `endpoint-cube-large.py`: `4c5d55bdd18dc2b44897d815829d8c483d0e8f71911c2699a1fa617227ac7a58`.
* `endpoint-cube-large-result.json`: `3742210c35f66e00e5ffbb97ee4c68921e82bb916c8c1cf0eb1a55c5a2d49447`.

From the repository root, reproduce into a fresh record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python research/weighted-template-counterexample/work/endpoint-cube-large.py <fresh-result-json>
```

The retained primary result must not be overwritten when comparing resource or provenance records.
