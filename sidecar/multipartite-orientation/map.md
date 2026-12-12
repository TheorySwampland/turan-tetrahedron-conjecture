# Result map · 结论对照

The two articles use identical equation and theorem numbers. Each triple counted by $p$ is the multiset of three independent draws from a probability vector. In a simple $3$-graph on $n$ vertices with equal weights this gives $6|H|/n^3$. Ordinary density uses $\binom n3$. All upper bounds below require a tetrahedron-free template of eligible triples, or its simple special case.

两版论文共用定理和公式编号。每条边在给定定向中都必须既没有孤立点，也没有出度为二的点。允许重标签时须按四个位置检验无四面体。下表中的数值上界均先针对有放回抽样，普通密度另由式 (4.5) 和 (4.6) 转换。

| Result / 结论 | Scope / 适用条件 | Evidence / 证明或证据 |
| --- | --- | --- |
| Lemma 2.1 | Tetrahedra correspond to induced directed four-cycles before deletions. After deletion the omitted two-edge paths must hit every such cycle. / 每个诱导有向四圈至少缺一条二步路 | [Four-position proof](tex/cycle.tex). Classical obstruction in the complementary convention. |
| Theorem 3.1, Lemma 3.2 | Arbitrary finite nonnegative weights, every path and every unordered pair marked nonnegatively. / 每个圈的四个路标与六个点对标记总和至少为一 | [Two weighted counts and minimisation](tex/cover.tex). Strict for $t>0$. Equality at $t=0$ exactly when $M=0$. No assertion of optimality of the constant $1/4$. |
| Theorem 1.1 | Any complete multipartite underlying graph, with no restriction on the number of parts. / 底图完全多部，允许诱导有向四圈及任意合规删边 | [Equations (4.1)–(4.4)](tex/bound.tex) use path marks alone. Equality on the support requires three parts of mass $1/3$, constant outneighbour weight $1/3$, and all eligible triples. The converse is proved. |
| Equations (1.3), (4.5)–(4.6) | Simple finite graphs, template blow-ups and ordinary limiting densities. / 简单三图的修正项、模板放大与普通渐近密度 | [Adjoin all eligible repeated triples](tex/bound.tex). Uncorrected finite mass is strictly below $5/9$. The cyclic three-part construction attains the corrected bound for $3\mid n$. |
| §5 | Changing the orientation and adding tetrahedron-free edges. / 改选定向与保持无四面体的加边 | [Five-label witnesses](tex/example.tex). The first forces positive induced cycle density. The modification forces the specified induced complements as well. |
| Lemma 6.1 | Two disjoint groups, with internal arcs and missing cross-pairs. / 两组可以有内弧和跨组缺弧 | [Shifted threshold and pair marks](tex/shift.tex), (6.2). No density assumption on the whole graph. |
| Theorem 1.2 | Adjacency probability $\rho\ge 33/50$ for two independent draws. / 一般定向的稠密底图 | [§7](tex/dense.tex) uses (6.2) and the triangle density theorem. Equality forces a complete tripartite positive support and the criterion of Theorem 1.1. Equation (7.11) also handles a vanishing error in $\rho$. |
| Theorem 1.3 | Three independent colour classes, arbitrary missing cross-pairs. / 底图可三着色，部间可任意缺弧 | [§8](tex/colour.tex), [Lemma A.1](tex/certificate.tex) and [integer calculation](cycle_box.py). No equality classification for the full three-colourable case. |
| §9 | The orientation requirement is a real restriction. / 存在不能如此定向的无四面体三图 | [Link independence argument](tex/scope.tex). The example is sparse. It does not decide whether a reduction is possible at high density. |

## Evidence level · 证据层级

Theorems 1.1 and 1.2 have mathematical proofs independent of the integer calculation. Theorem 1.3 additionally uses a finite interval certificate. It covers continuous parameter boxes by outward rounding of their endpoints. The calculation has been reproduced with $315\,559$ bisections and $315\,560$ excluded leaves. It establishes the last numerical lemma under the inequalities derived in the paper. It does not check the derivation from the graph hypotheses.

定理 1.1、1.2 的证明不依赖整数计算。定理 1.3 另需附录 A 的有限区间验证。按检验编号 $1,2,3,4,7,8,5,6$，排除数为 $0,35,22,24925,104836,23,1170,184549$。四维参数仍取实数，二分的是覆盖其取值域的闭盒。

The three theorems and the fractional cover inequality are not claimed as Lean-compiled or Comparator-accepted results. Separate auxiliary statements reported as compiled for a tournament template concern template legality, a disjoint-event count and some moment estimates. Neither the arbitrary multipartite application nor its four-cycle cover is supplied by those statements. No source from that partial development is needed or bundled here. See [prior work](prior.md) for external results.

本稿没有将任何主定理标为经 Lean 编译或经 Comparator 验收。先前记录为已编译的竞赛图模板局部模块只涉及合法性、不交计数和部分矩估计，不能代替本文的四圈覆盖及多部结论。未附无关的局部形式化工程。一般 Turán 四面体猜想仍未解决。
