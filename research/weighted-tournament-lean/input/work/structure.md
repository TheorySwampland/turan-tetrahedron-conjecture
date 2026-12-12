# Structural reduction

This note gives exact deductions from the template definition in [the statement](../input/statement.md). No external result is used. All weights below are nonnegative real numbers with total weight one, so the bounds also apply to the rational certificates required by the task. Zero-weight labels may be removed when discussing support size.

## Directed representation

Let \(D\) be the directed graph in which \(a\to b\) means that the repeated-label edge \(aab\) is present. Let \(H\) be the set of distinct-label template edges.

**Proposition.** The full repeated-label legality condition is equivalent to the following three conditions:

1. \(D\) has no pair of opposite arcs.
2. A triple \(abc\) can belong to \(H\) only when none of its vertices sends arcs to both of the other vertices.
3. \(H\), considered as an ordinary simple three-uniform hypergraph on the labels, is \(K_4^{(3)}\)-free.

**Proof.** Four-label multisets have multiplicity patterns \(4\), \(3+1\), \(2+2\), \(2+1+1\), and \(1+1+1+1\). The first two patterns have an \(aaa\) submultiset, which is absent by definition. On \(aabb\), all four submultisets are edges exactly when both \(aab\) and \(abb\) are edges; this is the pair of opposite arcs. On \(aabc\), all four submultisets are edges exactly when \(aab\), \(aac\), and \(abc\) are edges. Finally, the distinct-label case is precisely condition 3. This exhausts the cases.

Write

\[
\mathcal B(D)=\bigl\{\{a,b,c\}: \max_{v\in\{a,b,c\}}d^+_{D[\{a,b,c\}]}(v)\leq 1\bigr\}.
\]

Thus \(H\subseteq\mathcal B(D)\), subject only to ordinary tetrahedron exclusion. The density is

\[
F(D,H,w)=3\sum_{a\to b}w_a^2w_b+6\sum_{abc\in H}w_aw_bw_c.
\]

For a four-label set \(S\), all four of its triples belong to \(\mathcal B(D)\) if and only if every vertex of \(D[S]\) has outdegree at most one. Indeed, any vertex with two outgoing arcs supplies an ineligible triple, and the converse is immediate.

Consequently, for fixed \(D\) and \(w\), selecting the best \(H\) is exactly the following weighted covering problem. Start with every triple of \(\mathcal B(D)\), and delete a set meeting every four-label set \(S\) whose induced directed graph has maximum outdegree at most one. Minimize the deleted weight \(6w_aw_bw_c\). This is an exact reformulation, not a relaxation. In particular, keeping every eligible triple is legal if and only if every four-label set has a vertex sending at least two arcs within that set.

## Support at most three

**Theorem.** Every legal weighted template with at most three positive-weight labels has density at most \(5/9\). Equality requires exactly three positive-weight labels, equal weights, all three edges in a directed cycle, and the distinct-label triple.

For one label the density is zero. For two labels there is at most one arc, so the maximum is

\[
\max_{0\leq a\leq1}3a^2(1-a)=\frac49.
\]

Consider three labels with weights \(a,b,c\).

### The distinct-label triple is present

The directed graph on the three labels has maximum outdegree at most one. Every such graph can be extended to a directed three-cycle, except for a graph containing the two-arc in-star \(a\to c\), \(b\to c\). The extension claim follows directly by considering the number of arcs: zero or one arc extends to a cycle; two arcs form either a directed path or an in-star; three arcs must already form a cycle.

For the in-star, the density is

\[
6abc+3a^2c+3b^2c=3c(a+b)^2=3c(1-c)^2\leq\frac49.
\]

Adding any missing arcs of a cycle does not decrease the density. It therefore remains to prove

\[
3(a^2b+b^2c+c^2a)+6abc\leq\frac59(a+b+c)^3.
\]

Cyclically rename the variables so that \(c\) is minimum, and write \(a=c+x\), \(b=c+y\) with \(x,y\geq0\). The exact polynomial identity

\[
\begin{aligned}
&5(a+b+c)^3-27(a^2b+b^2c+c^2a+2abc)\\
&\quad=18c(x^2-xy+y^2)+x(5x^2-12xy+15y^2)+5y^3\\
&\quad=18c(x^2-xy+y^2)+5x\left(x-\frac65y\right)^2+\frac{39}{5}xy^2+5y^3
\end{aligned}
\]

is nonnegative. The last two terms and the square show that equality requires \(x=y=0\), hence equal weights. If an arc of the cycle was missing, adding it strictly increases the density when all three weights are positive, so the equality case has the complete directed cycle.

### The distinct-label triple is absent

Complete the partial orientation to a tournament. Since the triple remains absent, this does not create a forbidden multiset, and the density cannot decrease. A tournament on three labels is cyclic or transitive.

A cyclic tournament is bounded by the preceding argument after adding the distinct-label triple. Equality at \(5/9\) is impossible: the preceding equality weights are positive, and adding the missing triple then increases the density strictly.

For a transitive tournament, choose its source to have weight \(a\), the middle vertex to have weight \(b\), and the sink to have weight \(c\). Its density is

\[
3\bigl(a^2(b+c)+b^2c\bigr).
\]

Put \(x=b+c=1-a\). The elementary maximum \(b^2c\leq4x^3/27\) gives

\[
3\bigl(a^2(b+c)+b^2c\bigr)\leq f(x):=3x-6x^2+\frac{31}{9}x^3.
\]

The critical points of \(f\) are

\[
x_\pm=\frac{18\pm3\sqrt5}{31}.
\]

At either critical point, the derivative equation gives \(f(x)=2x(1-x)\). Together with the endpoints, the candidates for the maximum are \(0\), \(4/9\), and

\[
f(x_-)=\frac{378+30\sqrt5}{961},\qquad
f(x_+)=\frac{378-30\sqrt5}{961}.
\]

The maximum is \((378+30\sqrt5)/961<1/2<5/9\), where the first strict inequality already follows from \(\sqrt5<3\). It is attained within the transitive class by \(b=2x_-/3\), \(c=x_-/3\), and \(a=1-x_-\). This completes the proof.

## Complete pair orientation

Suppose exactly one of \(a\to b\) and \(b\to a\) is present for every pair: \(D\) is a tournament. Its eligible triples are precisely its directed three-cycles. All eligible triples may be included simultaneously. To see this, a tournament on four vertices has six arcs, so some vertex has outdegree at least two; the preceding four-label criterion then applies.

Define

\[
d_i=\sum_{i\to j}w_j,\qquad q=\sum_iw_i^2,\qquad r=\sum_iw_i^3.
\]

The saturated tournament template has the exact density identity

\[
F=1-r-3\sum_iw_id_i^2.
\]

**Derivation.** Distinct-label ordered triples have total weight \(1-3q+2r\). Every transitive unordered triple has a unique source, so its total ordered weight is

\[
3\sum_iw_i\left(d_i^2-\sum_{i\to j}w_j^2\right).
\]

Subtract this from the distinct-label mass and add \(3\sum_{i\to j}w_i^2w_j\), the repeated-label contribution. The two arc sums combine as

\[
\sum_{i\to j}(w_iw_j^2+w_i^2w_j)=\sum_{i<j}w_iw_j(w_i+w_j)=q-r,
\]

giving the stated formula.

Because \(\sum_iw_id_i=(1-q)/2\), Cauchy–Schwarz gives

\[
\sum_iw_id_i^2\geq\frac{(1-q)^2}{4},\qquad r\geq q^2.
\]

Hence every such template satisfies

\[
F\leq\frac14+\frac32q-\frac74q^2\leq\frac47.
\]

The first bound is at most \(5/9\) when

\[
q\leq\frac13\quad\text{or}\quad q\geq\frac{11}{21},
\]

as follows by factoring \(63q^2-54q+11=63(q-1/3)(q-11/21)\). In particular, this excludes every complete-pair template with \(\sum_iw_i^2\leq1/3\), including every equal-weight tournament with at least three labels. It also excludes highly concentrated weights with \(q\geq11/21\).

## Bound for every weighted tournament

**Theorem.** Every legal weighted template whose positive-weight labels have a complete pair orientation has density at most \(5/9\). Equality holds exactly when its positive-weight support is a directed three-cycle with equal weights and the distinct-label triple present.

It suffices to prove the result for the saturated template, since adding all cyclic triples is legal and cannot decrease the density. Write

\[
S=1-F=r+3\sum_iw_id_i^2,\qquad \mu=\sum_iw_id_i=\frac{1-q}{2}.
\]

We will prove \(S\geq4/9\). The proof is elementary; the conclusion is not presented as a new extremal result.

### Small second moment

If \(q\leq1/3\), the preceding Cauchy–Schwarz inequalities give

\[
S\geq q^2+\frac34(1-q)^2\geq\frac49.
\]

The second inequality is strict for \(q<1/3\): the difference from \(4/9\) is \(\frac74(q-1/3)(q-11/21)\). Hence we may assume \(q>1/3\) from now on.

### At most one weight exceeds one third

In this case,

\[
q-r=\sum_i f(w_i)\leq\frac29,\qquad f(t)=t^2-t^3.
\]

Here is a direct proof. If every weight is at most \(1/3\), then \(f(t)\leq(2/9)t\) on that interval and summation suffices. Otherwise let \(a>1/3\) be the unique larger weight. The function \(f\) is convex on \([0,1/3]\), because \(f''(t)=2-6t\geq0\). For a fixed sum of the smaller weights, repeatedly shifting mass between two entries until one is zero or \(1/3\) cannot decrease their maximal attainable sum of \(f\). Therefore, if \(1/3<a\leq2/3\), it suffices to consider the weight list \((a,1/3,2/3-a)\); direct expansion gives

\[
f(a)+f(1/3)+f(2/3-a)=\frac29.
\]

If \(a\geq2/3\), the same convexity argument concentrates the remaining mass into one entry and gives

\[
\sum_i f(w_i)\leq f(a)+f(1-a)=a(1-a)\leq\frac29.
\]

Combining this with Jensen's inequality for \(d_i\),

\[
\begin{aligned}
S-\frac49
&\geq r+\frac34(1-q)^2-\frac49\\
&=\left(r-q+\frac29\right)+\frac34\left(q-\frac13\right)^2
>0,
\end{aligned}
\]

where strictness uses the standing assumption \(q>1/3\).

### Two weights exceed one third

There can be at most two such weights. Call them \(a,b\), choosing their names so that the connecting arc is \(a\to b\); no numerical ordering between \(a\) and \(b\) is assumed. Put \(c=1-a-b\), and call the remaining weights the tail. Define

\[
\delta=c^2-\sum_{\mathrm{tail}}w_i^2\geq0,\qquad
\varepsilon=c^3-\sum_{\mathrm{tail}}w_i^3\geq0.
\]

The following moment inequality will control the effect of replacing the tail by a single weight \(c\):

\[
\varepsilon\leq\frac32c\delta.
\]

Indeed, if \(e_3\) is the sum of all products of three distinct tail weights, direct expansion gives

\[
\frac32c\delta-\varepsilon=3e_3\geq0.
\]

Isolate the label of weight \(a\) in the score sum. Conditional Jensen gives

\[
\sum_iw_id_i^2\geq a d_a^2+\frac{(\mu-a d_a)^2}{1-a}.
\]

For a variable \(t\), the derivative of the right side \(at^2+(\mu-at)^2/(1-a)\) is \(2a(t-\mu)/(1-a)\). Since \(d_a\geq b>1/3>\mu\), the right side is bounded below by its value at \(t=b\). Thus

\[
S\geq r+3ab^2+\frac{3(\mu-ab)^2}{1-a}.
\]

Because \(q=a^2+b^2+c^2-\delta\), we have

\[
\mu-ab=c(a+b)+\frac\delta2.
\]

Define

\[
H=a^3+b^3+c^3+3ab^2+\frac{3c^2(a+b)^2}{1-a}.
\]

The preceding lower bound on \(S\), minus \(H\), equals

\[
-\varepsilon+\frac{3c(a+b)\delta}{1-a}+\frac{3\delta^2}{4(1-a)}.
\]

Using the moment inequality, this is at least

\[
3c\delta\left(\frac{a+b}{1-a}-\frac12\right)+\frac{3\delta^2}{4(1-a)}\geq0.
\]

The last sign holds because \(a+b>2/3\) and \(1-a<2/3\). Hence \(S\geq H\).

Finally, put \(a=1/3+x\), \(b=1/3+y\), so that \(x,y>0\) and \(c=1/3-x-y\geq0\). The exact identity

\[
\left(1-a\right)\left(H-\frac49\right)
=3(x+y)^4+3x^3y+y^2(1+3x+2y)
\]

has a strictly positive right side. Therefore \(S>4/9\) in this final case. This identity was also checked by expanding both sides with rational polynomial coefficients, independently of its numerical use.

### Equality

Both cases with \(q>1/3\) are strict. Equality therefore requires \(q=1/3\) in the first case, together with equality in \(r\geq q^2\). The latter is the variance inequality for the random variable taking value \(w_i\) with probability \(w_i\); equality means that all positive weights are equal. Thus exactly three labels have positive weight, each \(1/3\). Equality in score Jensen then forces \(d_i=1/3\) for those labels, so they form a directed cycle. For an unsaturated template, omitting its positive-weight distinct triple would strictly lower the density. This proves the stated equality classification.

## Limitation

The support theorem settles support size at most three. The tournament theorem settles arbitrary support size only when every pair of positive-weight labels has a repeated-label edge in one direction. These two arguments alone require a prospective counterexample to have at least four positive-weight labels and at least one unoriented pair among them. The subsequent [four-label exclusion](four-label-bound.md), with independently checked exact certificates, strengthens the necessary support size to at least five.

Templates with missing pair orientations can have additional distinct-label edges and are not reduced to tournament templates by adding arcs: adding an arc can make an existing distinct-label edge illegal. The fixed-orientation covering formulation identifies exactly where this remaining freedom enters.

No counterexample, theorem resolving the full Turán conjecture, or complete finite search is claimed here.
