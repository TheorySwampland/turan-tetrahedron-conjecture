# Row cone certificate

## Status and scope

Lacia implemented the independent [certificate checker](row-cone-certificate.py) and reviewed its mathematics without executing or importing it. Its source SHA256 is `211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702`. A separate static reviewer checked the fixed edge predicate, repeated-label link legality, Gaussian arithmetic, transposed cofactor indices, schema checks, positive-witness path, and cone clause, and found no soundness blocker. A coordinated preflight remains required before the checker authorizes any actual incremental cut.

Schema `row-cone-v1` concerns the fixed twelve-label RBRB seed, its 78 old-pair link bits, and unit link score at most 79. It intentionally has no score-80 mode. The preceding score-80 weighted closure justifies the producer's restricted search, while each individual cone certificate below has its own complete copositivity justification. A clone with score 80 is an out-of-scope negative control for this schema, even though its row matrix is copositive.

The checker imports only the Python standard library. It imports neither the producer model nor the circuit, original row-link model, or original integer oracle. Module import itself does not enumerate a domain or verify a certificate. Verification, any prescribed control, and native execution remain in the lead's separately coordinated scope.

## Record

The producer supplies exactly these five top-level fields:

* `schema`: the string `row-cone-v1`.
* `primary`: 78 actual Boolean values, in lexicographic combinations-with-replacement order on unordered pairs of labels zero through eleven.
* `row_matrix`: the symmetric four-by-four integer count matrix \(A\).
* `unit_score`: \(\sum_{r,s}A_{rs}\), an integer from zero through 79.
* `support_records`: five ordered records for \(012,013,023,123,0123\).

Each support record has exactly `support`, `determinant`, `adjugate_row_sum`, and `accepted`. Its indices are actual original-row indices in the specified order. Its determinant and row sums are integers, and `accepted` is an actual Boolean indicating the strict positive-mass cofactor criterion. Every support must recompute as non-accepting for the certificate to authorize a cone.

No top-level claim of copositivity is trusted or required. Unexpected keys, missing keys, reordered or omitted supports, Boolean values masquerading as integers, integer values masquerading as primary Booleans, and mismatched arithmetic are rejected.

The ordinary standalone command has the form

```sh
uv run --no-project python research/weighted-template-counterexample/work/row-cone-certificate.py <certificate.json>
```

This documents the interface and is not an execution in this task. The command reads at most 65,537 bytes and rejects inputs exceeding 65,536 bytes, duplicate JSON keys, non-finite JSON constants, or malformed records. It writes only its JSON result to stdout. The root's runner can instead call `verify_certificate(record)` directly and persist the input and returned report under its own resource and artifact controls.

## Independent link reconstruction

The checker reconstructs all ten entries of \(A\) from the actual 78 primary bits. A selected old-label loop contributes one to its row diagonal; a selected ordinary pair within one row contributes two; a selected pair between rows contributes one to each of the two symmetric cross entries.

Its private old-edge predicate is a literal fixed-RBRB transcription of the reviewed `present()` relation in `row-link-model.py`, identified by SHA256 `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17`. This hash is provenance for the mathematical relation, not an imported runtime dependency. Label \(3r+c\) has row \(r\), cyclic column \(c\), and color \(r\bmod2\); natural label order equals the original row-then-column order.

For every old edge \(abc\), including repeated labels, the checker directly requires

\[
\neg(L_{ab}\land L_{ac}\land L_{bc}).
\]

The 364 old triple multisets contain the prescribed 184 edges; an unexpected count is rejected. Duplicate pairs in a repeated triple retain their literal Boolean meaning, so the repeated edge \(aab\) requires \(\neg(L_{aa}\land L_{ab})\). This check does not consume or trust SAT clauses from the producer.

The checker also verifies the declared row matrix, exact score, four bounds \(A_{rr}\le5\), and all twelve ordered pair bounds \(A_{rr}+A_{rs}\le10\). These bounds establish the one- and two-row copositivity premise required by the complete support criterion. The checker may accept a larger class of non-improving legal profiles than the producer's additional necessary search cuts permit; that does not weaken a cone certificate.

## Independent arithmetic

For each selected principal matrix \(C_I\), where \(C=5J-A\), the checker computes its determinant by exact `Fraction` Gaussian elimination with row pivoting. A row swap reverses the determinant sign; subtracting a multiple of the pivot row leaves it unchanged; multiplying the resulting pivots gives the determinant. A missing pivot yields zero. Every reported determinant must be integral.

Adjugate row \(i\) is checked by the defining transposed cofactor formula

\[
N_i=\sum_j(-1)^{i+j}
\det\bigl(C_I\text{ with row }j\text{ and column }i\text{ removed}\bigr).
\]

Every minor determinant uses the Gaussian algorithm again. These minors are computed even when the full determinant is zero. A singular matrix can have a nonzero adjugate, so returning zero row sums merely because the determinant vanishes would be incorrect.

This arithmetic is independent of the producer's permutation determinant expansion and column-replaced Cramer determinants. It also works on nonsymmetric matrices, although actual row matrices are symmetric. The shared-minor Boolean kernel from the previous pilot is not used.

The exact strict predicate is

\[
D\ne0\quad\text{and}\quad DN_i<0\text{ for every selected coordinate }i.
\]

Here integer products are unbounded Python integers. No fixed-width multiplication or sign-bit shortcut is involved. The recomputed determinant, row sums, and flag must agree with every declared value.

## Positive support

If any recomputed support satisfies the strict criterion, `verify_certificate()` raises `PositiveSupportError`, a subclass of `CertificateError`. Its `.details` dictionary contains `status="POSITIVE_SUPPORT"`, the original `support`, exact `determinant`, `adjugate_row_sum`, and

\[
v=-\operatorname{sgn}(D)N>0
\]

as `integer_witness`. That support satisfies \(C_Iv=-|D|\mathbf1\). It cannot authorize a downward-cone clause.

This report identifies a potentially improving support of the actual legal link; it is not itself the final complete hypergraph certificate. The worker must use the independently reviewed full candidate decoder, including the positive fourth-row lift when needed and the final literal receiver, before reporting a counterexample. A generic arithmetic positive control likewise must not be presented as a legal-link certificate.

Other record failures raise `CertificateError`. The standalone command exits zero only for a verified cone, three for a recomputed positive support, and two for a rejected input. Its verification conditions do not use Python `assert`, so optimized Python cannot silently disable them.

## Cone implication

When all five supports reject, the [complete cofactor criterion](row-mass-mechanism.md) and the independently checked one- and two-row bounds imply that \(C^*=5J-A^*\) is copositive. The certificate is finite even if some principal matrices are singular: a strict negative simplex minimum of smallest support would have a nonsingular principal matrix and would pass one of the five tests.

For every entrywise smaller matrix \(A\le A^*\) and every \(z\ge0\),

\[
z^{\mathsf T}(5J-A)z
=z^{\mathsf T}C^*z+z^{\mathsf T}(A^*-A)z\ge0.
\]

Thus the safe incremental clause is the disjunction

\[
\bigvee_{r\le s}\bigl(A_{rs}\ge A^*_{rs}+1\bigr).
\]

The checker returns its exact content as `clause_specification`, a list of `{"rows":[r,s],"minimum":A_star_rs+1}` records. Diagonal thresholds above five and cross thresholds above nine are false on legal profiles and are omitted. The returned threshold specifications form one disjunction, not separate mandatory inequalities.

The successful report has `status="CONE_VERIFIED"`, the reconstructed `row_matrix` and `unit_score`, 184 checked old edges, five checked support records, source-relation provenance, and the clause specification. The worker must retain the complete input record and this independent successful result before persisting or adding the corresponding SAT clause. A producer's own non-accepting flag alone does not authorize a cut. A complete eventual exclusion additionally needs a verified final UNSAT proof for the formula augmented by these individually certified clauses.

## Fixed cost

One successful certificate check visits 78 pairs and 364 old triple multisets and computes exactly five principal determinants plus 52 cofactor determinants. These 57 Gaussian determinants comprise one of order four, twenty of order three, and thirty-six of order two. Early singular returns reduce actual work.

Without early returns, these determinant calls require at most 150 elimination-entry updates, 102 pivot-factor divisions, and 136 pivot multiplications, all on exact fractions for matrices of order at most four. At most one small elimination matrix is live per call. Input entries have absolute value at most five; declared triple determinants and adjugate row sums are bounded by 750 and 150, while their full-support bounds are 15,000 and 3,000. No weight grid, link search, native solver, or unbounded-size matrix calculation occurs inside a certificate check.

These are operation and input bounds, not measured CPU or RSS claims. The incremental worker may verify many certificates, so its cumulative resource accounting and output limits remain necessary. The certificate checker assigns no new execution allowance.

## Proposed fixed control

The following expectations were derived independently by hand. They can inform the lead's single coordinated preflight; none was executed for this implementation.

| Actual primary link | Unit score | Expected support data and checker result |
| --- | ---: | --- |
| Empty link | 0 | Every support has determinant zero and zero adjugate row sums; verified cone |
| Only loop \(L_{00}\) | 1 | Every support again has determinant zero and zero row sums; verified cone |
| All nine pairs between rows zero and two | 18 | On \(012\): \(D=-405,N=(0,-81,0)\); on \(023\): \(D=-405,N=(0,0,-81)\); other supports have zero determinant and zero row sums; verified cone |
| An actual old-label clone | 80 | Reject the explicit score scope |
| All 78 pairs selected | 144 | Reject old-edge legality |

For arithmetic alone, \(I_4\) has \(D=1,N=\mathbf1\); \(2I_4-J_4\) has \(D=-16,N=8\mathbf1\) and passes the strict support predicate; and the singular matrix \(J_4-4I_4\) has \(D=0,N=-64\mathbf1\). The last case requires correctly retaining a nonzero singular adjugate. The nonsymmetric matrix \(I_4+E_{01}\) has \(D=1,N=(0,1,1,1)\), providing a direct cofactor-transpose control. A two-by-two swap matrix has determinant \(-1\), checking row-pivot sign handling.

Single-field mutations of a valid record should reject: a wrong matrix entry, determinant, primary type, schema, support order, or accepted-flag type. A separately prescribed comparison of all 364 fixed old triples with the frozen source predicate can validate the transcription during the coordinated preflight. The exact final control list and invocation belong to the lead's preflight source; these proposed checks do not authorize extra execution or a repeated preflight.
