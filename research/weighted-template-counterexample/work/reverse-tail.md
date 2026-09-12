# Collapse of the full \(010/111\) family

## Theorem

Every legal weighted template whose missing repeated-edge pairs are \(ab,ac\), whose core arc is \(b\to c\), and whose positive tail types lie in \(\{010,111\}\) has density at most \(5/9\). The tail support, internal orientation, cross orientation, and nonnegative real weights are arbitrary. The inequality is strict whenever the weight of \(b\) is positive, including every positive-core case.

For positive total mass, equality holds exactly when \(b\) has weight zero, merging \(a,c\) gives a balanced positive directed triangle after zero weights are removed, and every positive-weight eligible distinct triple of the original template is retained. The two merged labels may themselves have zero weights. At total mass zero, the homogeneous comparison is \(0=0\) and no density ratio is defined.

This proves one complete two-type exclusion. It does not settle arbitrary adjacent-pair templates or the unrestricted strict-counterexample objective.

## Legal saturation and actual collapse

Write the core weights as \((x,y,z)\), and let the total tail mass be \(t\). Type bits describe arcs from \(a,b,c\) to a tail label. Thus \(a,c\) have identical incidence with every tail label, while \(b\) points to every tail label and to \(c\).

Every legal distinct edge is eligible, meaning that its three labels contain no vertex with two outgoing arcs. Retaining every eligible triple is legal here. A quartet that does not contain all of \(a,b,c\) has at most one missing pair and hence at least five arcs; it contains an outgoing two-star. A quartet \(\{a,b,c,i\}\) contains the two-star \(b\to c,b\to i\). Thus neither kind can have all four distinct faces eligible. The opposite-arc prohibition and eligibility also handle repeated-label multisets, as in [the structural legality argument](structure.md). Saturation cannot lower the numerator at nonnegative weights.

Delete \(b\), then merge the missing twins \(a,c\) into \(M\) of mass \(s=x+z\), retaining every actual tail arc. This gives a complete tournament \(R\), with mass

\[
r=s+t,\qquad N=y+r.
\]

Its saturated numerator is \(F_R=r^3-S_R\), where \(S_R\) is its ordinary cubic score energy. The merge preserves the original numerator on triples avoiding \(b\). Terms involving one twin depend linearly on its weight. For a type-\(111\) label, the eligible \(aci\) triple supplies precisely the cross term in \((x+z)^2\); for a type-\(010\) label, \(aci\) is forbidden by \(i\to a,i\to c\), and the incoming repeated-edge terms are already linear in \(x+z\).

The retained edges containing \(b\) are exactly the repeated edges \(bbc,bbi\) and the distinct edges \(abc,abi\), with \(i\) ranging over the tail. The triples \(bci\) and \(bij\) are forbidden by outgoing two-stars at \(b\). Therefore the original saturated numerator satisfies the exact identity

\[
\boxed{F_{\rm sat}=F_R+3y^2(z+t)+6xy(z+t)
=F_R+3y(y+2x)(r-x).}
\]

Every term uses the original tail orientation; no independent replacement of cross-flow is involved. These identities remain valid with zero weights.

For comparison, adding a source of weight \(y\) to \(R\) gives an actual tournament \(T\) with energy \(y^3+3yr^2+S_R\). The equivalent exact correction is

\[
F_{\rm sat}=F_T+3xy(2r-y-2x).
\]

## Positive deficit and equality

Substitute the exact numerator and complete the square in \(x\). One obtains

\[
\boxed{
\frac59N^3-F_{\rm sat}
=\left(S_R-\frac49r^3\right)
+6y\left(x-\frac r2+\frac y4\right)^2
+\frac{y}{72}(13y^2+12yr+12r^2).
}
\]

The [ordinary weighted-tournament theorem](structure.md) makes the first term nonnegative. The other two terms are nonnegative for every \(x,y,r\ge0\). If \(y>0\), the last term is positive, giving the explicit bound

\[
F\le\frac59N^3-\frac{y}{72}(13y^2+12yr+12r^2)
<\frac59N^3.
\]

This includes \(r=0\), empty tail groups, and zero \(a\)- or \(c\)-weight. There is no core-weight ordering or threshold assumption.

If \(y=0\) and \(N>0\), the original saturated numerator equals \(F_R\). Equality consequently holds exactly when \(R\), after removing zero weights, is a balanced directed triangle. Passing from saturation to an arbitrary legal distinct-edge subset preserves equality exactly when no positive-weight eligible distinct triple is omitted. This proves the stated equality classification.

For example, core weights \((1,0,1)\), one type-\(010\) label of weight \(2\), and one type-\(111\) label of weight \(2\), with the latter pointing to the former, give equality. The merged tournament has three weights \((2,2,2)\) in a directed cycle. Thus strictness cannot be extended to every zero-\(b\) boundary.

## Exact check and review

The [checker](reverse-tail-check.py) verifies two polynomial identities by exact rational coefficient comparison: the source-tournament correction and the full deficit decomposition. Eleven deliberately fixed fixtures exercise an empty tail, each absent type, both singleton cross directions, an internal three-cycle with mixed cross incidence, zero \(a\), zero \(c\), the balanced zero-\(b\) equality, singleton positive \(b\), and zero total mass. Each positive-total original template and its two actual tournament comparisons pass the literal [four-label-multiset receiver](template.py). The zero-total objects are evaluated only through homogeneous identities; no density ratio or positive-total receiver call is used for them.

The complete fixed edge sets, energies, numerators, decomposition terms, counts, source hashes, and resource measurements are retained in [the result](reverse-tail-result.json). The single execution passed both identities, all eleven fixtures, 29 positive-total receiver objects, and all 1,547 four-label multisets. Four comparison objects had zero total and were treated homogeneously. The two homogeneous equality fixtures are the positive-total balanced example and the all-zero example. These fixtures calibrate the identities and implementation. The proof covers arbitrary real weights through the actual collapse and displayed square identity.

An independent analyst checked saturation legality, the exact edge count, every term in the square identity, strictness for \(y>0\), and the zero-weight equality case before execution. The final [independent review](reverse-tail-review.md) checks the source, record, and complete proof without rerunning the producer.

The first and only mathematical invocation completed successfully, using 0.028630 process CPU seconds before export, 0.002258 seconds within the checking interval, and 23,265,280 peak resident bytes. The total process measurement includes startup and imports through its measurement point and excludes final JSON serialization and teardown. There were no failed or discarded invocations, searches, optimizers, native solvers, package installations, or prior-file edits. Independent analytic and source review used no mathematical execution. The producer source and result remain frozen after this run.

From the repository root, the fixed check is reproduced by:

```sh
UV_CACHE_DIR=/private/tmp/weighted-template-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python -c 'import resource,runpy; resource.setrlimit(resource.RLIMIT_CPU,(5,5)); runpy.run_path("research/weighted-template-counterexample/work/reverse-tail-check.py",run_name="__main__")'
```

The command overwrites only this route's result JSON. The source checks its measured process CPU and resident memory against five seconds and 200 MB.
