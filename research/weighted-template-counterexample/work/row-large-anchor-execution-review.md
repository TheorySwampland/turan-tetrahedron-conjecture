# Large-cross anchor execution review

## Verdict and scope

**PASS.** The retained preflight is PASS and the sole pilot is **UNSAT_VERIFIED**. The evidence excludes all twenty-four exact simultaneous placements of the prescribed `(3,0,3,1)` anchor in the fixed ordered RBRB model. It does not exclude every count-seven link, every link with those diagonal counts, or the full four-row route. No actual candidate was produced.

Lacia read the full allocation, three frozen programs, manifest, static source review, native logs, command timers, and retained run records. The preflight's detailed arrays were inspected as recorded data and compared with their prescribed counts and the pilot's retained profile metadata. A separate bounded reviewer independently checked status and resource accounting. This audit used source reading, file hashes, JSON and CNF syntax inspection, and resource arithmetic only. It imported no mathematical source and replayed no formula, mathematical control, solver, proof checker, or candidate receiver. Only this new review was written.

## Provenance and preflight

The sources and static review were frozen in `789b118`. The three programs, source manifest, and static review remain byte-identical to that commit. Its pre-execution allocation hash is `8b82b3741c24e2323b2fdaa400c35e26def284d01e287e483cf9d1e58521afcb`; the separately pinned current allocation includes the accurate final outcome.

All 116 manifest source/dependency pins and the three recorded interpreter/native binary hashes match. Both stage-manifest copies and all six runtime program copies match their sources. All thirteen controller-retained output records have the stated sizes and hashes. Together with two run records, two command logs, and two external timers, these account for the nineteen frozen runtime artifacts. The current source, result, preflight-run admission, and pilot links are consistent.

The actual prerequisite is the retained passing frontier preflight and saved frontier CNF. The previous twelve-profile anchor remains unexecuted and supplies no passing prerequisite. The new preflight records:

| Control | Count |
| --- | ---: |
| Synthetic positive suffix profiles | 24 |
| All-selectors-false controls | 24 |
| Wrong-selector controls | 552 |
| One-count perturbations | 456 |
| Formal arithmetic records | 24 |

There is one preflight formula generation. Its recorded prefix has 4121 clauses; the new suffix has 457 clauses and 24 selectors, giving 1212 variables and 4578 clauses. The zero diagonal omits only its tautological lower bound and has no negative-count perturbation. These are suffix controls under semantic threshold assignments, not legal SAT fixtures. The cached profile mismatch is explicitly metadata-only. All replay, native, decoder, and receiver counters are zero, and `strict_candidates` is empty. The recorded arithmetic values and all twenty-four profile/vector/permutation records agree with the prescribed constants and pilot records; no arithmetic was recomputed here.

## Native evidence

The exported CNF has the stated header, 4578 terminated clauses, maximum variable 1212, and a byte-for-byte unchanged 4121-clause frontier prefix. This was a file-format and identity check, not a solver run. CaDiCaL's log displays requested seed `6091213`, closes a 161489-byte binary proof, reports `s UNSATISFIABLE`, and exits 20. The retained sample has no censor or exception.

DRAT-trim reads that exact CNF and all 161489 proof bytes, reports the exact line `s VERIFIED`, and exits zero without a censor or exception. The before/after input hashes agree with current bytes. The pilot records `trace_complete=true` and a passing final resource guard. The raw native logs, including their native carriage returns and spacing, remain unchanged.

There was one preflight command and one pilot command, two formula generations in total, one solver call, and one proof-checker call. There was no setup, failed invocation, retry, source revision, or additional mathematical replay. Decoder and literal-receiver counts are zero, and no candidate artifact exists. The positive SAT reception path remains statically reviewed rather than exercised by this UNSAT run.

## Resource

| Measurement | Preflight | Pilot, including proof check |
| --- | ---: | ---: |
| Complete-command CPU seconds | 0.18 | 0.17 |
| Complete-command wall seconds | 0.29 | 0.19 |
| Stage body CPU seconds | 0.138501 | 0.131560 |

Complete-command CPU totals **0.35 seconds**, at the timers' displayed precision, within the separate sixteen-second allocation. The combined body value **0.270061** overlaps that total. The preflight control body alone is 0.113591 and also overlaps both wider samples. Native child measurements are not added again.

The largest recorded controller/native/monitor bound is **133758976 bytes**, namely `30998528 + 2·51380224`, below 200000000. The preflight bound is 33374208. These are conservative sums of peaks for the stated mathematical process family, not simultaneous whole-launcher measurements. Final export follows the last guard sample; complete-command single-process peaks are separately 33439744 and 51380224. Body CPU omits startup/import baseline and export/teardown, which the external timers cover. All nineteen artifacts remain below the 20000000-byte per-file allowance. Both final guards pass.

The allocation outcome reports these distinctions correctly and makes the exact-target attempt terminal. Its unused balance does not authorize a retry or expanded campaign. The ordinary counterexample objective remains open.

## Evidence pin

The two run records pin the thirteen controller-retained artifacts, including all eight runtime source/manifest copies. The following direct pins also retain the external command evidence:

| File | SHA-256 |
| --- | --- |
| [Source manifest](row-large-anchor-source.json) | `208a1f00081762dd515aa0bef82400fca0a4c9c47ff4639f9cf5c77330c65ae5` |
| [Preflight run](row-large-anchor-preflight-run.json) | `0172e04f888a67e0a2c37cf8283b0b985dc528473e3c7d1d3e61b376fb43bc96` |
| [Preflight result](row-large-anchor-preflight-result.json) | `b1d55704ff51550cff7171e88366d6915e6455497529cc0d012f3a9965e650e9` |
| [Pilot run](row-large-anchor-pilot-run.json) | `1e6f6154ba1b3a3b0ec7471ae742ce200f4fd9e70337b82aa5134f47d4725cdb` |
| [CNF](row-large-anchor-pilot.cnf) | `cb9251a759c87f5b2499011f4f496e9474e288120f9c923297f29c28f4692edc` |
| [Complete proof](row-large-anchor-pilot.drat) | `972413a124bfcb2f4c545e7b3cc8f3001cd5f2d8039494429cb318b8bc2356c9` |
| [Checker log](row-large-anchor-pilot-check.log) | `6f0f017343c31e88bc2b9674ce5c77db332bff7ce8d6f03e88ec60956f27d9b8` |
| [Preflight command log](row-large-anchor-preflight-command.log) | `5db8eeb07035cad42a0203baeeec351d5be991b30fd2e966f293257de1910ec0` |
| [Preflight timer](row-large-anchor-preflight.time) | `83fea39bd4dbab844793ec3d9b8f06c17829fe669531deb4b55766e2ca9b1a79` |
| [Pilot command log](row-large-anchor-pilot-command.log) | `187ed6176099716e8dfe13ce19d1f3b515a55fecad97713e8c3d06afdf523b8c` |
| [Pilot timer](row-large-anchor-pilot.time) | `69ab48e59f67ecb0b6bd42f3cdccdd2b2e080040da9ae659b43e571b9a78c62c` |
| [Allocation outcome](row-large-anchor-experiment.md) | `088bda7367ba57647cef9512efbaeb9821317f7a9704565880e4a6eadf4e8e60` |
