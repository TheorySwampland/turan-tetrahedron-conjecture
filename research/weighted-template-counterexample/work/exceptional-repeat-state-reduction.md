# Finite old-repeat state reduction

## Result and premise

The arbitrary-old-repeat family with complete bottom incoming support and complete top outgoing support has an exact weight-independent family of **84 fixed templates** attaining its old-permission optimum. Six cyclically invariant members cannot exceed $5/9$ at any weights. The remaining 78 members form **26 orbits under simultaneous cyclic column rotation**. Any counterexample within this family is therefore dominated, at the same weights, by a member of one of those 26 orbits.

This is a complete reduction of this particular construction family. It is not a full classification of seven-label templates, and no remaining member is asserted to improve. The six exclusions and finite family count are hand deductions, with no enumeration program or mathematical execution. A separate [independent review](exceptional-repeat-state-reduction-review.md) checks the assembled argument.

The [exact arbitrary-repeat optimizer](exceptional-complete-row-incoming.md), with its [review](exceptional-complete-row-incoming-review.md), supplies full legality, bottom-cycle domination, and the attained top-state maximum. The [cyclic incoming exclusion](exceptional-three-column-incoming.md), with its [review](exceptional-three-column-incoming-review.md), supplies the cubic averaging lemma and its uniform canonical inequality. The accepted [six-label theorem](six-label-complete.md) and its [review](six-label-complete-review.md) remain the computational boundary premise. These direct documents were read; their historical computations were not replayed.

## Fixed template family

Use the old labels $T_i,B_i$, new label $x$, and fixed distinct triples from the exact optimizer. Thus the old distinct edges are one-per-column triples and $T_iB_ic$ with $c\in C_{i+1}$, and the distinct edges containing $x$ are all $xT_iB_j$. Incoming edges are exactly $xB_iB_i$ and outgoing edges exactly $xxT_i$. All constant triples are absent. Only old repeats vary.

Every bottom row optimum is attained by one of the two directed cycles, with direction $\varepsilon\in\{+,-\}$. Replace the top optimizer's weight-dependent zero state by the following four actual neighborhoods:

| State at $T_i$ | Complete old outgoing neighborhood |
| --- | --- |
| $F$ | $\{T_{i+1},B_{i+1}\}$ |
| $R$ | $\{T_{i-1},B_i\}$ |
| $Z$ | $\{B_i,B_{i-1}\}$ |
| $f$ | $\{B_{i+1}\}$ |

The only forbidden successive pair is $(F,R)$, because it selects reciprocal top arcs. Both $Z$ and $f$ have no top target. Bottom choices create no top reciprocity, so every profile obeying this condition defines a legal template for either bottom direction, independently of its weights.

Write $V=b_0+b_1+b_2$. At a zero state in the preceding optimizer, the best target mass is

\[
c_i=\max\{V-b_{i+1},\ b_{i+1}\}.
\tag{1}
\]

Choose $Z$ at a tie. The singleton $f$ is then needed only if $b_{i+1}>V/2$, which can occur at at most one position. This remains true at zero weights and gives no singleton when $V=0$.

It follows that the following finite family attains the complete optimizer at every nonnegative weight vector:

* Every profile on $\{F,R,Z\}^3$ with no successive $(F,R)$.
* Every profile with exactly one $f$, its other two states in $\{F,R,Z\}$, and no successive $(F,R)$.
* Either bottom cycle direction for every such top profile.

There are eighteen top profiles in the first class, by the already proved three-state count. For a prescribed singleton position, the other two states have nine possibilities; their one oriented successive $(F,R)$ pair is forbidden. This gives eight possibilities at each of three singleton positions. Thus there are $18+3\cdot8=42$ top profiles and $2\cdot42=84$ fixed templates.

Each is a genuine fixed list of permissions. Every one is legal even when its local $Z$ or $f$ choice is not weight-optimal. Conversely, at every weight vector, choosing a bottom maximizing cycle and an attaining top profile with the tie rule above gives one of these 84 templates. Therefore the maximum over this fixed finite family is exactly the arbitrary-old-repeat optimum; neither direction of the equality uses an aggregate relaxation.

The displayed count does not remove all graph isomorphisms. The four states give distinct neighborhoods, and the two bottom directions give distinct arcs, so these are 84 distinct labeled templates.

## Six invariant templates

Simultaneous column rotation has order three. A top profile fixed by this rotation is constant. In the listed family the only constant profiles are all $F$, all $R$, and all $Z$; an all-$f$ profile is not listed. Either bottom cycle is invariant. There are consequently exactly six fixed templates under this action. Every other orbit has size three, leaving $78/3=26$ nontrivial orbits.

Each of the six invariant templates has a cubic numerator invariant under simultaneous column rotation. Fix positive row totals $U,V$ and new mass $s>0$. By the accepted cubic averaging lemma, every interior local maximum on the product of the two row simplices has the row-uniform value. A boundary maximum has at most six positive labels and is bounded by the retained six-label theorem.

For constant $F$ or $R$, putting $t_i=t$, $b_i=b$ gives the same numerator for either bottom direction:

\[
K_F=K_R
=15(t+b)^3+54stb+9b^2(s-t)+9s^2t.
\tag{2}
\]

The complete cyclic incoming proof establishes $K_F<5[3(t+b)+s]^3/9$ for every $s>0$, $t,b\ge0$. Its averaging lemma and boundary premise therefore exclude all four fixed templates here, not just the original cyclic choice of bottom direction.

For constant $Z$, the top target mass at uniform weights is $2b$ instead of $t+b$. The change from (2) is exactly

\[
K_Z-K_F=9t^2(b-t).
\tag{3}
\]

This can be positive, so the canonical scalar bound alone does not bound the $Z$ template. The next computation supplies the needed inequality for both bottom directions.

## Uniform bound for the mate-predecessor profile

Put $r=t/s\ge0$, $v=b/s\ge0$, and $Q=3(t+b)+s$. Subtracting (3) from the canonical deficit gives

\[
\frac{5Q^3-9K_Z}{9s^3}
=(6+9r)v^2+(5-24r-9r^2)v
+9r^3+15r^2-4r+\frac59.
\tag{4}
\]

The constant term is

\[
9r^3+15\left(r-\frac2{15}\right)^2+\frac{13}{45}>0.
\]

For $0\le r\le1/6$, the linear coefficient is at least $3/4$, and the leading coefficient is positive. Thus (4) is positive for every nonnegative $v$.

For $r\ge1/6$, the discriminant of the quadratic in $v$ is $-P_Z(r)/3$, where

\[
P_Z(r)=729r^4+972r^3-810r^2+492r-35.
\tag{5}
\]

The exact identities

\[
P_Z'(r)=2916r^3+2916\left(r-\frac5{18}\right)^2+267>0,
\qquad P_Z(1/6)=\frac{473}{16}>0
\tag{6}
\]

show that this discriminant is negative throughout the range. The positive-leading quadratic in (4) is therefore strictly positive. This proves the required uniform bound for every $r,v\ge0$.

Apply the cubic averaging lemma separately to each fixed $Z$ template. Boundary maxima have the six-label bound; interior maxima have the strict row-uniform bound just proved. Thus these two remaining invariant templates also have density at most $5/9$ for every nonnegative weight vector. If all seven weights are positive, equality would itself be an interior global maximum on its fixed-row-total domain and would contradict the strict uniform value. Their inequality is therefore strict on seven positive labels, as it is for the other four invariant templates.

If $s=0$ or an old row total vanishes, at most six labels have positive weight. All such cases use the same retained boundary premise. Density is interpreted only at positive total mass.

## Residual construction problem

If any legal template with the fixed distinct seed and $I=B,O=T$ improved $5/9$, its old repeats could be replaced at the same weights by an attaining member of the 84-template family. None of the six invariant members can supply that improvement. Rotating the columns of one of the other 78 members, together with its weights, preserves all permissions and the numerator. Hence one representative from each of their 26 rotation orbits suffices for the remaining counterexample question in this family.

The finite family is completely specified by the four-state table, the successor prohibition, the at-most-one-singleton rule, and the bottom direction. No numerical orbit classification or mathematical program is needed for this reduction. The twenty-six remaining continuous problems are not solved here. Other incoming supports and other fixed distinct links remain outside its scope.

The cubic averaging lemma applies to each fixed invariant polynomial. It cannot be applied to the whole piecewise maximum merely because that maximum is cyclically invariant: rotated active profiles may supply different cubic polynomials, whose Hessians do not yield the fixed-polynomial argument. In particular, the twenty-six nontrivial profile orbits are not excluded by averaging their permission sets.

The [preceding integer control](exceptional-complete-row-incoming.md) illustrates an actual nonuniform profile whose old permissions improve the cyclic completion but remain below threshold. No strict-density certificate has been produced. The complete ordinary counterexample objective remains open, with best actual verified limiting density $5/9$.
