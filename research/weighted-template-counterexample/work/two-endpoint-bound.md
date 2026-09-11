# Conditioning on both arc endpoints

## Status

This note gives exact sufficient bounds for the [designated-arc target](two-mark-collapse-reduction.md), using both endpoint scores, all four tail incidence groups, their second moments, and every cut between those groups. The general target remains open. No counterexample or additional entire type-family exclusion is claimed.

The [rational implementation](two-endpoint-bound.py) and [record](two-endpoint-bound.json) evaluate the twelve previously frozen actual tournament records and one explicit calibration. All thirteen satisfy the target using the endpoint and moment bounds below. The simultaneous cut constraints improve the energy estimate on eight records but certify no additional records in this particular set. Thus these finite results establish a stronger usable estimate, not a global proof or an independently sampled search campaign.

## Endpoint identity

Let a finite complete tournament have nonnegative real weights of total \(N>0\), and distinguish \(M\to c\). Write

\[
s=w_M,\quad z=w_c,\quad d=d_M=p+z,\quad r=d_c,
\quad h=N-s-z.
\]

The substantive target has \(0<p<s\) and \(z>0\), hence \(h>0\). Zero-weight labels can be removed. Define

\[
Q=\sum_iw_i^2,\quad R=\sum_iw_i^3,
\quad E=\sum_iw_id_i^2,\quad S=R+3E,
\quad \mu=\frac{N^2-Q}{2N}.
\]

Set

\[
B=sd+zr,\qquad C=sd^2+zr^2,\qquad K=N\mu-B.
\]

The total weighted score of the tail is exactly \(K\). Jensen on the tail, keeping both endpoints separate, gives

\[
E\ge C+\frac{K^2}{h},\qquad
V:=E-N\mu^2\ge V_2:=C+\frac{K^2}{h}-N\mu^2.
\]

Consequently the [joint variance theorem](marked-variance.md) gives

\[
S\ge\frac{4N^3}{9}
+\frac{3(Q-N^2/3)^2}{4N}
+\frac{15}{8}V_2.
\]

Unlike a one-endpoint condition, this retains both \(d_M=p+z\) and \(d_c=r\), with the exact remaining score sum rather than independently chosen tail scores.

When normalized to \(N=1\), this right side is a quadratic function of \(\mu\). If only a necessary moment interval is known, its minimum over that interval is obtained by clipping

\[
\mu_0=\frac{8h+15B}{3(5+3h)}
\]

to the corresponding interval for \(\mu=(1-Q)/2\). This optional elimination is weaker than retaining the actual moment and incidence data. The implementation below retains those data rather than using this elimination.

## Four incidence groups

Partition the tail according to

\[
\alpha_i=\mathbf1_{i\to M},\qquad
\beta_i=\mathbf1_{i\to c}.
\]

For a positive group \(g\in\{00,01,10,11\}\), let its mass and second moment be \(h_g,Q_g\), and put

\[
o_g=s\alpha_g+z\beta_g.
\]

This is the fixed endpoint contribution to every full outgoing score in that group. The remaining contribution comes from its outgoing arcs within the tail. In particular,

\[
0<Q_g\le h_g^2,
\qquad \sum_gh_g=h,
\qquad \sum_gQ_g=Q-s^2-z^2.
\]

The marginal identities are

\[
\sum_{\alpha_g=0}h_g=p,
\qquad \sum_{\beta_g=0}h_g=r.
\]

Thus the group data enforce the atom-square capacities of both endpoint rows. For example,

\[
Q-s^2-z^2\le\sum_gh_g^2
\le p^2+(h-p)^2.
\]

Moment and score variables violating these necessary conditions are not eligible inputs to a theorem about actual tournaments.

Let \(T_g=\sum_{i\in g}w_id_i\) be the group's full weighted score sum. For a union \(A\) of groups, put

\[
h_A=\sum_{g\in A}h_g,\quad Q_A=\sum_{g\in A}Q_g,
\quad O_A=\sum_{g\in A}h_go_g,
\quad L_A=O_A+\frac{h_A^2-Q_A}{2}.
\]

Counting all internal pairs of the union gives the exact identity

\[
\sum_{g\in A}T_g
=L_A+\sum_{\substack{i\in A,j\notin A\\i\to j}}w_iw_j.
\]

Here the second sum runs only over tail labels across the indicated cut. Therefore every nonempty proper group union obeys

\[
L_A\le\sum_{g\in A}T_g\le K-L_{A^c}.
\]

For the entire tail, the outgoing cut is empty and

\[
K=\sum_gh_go_g+\frac{h^2-\sum_gQ_g}{2}.
\]

There are at most fourteen lower-cut inequalities, or seven complementary cut partitions. These constraints retain obligatory internal pair contributions; they are stronger than merely requiring every score to exceed its endpoint offset.

## Explicit cut correction

For a proper cut with \(0<h_A<h\), set

\[
I_A=[L_A,K-L_{A^c}].
\]

Two-group Jensen on the tail gives

\[
\begin{aligned}
E_{\rm tail}
&\ge\min_{t\in I_A}
\left\{\frac{t^2}{h_A}+\frac{(K-t)^2}{h-h_A}\right\}\\
&=\frac{K^2}{h}
+\frac{h}{h_A(h-h_A)}
\operatorname{dist}\!\left(\frac{h_AK}{h},I_A\right)^2.
\end{aligned}
\]

Adding this correction to \(V_2\) gives an explicit stronger input to the joint variance theorem. Corrections for different cuts may be maximized; they must not be summed without another argument because the cuts overlap. Empty intervals indicate inconsistent summary data. Zero-mass groups and trivial cuts are omitted.

If only the total tail second moment \(Q_{\rm tail}\) is supplied, the weaker but valid lower bound

\[
L_A\ge O_A+\frac{(h_A^2-Q_{\rm tail})_+}{2}
\]

still gives a cut correction. The implementation retains the individual group moments and uses all cuts simultaneously.

## Simultaneous cut bound

For the actual group summary, define the rational convex quadratic minimum

\[
\mathcal E=
\min\left\{
\sum_g\frac{T_g^2}{h_g}:
\sum_gT_g=K,
\quad\sum_{g\in A}T_g\ge L_A
\text{ for every proper nonempty }A
\right\}.
\]

Every actual tournament's group scores are feasible, and Jensen inside each group implies

\[
E_{\rm tail}\ge\mathcal E\ge\frac{K^2}{h}.
\]

This yields the first simultaneous bound

\[
\boxed{
S\ge L_V:=\frac{4N^3}{9}
+\frac{3(Q-N^2/3)^2}{4N}
+\frac{15}{8}\bigl(C+\mathcal E-N\mu^2\bigr).
}
\]

A second bound uses the [third-moment supporting lines](tail-moment-bound.md). For \(m>0\), \(0<q\le m^2\), let

\[
k=\left\lfloor\frac{m^2}{q}\right\rfloor,
\qquad \ell(m,q)=\frac{(2k+1)mq-m^3}{k(k+1)}.
\]

Every finite atom list of mass \(m\) and second moment \(q\) has cubic moment at least \(\ell(m,q)\). At reciprocal endpoints either adjacent supporting line agrees. Put

\[
R_{\rm low}=
\max\left\{
\ell(h,Q_{\rm tail}),\quad\sum_g\ell(h_g,Q_g)
\right\}.
\]

Then

\[
\boxed{S\ge L_R:=s^3+z^3+R_{\rm low}+3(C+\mathcal E).}
\]

In particular,

\[
\max(L_V,L_R)\ge\frac49N^3+3zp^2
\]

is an exact sufficient condition for the designated-arc target. For known individual weights one may additionally replace \(s^3+z^3+R_{\rm low}\) by their exact cubic moment \(R\). The record reports that optional stronger estimate separately.

The cut polytope permits continuously divided cross-group pair flows, while an actual atom pair must choose one orientation. Its bounds also omit some information about variation of scores within groups. Passing the summary constraints is not asserted to realize a tournament with the prescribed atoms or moments. This is precisely why the sufficient inequality above is not promoted to a universal conclusion.

### Exact quadratic certificate

The program uses at most four positive groups and enumerates sets of at most three independent active cuts. For a chosen active family, weighted projection gives rational candidates \(T_g^*\) and multipliers \(\lambda_A\). A candidate is accepted only when every cut is feasible, every active cut is tight, \(\lambda_A\ge0\), and

\[
\frac{T_g^*}{h_g}=\lambda_0+\sum_{A\ni g}\lambda_A.
\]

These equalities are checked exactly and retained in the output. They provide an elementary certificate of the minimum: for any other feasible \(T\),

\[
\sum_g\frac{T_g^2-(T_g^*)^2}{h_g}
=\sum_g\frac{(T_g-T_g^*)^2}{h_g}
+2\sum_A\lambda_A\left(\sum_{g\in A}T_g-L_A\right)\ge0.
\]

Thus acceptance does not depend on a floating solver or on assuming a projected point is optimal. The equality of total scores eliminates \(\lambda_0\). Singular active systems are skipped, because redundant active constraints can be replaced by an independent basis; a minimum has a normal-cone representation with at most three independent nonnegative cut multipliers in the total-score hyperplane. The search either returns an exact certificate or reports failure.

## Obstruction avoided

The independent one-missing-pair investigation found a scalar Jensen false positive with endpoint weights \(s=1/2,z=1/6\), a single tail atom of weight \(1/3\), and an assigned marked tail score \(p=1/6\). The proposed split of that one atom into outgoing and incoming masses would have both row masses \(1/6\), while its second moment is \(1/9\). This violates

\[
Q_{\rm tail}=\frac19>
\left(\frac16\right)^2+\left(\frac16\right)^2=\frac1{18}.
\]

It is therefore rejected before the present score optimization. For reference, the corresponding completed but unrealizable score assignment is

\[
(d_M,d_c,d_{\rm tail})=(1/3,5/18,5/18).
\]

It has formal energy \(S=97/216\), below the target \(99/216\). Those values describe an inconsistent summary, not an actual tournament and not a counterexample to the designated-arc inequality. Keeping the four group moments prevents this error.

## Calibration and remaining gap

The input consists of the twelve frozen [designated-arc search records](two-mark-search-result.json), plus one four-label tournament. No orientation or weight search is run. For every record the program recomputes actual scores, the endpoint identity, all group masses and moments, every cut, the rational quadratic certificate, and the actual energy above each proposed bound.

All thirteen records satisfy the sufficient target comparison. Already replacing \(\mathcal E\) by \(K^2/h\) in both bounds certifies these same records, so the cut refinement does not add a certified record here. It does strictly improve the tail energy lower bound on eight of them.

The additional calibration has weights \((M,c,a,b)=(2,1,1,1)\) and arcs

\[
M\to c,\quad M\to a,\quad b\to M,
\quad c\to a,\quad c\to b,\quad a\to b.
\]

The two tail full scores are \(1,2\). Their total is \(3\), so endpoint Jensen gives \(E_{\rm tail}\ge9/2\). The incoming-to-\(M\) tail atom must have score at least \(2\), and the cut constraints improve the exact minimum to \(5\). The improvement is \(1/2\). This is a direct actual-tournament demonstration of information discarded by endpoint Jensen.

The remaining analytic problem is to prove the target throughout the feasible summary region, strengthen the score bound further when these estimates fail, or exhibit an actual tournament violating the target. The present calculations do not claim that the sufficient bound holds for all summary data. In particular, all retained search points passing it does not exhaust actual tournaments, feasible group moments, or the fractional cut polytope.

## Resource and reproduction

One successful exact run used 0.024252 process CPU seconds and 23,740,416 bytes maximum RSS on macOS, within the allocated five CPU seconds and 200 MB. It considered 577 projected active families across the thirteen records. No preliminary execution failed, and no stochastic search, native solver, new dependency, or earlier-file modification occurred. The analytic child independently derived the endpoint conditioning and cut corrections; the exact finite checks are distinct from that proof review.

The final independent read-only audit passed the full written argument and source: it checked the optional moment minimizer, all scaling factors, the centered projection and multiplier signs, the exact square/dual certificate, independent-active-set coverage, the supporting-line combination, zero-group cases, and all reported counts. It required no further computation and found no correction necessary.

The source SHA256 is `10d87b98081e126c423ba488819a684d235bc9dc030132e43e0cdfc0d2295eb1`. The frozen retained-input SHA256 is `fa2efbd4e4a144efe10d91485c9bc9aff3a768b8819652320ac2f67ee936005f`.

From the repository root, reproduce the checker with:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-review-uv PYTHONPYCACHEPREFIX=/private/tmp/weighted-template-review-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/two-endpoint-bound.py",run_name="__main__")'
```
