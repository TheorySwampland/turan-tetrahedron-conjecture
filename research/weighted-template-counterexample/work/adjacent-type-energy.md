# Tail-type score energy

## Result and scope

For exactly two adjacent missing pairs, the eight incidence types determine more than a tail second-moment bound. Their moments also constrain score energy and the directed flow between types. This note gives an explicit arbitrary-support upper bound that retains those constraints.

The bound is necessary for actual templates. Optimizing its variables subject only to the stated inequalities remains a relaxation: this note does not prove that every feasible aggregate vector has a realizing weighted orientation, or exclude the whole adjacent-pair class.

An exact example with positive core weights demonstrates the distinction. It passes joint incidence and conditional score Jensen, giving a false upper value above \(5/9\). The new pair-atom and target-atom inequalities both reject it. No numerical search was needed to construct the example.

## Coupled type data

Use the notation of [adjacent-type-bound.md](adjacent-type-bound.md): the missing pairs are \(ab,ac\), \(b\to c\), and \(x=w_a,y=w_b,z=w_c\), with \(s=x+y+z\). A type \(\sigma\in\{0,1\}^3\) records which core labels send arcs to a tail label. Write

\[
h_\sigma=\sum_{i\in\sigma}w_i,\qquad
Q_\sigma=\sum_{i\in\sigma}w_i^2,\qquad
R_\sigma=\sum_{i\in\sigma}w_i^3.
\]

The outgoing core mass of every label in this type is

\[
\ell_\sigma=x(1-\sigma_a)+y(1-\sigma_b)+z(1-\sigma_c).
\]

The core scores are fixed by the type masses:

\[
p_i=\sum_\sigma \sigma_i h_\sigma,\qquad
d_a=p_a,\quad d_b=z+p_b,\quad d_c=p_c.
\]

The repair mass is \(T=h_{101}\). Thus the exact optimal repair cost remains

\[
P=6\min\{xyz,\min(xy,xz,yz)h_{101}\}.
\]

For distinct types define the directed flow

\[
A_{\sigma\rho}=\sum_{\substack{i\in\sigma,\ j\in\rho\\ i\to j}}w_iw_j.
\]

It satisfies \(A_{\sigma\rho}\ge0\) and

\[
A_{\sigma\rho}+A_{\rho\sigma}=h_\sigma h_\rho.
\]

Write \(A_\sigma=\sum_{\rho\ne\sigma}A_{\sigma\rho}\). The total weighted score in type \(\sigma\) is exactly

\[
L_\sigma:=\sum_{i\in\sigma}w_i d_i
=h_\sigma\ell_\sigma+\frac{h_\sigma^2-Q_\sigma}{2}+A_\sigma.
\]

The middle term counts each internal tournament pair once. In particular, the type scores cannot be chosen independently of these flows and moments.

## Pair-atom constraint

The product weights \(w_iw_j\), for \(i\in\sigma,j\in\rho\), partition into the two possible arc directions. The sum of their squares is \(Q_\sigma Q_\rho\). Concentrating squares within each direction gives the universal inequality

\[
\boxed{\quad
Q_\sigma Q_\rho\le A_{\sigma\rho}^2+A_{\rho\sigma}^2.
\quad}
\]

For example, if \(Q_\sigma=h_\sigma^2\) and \(Q_\rho=h_\rho^2\), each type contains one positive label, and this inequality forces

\[
A_{\sigma\rho}\in\{0,h_\sigma h_\rho\}.
\]

Independent interval bounds \(0\le A_{\sigma\rho}\le h_\sigma h_\rho\) miss this restriction.

The pair inequalities are necessary, not a complete realization criterion. All pair flows must arise from one common collection of weighted labels and one tournament on the tail. In particular, selecting one largest label from each positive type gives a single tournament of these representatives; separate pairwise choices do not replace that joint requirement.

## Target-atom energy

Fix a source type \(\sigma\) and a target type \(\rho\). For \(i\in\sigma\), let \(f_i^\rho\) be its outgoing mass inside \(\rho\). The target weights split into outgoing and incoming sets, so

\[
Q_\rho\le(f_i^\rho)^2+(h_\rho-f_i^\rho)^2.
\]

Multiply by \(w_i\), sum over the source type, and use \(\sum_iw_i f_i^\rho=A_{\sigma\rho}\). Together with weighted Jensen, this gives

\[
\boxed{\quad
\sum_{i\in\sigma}w_i(f_i^\rho)^2
\ge
\max\left\{
\frac{A_{\sigma\rho}^2}{h_\sigma},
\ h_\rho A_{\sigma\rho}
-\frac{h_\sigma}{2}(h_\rho^2-Q_\rho)
\right\}.
\quad}
\]

When the target is a single positive label, this becomes the exact identity \(\sum_iw_i(f_i^\rho)^2=h_\rho A_{\sigma\rho}\).

Now let \(f_i=\sum_{\rho\ne\sigma}f_i^\rho\), and put

\[
H_\sigma=\sum_{\rho\ne\sigma}h_\rho,\qquad
Q_\sigma^{\rm ext}=\sum_{\rho\ne\sigma}Q_\rho.
\]

Pooling the external targets gives another bound by the same argument. Alternatively, use \(f_i^2\ge\sum_{\rho\ne\sigma}(f_i^\rho)^2\) and sum the individual target bounds. Therefore

\[
\sum_{i\in\sigma}w_i f_i^2\ge\Psi_\sigma,
\]

where

\[
\begin{aligned}
\Psi_\sigma=\max\Bigg\{&
\frac{A_\sigma^2}{h_\sigma},
H_\sigma A_\sigma-\frac{h_\sigma}{2}
(H_\sigma^2-Q_\sigma^{\rm ext}),\\
&
\sum_{\rho\ne\sigma}
\max\left(
\frac{A_{\sigma\rho}^2}{h_\sigma},
h_\rho A_{\sigma\rho}
-\frac{h_\sigma}{2}(h_\rho^2-Q_\rho)
\right)
\Bigg\}.
\end{aligned}
\]

Zero-mass target types contribute zero.

## Cubic moment and internal score

For one positive type, abbreviate its data by \(h,Q,R,\ell,A,L\). The cubic moment has two elementary lower bounds:

\[
R\ge M(h,Q):=
\max\left\{\frac{Q^2}{h},\frac{3hQ-h^3}{2}\right\}.
\]

The first is weighted Cauchy. The second follows from

\[
h^3-3hQ+2R
=6\sum_{i<j<k}w_iw_jw_k\ge0.
\]

Let \(e_i\) be the outgoing score of \(i\) within its own type. Then \(\sum_iw_i e_i=(h^2-Q)/2\). The self-contained [weighted tournament bound](structure.md) applies to this internal tournament and gives \(R+3\sum_iw_i e_i^2\ge4h^3/9\). Combining it with the separate moment and score bounds yields

\[
R+3\sum_iw_i e_i^2\ge
I(h,Q):=
\max\left\{\frac{4h^3}{9},
M(h,Q)+\frac{3(h^2-Q)^2}{4h}\right\}.
\]

These bounds require no limit on the number of labels in a type.

## Mixed internal and external energy

The mixed term also has a useful lower bound. Let \(H\) be the total tail mass outside the type and \(A=\sum_iw_i f_i\). For each external tail label \(j\), let \(S_j\) be the labels of this type sending an arc to \(j\), and let \(m_j\) be their total mass. The internal tournament on \(S_j\) implies

\[
\sum_{i\in S_j}w_i e_i
\ge\frac12\left(m_j^2-\sum_{i\in S_j}w_i^2\right).
\]

Multiply by \(w_j\) and sum. Jensen gives \(\sum_jw_jm_j^2\ge A^2/H\), while \(\sum_iw_i^2 f_i\le HQ\). Therefore, for \(H>0\),

\[
6\sum_iw_i e_i f_i
\ge\Gamma:=3\max\left(0,\frac{A^2}{H}-HQ\right).
\]

Set \(\Gamma=0\) when \(H=0\); the mixed term is then also zero.

## Full type bound

For a label in the type, \(d_i=\ell+e_i+f_i\), where both \(e_i\) and \(f_i\) are nonnegative. Exact expansion gives

\[
\begin{aligned}
R+3\sum_iw_i d_i^2
={}&R+3\sum_iw_i e_i^2
+3h\ell^2+3\ell(h^2-Q)+6\ell A\\
&+6\sum_iw_i e_i f_i+3\sum_iw_i f_i^2.
\end{aligned}
\]

Use \(I,\Psi,\Gamma\) in this expansion. A second bound follows by applying Jensen directly to the full scores and using \(M\). Thus

\[
\boxed{\quad
R_\sigma+3\sum_{i\in\sigma}w_i d_i^2
\ge B_\sigma:=
\max\left\{
M_\sigma+\frac{3L_\sigma^2}{h_\sigma},
I_\sigma+3h_\sigma\ell_\sigma^2
+3\ell_\sigma(h_\sigma^2-Q_\sigma)
+6\ell_\sigma A_\sigma+3\Psi_\sigma+\Gamma_\sigma
\right\}.
\quad}
\]

Here \(M_\sigma=M(h_\sigma,Q_\sigma)\), and similarly for \(I_\sigma\). Types of mass zero are omitted, so no division by zero occurs.

The resulting arbitrary-support density bound is

\[
\boxed{\quad
F_{\max}\le
1-\left[s^3-3yz(s+x)\right]
-3\left[xp_a^2+y(z+p_b)^2+zp_c^2\right]
-\sum_{\sigma:h_\sigma>0}B_\sigma-P.
\quad}
\]

Every actual adjacent-pair template satisfies the incidence equations, pair-atom inequalities, and this energy bound simultaneously. The only earlier theorem used in the displayed estimate is the self-contained tournament theorem.

## Exact fractional-flow obstruction

To see why the atom constraints matter, set

\[
x=y=z=\frac1{100},\qquad
h_{000}=h_{111}=h=\frac{97}{200},\qquad
Q_{000}=Q_{111}=h^2,
\]

with all other types zero. These incidence and moment data are realized by one positive label of each type. The core scores are \((h,h+1/100,h)\), and the repair cost is zero.

However, give these two types the proposed flows

\[
A_{000,111}=\frac{8827}{80000},\qquad
A_{111,000}=\frac{9991}{80000}.
\]

They sum to \(h^2\). The exact type-score identities would assign both types the same average score \(103/400\). Ordinary conditional score Jensen, even with the sharp cubic value \(R_\sigma=h^3\), gives the relaxed density

\[
\widehat F_J
=\frac{8918421}{16000000}
=\frac59+\frac{265789}{144000000}>\frac59.
\]

Even the strengthened internal moment bound \(I\), combined with only external Jensen, permits this same value. The flows nevertheless have no realizing orientation: two positive labels admit one directed edge. Quantitatively,

\[
Q_{000}Q_{111}
-A_{000,111}^2-A_{111,000}^2
=\frac{88190557}{3200000000}>0,
\]

violating the pair-atom constraint.

The new target-atom energy independently detects the same error. It gives \(B_{000}=B_{111}=4732727/16000000\), so evaluation of the strengthened density expression at this aggregate point is only \(3095439/8000000<5/9\). This evaluation illustrates the strength of the necessary energy inequality; the proposed aggregate point itself remains unrealizable.

## Verification and limitation

The assembled moment, flow, and energy bounds passed two independent analytic reviews, including the mixed-energy correction. The audits checked that the maxima combine bounds for the same quantities and do not double count any energy term.

[adjacent-type-energy-check.py](adjacent-type-energy-check.py) verifies the exact fractional-flow obstruction and exercises the universal identities and inequalities on actual orientations with exact rational arithmetic. The output, case counts, and source hashes are in [adjacent-type-energy-result.json](adjacent-type-energy-result.json). Those finite checks support the analytic proof and do not establish a universal density exclusion.

The checker exhausts 137 orientations on three through five labels with \(b\to c\) fixed, using three weight vectors per orientation, including zero weights. It also checks 32 selected six-label orientations at two weight vectors and one additional fixture with a positive mixed-energy correction. In total, 476 orientation-weight cases give 784 positive-type checks, 353 pair-atom checks, seven positive mixed corrections, and 35,955 full four-label-multiset legality checks. One measured replay used approximately 0.11 CPU seconds and 25 MiB peak resident memory. No optimization run or numerical parameter search was used in this branch.

The remaining issue is optimization together with realizability of the type moments and cross flows. Neither the incidence polytope nor these added inequalities alone are claimed to characterize the full feasible set.

Reproduce the exact checks from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-type-energy-check.py --output research/weighted-template-counterexample/work/adjacent-type-energy-result.json
```
