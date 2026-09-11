# Tournament moment frontier review

## Verdict

The [optimal stability bound and high-moment frontier](tournament-moment-frontier.md) pass independent review. The universal coefficient \(5/4\), its equality classification, the exact frontier for \(3/5\le q\le1\), and the rational API are valid on their stated domains. The example at \(q=29/50\) is an actual tournament with energy below the two-atom formula, so that formula cannot be extended indiscriminately below the proved interval.

The producer proof, source, and result were read in full. A second review agent independently checked the stability cases and equality conditions. The checker written for this review does not call the producer's symbolic or fixture functions and uses new exact arithmetic cases. No numerical search was performed.

## Stability coverage

After deleting zero-weight labels, \(q\le\max_iw_i\). Thus \(q>1/3\) forces at least one weight above \(1/3\), while the total mass permits at most two. The proof's cases are exhaustive: \(q\le1/3\); a weight at least \(2/3\); exactly one weight in \((1/3,2/3)\); or two weights above \(1/3\). A weight equal to \(1/3\) is handled by the non-heavy part, and a weight equal to \(2/3\) is handled by the large-atom case.

For \(q\le1/3\), weighted Jensen gives \(R\ge q^2\) and \(E\ge(1-q)^2/4\). The remaining gap is \((q-1/3)(q-1)/2\), strictly positive for \(q<1/3\). Equality at \(q=1/3\) forces every positive weight to be equal, hence exactly three labels; equality of their scores forces a directed three-cycle.

For one heavy weight \(a=1/3+x<2/3\), capped convex packing is valid for both the square function and \(t^2-t^3\) on \([0,1/3]\). It yields \(\Delta=q-1/3\le2x^2\) and \(R-q+2/9\ge0\). The variance bound uses incoming mass \(B-z\), with \(z=d_a-\mu\le B\). Minimizing over this enlarged domain is legitimate even though actual scores also impose a lower bound on \(z\).

Both quadratic branches are strict. In the interior branch, \(A^2\ge\Delta(1/2+x)\) and \((1/2+x)^2-2a/3=(x+1/6)^2>0\) give \(V>\Delta^2/6\). In the boundary branch, writing \(b=1/3-x>0\) and \(s=\Delta/2\), the exact remainder is \(b[ab+s(2a-s)]>0\), because \(s\le x^2<1/9<2a\). The shared boundary of these branches causes no equality exception.

For two heavy weights, conditional Jensen at the losing heavy label gives \(3V\ge2z^2/3\). The tail estimate \(\eta_3\le3c\eta_2/2\le\eta_2\) follows from the nonnegative third elementary symmetric sum. Together with \(3xyz\le z^2/4\) and \(\Delta^2\le4z^2/9\), the proof gives coefficient \(27/16>5/4\). This is strict because \(\Delta>0\); empty tails are included.

## Source flip and equality

For an incoming arc \(b\to a\), its reversal changes the energy by

\[
\Delta S=3ab[2(d_a-d_b)+a+b].
\]

The original scores satisfy \(d_b\ge a\) and \(d_a\le1-a-b\). Thus for \(a\ge2/3\),

\[
\Delta S\le3ab(2-3a-b)<0
\]

whenever \(b>0\). The same argument applies at each successive flip. Consequently equality in an argument that makes the large atom a source requires that it was already a source.

The large-atom stability branch uses only the previously proved ordinary \(4/9\) energy bound on the tail. It does not use the stronger theorem being proved or the later moment API. Its displayed polynomial has strictly positive remainder for every nonempty tail, including \(a=2/3\). A singleton is the only equality case in this branch.

The small-moment branch therefore supplies precisely balanced directed three-cycles, and the large-atom branch supplies precisely singleton positive support, with arbitrary zero padding. At a singleton, \(q=S=1\), so any coefficient \(C\) in \(S\ge4/9+C(q-1/3)^2\) satisfies \(C\le5/4\). This establishes optimality as well as equality classification.

## Frontier domain and derivative

For fixed \(3/5\le q<1\), the largest atom satisfies \(a\ge q>1/2\), \(a\ge a_0=(1+\sqrt{2q-1})/2\), and \(a\le\sqrt q\). The interval relevant to the derivative comparison is therefore

\[
a\in[a_0,\sqrt q].
\]

An actual positive tail has \(a<\sqrt q\); the upper endpoint is a harmless closure point. Throughout this whole interval, \(0\le q-a^2\le(1-a)^2\), because \(a^2+(1-a)^2\) is increasing for \(a>1/2\). Hence the bound \(0\le u=(q-a^2)/(1-a)\le c=1-a\) is valid along every segment over which \(L\) is compared, not merely at the original atom mass.

The tail identity and Jensen bound give \(S_{\mathrm{tail}}\ge c^3/4+3t^2/(4c)\). Differentiation at fixed \(q\) is correct, as is the factorization

\[
L'(a)-3(5a^2-5a+1)
=(c-u)\left[3a-\frac34(c+u)\right]\ge0.
\]

The relevant root of \(5a^2-5a+1\) is \((5+\sqrt5)/10\), which equals \(a_0\) at \(q=3/5\). At that threshold the derivative can vanish only at the left endpoint, and it is positive for every larger feasible \(a\). For larger \(q\), it is positive already at the left endpoint. Thus the minimum is uniquely at \(a_0\) throughout the claimed interval.

Equality forces an already-source heavy atom, \(a=a_0\), and tail moment \(t=c^2\). The latter leaves exactly one positive tail atom. The unique optimizer is therefore the two-atom tournament oriented from its larger atom to its smaller atom, up to labels and zero padding. The separate \(q=1\) singleton case avoids division by zero.

## Scaling and API

Under \(w_i=h v_i\), the second moment scales by \(h^2\) and the cubic moment, score energy, and total energy all scale by \(h^3\). This gives exactly the stated homogeneous stability term and algebraic frontier. The internal rational lower bound retains the same moment-support term as the preceding API and increases its stability term, so it dominates that preceding bound.

The exact frontier comparator writes the bound as \(B-C\sqrt D\), with \(C,D\ge0\). If \(B-S\le0\), the desired comparison holds immediately. Otherwise squaring is reversible, so \((B-S)^2\le C^2D\) is equivalent. The equality API also keeps the necessary sign \(B-S\ge0\). These tests include the singleton, where \(C=0\).

`frontier_parameters`, its comparison routines, and `frontier_tangent` require positive total mass and the proved high-moment interval. The zero-mass return value belongs to `stability_lower` and `internal_lower`; `internal_lower(h,0)=3h^3/4` is explicitly a continuous extension rather than a finite positive-mass realization. The empty tangent-anchor list is handled correctly.

An independent exact factorization confirms the tangent API. Let \(q(u)=(1+u^2)/2\), and let \(T_v\) be the tangent at \(q(v)\). Then

\[
\Phi(q(u))-T_v(q(u))
=\frac{3(u-v)^2(2uv+1+v^2)}{16v}\ge0.
\]

Multiplication by \(h^3\) gives the homogeneous gap. This independently checks the value, slope, scaling, and contact equality of every valid rational anchor. The code correctly uses these tangents only for \(Q\ge3h^2/5\); their algebraic validity does not extend the theorem's optimizer claim below that interval.

## Attained limitation

For the transitive tournament with weights \((135,52,3)\), the outgoing weighted scores are \((55,3,0)\). Direct arithmetic gives second moment \(29/50\) after normalization by total mass 190, and energy \(3827539/6859000\). The two-atom source with weights \((7,3)\) has the same normalized second moment and energy \(559/1000\). Their difference is the positive rational number \(3321/3429500\). This verifies an attained failure of the two-atom formula below the claimed frontier interval.

## Exact replay

[The review script](tournament-moment-frontier-review.py) and [its result](tournament-moment-frontier-review-result.json) retain the independent arithmetic check. It uses all 120 ordered positive four-part compositions of 11 and all 64 orientations on those four labels, giving 7,680 fixtures distinct from the producer's fixed weight profiles. All have strict stability slack, satisfy the new internal lower bound, and verify domination of the actual preceding API. It additionally checks:

* 384 strict source-flip identities.
* Singleton and directed-cycle equality with zero padding, optimality of \(5/4\), and zero-mass, zero-moment, and empty-anchor API behavior.
* 234 scaled tangent-gap identities at 39 distinct scaled two-atom contact points, each paired with six anchors.
* Twelve exact comparator cases using rational enclosures of nonsquare radicals, including \(q=3/5\).
* Nineteen derivative checks on the feasible interval using an independently expanded numerator for \(4(1-a)L(a)\).
* The exact attained example at \(q=29/50\).

The review run used 0.403545 CPU seconds and 25,362,432 bytes of peak resident memory, within the separate 10-CPU-second and 200-MB allocation. The analytic second review performed no numerical computation. Neither producer fixture function was invoked, and no producer file was changed.

The checked producer source SHA-256 is `6b354102faa4709e413abd2b0e7e15489ba7411afb01a5f1b32856e41dd5c005`. Its result SHA-256 is `eb2628b600f0ac7bc5949675cdae5411e002c7f5b9fc1b79493711891d879e5e`. After the final API-scope clarification and review link, the proof-note SHA-256 is `b883f4fa9835461cd3136001d29f5d8e5f1f7d2cef930a1cabdf62ba103de023`.
