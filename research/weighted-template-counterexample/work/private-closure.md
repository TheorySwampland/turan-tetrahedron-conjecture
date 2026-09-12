# Complete \(100/101\) exclusion

## Theorem

Every legal weighted template with exactly the adjacent missing pairs \(ab,ac\), core arc \(b\to c\), and positive tail types contained in \(\{100,101\}\) has density at most \(5/9\). The tail support, tail orientation, and nonnegative real weights are unrestricted. If all three core weights are positive, the density is strictly smaller than \(5/9\).

This closes the entire pair left open by the [private-cover extension](private-extension.md). Together with the previously proved families, it is the sixteenth complete two-type exclusion. It does not exclude any additional complete pair or resolve the counterexample task.

## Reduction to one cover

Write the core weights as \(x,y,z\), and the type-\(100\) and type-\(101\) masses as \(u,v\). A type bit is one when the core vertex points toward the tail label. Let \(N\) be total weight and \(F\) the homogeneous numerator, so the density is \(F/N^3\) when \(N>0\).

Remove zero-weight labels. If a core weight vanishes, the [matching theorem](matching-theorem.md) applies to the remaining support. The zero-total comparison is \(0\le0\), without defining a density ratio. It remains to prove strictness for \(x,y,z>0\).

The [exact repair formula](missing-pair.md) is

\[
F_* = F_B-6\min\{xyz,xyv,xzv,yzv\}.
\]

It suffices to treat this maximum; every legal distinct-edge subset has numerator at most \(F_*\). The previous extension gives the following exact reductions:

* The shared-\(abc\) cover admits \(b\to a\), with gain \(3xy^2>0\).
* The private-\(ac\) cover admits \(c\to a\), with gain \(3xz^2>0\). When \(v=0\), this cover is optimal.
* If \(x\ge z\), changing type \(100\) to \(001\), exchanging core weights \(x,z\), and retaining the entire actual tail changes the numerator by \(3y^2(x-z)\ge0\). The [complete \(001/101\) theorem](private-tail-bound.md) excludes the target strictly for positive core weights.

The two additions leave one missing pair. If private-\(bc\) is optimal and \(v>0\), comparison with private-\(ab\) gives \(yzv\le xyv\), hence \(z\le x\), so the old transfer applies. Any shared or private-\(ac\) optimum, including a tie, admits the indicated completion. Consequently, after \(x<z\), the only remaining branch is uniquely private-\(ab\), with

\[
z>\max(x,y,v)>0.
\]

If \(z>2v\), adding \(c\to a\) and deleting the remaining \(ac\)-faces on type \(101\) gives gain \(3xz(z-2v)>0\), and matching again applies. We therefore need only

\[
v\le z\le2v,\qquad 0<x,y\le z,\qquad u\ge0.
\]

Closed inequalities are deliberately used here: the new bound includes the completion boundary \(z=2v\) and the ordering boundaries. No condition on the second moments, cross-flow, or relation between \(x\) and \(2u\) is needed.

## An actual one-missing-pair comparison

Start with the private-\(ab\) cover. Add \(a\to b\), and delete its retained \(ab\)-faces on type \(100\). The type-\(101\) \(ab\)-faces were already deleted by the chosen repair. The result \(L\) is exactly the saturated legal template with one missing pair \(ac\), and

\[
F_*=F_L+3xy(2u-x).
\]

Every original tail label, weight, and tail arc is retained. The three core scores in \(L\) are

\[
d_a=y+u+v,\qquad d_b=z,\qquad d_c=v.
\]

Let \(\mu\) be its part-moment score mean, and let

\[
V=\sum_iw_i(d_i-\mu)^2.
\]

The [joint single-pair variance theorem](pair-variance-extension.md), with its [independent certificate review](pair-variance-extension-review.md), gives

\[
\frac59N^3-F_L\ge\frac{15}{8}V.
\]

Put \(\ell=x+y+z\). The weighted variance identity on the three core labels, followed by dropping the other nonnegative contributions, gives

\[
V\ge\frac{\mathcal Q}{\ell},
\]

where

\[
\mathcal Q
=xz(y+u)^2+xy(y+u+v-z)^2+yz(z-v)^2.
\]

This uses actual fixed scores, not separately assigned relaxed scores. The scalar lemma below proves

\[
\mathcal R
 :=5\mathcal Q-8xy(2u-x)\ell>0.
\]

It follows that

\[
\boxed{\quad
\frac59N^3-F_*\ge
\frac{3\mathcal R}{8\ell}>0.
\quad}
\]

This closes the only remaining cover and proves the theorem.

## Scalar lemma

**Lemma.** If \(v>0\), \(v\le z\le2v\), \(0<x,y\le z\), and \(u\ge0\), then \(\mathcal R>0\).

**Proof.** Normalize by \(v\), writing

\[
a=\frac{x}{v},\qquad b=\frac{y}{v},\qquad
k=\frac{z}{v}\in[1,2],\qquad r=\frac{u}{v}.
\]

Then \(0<a,b\le k\), and the normalized quartic is a quadratic in \(r\):

\[
\frac{\mathcal R}{v^4}=Ar^2+Br+C,
\]

where

\[
\begin{aligned}
A&=5a(b+k),\\
B&=ab\{10(b+1)-16(a+b+k)\},\\
C&=b\{5akb+5a(b-k+1)^2+5k(k-1)^2
+8a^2(a+b+k)\}.
\end{aligned}
\]

In particular \(A>0\). Set \(p=a/k\), \(q=b/k\), so \(0<p,q\le1\). The exact discriminant factorization is

\[
4AC-B^2=4abk^2(p+q+1)E,
\]

with

\[
E=25(k-1)^2+8k^2(5-3q)p^2
+16kq(kq+5-4k)p.
\]

If \(kq+5-4k\ge0\), every term is nonnegative and the \(p^2\) term is positive. Hence \(E>0\).

Otherwise put \(d=k-1>0\) and \(h=4k-5-kq>0\). Completing the square in \(p\) gives

\[
E\ge25d^2-\frac{8q^2h^2}{5-3q}.
\]

The interval \(1\le k\le2\) gives

\[
h\le d(3-2q),
\qquad
d(3-2q)-h=(2-k)(1+q)\ge0.
\]

Also

\[
q(3-2q)\le\frac98,\qquad
\frac98-q(3-2q)=2(q-3/4)^2,
\qquad
5-3q\ge2.
\]

Therefore

\[
E\ge
\left(25-\frac{81}{16}\right)d^2
=\frac{319}{16}d^2>0.
\]

Thus \(4AC-B^2>0\) throughout the domain. Finally

\[
Ar^2+Br+C
=A\left(r+\frac{B}{2A}\right)^2
+\frac{4AC-B^2}{4A}>0.
\]

In fact this last conclusion holds for every real \(r\); only nonnegative \(u\) is used in the template application. The proof includes \(k=1\), \(k=2\), \(p=1\), \(q=1\), and \(u=0\). Zero \(x\) or \(y\) was separately handled by deleting the zero core label. \(\square\)

## Route and scope

The earlier [actual-tail diagnostic](private-extension.md) showed that optimal-coefficient tournament moment stability alone did not pay the private-\(ab\) repair cost. The present comparison uses a different actual reference object: one missing pair, with all three core scores retained. The new variance theorem supplies a definite loss from their differences.

An initial analytic route revisited the two unresolved \(101/111\) covers through core optimization and conditional score energy. It produced no complete closure and was not developed into an additional theorem or numerical campaign. A direct box split for the present quartic was also considered, then replaced before execution by the shorter discriminant proof above. The only preliminary numerical helper checked three exact identities for this final argument; no parameter search or candidate search was run.

The full \(101/111\) family and the other eleven previously unexcluded two-type pairs remain open after this batch. The new result reduces the total number of unexcluded two-type pairs from thirteen to twelve. It does not strengthen the general finite-support bound or claim a global exclusion of adjacent missing pairs.

## Check and resource

The [exact checker](private-closure-check.py) and [primary result](private-closure-result.json) verify five polynomial identities: the quadratic expansion, discriminant factorization, interval comparison, quadratic maximum, and square completion. They check 818 original actual templates on zero through three tail labels, all assignments to the two types, all tail orientations, and up to twelve deterministic core profiles.

The 818 original cases split into 237 zero-core cases, 325 strict completions, 97 transfers to \(001/101\), and 159 uses of the new variance argument. Including all reference and transformed objects gives 1,399 receiver checks and 164,979 four-label multisets. Four additional exact scalar checks include the endpoints \(k=1,2\), equal core weights, and \(u=0\). Both discriminant branches are exercised. The receiver checks complete repeated-label legality; the arbitrary-support and real-weight scope follows from the analytic proof.

The first and only primary run passed. It used \(0.162893\) process CPU seconds before result export and \(23,134,208\) peak RSS bytes. The earlier independent identity helper recorded \(0.000979\) CPU seconds and \(21,610,496\) peak RSS bytes. No failed process run, solver, dependency installation, stochastic search, or earlier frozen-file edit occurred. Final replay resources and the complete provenance record are retained in [the independent review](private-closure-review.md).

The comparison, scalar proof, and boundary cases were independently audited by the cover reviewer and its separate analytic child. The final artifact audit checks the note, source, result, dependencies, and one replay. The source and dependency hashes are retained in the result and review without overwriting the primary timings.

Reproduce from the repository root, preserving the primary result:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project research/weighted-template-counterexample/work/private-closure-check.py /private/tmp/private-closure-replay.json
```
