# Obstruction to pairwise flow realization

## Result

The [exact two-group criterion](two-type-flow.md) is insufficient for simultaneous realization of three groups. A rational example passes that criterion on every pair, but two flows force atom weights that make the third flow impossible. This is an obstruction in the aggregate domain, not a density counterexample.

Give each of three groups total mass one and second moment \(17/25\). Prescribe

| Group pair | Forward flow | Reverse flow |
| --- | ---: | ---: |
| \(1,2\) | \(16/25\) | \(9/25\) |
| \(2,3\) | \(16/25\) | \(9/25\) |
| \(1,3\) | \(7/10\) | \(3/10\) |

These unnormalized data are homogeneous. Dividing all masses by three, and all moments and flows by nine, gives a total mass of one with the same obstruction.

## Every pair is realizable

The minimum heavy mass in each group is

\[
\alpha=\frac{1+\sqrt{2(17/25)-1}}2=\frac45.
\]

Thus the complete two-group criterion allows exactly

\[
[0,9/25]\ \cup\ [16/25,1]
\]

for each forward flow. All three prescribed pairs lie in this set. The old pair-atom constraints also have positive slack: \(48/625\) on the first two pairs and \(147/1250\) on the third. Each pair therefore has some finite real realization considered on its own.

## No common realization

The first pair has directional flows \(16/25\) and \(9/25\). Its two unique heavy atoms have weights at least \(4/5\). Their product is at least \(16/25\), so their arc cannot lie in the smaller direction. In the larger direction it exhausts the available flow. The product equals \(16/25\), forcing both heavy weights to equal \(4/5\).

The remaining mass in either group is \(1/5\), and its second moment is

\[
\frac{17}{25}-\left(\frac45\right)^2=\frac1{25}
=\left(\frac15\right)^2.
\]

Equality between a sum of squares and the squared sum forces at most one positive atom. Each of the first two groups therefore has exactly the positive weights \((4/5,1/5)\). The second boundary pair forces the third group to have the same weights.

The third pair must consequently orient four cross products

\[
\frac{16}{25},\quad\frac4{25},\quad\frac4{25},\quad\frac1{25}.
\]

Every directional flow is a subset sum of these four numbers and hence an integer multiple of \(1/25\). The required \(7/10\) is not such a multiple. This contradiction proves that the three pairs have no common realization, regardless of any internal orientations.

## Consequence and verification

A tight heavy-pair condition can force the atom distribution of both groups. Such information propagates to other pairs and is lost when their exact two-group feasibility is tested independently. In a larger type relaxation, retaining these forced distributions supplies additional consistency checks. No general characterization of all simultaneous flows is claimed.

The [exact check](two-type-flow-joint.py) confirms every pair's complete criterion and atom slack, reconstructs the forced weights, and enumerates all sixteen orientations of the final four cross pairs. The [result](two-type-flow-joint-result.json) retains the attainable subset sums and source hashes. The argument forcing the distributions is analytic; the finite enumeration checks the last incompatibility. Independent review is included in [the flow review](two-type-flow-review.md).

From the repository root:

```sh
uv run --no-project research/weighted-template-counterexample/work/two-type-flow-joint.py
```
