# Directed-cycle matching bound

Together with the noncyclic cases, this result is assembled into [the arbitrary-support matching theorem](matching-theorem.md).

## Result

Let a legal weighted template have a missing-pair graph that is a matching. Suppose two parts have masses \(a,b>1/3\), and the arcs between their four endpoints form a directed four-cycle. Then the template's limiting density is strictly below \(5/9\), regardless of the number or weights of tail parts. More precisely, put

\[
c=1-a-b,\qquad \Delta=ab-c^2.
\]

The bound proved below is

\[
F\le\frac59-\min\left\{\frac{\Delta^2}{40},\frac{3\Delta^3}{8}\right\}<\frac59.
\]

This closes the entire directed-cycle case of the score relaxation in [matching-bound.md](matching-bound.md), including clipped scores. It does not by itself settle the other heavy cross-orientations. The proof uses the previously reviewed tail-concentration inequality and the exact cycle-repair formula. Zero endpoint weights and zero tail mass are included.

## Moment gap

Write

\[
\mu=ab+c(a+b)=c+\Delta,\qquad
J=\frac49-(a^3+b^3+c^3+3\mu^2).
\]

The heavy-mass assumptions give \(0<\Delta\le ab\le1/4\). Two useful bounds on the possible moment gain are

\[
J\le\frac{\Delta^2}{8},\qquad
J\le\frac{3\Delta^3}{4}.
\]

To prove them, set \(a=1/3+x,b=1/3+y\), \(s=x+y\in(0,1/3]\), \(p=xy\in(0,s^2/4]\), and \(h=s^2-p\). Direct expansion gives

\[
\Delta=s-h,
\qquad J=3(ps-h^2).
\]

For fixed \(s\), both \(J/\Delta^2\) and \(J/\Delta^3\) increase with \(p\). Indeed, with \(J_p=\partial J/\partial p\) and \(\Delta_p=1\), their derivative numerators are

\[
J_p\Delta-2J=3s(s+s^2-3p)>0,
\]

\[
J_p\Delta-3J=3(s^2+s^3-4ps+h^2)>0.
\]

The second sign uses \(4p\le s^2\). At \(p=s^2/4\), the exact identities

\[
\Delta^2-8J=\frac{s^2(15s-4)^2}{16},
\qquad
\frac{3\Delta^3}{4}-J=\frac{81s^5(4-s)}{256}
\]

give the stated bounds. This ratio argument applies even when \(J\) is negative.

## Score variance

Let \(E_0\) be the bounded score minimum in the heavy-part note. Every feasible score vector has weighted mean \(\mu\). Hence

\[
V:=E_0-\mu^2
=\sum_{i\in A\cup B}w_i(d_i-\mu)^2+c(t-\mu)^2\ge0
\]

at a minimizing vector. If an endpoint of weight \(q\) has heavy outneighbor weight \(z<\Delta\), its upper score bound is \(c+z<\mu\). This implies both

\[
V\ge q(\Delta-z)^2,
\qquad
V\ge\frac{q}{1-q}(\Delta-z)^2.
\]

For the second inequality, if the endpoint score differs from the mean by \(-u\), the other coordinates have total weighted deviation \(qu\). Weighted Cauchy gives squared deviation at least \(q^2u^2/(1-q)\) on those coordinates. Adding the endpoint's \(qu^2\) proves the claim. The heavy-mass assumptions ensure \(q<1\); no division by the tail mass is used.

Let \(m\) be a smallest endpoint weight, \(u\) its predecessor around the directed cycle, \(v\) the predecessor of \(u\), and \(r\) the remaining endpoint. Thus

\[
v\longrightarrow u\longrightarrow m\longrightarrow r\longrightarrow v,
\qquad m+v>1/3,\quad u+r>1/3.
\]

The exact repair cost \(P\) of this heavy cycle is six times the product of its three smallest endpoint weights. The third smallest endpoint exceeds \(1/6\): the part not containing a largest endpoint has both its endpoints among the three smaller ones and mass greater than \(1/3\).

## Case bound

If \(m\ge\Delta/2\), then

\[
P>6\left(\frac\Delta2\right)^2\frac16
=\frac{\Delta^2}{4}.
\]

Thus \(3V+P-J>\Delta^2/8\).

Now assume \(m<\Delta/2\). If \(u\ge1/6\), the conditional variance bound at \(u\) gives

\[
3V\ge\frac{3u}{1-u}(\Delta-m)^2
>\frac{3\Delta^2}{20},
\]

so \(3V+P-J>\Delta^2/40\).

If instead \(u<\Delta/2\), then

\[
v>\frac13-\frac\Delta2\ge\frac5{24}.
\]

The ordinary variance bound at \(v\) yields

\[
3V\ge3v(\Delta-u)^2>\frac{5\Delta^2}{32},
\]

and therefore \(3V+P-J>\Delta^2/32\).

The remaining case is \(\Delta/2\le u<1/6\). Here \(v>5/24\) and \(r>1/6\), so \(m,u\) are the two smallest weights and

\[
P=6m u\min(v,r)\ge m u.
\]

Combining this with the variance contribution at \(u\) gives

\[
\begin{aligned}
3V+P
&\ge3u\left((\Delta-m)^2+\frac m3\right)\\
&\ge\frac94u\Delta^2
\ge\frac98\Delta^3.
\end{aligned}
\]

The middle step follows from the nonnegative identity

\[
(\Delta-m)^2+\frac m3-\frac34\Delta^2
=\left(m-\frac\Delta2\right)^2+m\left(\frac13-\Delta\right)\ge0.
\]

Thus \(3V+P-J\ge3\Delta^3/8\) in this last case. The four cases cover their shared boundaries and remain valid when a smallest endpoint has weight zero.

Finally, the reviewed tail reduction and the nonnegativity of all other cycle costs give

\[
F\le1-a^3-b^3-c^3-3E_0-P
=\frac59+J-3V-P.
\]

The four margins prove the quantitative claim. When \(c=0\), the same energy and mean identity hold without a tail coordinate, so the proof applies directly.

## Verification

The [independent analytic review](matching-cycle-review.md) passed the moment ratios, the variance inequalities, all four cases, their quantitative margins, and the zero-weight and zero-tail boundaries. A separate scalar audit independently verified both ratio bounds. [matching_cycle_bound.py](matching_cycle_bound.py) checks the five polynomial identities by exact coefficient arithmetic; it supplies no numerical optimization or sampling claim. Its [result](matching-cycle-bound-result.json) records the checked identity and source hashes.

From the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/matching_cycle_bound.py --output research/weighted-template-counterexample/work/matching-cycle-bound-result.json
```
