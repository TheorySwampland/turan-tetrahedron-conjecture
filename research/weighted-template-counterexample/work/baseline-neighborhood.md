# Exact obstruction at the split cyclic baseline

## Result

For the cyclic three-class construction split into \(r\) equal labels per class, every single-edge deletion lowers the limiting density. Inserting any one missing edge and then repairing by deletions also lowers it if the inserted edge must remain. This holds for the best possible deletion-only repair, independently of the repair order or policy. A repair that deletes the inserted edge can return to the baseline but cannot improve it.

Changing the weights alone cannot improve this baseline either: its density depends only on the three class totals, whose maximum is \(5/9\) by the [three-label theorem](structure.md). Thus a hill climber that only accepts improving single-edge repaired moves or weight moves cannot leave this baseline. This is a local method obstruction, not a bound on multi-edge changes, moves through lower-density states, or changes of edges coupled with reoptimization of weights.

## Setup

Let \(A,B,C\) each contain \(r\) template labels of integer weight one, with cyclic direction \(A\to B\to C\to A\). Include precisely the template edges of macro types \(AAB\), \(BBC\), \(CCA\), and \(ABC\), and continue to forbid any triple with three identical labels. Here no internal triple of a macro class is present anyway.

The denominator is \(Q=3r\); repeated-label edges have numerator weight 3, and distinct-label edges weight 6. The entire numerator is \(K=15r^3\), giving density \(5/9\). This representation is a splitting of the equality construction, not a new construction.

## Optimal repair proof

Start from the legal baseline and insert a missing edge \(e\). A newly created violation must contain \(e\). If \(e\) is retained, at least one old edge from each such violation must be deleted. In each case below, the sets of old edges in the different violations are disjoint. Therefore the minimum possible loss is the sum of the cheapest old-edge weights in those sets. Deleting one cheapest edge from every set attains that loss: no other new violation is possible and deleting edges cannot create one.

It suffices to list the four missing-edge types, using cyclic symmetry.

* **Repeated labels within one class:** \(e=aab\) with \(a,b\in A\), \(a\ne b\). For each \(x\in B\), the multiset \(aabx\) violates legality through the old edges \(aax\) and \(abx\), of weights 3 and 6. These \(r\) pairs are disjoint. Minimum deletion loss is \(3r\), so \(\Delta K=3-3r\). This case exists only for \(r\ge2\).
* **A reverse repeated edge:** \(e=aac\) with \(a\in A,c\in C\). The multiset \(aacc\) forces deletion of the old edge \(acc\), of weight 3. Each \(x\in B\) supplies the disjoint old-edge pair \(aax,acx\), of weights 3 and 6. Minimum loss is \(3+3r\), so \(\Delta K=-3r\).
* **Three distinct labels within one class:** \(e=abc\) with distinct \(a,b,c\in A\). For each \(x\in B\), the quartet \(abcx\) supplies the three old edges \(abx,acx,bcx\), each of weight 6. These \(r\) sets are disjoint. Minimum loss is \(6r\), so \(\Delta K=6-6r\). This case exists only for \(r\ge3\).
* **A reverse distinct edge:** \(e=abc\) with distinct \(a,b\in A\) and \(c\in C\). The multiset \(abcc\) supplies the old-edge pair \(acc,bcc\), each of weight 3. Each \(x\in B\) supplies the three old edges \(abx,acx,bcx\), each of weight 6. All these sets are disjoint. Minimum loss is \(3+6r\), so \(\Delta K=3-6r\). This case exists only for \(r\ge2\).

These are all possible missing edges. The four-multiset multiplicity classification shows there are no omitted violations in each case: a repeated-edge insertion only creates the opposite-pair or outgoing-fan violations displayed, while a distinct-edge insertion only creates the displayed outgoing-fan or ordinary quartet violations. All stated changes are strictly negative whenever the corresponding type exists.

## Complete 30-label neighborhood

The [program](baseline_neighborhood.py) constructs every nontrivial constraint directly from four-label multisets, computes every created violation for each missing edge, and verifies disjointness of its old-edge sets. It then records an optimal repair and checks all constraints incident to the new edge. This incremental check is complete because the original template is legal and the remaining changes are deletions. One repair of each type also passes the independent full checker.

Runs at \(r=1,2,3,10\) check the small cases where some types do not exist as well as the source-scale label count. The [complete JSON record](baseline-neighborhood.json) includes all 4930 edge positions and moves at \(r=10\), including the deleted edge indices for every optimal repair. The 30-label baseline has 2650 present and 2280 missing edge positions. It uses \(Q=30\); it is not the archived \(Q=196608\) grid scenario.

| Missing-edge type | Count at \(r=10\) | Best retained-insertion \(\Delta K\) |
| --- | --- | --- |
| Repeated within a class | 270 | \(-27\) |
| Reverse repeated | 300 | \(-30\) |
| Distinct within a class | 360 | \(-54\) |
| Reverse distinct | 1350 | \(-57\) |

Deleting a present repeated edge has \(\Delta K=-3\), and deleting a present distinct edge has \(\Delta K=-6\). The same program evaluates all 870 directed transfers of one integer weight unit: 270 within-class transfers have \(\Delta K=0\), 300 cross-class transfers have \(\Delta K=-57\), and the remaining 300 have \(\Delta K=-63\). A zero-weight donor label after transfer is allowed. Total weight stays 30, so comparison of \(K\) is exactly comparison of density.

The whole run uses CPython 3.14.6 with no third-party dependency. The \(r=10\) invocation took approximately 1.84 seconds on this host; timing is observational and not part of the certificate. Reproduce from this unit directory:

```sh
UV_CACHE_DIR=/private/tmp/turan-uv-cache PYTHONPYCACHEPREFIX=/private/tmp/turan-pycache uv run --no-project python work/baseline_neighborhood.py --output /private/tmp/baseline-neighborhood-recheck.json
```

Compare mathematical fields while ignoring `elapsed_seconds`. The result supersedes the need to try alternative one-edge deletion policies at this particular center and fixed weight vector. It does not execute or claim completion of the six-sweep scenario archived as nonbinding input.
