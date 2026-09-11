# Marked tournament template connection

## Result

The [optimal marked tournament bound](marked-tournament.md) closes the adjacent-pair class whose tail incidence types are restricted to \(000\) and \(111\). With total mass \(N>0\), collapsed marked mass \(s\), and its outgoing mass \(v\), the optimized template numerator satisfies

\[
F_*\le\frac59N^3-\frac19(s-v)_+^3.
\]

There is a stronger explicit deficit for a specified core split. In particular, positive weights at both endpoints of the remaining core arc already force density strictly below \(5/9\). The full statement includes empty tail types and zero core weights; equality occurs only at the boundary described below.

A numerical marked-gap search was planned but canceled before any search program was written or run, because the complete analytic bound emerged. This note replaces that search design with an exact template connection and independent legality checks. The integer certificate conversion remains recorded as an auditable identity.

## Collapsed tournament

Take core labels \(a,b,c\), with weights \(x,y,z\ge0\), missing pairs \(ab,ac\), and arc \(b\to c\). Every tail label has type \(000\), pointing toward all three core labels, or type \(111\), receiving arcs from all three. Orient every pair within the tail and saturate the eligible distinct triples and directed repeated edges.

Every legal template with this pair orientation is dominated by that saturation, since all weights are nonnegative and the saturated object is legal. Thus its upper bound excludes the entire orientation class, including templates with fewer distinct edges. The equality classification below describes the saturated template; an unsaturated template can tie it only by omitting edges of zero weight.

Collapse the core to one marked tournament label of weight \(s=x+y+z\). Let \(v\) be its outgoing mass, namely the total type-\(111\) mass. Write \(S=R+3E\) for the energy of this collapsed weighted tournament and put \(r=(s-v)_+\). The exact template numerator is

\[
F=N^3-S+J,
\qquad
J=3yz(2x+y-2v)=3yz[2(s-v)-y-2z].
\]

Here \(F/N^3\) is the template density; \(F\) itself is the homogeneous cubic numerator. This identity follows by comparing the marked cube and score with the three core contributions. No repair penalty is needed in the \(000/111\) class.

## Core optimization

For fixed collapsed tournament, maximize \(J\) over nonnegative \(x,y,z\) with sum \(s\). If \(s\le v\), then \(J\le0\), with equality exactly when \(yz=0\). If \(s>v\), write \(u=s-v>0\). When \(2u-y-2z<0\), the gain is nonpositive. Otherwise the three nonnegative factors \(y,2z,2u-y-2z\) have sum \(2u\), so AM–GM gives

\[
J=\frac32y(2z)(2u-y-2z)\le\frac49u^3.
\]

Equality uniquely requires

\[
x=v,\qquad y=\frac{2u}{3},\qquad z=\frac u3,
\]

which is feasible because \(0\le v<s\). Thus the exact optimized numerator is

\[
F_*=N^3-S+\frac49r^3.
\]

## Quantitative deficit

The marked theorem states \(S\ge4N^3/9+5r^3/9\). Applying it before optimizing gives

\[
F\le\frac59N^3-\left(\frac59r^3-J\right).
\]

If \(s>v\), core optimization bounds the displayed deficit below by \((s-v)^3/9>0\). If \(s\le v\), the deficit is exactly

\[
3yz[2(v-s)+y+2z]\ge0.
\]

Consequently \(y,z>0\) suffice for strictness, regardless of \(x\) and regardless of whether either tail type is empty. In particular, every core with all three weights positive is strict. Optimizing the split recovers \(F_*\le5N^3/9-r^3/9\).

## Equality boundary

Suppose \(s>0\). Equality \(F=5N^3/9\) forces \(r=0\), equality in the ordinary tournament bound after collapse, and \(J=0\). Hence the collapsed positive support is a balanced directed three-cycle. The marked weight and each of the two tail weights equal \(N/3\). There is exactly one positive type-\(000\) atom and one positive type-\(111\) atom, with the type-\(111\) atom pointing to the type-\(000\) atom. In particular, \(s=v=N/3\), and the core split must satisfy \(yz=0\). Conversely these conditions give equality. Any two surviving core labels are interchangeable clones with the same tail incidence; their weights sum to \(N/3\).

If \(s=0\), all core weights vanish and equality holds exactly when the positive tail tournament is a balanced directed three-cycle. Its labels may be assigned either incidence type, since the core has zero mass. This also allows an empty tail type. Zero padding does not change either classification.

Equality in the stronger optimized bound can also occur at a marked singleton: then \(s=N,v=0\), and the optimizing core is \((0,2N/3,N/3)\), with density \(4/9\). This is not equality at \(5/9\). At the level of collapsed tournaments, the marked-singleton and balanced-cycle cases exhaust equality in the stronger optimized estimate, by the marked theorem's equality classification.

## Template conversion

For integer tournament weights, define the original proposed counterexample gap

\[
G_i=9R+27E-4N^3-4(s-v)_+^3.
\]

Let the marked atom have weight \(s\), outgoing mass \(v\), and \(u=s-v>0\). Replace it by core weights

\[
(x,y,z)=(3v,2u,u),
\]

and multiply every other weight by three. The new total is \(3N\). Orient only \(b\to c\) inside the core, leaving \(ab,ac\) missing. An old in-neighbor of the marked atom points to all three core labels, giving type \(000\); all core labels point to an old out-neighbor, giving type \(111\). Retain the old orientations between the other labels.

Every noncore score becomes three times its old score. The three core scores are \(3v,3v+u,3v\). In the saturated adjacent-pair density identity, the core correction plus three times its score energy is

\[
27s^3+81sv^2-12u^3.
\]

Writing \(K_0=N^3-R-3E\), the complete new numerator is therefore

\[
K'=27K_0+12u^3.
\]

Consequently,

\[
\boxed{9K'-5(3N)^3=-27G_i.}
\]

This is an integer identity. It explains why a strict negative gap would have supplied a strict positive counterexample margin. The stronger marked theorem instead gives \(G_i\ge u^3>0\), so the converted margin is at most \(-27u^3<0\). The identity remains available for independent arithmetic checking, without a surviving search objective in this class.

## Full legality

Include one repeated edge for every directed pair and every distinct triple with no vertex pointing to its other two labels. Triple repetitions are absent. A four-label multiset with multiplicities three and one, or four, therefore has a missing face. A two-and-two multiset cannot be forbidden because opposite pair directions are not both present. For multiplicities two, one, one, the two required repeated edges would force the corresponding distinct triple to have a source and hence to be excluded.

For four distinct labels, any quartet with at most one missing pair has at least five directed arcs, so some label has two outgoing arcs and one face is excluded. A quartet containing both missing pairs must consist of all three core labels and one tail label. Such a quartet can be forbidden only at tail type \(101\), whereas this conversion uses only \(000\) and \(111\). Saturation is therefore legal without repair.

If \(v=0\), the first core weight is zero. It may be retained as zero padding or deleted; after deletion the positive support is an ordinary tournament template. The known tournament bound rules out a negative gap in this boundary case as well. If \(v>0\), all three new core weights are positive; any original zero-weight unmarked labels remain zero until removed. The conversion must not describe a zero-padded case as having all positive weights.

## Exact verification

[The standalone checker](marked-template-connection.py) imports neither the primary marked-tournament checker nor the existing template receiver. It constructs every edge explicitly, sums its exact integer contribution, and checks every four-label multiset directly. Its [record](marked-template-connection-result.json) covers 1,947 templates and 243,042 multisets:

* 1,728 arbitrary-core fixtures, using core weights in \(\{0,1,2\}^3\), tail weights \((1,2,4)\), all eight type assignments, and all eight tail orientations.
* 208 optimized integer conversions from fixed tournament fixtures on one through four labels. Each verifies both \(K'=27(N^3-S)+12(s-v)^3\) and the exact \(-27G_i\) margin.
* Eleven \(5/9\) equality fixtures: three with a positive marked mass and \(yz=0\), and eight with a zero core and all type assignments on a balanced tail cycle.

There are 976 checked cases with \(y,z>0\), all strictly below \(5/9\). Seven complete certificates are retained: three positive-mark equality cases, two zero-core equality cases, the optimized marked singleton with density \(4/9\), and a conversion with every weight positive and both tail types present.

The latter starts from the directed cycle \(0\to1\to2\to0\) with weights \((1,2,3)\), marking label 2. It has \(N=6,S=111,s=3,v=1,G_i=103\). The converted weights are \((3,4,2,3,6)\), with \(N'=18\), \(K'=2931\), and exact margin \(-2781=-27\cdot103\).

The final run used 0.242794 CPU seconds and 22,478,848 bytes of peak resident memory. An earlier complete run used 0.243958 CPU seconds; the follow-up corrected which fixture was retained as the positive-core example. The two runs together used 0.486752 CPU seconds. These are bounded exact verification fixtures, not a numerical optimization campaign.

A separate reviewer checked the analytic connection and equality cases, then sent all seven retained certificates through the existing independent template receiver. This supplemental audit checked 547 four-label multisets, reproduced every retained numerator, denominator, density, collapsed energy, and gain, and verified both stored original \(-27G_i\) identities. It reconciled the full fixture counts and final producer hash without rerunning the other 1,940 fixtures. The supplemental computation used 0.000947 CPU seconds, bringing the recorded connection checks to 0.487699 CPU seconds, within the 10-second and 200-MB allocation.

The frozen checker SHA-256 is `ab4341bb0459c2d41c27a9c2ddef377ec35215253ceafe679e2795c506dd023f`. Its record includes complete edge lists for every retained certificate and identifies the direct full-multiset receiver used by this checker. The marked theorem is a separately reviewed analytic dependency; this program does not substitute its finite fixture set for that proof.
