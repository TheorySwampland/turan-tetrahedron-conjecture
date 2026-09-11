# Independent review of the sole-type bound

## Verdict

PASS on 2026-09-11. The [complete note](adjacent-one-type.md), [exact checker](adjacent-one-type-check.py), and [saved result](adjacent-one-type-result.json) establish the stated bound for the original assembled relaxation with one positive tail incidence type. The review found no remaining mathematical or implementation issue.

The conclusion covers all eight incidence patterns, every formal second moment \(0\le Q\le h^2\), arbitrary nonnegative core weights, and arbitrary support within the sole type. Realizability of the formal moment is unnecessary. An empty tail reduces to the core. Saturation and the exact optimal repair dominate every admissible distinct-edge set, so the conclusion applies to every legal template in the stated family.

This does not prove the adjacent-pair bound with two or more positive tail types. The older obstacle note remains a historical snapshot; the new theorem supersedes its unresolved sole-type statement.

## Analytic review

The scalar reduction was checked directly against the frozen definitions of \(M\), \(I\), and the two branches of the assembled bound. With one type, the external terms vanish and the branch containing \(I\) dominates the other branch. Thus the translation to \(F_4+h^3-I-3\ell(h^2-Q)\) is exact.

The switch of \(M/h^3\) at \(v=1/2\), the three active pieces of \(i(v)\), the derivative maximization giving \(K(l)\), and both comparisons with the rational majorant \(G(l)\) were checked analytically. This establishes the scalar assertion on the whole interval, independently of the finite rational fixtures.

The reviewer independently derived the Bernstein arrays for \(010\), \(100\), and the two half intervals of \(011\), and compared all 60 resulting coefficients with the saved arrays. The \(001\) reduction and its final square factorization also agree. Every cubic coefficient uses the stated sufficient positivity condition with its correct unbounded variable domain.

A second analyst independently checked the final note, scalar reduction, and the \(110\) and \(101\) branches. The \(110\) maximizer is \(x=\min(1,r)\); the two resulting bounds cover \(r\le1\) and \(r\ge1\), including their common boundary. In \(101\), the repair is exactly \(6lrs/\max(1,r,s)\). The small and large endpoint cases exhaust the domain. Proving the large-case polynomial on all nonnegative endpoint parameters safely enlarges the ordered parameter domain. Removing the displayed squares leaves nonnegative monomial polynomials.

The previously established \(000\), \(111\), and \(\ell\ge h/2\) arguments have the required formal-moment and boundary scope. The final proof therefore bounds the current relaxation itself, rather than only realizable templates.

## Implementation review

The complete source was read. Its rational polynomial operations, affine substitutions, conversion to the Bernstein basis, reconstruction in the original coordinates, branch penalties, and positivity checks match the analytic argument. The reviewer additionally recovered the general saturated four-label cubic directly from the arcs and eligible triples, as a polynomial in four independent weights, for all eight patterns. It equals the general \(F_4\) formula before the separately justified repair.

One independent replay wrote only to a temporary output file. Every saved field other than the measured resource field reproduced exactly. The counts reconcile:

| Check | Count |
| --- | ---: |
| Bernstein coefficient | 72 |
| Cubic positivity certificate | 63 |
| Monomial remainder after removing a square | 8 |
| Separate final \(001\) factorization | 1 |
| Rational internal-bound fixture | 324 |
| Exact radical comparison | 3 |
| Four-label orientation and weight fixture | 648 |
| Full four-label multiset predicate | 22,680 |
| Translation against the frozen assembled bound | 3,240 |

The fixture counts describe implementation checks. The universal claim follows from the analytic reductions and exact polynomial identities.

## Source record

All hashes in the producer result match the files reviewed. The final note, including the explicit empty-tail and arbitrary-admissible-set statements, has SHA-256 `75ef2c2dbfaa64c1654c62a2f7710dbcb9fad1600efce0c54b9c7bd97d3dcc73`.

| File | SHA-256 |
| --- | --- |
| `adjacent-one-type-check.py` | `2543eaee01951c69b79fff38bb6efa7acd28ccc5a87a128fcf19af84cb3eccff` |
| `adjacent-type-energy-check.py` | `e3af83d996073f6bcbd1a1e4f03091d0be7fd23bd6e7a0f471a26516b2d31cac` |
| `template.py` | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| `adjacent-flow-obstacle.md` | `51cae5a2d3a4811581f8e1c083b68e015409f66d4c8cf45009696567473f07a2` |
| `four-label-bound.md` | `b3566687326b64af313f77647fae86602323797d40255a977c5d51ee058595a0` |
| `sink-template.md` | `2fe6378a9a2dfc69ae90d6e4c307ae918c5fea5db19899a835103283c2677a68` |
| `missing-pair.md` | `7bdfeeb7b4281321e36d7622504d4c9f874826be6334b8df6bfda5bbe2f23726` |
| `adjacent-type-energy.md` | `47d63a2f5592ad6b013508a92dbca6f3967a18a320c34b1c68665a9804991d8b` |

## Resource and reproduction

The independent checker replay reported 0.167870 CPU seconds and 25.328125 MiB peak resident memory under Python 3.14.6. The additional exact polynomial extraction, array comparison, and hash check used 0.001628 CPU seconds and 20.6875 MiB peak resident memory. No stochastic proposal, native solver, external numerical package, or search campaign was run. Only this new review note was added to the research unit; the producer artifacts were not edited by the reviewer.

From the repository root, reproduce the exact checker into a separate temporary file:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python research/weighted-template-counterexample/work/adjacent-one-type-check.py --output /private/tmp/adjacent-one-type-review-replay.json
```

Compare the parsed result with the saved producer JSON after omitting only the `resource` field, whose CPU and memory measurements may vary between runs.
