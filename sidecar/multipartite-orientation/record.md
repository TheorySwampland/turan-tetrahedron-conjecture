# 内部证据与恢复入口

本页仅作仓内交接，未列入 [匿名清单](SHA256SUMS)。从[审阅入口](README.md)进入四份 PDF、全文 TeX、[论证映射](map.md)、[查重](prior.md)、[许可说明](NOTICE.md)与两个独立程序。使用 `check.py --copy <new-directory>` 导出只含清单文件的目录，不连同上级 Git 历史、日志、SyncTeX 或本页移交。

## 固定输入

* [题目登记](../../../../research-task/problem/turan/status.toml) 在 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 的 SHA-256 为 `f9a2e8a5822a3d2120813a83d28a6997d890be9ff79a66b38094f7dbad5560c2`。目标是普通简单无四面体三图的渐近边密度能否严格超过 $5/9$。等价的无界阶数有限判据是存在 $54|E|>5n^3$ 的无四面体简单三图。有限的 $|E|/\binom n3>5/9$ 不够。
* [旧单元题卡](../../research/weighted-template-counterexample/input/atlas/card.md) 所指 B010-R1-01 固定于 `ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9`。旧单元采用本仓 `4779c93004c60bfbced49acf5917e526d3f1f4a6` 的 [statement](../../research/weighted-template-counterexample/input/statement.md)、[foundation](../../research/weighted-template-counterexample/work/foundation.md) 和 [structure](../../research/weighted-template-counterexample/work/structure.md)。前两份给出四位置条件与放大计数，后者的带权竞赛图部分只作已知子类对照。没有把有限搜索、扩张排除、数值拟合或未定候选引入证明。
* [本轮入口](../../research/turan-astra-20261211/ENTRY.md)、[题意](../../research/turan-astra-20261211/input/README.md)、[查重底稿](../../research/turan-astra-20261211/input/literature.md) 及[研究交接](../../research/turan-astra-20261211/README.md) 核对到 `19ab2bd560d77bd1f93f2bad7113903597b5cf4c`。主线限于完全多部、稠密和可三着色三项，后两项共用同一两组估计。收束后未加入 `450a0236237753bc6437908eae1b6ad687050aa3` 的另一独立部应用或其程序。
* 以下三份查重和复核记录不在其仓的版本跟踪中，按实际内容固定。审阅时的 SHA-256 分别为 [discrete](../../../../research-task/task/research-swarm/lean/screen/discrete.md) 的 `81a7a2b77350eb105d808a77473f7dde879183ce0004cea408b259d80d667624`、[partial-discrete](../../../../research-task/task/research-swarm/lean/review/partial-discrete.md) 的 `5a0386672deb6c40f4894f204322c9c0a3bddf357c6cb82e2520cef988461989` 及 [discrete-update](../../../../research-task/task/research-swarm/lean/review/discrete-update.md) 的 `f761e75d7861cfbf3be9a16b12494aa91669a8b6dfef7ccc0dd0723ffa8f664e`。最后一份复核范围是最初的二步路不等式、完全多部应用及五标签区分，不能据此声称后续各章也在该复核之内。

## 证明来源

下表路径相对 `research/turan-astra-20261211/`，提交均在本仓。以给出的对象读取，不用变化中的工作树替代。

| 固定提交 | 原材料 | 成稿及差异 |
| --- | --- | --- |
| `cabe8164185d738f7747e80d22a9d06c4eda48cf` | `output/bipartite.md` (1)–(10) | 第 2 至 4 节。采用全域非负标记约定，保留阈值、边界项、零权、分数权及两类圈的补圈计数。 |
| `e5381e02d9590f1f18e1fc6ddd0ba4ed584dda2c` | `output/exception.md` (P) | 定理 3.1 在同一证明中允许所有无序点对，点对标记为零即原式。 |
| `5789a579ba1462b1c77999b613954ad4dd433637` | `output/exception.md` 第 2 版 (C)，`output/tripartite-cycle.md` (1) | 引理 6.1。内部弧按出度选路或点对，代价为 $2w$，并允许平移阈值。 |
| `aee3236b9b7e340a0c160f4b7c4b09f88d8d5538` | `output/dense-direction.md` | 第 7 节复用带罚项驻定、局部估计及最小错误划分。外部三角形密度定理见文献 [5]。 |
| `0dd555c98c8b9c7feaae2ba5a98c95682bfc11a9` | `output/tripartite.md` | 第 8 节只用无向底图与参数部分。原先要求无诱导圈的重排论证与旧程序均非本稿依赖。 |
| `5789a579ba1462b1c77999b613954ad4dd433637` | `output/tripartite-cycle.md` (2)–(4)，`work/cycle_box.py` | 式 (8.11)–(8.13) 与附录 A。后续 `19ab2bd` 对此稿仅将 (3) 左端的方括号改为圆括号。程序与固定提交逐字节相同。 |

* **勘误与等号。** 原稿写“每个四圈的四条二步路标记量非负”会漏掉不在圈上的路。成稿要求所有路、所有点对的标记都非负，变权时保持不变。否则一条未入圈的负标记路在 $t=0$ 即给反例。由局部计数中的 $w_x\ell_x^2>0$ 直接得到有限情形 $t>0$ 时严格。没有主张 $1/4$ 是最优常数。
* **稿内推论。** 利用严格性与 (4.1) 给出有限模板等号判据。由四点障碍必用互异标签，添加全部合格重标签边，得到 (1.3)。第 7 节在罚函数最大值非负时统一处理等号，边界处 $13/4096<513/160000$ 留有严格余量。由该目标函数还可直接读出式 (7.11)。这些陈述在稿中给出推导，不将它们倒算为早期复核已包含的结论。
* **区分与局限。** 第 5 节从复核中的二部五标签例出发，定量计代表并给出三部修改版，逐一检查对补图 $H_3,H_4,M_2$ 的强迫关系。第 9 节按链接独立集给出稀疏反例，使用期望和删边。不能据此推出任何极值序列或严格超界族的结构。
* **等价改写。** 第 8 节对不平衡缺度按比例拆分原子。以 $\mu_z/(2\lambda)$ 选点并临时移出其内部邻域，用平均增益消去 $U_2$。两项改写的目标不等式与原整数证书完全一致。保留 $v\ge 0$ 的交换条件、严格不等号及交换时 $F,L,U$ 的原次序。
* **数值证书。** 只使用 `cycle_box.py`，SHA-256 为 `496084f7441f9b76a89feb88f63f4d0a97f970ffa8c5a6dae355828973707094`。以低优先级 Python 3.14.6 复现各分支计数，二分 315,559 次，叶盒 315,560 个，未解决数为零。附录列全上下界、取整方向和严格判据。算例另由 `check.py` 核对，二者职责不同。

## 形式化界线

[竞赛图工程](https://github.com/TheorySwampland/turan-tetrahedron-conjecture/blob/9deac09d098d5f6f8e3e04cbf735fa018e808876/research/weighted-tournament-lean/ENTRY.md) 的初始化提交为 `9deac09d098d5f6f8e3e04cbf735fa018e808876`。按[已有状态](../../../../research-task/task/research-swarm/lean/STATUS.state.md)与[前次复核](../../../../research-task/task/research-swarm/lean/review/partial-discrete.md)，下列未提交文件曾由原实施者编译。以下是只读源码对应关系，未在本次重建工程，未重新作公理检查，未运行 Comparator。

| 文件 | 审阅快照 SHA-256 | 实际范围 |
| --- | --- | --- |
| `Template.lean` | `1827d788dbca86a915fddc2b2c6f7165cb637a3b276c4e80c50cbe91ee87a49e` | 四位置合法性、由重标签定义弧、无反向弧与无源条件、完全支撑时的 `mean_score`。`BalancedCycle` 是定义。 |
| `Count.lean` | `7b064d29308539acd7888eace77bcde3c43acbef413566f3d26528a4c1b2dc78` | `density_add_moments_le` 使用三个位置全同及指定源事件。没有任意部上的式 (4.1) 与删边余量。 |
| `Moment.lean` | `d9fcd3d016fb36ccbb20a32b18f88d76cd845cc9231071b3ee089618fb9be453` | `centered_sum`、`moment_gap_of_one_large`、`tail_moments` 等局部估计。未据此认定完整模板定理。 |

匿名清单不附该未完工程。三项上界和分数覆盖定理均无本稿的 Lean 编译或 Comparator 验收记录。外部 Lean 的题面、下界和大于 $5/9$ 的上界各自独立，见[查重](prior.md)。

## 恢复

按清单从本目录复现，无须外部研究仓。核对来源时再按上表在叶仓只读调用 `git show <commit>:<path>`。若续稿，仅对本目录按路径提交。此前的实验、独立部应用、一般猜想和完整形式化均不在匿名交付范围。

## 交付检查

* 四个主入口均按单份低优先级串行编译。英文与中文正文分别为 23、22 页，两份说明各 2 页。最后一次日志无警告、缺字、溢出、未定引用或重复标签。
* 两版共 68 个标签，编号、20 组引文、8 项书目及各自的外部链接一致。检查 PDF 信息、可提取文本、附加文件及字体嵌入，未见个人身份、内部调度或机器路径。未作长稿逐页目检。
* 已从清单独立复制 30 个文件并复查摘要，在不加载机器定制目录及用户配置的环境中，用标准 XeLaTeX 与 amsthm 试编中文全文。22 页，68 个标签编号与交付版相同。宏包和分页算法差异可改变换行和二进制摘要。
* 审阅清单只列匿名材料。入口为 README.md，单份稿件在 output/pdf/，本页及忽略目录不进入匿名副本。保留私有仓既有同步设置，未另行推送、上传或发布。
