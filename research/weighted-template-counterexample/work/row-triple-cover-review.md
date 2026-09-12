# Row triple cover review

**PASS.** Lacia checked the nine explicit items in [the cover proof](row-triple-cover.md) against `old_edge` in [the frozen independent checker](row-cone-certificate.py). The bound uses only original old-edge legality and requires no score or row-mass premise. An independent static reviewer also confirmed the labels and pair partition.

The rows are $U=0$, $V=2$, $W=3$, with colors red, red, blue. Natural label order puts $U<V<W$. The table below gives the sorted labels and their columns in that same order; every label agrees with $3r+i$.

| $i$ | Family | Labels | Columns | Final forbidden-case test |
| ---: | --- | --- | --- | --- |
| 0 | Singleton $W$ | $(0,6,11)$ | $(0,0,2)$ | Lower two columns differ |
| 0 | Singleton $V$ | $(0,8,9)$ | $(0,2,0)$ | Left vertex is red |
| 0 | Singleton $U$ | $(2,6,9)$ | $(2,0,0)$ | Left vertex is red |
| 1 | Singleton $W$ | $(1,7,9)$ | $(1,1,0)$ | Lower two columns differ |
| 1 | Singleton $V$ | $(1,6,10)$ | $(1,0,1)$ | Left vertex is red |
| 1 | Singleton $U$ | $(0,7,10)$ | $(0,1,1)$ | Left vertex is red |
| 2 | Singleton $W$ | $(2,8,10)$ | $(2,2,1)$ | Lower two columns differ |
| 2 | Singleton $V$ | $(2,7,11)$ | $(2,1,2)$ | Left vertex is red |
| 2 | Singleton $U$ | $(1,8,11)$ | $(1,2,2)$ | Left vertex is red |

Every item enters the two-column branch. Its repeated column is $i$, its singleton column is $i-1$, and the upper repeated-column vertex is red. The first forbidden case requires singleton column $i+1$, so it does not apply; the second requires a blue upper repeated-column vertex, so it also does not apply. The cyclic left and right columns are $i-1$ and $i$. The final forbidden case requires both a blue left vertex and equality of the two lower columns. The last table column identifies a failed requirement in each of the nine items. Thus every item reaches `return True`.

For the three families in the proof's order, the column pairs are:

| Row pair | Singleton $W$ | Singleton $V$ | Singleton $U$ |
| --- | --- | --- | --- |
| $UV$ | $(i,i)$ | $(i,i-1)$ | $(i-1,i)$ |
| $UW$ | $(i,i-1)$ | $(i,i)$ | $(i-1,i)$ |
| $VW$ | $(i,i-1)$ | $(i-1,i)$ | $(i,i)$ |

For each row pair, these have differences $0,1,-1$, respectively up to order. Each difference class contains its three distinct cyclic pairs. Hence every one of the nine pairs for that row pair occurs once, giving an exact partition of all 27 cross pairs. Each of the nine old edges allows at most two selected link pairs. Summation therefore gives

\[
b_{02}+b_{03}+b_{23}\le 9\cdot2=18.
\]

Here each $b_{rs}$ counts its cross pairs once; the doubled off-diagonal contribution to the unit score is not being used.

This was source reading and hand checking only. No mathematical program, enumeration, import, or native call was performed. Reviewed SHA-256 pins are `daed7d284cac39e902b0c3da7ef07da61bd64aa62417f6b7a83ec7bad7c743c7` for the proof and `211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702` for the frozen checker.
