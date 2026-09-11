# Conditional bound for alternating tail groups

## Scope

This note records analytic reductions for the two incidence pairs \(001/110\) and \(001/111\). It does not prove either unrestricted two-type family. The orientation and module arguments were derived analytically without computational checks. Two tiny exact polynomial expansion helpers supported the later atom-case identity, using 0.015024 process CPU seconds in total; a reproducible exact identity checker is linked below. No numerical search or grid was used on this route.

Let the original core have weights \((x,y,z)\) at \((a,b,c)\), missing pairs \(ab,ac\), and the arc \(b\to c\). Both families give \(a,b\) identical incidence to every tail label. Collapse them to a tournament label \(M\) of weight \(s=x+y\), with \(M\to c\). Let \(I\) be the type-\(001\) group, of mass \(u\), and let \(P\) be the other group, of mass \(p\). Thus

\[
c\to I\to M,\qquad M\to P.
\]

For \(001/110\), additionally \(P\to c\); for \(001/111\), instead \(c\to P\). All internal and cross-group tail arcs are otherwise arbitrary. The density numerator of the saturated template is

\[
F=N^3-S+3xz(2p-x),\qquad
S=\sum_iw_i^3+3\sum_iw_i d_i^2.
\]

The gain is independent of the direction of each \(c\)-tail arc. Neither original incidence pair contains type \(101\), so saturation is legal without repair. Every unsaturated legal template with the same orientation and weights is dominated by this saturation.

When \(0<p<s\), optimizing the split gives \(x=p,y=s-p\), with gain \(3zp^2\). Therefore the target in the collapsed tournament is

\[
S\ge\frac49N^3+3zp^2.
\]

## Orientation change to an excluded family

Define the tail quantities

\[
Q_I=\sum_{i\in I}w_i^2,\qquad Q_P=\sum_{i\in P}w_i^2,
\qquad W_{IP}=\sum_{i\in I,\ j\in P\atop i\to j}w_iw_j,
\qquad W_{PI}=up-W_{IP}.
\]

Write \(e_i\) for each label's outgoing score inside the entire tail \(I\cup P\), and set \(J_I=\sum_{i\in I}w_ie_i\), with \(J_P\) defined similarly. Counting each internal pair once gives

\[
2J_I=u^2-Q_I+2W_{IP},\qquad
2J_P=p^2-Q_P+2W_{PI}.
\]

### Alternating pair

For \(001/110\), reverse every arc between \(c\) and the tail, retaining \(M\to c\). The original types become \(000/111\), a family excluded by the [marked-tournament theorem and its template connection](marked-template-connection.md). Saturation after this change is legal.

The score of \(c\) changes from \(u\) to \(p\); each \(I\)-score increases by \(z\), and each \(P\)-score decreases by \(z\). Every other score is unchanged. Thus

\[
\begin{aligned}
S_{\rm old}-S_{\rm new}
&=3z(u^2-p^2)-6z(J_I+su)-3uz^2+6zJ_P+3pz^2\\
&=3z\bigl[Q_I-Q_P+2(W_{PI}-W_{IP})-u(2s+z)+zp\bigr].
\end{aligned}
\]

The split gain is unchanged, so this is also \(F_{\rm new}-F_{\rm old}\). Consequently

\[
Q_I-Q_P+2(W_{PI}-W_{IP})-u(2s+z)+zp\ge0
\]

is a sufficient exclusion screen.

Reversing only the \(c\)-\(I\) arcs instead produces the already excluded pair \(000/110\). The corresponding change is

\[
F_{\rm new}-F_{\rm old}
=3z\bigl[Q_I-2W_{IP}-u(2s+z)\bigr].
\]

### Pair with common outgoing incidence at c

For \(001/111\), reverse only the \(c\)-\(I\) arcs. This produces \(000/111\), again with legal saturation and unchanged split gain. The score of \(c\) changes from \(u+p\) to \(p\); each \(I\)-score increases by \(z\), and every other tail score is unchanged. Therefore

\[
\begin{aligned}
F_{\rm new}-F_{\rm old}
&=3z\bigl[(u+p)^2-p^2-2J_I-2su-uz\bigr]\\
&=3z\bigl[Q_I+2W_{PI}-u(2s+z)\bigr].
\end{aligned}
\]

Nonnegativity of the last bracket is a sufficient exclusion screen.

### Sign example

These comparisons have no universal sign. Both examples below use \(x=p=1,y=1,z=1\), so \(s=2>p\), and one atom in each tail group.

* If the \(I\)-atom has weight \(5\), the \(P\)-atom has weight \(1\), and \(P\to I\), then \(Q_I=25,Q_P=1,W_{PI}=5,W_{IP}=0\). Both changes to \(000/111\) have bracket \(10\), hence increase \(F\) by \(30\).
* If both atoms have weight \(1\), and \(I\to P\), then the alternating-pair bracket is \(-6\), while the \(001/111\) bracket is \(-4\). Both proposed changes decrease \(F\).

The negative comparisons disprove only the universal monotonicity of these particular orientation changes. They do not disprove the target inequality.

## Module collapse

A tournament module \(G\) has identical incidence from each of its labels toward every label outside \(G\). Let its total mass be \(g\), second moment \(Q_G\), internal energy \(S_G\), and outgoing mass outside \(G\) be \(B\). Collapse it to a single atom of mass \(g\), producing energy \(S'\).

All outside scores are unchanged. If \(e_i\) is the internal score of \(i\in G\), then the old full score is \(e_i+B\), and the collapsed score is \(B\). Hence

\[
S-S'=S_G-g^3+6B\sum_{i\in G}w_ie_i
=S_G-g^3+3B(g^2-Q_G).
\]

For the subtournament induced by \(P\), write \(F_P=p^3-S_P\). The following elementary bound will suffice:

\[
0\le F_P\le\frac32p(p^2-Q_P).
\]

Indeed, its density polynomial contains one of the two repeated-label monomials \(3w_i^2w_j,3w_iw_j^2\) for each unordered pair, and \(6w_iw_jw_k\) precisely for each directed triangle. Meanwhile

\[
\frac32p(p^2-Q_P)
=3\sum_{i<j}(w_i^2w_j+w_iw_j^2)
+9\sum_{i<j<k}w_iw_jw_k.
\]

Subtracting the density polynomial leaves nonnegative coefficients.

### Every cross arc points from P to I

Assume \(001/110\) and \(P\to I\) on every cross pair. The union \(G=P\cup\{c\}\) is a module: it receives every arc from \(M\) and points to all of \(I\). Thus \(g=p+z\), its outside outgoing mass is \(u\), and

\[
Q_G=Q_P+z^2,\qquad
S_G=S_P+z^3+3z(p^2-Q_P)+3pz^2.
\]

The module identity becomes

\[
S-S'-3zp^2
=-F_P+3u(p^2-Q_P)+3z(2up-p^2-Q_P).
\]

If \(u\ge p\), the elementary bound yields

\[
S-S'-3zp^2
\ge\left(3u-\frac32p+3z\right)(p^2-Q_P)+6zp(u-p)\ge0.
\]

The ordinary tournament theorem applied after collapse gives \(S'\ge4N^3/9\). Therefore the full target is proved whenever every cross arc points from \(P\) to \(I\) and \(u\ge p\), with arbitrary internal orientation and arbitrary support sizes in both groups.

### Every cross arc points from I to P

Assume \(001/110\) and \(I\to P\) on every cross pair. Now \(G=\{M\}\cup P\) is a module: it receives every arc from \(I\) and points to \(c\). Its outgoing mass outside the module is \(z\), and

\[
Q_G=s^2+Q_P,\qquad S_G=s^3+3sp^2+S_P.
\]

The exact residual is

\[
S-S'-3zp^2
=-F_P+3z(p^2-Q_P)+3p\bigl[z(2s-p)-s^2\bigr].
\]

If \(0<p<s\) and

\[
z\ge\frac{s^2}{2s-p},
\]

then \(z>p/2\). Consequently

\[
S-S'-3zp^2
\ge\left(3z-\frac32p\right)(p^2-Q_P)
+3p\bigl[z(2s-p)-s^2\bigr]\ge0.
\]

Applying the ordinary tournament theorem after collapse proves the target under this second uniform-cross condition.

## Limit of orientation and module argument

The module arguments need uniform direction on all cross arcs. For mixed cross orientations, neither proposed union is necessarily a module. Even with a uniform direction, the arguments leave \(P\to I\) with \(u<p\), and \(I\to P\) with \(z<s^2/(2s-p)\), unresolved unless another screen applies.

The orientation-change identities apply to arbitrary cross orientations, but their signs depend on second moments and directed crossflow. No universal sign or combination of these screens has been established. These are conditional exclusions and exact descriptions of failed universal reductions, rather than a proof or counterexample for either complete two-type family.

## Exact atom-case strip

Continue with \(001/110\), and assume \(u,p>0\). Write \(A=W_{IP}\in[0,up]\). If both tail groups are single atoms, but their crossflow is allowed the relaxed continuous value \(A\), the group-Jensen expression is

\[
\begin{aligned}
B_{\rm atom}(A)
={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+3u\left(s+\frac Au\right)^2
+3p\left(z+u-\frac Ap\right)^2.
\end{aligned}
\]

Continuous crossflow between two atoms is a relaxation; it need not be realized by a tournament arc. Minimizing over all real \(A\), rather than the feasible interval, only weakens a lower bound. Put \(t=u+p\). The unconstrained minimizer and minimum are

\[
A_* =\frac{up(z+u-s)}{t},
\]

\[
\begin{aligned}
B_*={}&s^3+z^3+u^3+p^3+3s(z+p)^2+3zu^2\\
&+\frac3t(us+pz+up)^2.
\end{aligned}
\]

The exact completion of the square is

\[
B_{\rm atom}(A)-B_*
=\frac{3t}{up}(A-A_*)^2.
\]

To compare the minimum to the target, assume \(s\ge p\) and put

\[
r=s-p,\qquad v=u-p,\qquad L=r+v+z.
\]

Define the ordinary ternary tournament gap

\[
P(r,v,z)=5L^3-27(r^2z+rv^2+vz^2+2rvz).
\]

When \(r,v,z\ge0\), the ordinary tournament theorem gives \(P\ge0\). The following polynomial identity is exact:

\[
\boxed{
9(u+p)\left(B_*-\frac49N^3-3zp^2\right)
=(u+p)P(r,v,z)+9p(p-v)L^2+54pvr(v+z).
}
\]

Every term on the right is nonnegative when \(0\le v\le p\). Thus the atom-case target holds for the entire strip

\[
p\le u\le2p,\qquad s\ge p,\qquad z\ge0,
\]

even after allowing arbitrary real \(A\) in the relaxed minimization.

## Arbitrary-support strip

An elementary moment comparison promotes part of the atom strip to arbitrary support and arbitrary cross orientation. For a nonnegative group of mass \(h\), second moment \(Q\), and cubic moment \(R\), expansion gives

\[
h^3-3hQ+2R=6\sum_{i<j<k}w_iw_jw_k\ge0.
\]

Consequently, for every \(b\ge h/2\),

\[
\begin{aligned}
&R+3h\left(b+\frac{h^2-Q}{2h}\right)^2-h^3-3hb^2\\
&\quad=\frac12(h^3-3hQ+2R)
+3\left(b-\frac h2\right)(h^2-Q)
+\frac{3}{4h}(h^2-Q)^2\ge0.
\end{aligned}
\]

Here \(Q\le h^2\). This comparison needs no exact characterization of attainable moments.

For the actual \(I\)-group, the external part of its mean score is \(b_I=s+A/u\); for \(P\), it is \(b_P=z+(up-A)/p\). Jensen within each group gives

\[
\begin{aligned}
S\ge{}&s^3+z^3+3s(z+p)^2+3zu^2+R_I+R_P\\
&+3u\left(b_I+\frac{u^2-Q_I}{2u}\right)^2
+3p\left(b_P+\frac{p^2-Q_P}{2p}\right)^2.
\end{aligned}
\]

Assume

\[
0<p\le s,\qquad p\le u\le2p,\qquad z\ge\frac p2.
\]

Then \(b_I\ge s\ge p\ge u/2\) and \(b_P\ge z\ge p/2\). The moment comparison replaces each group term by its atom value without increasing the lower bound. It follows that

\[
S\ge B_{\rm atom}(A)\ge B_*\ge\frac49N^3+3zp^2.
\]

This proves an arbitrary-support, arbitrary-cross-orientation exclusion for \(001/110\) in the displayed weight region. It is stronger than an atom-only or uniform-cross statement.

## Exact identity check

The [standalone checker](alternating-group-hard-check.py) verifies the completed square, the atom-strip identity, and the moment-comparison algebra by integer polynomial expansion. Its [result](alternating-group-hard-result.json) records the checked identities, source hash, and measured CPU time. The signs used in the proofs follow analytically from the stated hypotheses; no finite fixture set substitutes for those hypotheses.

The two exploratory expansion helpers took 0.007324 and 0.007700 process CPU seconds. They expanded the atom-gap polynomial after substituting \((s,u)=(p+r,p+v)\) and \((s,u)=(p+r,u)\), respectively. The first exposed the exact identity above. Reproduce the retained check from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache \
PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache \
uv run --no-project python research/weighted-template-counterexample/work/alternating-group-hard-check.py \
    --output research/weighted-template-counterexample/work/alternating-group-hard-result.json
```

## Remaining gap

The arbitrary-support strip excludes an additional continuous weight region. It does not settle the remaining mixed-cross cases or either full two-type family. In particular, a group-Jensen lower bound outside the stated region must not be assumed to prove the target universally.
