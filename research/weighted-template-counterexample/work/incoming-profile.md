# Incoming profile of a designated arc

## Result

Two bounds strengthen the general designated-arc target, without restricting the four possible tail incidence types. Let a complete finite weighted tournament have designated arc \(M\to c\), endpoint weights \(s,z>0\), outgoing tail mass \(p\), and incoming mass \(u\), where \(s>p>0\). Its energy and target gap are

\[
S=\sum_iw_i^3+3\sum_iw_id_i^2,\qquad H(s)=S-\frac49N^3-3zp^2.
\]

The [inverse split](two-mark-collapse-reduction.md) turns \(H(s)\ge0\) into the desired adjacent-pair density bound. This note gives sufficient conditions for \(H(s)>0\), not a proof of the unrestricted target or a new counterexample.

Let \(I\) be the incoming labels at \(M\), \(P\) its outgoing tail labels, and put \(h=u+p\). All tail scores \(e_i\) below exclude \(M\) but **include \(c\)**. Define

\[
Q_I=\sum_{i\in I}w_i^2,\quad
A=\sum_{i\in I,j\in P,\ i\to j}w_iw_j,\quad
v=\sum_{i\in I,\ i\to c}w_i,
\]

\[
B=\sum_{i\in I}w_ie_i=\frac{u^2-Q_I}{2}+A+zv,\qquad
W=u^2-2B=Q_I-2A-2zv.
\]

The first sufficient condition is

\[
\boxed{W\le h^2/5\quad\Longrightarrow\quad H(s)>0.}
\]

In particular, \(Q_I\le h^2/5\) suffices. Thus an incoming group with at least five equal positive atoms is excluded, regardless of the endpoint weights, outgoing-group atoms, or any tail direction. This does not bound arbitrary incoming groups merely from their number of labels. A further mass-only consequence is \(u\le(1+\sqrt5)p/4\), since \(W\le Q_I\le u^2\). The earlier [sink-family shift](sink-closure.md) obtained this ratio within that family; the present incidence-independent derivation applies to the whole designated-arc representation.

The second condition keeps the two incoming score thresholds separately. Write \(q=u-v\), \(\delta=s-p>0\), and

\[
V_{\mathrm{in}}=
\begin{cases}
\displaystyle\frac{su\delta^2+2sv\delta z+v(s+q)z^2}{s+u},&vz\le s\delta,\\[6pt]
\displaystyle\frac{sv(\delta+z)^2}{s+v},&vz\ge s\delta.
\end{cases}
\]

The formulas agree on their common boundary; set \(V_{\mathrm{in}}=0\) when \(u=0\). With the [optimal single-pair coefficient](pair-variance-optimal.md),

\[
\boxed{\beta_*V_{\mathrm{in}}\ge3z\delta^2\quad\Longrightarrow\quad H(s)>0.}
\]

A simple consequence valid for every \(z>0\) is

\[
v\ge\frac{3s}{4\beta_*-3}.
\]

Since \(\beta_*>207/100\), the convenient rational sufficient condition is \(v\ge25s/44\). These are sufficient regions; no optimality of the variance-based regions is asserted. Any proposed counterexample must fail both boxed bounds.

## Exact shift from the matching boundary

Keep every tail weight and direction fixed, and vary only the weight of \(M\). The energy polynomial is

\[
S(s)=s^3+3us^2+3\{(z+p)^2+2B\}s+C_0,
\]

with \(C_0\) independent of \(s\). Set

\[
b=p+5u-4z,\qquad
c_0=2p^2+2p(z+u)+5z^2-4u^2-8uz,
\qquad a=c_0+18B.
\]

The exact expansion is

\[
H(p+\delta)-H(p)=\frac{\delta}{9}(5\delta^2+3b\delta+3a).
\]

At \(s=p\), the inverse split has a zero middle-core weight. Deleting that zero label gives a legal one-missing-pair template. Hence \(H(p)\ge0\) by matching. In fact \(H(p)>0\): equality in the [matching theorem](matching-theorem.md) would force both the missing part of mass \(p+z\) and the outgoing score \(p\) of its \(M\)-endpoint to equal the new total divided by three, contradicting \(z>0\).

Two useful identities are

\[
a=5\left(z+\frac{p-4u}{5}\right)^2+\frac95h^2-9W,
\qquad
5a-b^2=9\{(p+z)^2-5W\}.
\]

Suppose \(W\le h^2/5\). Then \(a\ge0\). If \(b\ge0\),

\[
3H'(p+\delta)=5\delta^2+2b\delta+a>0\qquad(\delta>0).
\]

If \(b<0\), then \(z>(p+5u)/4\), so \(p+z>5h/4\). Consequently \(5a-b^2>0\); completing the derivative square again proves strict positivity. Therefore \(H(s)>H(p)>0\).

The exact criteria for the two different comparison properties are also available. Write \(b_-:=\max(0,-b)\). Direct minimization of the two quadratics gives

\[
H'(p+\delta)\ge0\ \text{for every }\delta\ge0
\quad\Longleftrightarrow\quad a\ge b_-^2/5,
\]

\[
H(p+\delta)\ge H(p)\ \text{for every }\delta\ge0
\quad\Longleftrightarrow\quad a\ge3b_-^2/20.
\]

Thus the second, weaker criterion also proves \(H(s)>0\), because the matching boundary is already strict. Both equivalences concern this fixed-tail polynomial on the entire nonnegative shift ray. Failure of either condition does not imply \(H(s)<0\) at the original weight.

## Limit of the uniform shift constant

The constant \(1/5\) cannot be increased in a uniform implication from \(W\le\kappa h^2\) to monotonicity, or even to domination of the matching-boundary value for every shift. Take \(p=u=1\), \(z=3/5\), two incoming atoms, and one outgoing atom. Direct every incoming atom toward \(M\), let \(c\) point toward both incoming atoms, and direct \(P\) toward both incoming atoms. The internal incoming arc and the \(cP\) direction can be fixed arbitrarily. Then \(B=(1-Q_I)/2\), \(W=Q_I\), and

\[
a=9(4/5-Q_I).
\]

Positive rational incoming weights summing to one can make \(Q_I\) arbitrarily close to \(4/5\) from above. Hence any \(\kappa>1/5\) admits an actual rational tail with \(W/h^2<\kappa\) but \(H'(p)<0\). Small positive rational shifts then have \(H(p+\delta)<H(p)\). This is a sharpness statement for the proposed shift implication, not for the density target. These small templates remain excluded by the established finite-label theorem.

A second actual example separates the two exact criteria. Set \(p=1,u=2,z=69/20\), with one incoming atom, \(c\to I\), and \(P\to I\). Then \(B=0\), \(a=97/80\), \(b=-14/5\), and

\[
a-3b^2/20=73/2000>0,
\qquad a-b^2/5=-711/2000<0.
\]

The gap always exceeds its matching-boundary value, although it decreases on part of the shift ray. The checker uses \(\delta=14/25\), at the derivative minimum, as a fixed rational diagnostic.

## Two incoming score levels

Delete the designated arc and saturate the resulting one-missing-pair template. Its marked endpoint score is \(p\). Every incoming label in the group of mass \(q\) has score at least \(s\); every label in the common incoming group of mass \(v\) points to both endpoints and has score at least \(s+z\).

For any variance center \(\mu\), put \(x=\mu-p\). Discard all other score contributions and minimize each incoming score subject to its lower bound. This gives

\[
V\ge s x^2+q(\delta-x)_+^2+v(\delta+z-x)_+^2.
\]

The minimum over every real \(x\) is exactly \(V_{\mathrm{in}}\). If \(vz\le s\delta\), its minimizer is \(x=(u\delta+vz)/(s+u)\le\delta\); otherwise it is \(x=v(\delta+z)/(s+v)\ge\delta\), and the lighter-threshold group contributes zero. This argument does not add overlapping variance bounds. It also does not claim that the minimizing scores are realized by a tournament.

The optimal single-pair theorem now gives the stated target. To verify strictness at the threshold, let \(Q\) and \(R\) be the second and third moments of the missing part and singleton parts. If \(Q\ne N^2/3\), its moment square is positive. Otherwise weighted Cauchy gives \(R\ge Q^2/N=N^3/9\), and the exact saturated identity gives

\[
\frac59N^3-F_{\mathrm{pair}}=R-N^3/9+3V\ge3V>\beta_*V.
\]

Here \(V>0\): a successful variance screen has \(3z\delta^2>0\). Since \(\beta_*<3\), strictness follows without needing its equality classification.

Dropping the \(q\)-group yields \(V\ge sv(\delta+z)^2/(s+v)\). The inequality \((\delta+z)^2\ge4\delta z\) shows that

\[
v\ge\frac{3s\delta}{4\beta_*s-3\delta}
\]

is another sufficient condition. Its denominator is positive. The stated uniform threshold \(3s/(4\beta_*-3)\) is stronger, since \(0<\delta<s\), and therefore gives strictness directly as well. The arbitrary-incidence shift and variance conditions may be combined by taking either successful certificate, not by adding overlapping lower bounds.

## Verification

The [companion source](incoming-profile.py) and [retained result](incoming-profile-result.json) verify nine polynomial identities and thirteen fixed actual tournaments, including both variance branches, zero incoming mass, concentration and flow corrections, the two shift diagnostics, and the [proper-subset incidence obstruction](incoming-subset.md). Full inverse-split templates and one-pair references give 26 receiver objects and 4,003 four-label multiset checks, including repeated labels. Every actual numerator agrees with the inverse-split identity and every recorded target gap is positive.

For the fixed below-transition example \((s,z;C,D;P)=(6,2;3,1;2)\), the two-level variance floor is \(258/5\), compared with \(192/5\) from the undifferentiated incoming group. The rational coefficient \(207/100\) makes the new floor pay the target \(96\); even \(208/100>\beta_*\) times the old floor does not. This compares those two mean-free variance estimates only. It does not assert that the fixture survives the other established bounds.

An [independent analytic and source review](incoming-profile-review.md) checked the full proof and program before its first execution and predicted both receiver counts. The same review inspected the completed record without a second mathematical execution. The separate incoming-subset argument was independently checked by the root researcher; all four of its incidence choices appear in the producer's fixed receiver list.

The first and only producer invocation passed. It recorded 0.038170 total process CPU seconds through measurement and 26,394,624 bytes peak RSS, with final JSON export and teardown occurring afterward. A five-second hard process CPU limit was installed before substantive imports, and the program checked its measured peak RSS below 200 MB. One worker was used. There was no failed invocation, numerical search, external solver, dependency installation, or earlier-file edit. Source and theorem-dependency hashes are retained in the result.

From the repository root, reproduce into a separate record:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/incoming-profile.py /private/tmp/incoming-profile-recheck.json
```
