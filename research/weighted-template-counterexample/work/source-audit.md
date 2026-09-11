# Source audit

Audit date: 2026-09-11. Scope: the supplied notebook, its exact-template interpretation, and a bounded review of six primary mathematical papers plus NumPy documentation. No counterexample is supplied by these sources.

## Finding

The notebook's repeated-label repair is mathematically complete for the supported edge representation. Its output is suitable as a search proposal after exact conversion and independent verification. Its numerical score, printed target, initialization, and saved feedback are insufficient as a counterexample certificate.

A new preprint dated 2026-09-10 announces the uniform tetrahedron density \(1/2\); this concerns an additional distribution requirement and leaves the ordinary edge-density task in this unit unchanged. Its introduction still describes the ordinary problem as unresolved. See the [versioned primary source](https://arxiv.org/html/2609.08336v2).

## Provenance

* Read [ENTRY.md](../ENTRY.md), [statement.md](../input/statement.md), the input orientation and manifest, and all five notebook cells, including metadata and output arrays.
* Notebook: [local input](../input/source/hypergraph_turan_tetrahedron.ipynb), originally [Google DeepMind commit `9f0b280845de6800db352a73b32ffd3ba91bd622`](https://github.com/google-deepmind/alphaevolve_repository_of_problems/blob/9f0b280845de6800db352a73b32ffd3ba91bd622/experiments/hypergraph_turan_tetrahedron/hypergraph_turan_tetrahedron.ipynb), copied through the pinned Atlas source identified in [source-manifest.json](../input/source-manifest.json).
* SHA-256 independently recomputed: `a0ad9476a4a09ebb2d437aee9c315e57197411ebd8bff7ebabc00878ea27d28c`, matching the manifest.
* Both code cells have null execution counts; all output arrays are empty. The notebook carries no dependency versions, random seed, complete candidate edge set, or execution trace. Its final markdown reports recovery of the known construction, which is an author statement rather than saved executable evidence.
* The notebook was not run as a notebook. The bounded probe below extracts only the two pure functions `get_hypergraph_from_list` and `remove_k4s` from the already inspected code using the Python AST. It never imports SciPy, NumPy, or Numba and never invokes the timed search.
* Probe environment: CPython 3.14.6, macOS 26.5.2, arm64. No third-party dependency is required. The protected default `uv` cache was replaced by a temporary cache location.

## Representation

The decoder enumerates \(m(m-1)\) repeated-label positions, followed by \(\binom m3\) distinct-label positions. Its repeated-label order is by repeated label `a`, then singleton `b`, with each dictionary key sorted. The length is therefore

\[
L=m(m-1)+\binom m3=\frac{m(m-1)(m+4)}6.
\]

For \(m=30\), \(L=4930\). A bit is interpreted as present exactly when its value is greater than `0.5`; neither strict binary input nor sequence length is validated. Extra entries are ignored, a short sequence raises an indexing error, and non-finite sequence entries can be silently mapped by the comparison. Certificates should instead reject anything outside the declared exact schema.

## Repair

For sorted keys and no `aaa` edges, the only nontrivial four-label cases are:

| Four-label type | Required edge set for a violation | Notebook action |
| --- | --- | --- |
| `aabb`, \(a<b\) | `aab`, `abb` | Deletes `aab`. |
| `aabc`, \(a<b<c\) | `aab`, `aac`, `abc` | Deletes `aac`. |
| `baac`, \(b<a<c\) | `baa`, `aac`, `bac` | Deletes `bac`. |
| `bcaa`, \(b<c<a\) | `baa`, `caa`, `bca` | Deletes `baa`. |
| `abcd`, \(a<b<c<d\) | All four distinct-label triples | Deletes `acd`. |

The three positional repeated-label loops exhaust the choices of repeated label in a three-label set. Types `aaaa` and `aaab` have an absent `aaa` face, so they cannot violate the rule. A repeated face, such as the two copies of `abc` in `aabc`, only needs one membership test.

Every action deletes an edge from a currently complete violation. Deletion cannot create a complete violation. Hence a single sweep establishes all cases for every \(m\), and a second sweep changes nothing. The input dictionary is copied, so the source repair does not mutate its input. This is a structural proof, independent of the finite probe.

The order is deterministic and depends on label names. It is not a maximum-weight repair and does not compute an isomorphism-invariant result. It is complete only for graphs produced by the supported decoder: a caller directly passing unsorted keys or `aaa` edges to `remove_k4s` falls outside this argument.

There are \(\binom{m+3}{4}\) four-label multisets, of which \(\binom m2+3\binom m3+\binom m4\) impose nontrivial constraints. At \(m=30\), these counts are \(40920\) and \(40020\), respectively.

## Score and numerical behavior

For integer part multipliers \(z_i\), a distinct-label edge contributes \(t^3z_az_bz_c\) ordinary edges, and a repeated-label edge `aab` contributes

\[
\binom{tz_a}{2}tz_b=\frac{t^3z_a^2z_b-t^2z_az_b}{2}.
\]

After division by \(\binom{tQ}{3}\), the limiting coefficients are respectively \(6\) and \(3\). These agree with `get_score` and the unit's exact numerator \(K\). The code nevertheless uses `3.0` and `6.0`, ordinary floating arithmetic, and no error bound.

The prompt's target `0.5555` differs from the required \(5/9\) by exactly \(1/18000\). The incumbent therefore beats the prompt without refuting the conjecture. Six-decimal printing likewise provides no strict certificate. The acceptance predicate must be the integer comparison \(9K>5Q^3\).

`evaluate_sequences` clips each weight into \([0,1]\) before normalizing the sum. Clipping is a transformation of the proposed vector, not validation. It changes ratios when entries exceed one. All-zero weights divide by zero, and NaN input is unguarded. An empty graph can still return the integer score zero after invalid normalization because the scoring loop has no terms. Integer-typed inputs also require care: the source preserves the array dtype before in-place division, so an exact integer vector is not an appropriate drop-in input for this floating evaluator. These normalization observations come from code inspection; the bounded probe does not execute NumPy.

The exact implementation should reject zero total mass and invalid values, retain integer weights, and score the final repaired graph. Zero-weight labels are permitted by the mathematical statement; the full certificate still checks all declared label multisets unless it explicitly removes such labels first.

## Search behavior

* `np.random.randint(0, 1, sequence_length)` initializes every edge bit to zero. NumPy's upper endpoint is exclusive; a Bernoulli initializer requires a different call and is an explicit adaptation. This is confirmed by the [NumPy 2.2 API documentation](https://numpy.org/doc/2.2/reference/random/generated/numpy.random.randint.html).
* The source has no seed. Existing global variables named `best_sequence_<m>` and `best_weights_<m>` can override initialization without recording their provenance. Checking the sequence variable alone does not ensure the matching weight variable exists.
* Each iteration flips one raw edge bit and replaces one raw weight. Accepted improvements compare two floating scores of repaired templates. This does not explore a neighborhood of only one edge change or only one weight transfer.
* A 20% reset restores `curr_sequence` to `best_sequence` but leaves `curr_weights` untouched. The two current objects therefore need not originate from the same incumbent. That is a defined asymmetric random walk, not necessarily a programming error; an adapted search must document whether it preserves this behavior.
* Repair happens on a copy during evaluation. The evolving raw bit string retains edges that scoring deletes, so many raw states can have the same repaired phenotype. A deletion of a raw bit can cause a different repaired graph with several changed edges.
* `evaluate` returns the raw `best_sequence` in feedback while scoring its repaired version. A certificate must serialize the repaired edge set, not merely the raw bit string and its score.
* `total_time=999` is a wall-clock loop condition checked between evaluations. It supplies neither a deterministic evaluation count nor a hard deadline for a running evaluation.
* A clean top-to-bottom execution encounters `linprog = optimize.linprog` in code cell 1 before `optimize` is imported in code cell 2. The alias is unused in the notebook's displayed functions. Removing it or placing imports first is needed for a standalone adaptation; cached interactive imports can hide the issue.

## Bounded independent probe

Run from the repository root:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache uv run python research/weighted-template-counterexample/work/source_audit_probe.py
```

The [probe](source_audit_probe.py) enumerates every binary template for one through four labels. It checks that the decoder's positions form a bijection, repair preserves its input and deletes only, every repaired graph passes a separately generated full multiset predicate, repair is idempotent, and each initially legal graph is unchanged. The recorded [JSON result](source-audit-probe.json) contains the hash and environment.

| Label count | Edge-position count | Raw-template count | Legal-input count |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 2 | 4 | 3 |
| 3 | 7 | 128 | 45 |
| 4 | 16 | 65536 | 5689 |

All checks passed over \(65669\) raw templates. This verifies the implementation on that finite domain; it is not a weighted-density optimization or a nonexistence proof for counterexamples.

## Literature

All sources below were opened on 2026-09-11. Version dates are arXiv submission dates, not search-engine crawl dates. Search results from secondary problem trackers were used only to locate primary material.

### Ordinary problem and incumbent

Georgiev, Gómez-Serrano, Tao, and Wagner, *Mathematical exploration and discovery at scale*, [arXiv:2511.02864v3](https://arxiv.org/html/2511.02864v3), 2025-12-22, §20 / Problem 6.37, explicitly treats the ordinary problem as open. It gives the weighted \(6,3\) expression and the three-label cyclic construction. Its reported searches used \(m=10,15,20,25,30\) and found no improvement over \(5/9\). Its quoted upper bound \(0.561666\) is weaker than Baber's result below. The finite searches are evidence about those runs only.

Rahil Baber, *Turán densities of hypercubes*, [arXiv:1201.3587v2](https://arxiv.org/abs/1201.3587v2), 2012-11-13, states the upper bound \(\pi(K_4^3)\leq0.5615\) in the abstract and provides verification source/data files. This audit verifies the stated bound and attribution, not the certificate itself. The bounded current search located no primary source improving the ordinary \(5/9\) lower bound or this upper bound; absence from a search is not a proof of record status.

### Distinct objective

Kielak, Král’, Lamaison, Liu, Shu, and Wu, *Solution of uniform Turán's Tetrahedron Problem*, [arXiv:2609.08336v2](https://arxiv.org/html/2609.08336v2), first submitted 2026-09-08 and revised 2026-09-10, Theorem 1, states uniform density \(1/2\). Its definition requires density at least \(d\) inside every sufficiently large vertex subset. The announcement includes computer-assisted proof files. The mathematical proof and ancillary certificates were not independently checked in this audit. The unit's finite blowups have large empty individual parts and need not satisfy this uniformity condition.

Bodnár, Chen, Deng, Hou, Liu, Song, Yang, and Zhang, *Tetrahedron Conjecture in the \(\ell_2\)-norm*, [arXiv:2511.12506v2](https://arxiv.org/abs/2511.12506v2), 2025-11-18, replaces edge count by the sum of squared codegrees. Its abstract states uniqueness of the balanced cyclic construction for that objective for sufficiently large order. This does not establish the ordinary density conjecture or a counterexample to it.

### Construction and obstruction

Alexander Razborov, *On the Fon-der-Flaass Interpretation of Extremal Examples for Turán's (3,4)-problem*, [arXiv:1008.4707v1](https://arxiv.org/html/1008.4707v1), 2010-08-27, uses the complementary convention: no independent set of size four and target minimum density \(4/9\). Its oriented graphs forbid **induced** directed four-cycles. In §2, \(FDF(\Gamma)\) contains a triple exactly when its induced orientation has an isolated vertex or a vertex of out-degree two. Complementing gives a \(K_4^{(3)}\)-free graph. Theorem 2.3 rules out a strict improvement in this construction class when the underlying graph is complete multipartite, or has edge density at least \(2/3-\varepsilon\) for an absolute positive \(\varepsilon\). Thus changing only orientations of a complete multipartite source stays inside a known obstruction. Inference for this project: a productive Fon-der-Flaass search needs to leave those hypotheses and still verify the induced-cycle condition.

Xizhi Liu and Oleg Pikhurko, *Finite Hypergraph Families with Rich Extremal Turán Constructions via Mixing Patterns*, [arXiv:2212.08636v3](https://arxiv.org/html/2212.08636v3), 2024-10-07, §1.2 defines patterns \(P=(m,E,R)\), with multiset edges \(E\) and recursion into parts \(R\). Equation (6) gives the factorial-weighted polynomial matching this unit's \(6,3\) coefficients when \(R=\varnothing\). Lemma 15 states that mixing a finite family of patterns has asymptotic maximum equal to the largest individual recursive-pattern Lagrangian. Inference for this project: arbitrary mixing of already bounded recursive patterns cannot by itself produce a gain. The theorem does not automatically prove \(K_4^{(3)}\)-freeness of a proposed recursion. Recursing inside a part with an outgoing `aab` edge immediately creates a tetrahedron once that part contains any internal edge.

## Next use

Use the notebook as a transparent proposal mechanism, preserving every intentional adaptation. Store a seed, exact weight vector, raw proposal when relevant, repaired edge set, deletion diagnostic, exact numerator and gap, and independent legality result. Prioritize changes in representation or multi-edge structure over interpreting near-equal printed decimals as progress. The fresh uniform result and existing recursive-pattern obstruction narrow some tempting routes but leave the unit's ordinary counterexample goal open.
