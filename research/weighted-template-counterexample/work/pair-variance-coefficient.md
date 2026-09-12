# Coefficient two for single-pair variance

## Result

The exact certificate and analytic argument passed independent verification. The coefficient in the single-missing-pair joint variance bound improves from \(15/8\) to \(2\).

For a legal template with exactly one missing pair and nonnegative weights of total \(N>0\), combine the two missing endpoints into one part and keep every other label as a singleton part. Write

\[
Q=\sum_Pw_P^2,\qquad
\mu=\frac{N^2-Q}{2N},\qquad V=\sum_iw_i(d_i-\mu)^2.
\]

The improvement of the [preceding joint theorem](pair-variance-extension.md) is

\[
\boxed{\frac59N^3-F\ge
\frac{3}{4N}(Q-N^2/3)^2+2V.}
\]

The statement allows arbitrary finite support and nonnegative real weights. It is restricted to one missing pair; the distinct-edge saturation identity used here does not extend without correction to every missing matching. No optimality or equality classification is asserted for the coefficient two.

## Deficit and uniform incidence

Normalize \(N=1\), and let \(q,r\) be the second and third part moments. The established single-pair saturation identity gives

\[
\frac59-F_{\rm sat}=C+\frac34(q-1/3)^2+3V,
\qquad C=r-q+\frac29.
\]

It suffices to prove \(C+V\ge0\). When at most one part exceeds \(1/3\), the capped-mass lemma already gives \(C\ge0\). Otherwise the two heavy parts have masses

\[
a=\frac13+x,\quad b=\frac13+y,\quad
\tau=x+y\in(0,1/3],\quad h=\frac13-\tau.
\]

The preceding moment argument, retaining arbitrary light-part splitting, gives

\[
C\ge-3xy\tau,\qquad \mu-h\ge\frac23\tau.
\]

First suppose their cross incidence is uniform, and name the receiving part \(b\). Its score mean is at most \(h\), so conditional Jensen gives

\[
V\ge\frac{b}{1-b}(\mu-h)^2\ge\frac{4\tau^2b}{9(1-b)}.
\]

Using \(x=\tau-y\),

\[
\begin{aligned}
4\tau b-27xy(1-b)
&=18(y-7\tau/18)^2+\frac43\tau-\frac{49}{18}\tau^2+27xy^2\\
&\ge18(y-7\tau/18)^2+\frac{23}{54}\tau>0.
\end{aligned}
\]

Thus \(V>3xy\tau\ge-C\). This covers two heavy singletons as well as uniform incidence with a heavy paired part.

## Mixed incidence

For the remaining case let the paired part have endpoint weights \(s,z\) with \(s+z=a\), and let the cross arcs be \(c\to B\to M\), with weights \(z,b,s\). Set \(G=b-h=x+2y\), \(W=a+b\). Their outgoing scores satisfy

\[
d_M\le h,\qquad d_c\ge b,\qquad s\le d_B\le s+h.
\]

Two different valid variance bounds will be used without adding them. The weighted three-label pair identity gives the earlier estimate

\[
WV\ge\mathcal Q:=szG^2+sb(s-h)_+^2+zb(G-s)_+^2.
\]

Keeping just the two missing endpoints and minimizing their contribution over the centering value gives a second bound,

\[
V\ge\frac{sz}{a}(d_c-d_M)^2\ge\frac{sz}{a}G^2.
\]

Therefore either of the following sufficient quartic inequalities proves \(V\ge3xy\tau\):

\[
P_0:=9\mathcal Q-27Wxy\tau\ge0,
\qquad
P_1:=szG^2-3axy\tau\ge0.
\]

The [complete exact certificate](pair-variance-coefficient-refined.json) proves that at least one holds at every point of

\[
x,y\ge0,\quad x+y\le1/3,\quad0\le s\le1/3+x.
\]

The two planes \(s=h\), \(s=G\) divide this domain into four closed convex polytopes. The certificate triangulates these using the preceding exact geometry and bisects tetrahedra along their longest edge when necessary. Each final leaf is labelled by one of \(P_0,P_1\). After homogeneous barycentric substitution, every coefficient of its selected quartic is nonnegative. Thus its entire tetrahedron satisfies that inequality. Different leaves may use different inequalities; their lower bounds are never summed.

The [independent verifier](pair-variance-coefficient-review.py) imports no producer module. It reconstructs all four cells, their 74 root tetrahedra, and all 43 binary subdivisions, consuming every terminal leaf exactly once. The complete certificate has 117 leaves: 93 use \(P_0\) and 24 use \(P_1\). All 4,095 independently expanded homogeneous coefficients are nonnegative, with 3,881 positive and 214 zero. The cells have total volume \(2/81\); coverage follows from their exact convex facet fans and verified subdivision trees, including boundaries. The [review note](pair-variance-coefficient-review.md) and [record](pair-variance-coefficient-review.json) separate this complete coverage proof from any mere comparison of volumes.

Combining the uniform and mixed cases proves \(C+V\ge0\), and hence the joint bound for saturation. Any legal distinct-edge subset has no larger numerator. Homogeneity restores the stated powers of \(N\).

## Failed single-bound shortcut

Replacing the old coefficient \(15/8\) by two in the three-pair estimate alone would require \(P_0\ge0\) universally. The [first exact attempt](pair-variance-coefficient.py) instead finds the rational obstruction

\[
(x,y,s)=(11/96,1/16,19/96),\qquad
P_0=-2639/4718592<0.
\]

Here \((a,b,h,z)=(43,38,15,24)/96\). The separately minimized gaps involving \(B\) would require its score to equal both \(s\) and \(s+h\); the lower estimate discards that incompatibility. This is an obstruction to the sufficient scalar bound, not an actual template or a counterexample to the coefficient-two theorem. The [initial record](pair-variance-coefficient.json) preserves its unfinished geometry and negative scalar value. The [refined producer](pair-variance-coefficient-refined.py) starts from the complete original domain and uses both valid inequalities; it does not treat the initial unsuccessful certificate as part of the proof.

## Incoming consequence

For a designated missing endpoint of weight \(s>0\), outgoing score \(p<s\), other endpoint weight \(z>0\), and incoming mass \(u=N-s-z-p\), the known incoming-group estimate gives

\[
\frac59N^3-F\ge\frac{3}{4N}(Q-N^2/3)^2
+\frac{2su}{s+u}(s-p)^2.
\]

Consequently \(z\le2su/[3(s+u)]\) suffices for the strict quantitative target \(5N^3/9-F>3z(s-p)^2\). The positive moment square supplies strictness unless \(Q=N^2/3\), where the preceding small-part-moment theorem applies. Positive \(z\) excludes \(u=0\) from this sufficient region. The coefficient-three incoming theorem is still stronger on its at-most-one-heavy-part domain. The unrestricted quantitative target remains open.

## Resource

The initial scalar-certificate attempt completed normally after checking 267 tetrahedra and retaining the stated obstruction. It used 0.316128 total process CPU seconds and 21,938,176 bytes peak RSS. The refined construction completed normally after checking 160 tetrahedra, using 0.252188 total process CPU seconds and 22,773,760 bytes peak RSS. Total producer CPU is 0.568316 seconds. Each invocation had a five-second process CPU guard, and the two ran sequentially. Neither execution failed; the first result is a mathematical obstruction to a stronger intermediate inequality. No template search or dependency installation was performed.

The first and only independent verifier run passed, including the exact failed scalar bound and the uniform-incidence coefficient identity. It used 0.098963 total process CPU seconds and 27,607,040 bytes peak RSS, within its separate five-second, 200 MB allocation. Aggregate producer and verifier CPU is 0.667279 seconds. The independent analytic review also checks the one-pair scope, saturation, zero endpoints, incoming consequence, and strictness.

Both sources and records remain frozen. Reproduction commands from the repository root are:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-coefficient.py
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/pair-variance-coefficient-refined.py
```

Each command overwrites its own result JSON, including timing fields. The refined proof depends on the two frozen producer sources and the earlier geometric constructor, not on the initial incomplete result.
