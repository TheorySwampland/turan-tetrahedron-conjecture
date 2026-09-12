# Large incoming cube review

## Verdict

**PASS for the scalar certificate.** Independent analytic expansion and read-only inspection of the [source](endpoint-cube-large.py) and [retained result](endpoint-cube-large-result.json) verify strict positivity on the entire stated closed box. No mathematical program, numerical search, or checker replay was run for this review. Reading files and checking their hashes were bookkeeping only.

The final [scalar note](endpoint-cube-large.md) was read in full and agrees with the source and result, including its homogeneous statement, complete domain, certificate count, resource qualifications, and explicit scope restriction. This review does not establish the actual-energy lower bound needed to apply the scalar inequality to a tournament; that bridge belongs to the separate assembly.

## Polynomial and domain

With \(s=1\), write \(D=u+p+z\), \(N=1+D\), and

\[
B^{**}=1+z^3+u^3+p^3+3(z+p)^2
+\frac{3\{z(u+p)+u(1+p)\}^2}{D},
\qquad \Phi=\frac{u(5u-9)^2}{45}.
\]

The source constructs exactly

\[
G=45D\left(B^{**}-\Phi-\frac49N^3-3zp^2\right).
\]

Every term, sign, and factor agrees with direct expansion. As an independent check before inspecting the source, putting \(w=p+z\) and \(b=pz\) gives

\[
\begin{aligned}
G={}&(30-60w)u^3+(15w^2+180w-6)u^2\\
&+\{25-201w-45w^2-35w^3+135b(2+z)\}u\\
&+25w-60w^2+75w^3+25w^4
+135b^2-135bw^2-135bwp.
\end{aligned}
\]

This also explains the cancellation of the fourth power of \(u\) and matches the saved polynomial. The affine substitution is

\[
u=2+U,\qquad z=\frac49+\frac{Z}{18},\qquad
p=\frac{12}{25}+\frac{13P}{25},
\qquad (U,Z,P)\in[0,1]^3.
\]

It covers precisely the complete requested box, including every face and corner. The denominator \(D\) is positive throughout. No feasibility or realizability restriction is silently added to the scalar domain.

## Exact conversion

All arithmetic uses `Fraction`. Polynomial addition, multiplication, substitution, and zero removal preserve exact coefficients. In the forward conversion, multiplying the local coefficient variable does not mutate the stored polynomial, because fractions are immutable.

For tensor degree \(n=(3,4,4)\), the conversion implements

\[
b_i=\sum_{a\le i}c_a\prod_{j=1}^3
\frac{\binom{i_j}{a_j}}{\binom{n_j}{a_j}}.
\]

The separate inverse formula reconstructs every power coefficient, including the zero coefficients omitted from the sparse representation:

\[
c_a=\left(\prod_j\binom{n_j}{a_j}\right)
\sum_{i\le a}b_i\prod_j(-1)^{a_j-i_j}\binom{a_j}{i_j}.
\]

The source asserts exact equality with the mapped polynomial. Both formulas and their index ranges are correct. The recorded degree gives \(4\cdot5\cdot5=100\) coefficients; all are positive, with minimum \(737317/6561\) at index \((0,0,4)\). A direct evaluation at the corresponding corner \((u,z,p)=(2,4/9,1)\) independently gives the same value. The retained coefficient list agrees with the positive count and minimum. The full-box certificate passed, so the optional subdivision branch was not used. The duplicate serialization under `full_box` and `certificates` does not represent a second certificate or a second execution.

Since the tensor Bernstein basis is nonnegative and sums to one on the closed cube,

\[
G\ge\frac{737317}{6561}>0.
\]

Thus this is a certificate for every real point in the box, rather than a finite grid of scalar evaluations.

## Scaling and resource

The upper bound \(D\le3+1+1/2=9/2\) gives \(45D\le405/2\), hence exactly

\[
B^{**}-\Phi-\frac49N^3-3zp^2
\ge\frac{1474634}{2657205}>0.
\]

This uniform gap bound is not asserted to be its sharp minimum. For an arbitrary normalization mass \(s>0\), the box concerns \(u/s,z/s,p/s\); the numerator \(G\) scales as \(s^4\), and the displayed gap bound scales as \(s^3\). The case \(s=0\) is outside this normalization and requires separate treatment in any application.

The retained record reports one successful mathematical invocation, one exact conversion check, no subdivision, no search, and no prior failed invocation. Its process-CPU snapshot is 0.046914 seconds and peak RSS is 24,854,528 bytes, within the configured five-second and 200,000,000-byte limits. The CPU snapshot includes startup through measurement and excludes final export and teardown. No additional mathematical execution was performed by this reviewer.

## Provenance

| Artifact | SHA-256 |
| --- | --- |
| `endpoint-cube-large.md` | `336a756952a97c154863762fd15881d96bc6b3be35d7658b933869ce658991ea` |
| `endpoint-cube-large.py` | `4c5d55bdd18dc2b44897d815829d8c483d0e8f71911c2699a1fa617227ac7a58` |
| `endpoint-cube-large-result.json` | `3742210c35f66e00e5ffbb97ee4c68921e82bb916c8c1cf0eb1a55c5a2d49447` |

Only this new review file was written. The mathematical source and result were not modified.
