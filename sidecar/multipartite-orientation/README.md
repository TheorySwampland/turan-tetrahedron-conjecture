# Tetrahedron-free triples in orientations of complete multipartite graphs

## 定向完全多部图中无四面体三图的密度上界

A triple is eligible if its induced orientation has no isolated vertex and no vertex of outdegree two. In a complete multipartite orientation, retain any tetrahedron-free subfamily of eligible triples. Its ordinary asymptotic edge density is at most $5/9$, even when induced directed four-cycles occur with positive density. The general Turán tetrahedron problem remains open.

在完全多部图的任意定向中，从没有孤立点也没有出度为二的点的三元组中选边。只要结果无四面体，普通渐近密度就至多为 $5/9$。允许诱导有向四圈具有正密度，删边方式不受其他限制。这一结论没有解决一般 Turán 四面体猜想。

| Document / 审阅材料 | 中文 | English |
| --- | --- | --- |
| Paper / 论文全文 | [PDF · 22 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 23 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance / 重要性说明 | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

* [Result map / 结论与证据](map.md) distinguishes the two proofs without computation, the interval calculation for Theorem 1.3, the examples and the scope of formal verification.
* [Prior work / 文献边界](prior.md) compares the fixed public sources, definitions, earlier results, numerical reports and research catalogues.
* [Review notice / 审阅与许可](NOTICE.md) identifies the distribution status and external typesetting dependencies.

For the main argument, read Theorem 1.1, the obstruction in §2, the two cycle counts in §3 and the proof in §4. The five-label examples in §5 show why changing the orientation does not reduce the problem to the cycle-free setting. Sections 6–8 use pair marks to treat dense or three-colourable underlying graphs. Section 9 explains the limitation. Equation and theorem numbers agree in the two languages.

主证明可按定理 1.1、第 2 节的障碍、第 3 节的两类圈计数和第 4 节的密度估计阅读。第 5 节说明重新选定向仍可被迫留下正密度的诱导有向四圈。第 6 至 8 节用点对标记处理稠密或可三着色的底图。第 9 节说明局限。两版定理和公式编号相同。

## Reproduction · 独立重现

The source package needs no parent repository or network connection once Python and TeX are installed. Run the following in this directory with Python 3.10 or later. Both programs use the standard library. With an existing Python installation, `python3 -B` may replace `uv run --no-project python -B`.

~~~sh
uv run --no-project python -B check.py
uv run --no-project python -B cycle_box.py
~~~

The [first program](check.py) verifies the [file manifest](SHA256SUMS), checks all $729$ oriented graphs on four labelled vertices, tests the weighted examples and the forced nonedges, and compares selected exact rational margins. These are consistency checks. For Theorem 1.3 the [second program](cycle_box.py) is part of the proof. Its opening comment preserves the name of the proof note from which §8 and Appendix A were developed. It reads no external file. It should print

~~~text
Exhausted closed boxes at scale 131072
[(0, 315559), (2, 35), (3, 22), (4, 24925), (5, 1170), (6, 184549), (7, 104836), (8, 23)]
~~~

首个程序核对清单、四点定向、加权例子、强迫缺边和若干精确数值。第二个程序仅用于定理 1.3，按附录 A 对连续实参数域作向外舍入的闭盒覆盖。编号 0 计二分次数，未列出的编号 1 计数为零，其他编号合计排除 315,560 个叶盒。若存在不能排除的最小盒，程序会抛出异常。任何一项检查都不等同于 Lean 或 Comparator 验收。

To create an independent review directory, replace the placeholder below by a new directory name. This copies only listed files and the manifest. It excludes version history, proof notes outside the package, auxiliary files, logs and SyncTeX data.

~~~sh
uv run --no-project python -B check.py --copy <new-directory>
~~~

以上命令向尚不存在的新目录复制清单所列的匿名文件及清单本身。可在新目录重新运行相同检查。请在重新编译前核对交付文件的摘要。

## Typesetting · 排版

The four entry files select a language and share [the layout](tex/format.tex), [the article](tex/paper.tex) or [the significance statement](tex/significance.tex). Each `\bi` command takes the English text first and the Chinese text second. Displayed equations and the [bibliography](tex/reference.tex) have one source for both languages. The review build used XeLaTeX from TeX Live 2025 with STIX Two, Libertinus, Latin Modern and Fandol. The theorem environments use `yurie-thm` if installed and otherwise use `amsthm`. Bibliography processing does not require BibTeX or Biber.

The following is the portable build from a standalone copy. The output is written to `tex/.aux/` so a rebuild leaves the delivered PDFs untouched.

~~~sh
cd tex
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
for name in paper-zh paper-en significance-zh significance-en
do
    latexmk -xelatex -outdir=.aux -halt-on-error -file-line-error "$name.tex" || exit 1
done
~~~

四个入口首行均指定 XeLaTeX。支持引擎标记且默认进入源文件目录的 `latexmk` 配置可直接编译单个入口。两种语言共享公式及参考文献。字体或工具版本差异可能改变分页和文件摘要。[PDF 摘要](output/pdf/SHA256SUMS) 标识本次交付的四份文件。
