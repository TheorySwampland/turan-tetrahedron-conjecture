# Internal-row factorization review

## Verdict

**PASS.** Lacia independently read the complete [entry](../ENTRY.md) and final [primary note](row-internal-factorization.md), checked `present()`, `pair_data()`, and `extend()` in the literal [model](row-link-model.py), checked `old_edge()` and `reconstruct_link()` in the independent [certificate checker](row-cone-certificate.py), and checked the complete four-label-multiset rule in [template.py](template.py). The retained [row-pair lemma](row-mass-mechanism.md) and its [review](row-mass-mechanism-review.md) supply the unconditional endpoint bound used in the all-six corollary.

This was a hand review with source reading and file hashes only. No mathematical program, import, model generation, formula generation, enumeration execution, native solver, proof checker, or historical replay was performed. The review accepts the product decomposition, canonical simultaneous maximum, domination equivalence, and exact all-six reciprocal criterion. It supplies no crossing assignment with a strict improvement and no completed crossing-family classification.

## Literal legality

The primary reproduces every branch of the frozen old-edge predicate correctly: the all-column case, the same-column comparison of the highest two positions, both color-dependent initial deletions for two columns, and the final blue-left/red-right deletion with equal columns in the bottom two positions. Sorting retains repeated positions. In particular, the final deletion is not discarded or replaced by a cover condition.

The model constructs a negative clause from the three old-pair variables of each present old triple. Its set construction deduplicates repeated pair variables. The independent checker expresses the same condition as a conjunction, where repeating a Boolean variable has the same effect. Thus an old edge `(i,i,j)` imposes `L_ii L_ij=0`; the two appearances of `L_ij` are not independent variables.

The legal-link equivalence also agrees with the receiver's full multiset criterion. Four old labels are covered by the retained valid seed. Exactly one new label produces precisely the old-triple clause. At least two new labels guarantee a missing edge containing repeated new labels, because `extend()` adds only old-old-new edges. The absence of `xxi` and `xxx` therefore introduces no additional constraint on the old-pair indicators. This argument includes repeated old labels and does not merely check four distinct labels.

## Locality and product

For three occupied rows, every indicator in an old-triple clause is a fixed crossing bit. For exactly two occupied rows, two positions belong to one row and the third lies outside it. There is exactly one internal indicator, including a loop when the first two labels coincide. Once crossings are fixed, the clause either forbids that one internal indicator or is automatically satisfied. A triple contained in one row uses only that row's six-bit mask. No three-position clause can involve internal indicators belonging to two rows.

This proves necessity and sufficiency of the primary's four local feasible sets. Their zero masks satisfy every local clause, so each factor is nonempty. A crossing assignment failing a three-row clause has no completion; one passing all such clauses has at least the completion with every internal bit zero. The cross-admissibility premise is consequently essential to the nonempty-product and maximum statements.

The forbidden-bit sets use pairs `(u,v)` with `u≤v`, explicitly retaining loops, and depend on all 54 exact crossing indicators. The six aggregate crossing counts alone do not determine them. Initial color restrictions and the final deletion can affect which bits are forbidden, but cannot change the locality argument because it partitions the actual old clauses by occupied rows.

Within one homogeneous row, the all-column triple forbids selecting all three ordinary pairs. The only remaining old triples are `(c,c,c−1)` in red rows and `(c,c,c+1)` in blue rows. They give exactly the three loop-pair conflicts displayed in the primary. The all-equal-label triple is absent, and the final mixed-color deletion cannot occur inside one homogeneous row. There is no omitted internal clause.

## Canonical maximum and domination

The unsigned encoding assigns successive powers `1,2,4,8,16,32` to `(00,01,02,11,12,22)`. Its internal-score coefficients are `1,2,2,1,2,1`, as required by the model's pair weights and the checker's diagonal reconstruction. The minimum unsigned integer among score maximizers is therefore unambiguous. It optimizes the weighted internal score, not the number of selected bits or inclusionwise maximality.

Because all four factors are independent and nonempty, the four selected score maxima form one actual legal completion. For every other completion the off-diagonal counts agree, while each diagonal count is no larger. Hence the difference of link quadratic forms is exactly the nonnegative sum

\[
\sum_r\bigl(a_r^{\max}-a_r\bigr)z_r^2.
\]

This is valid even for arbitrary real row coordinates, and in particular for all nonnegative row masses. The deficit of any other completion is the maximal completion's deficit plus a nonnegative diagonal matrix. Therefore all completions are copositive if and only if the simultaneous maximum is copositive. The converse uses actual feasibility of that maximum, which the product theorem establishes; no assumption that the selected masks contain every other feasible mask is made.

## All-six criterion

When every cross count is six, the retained unconditional endpoint inequality `a_r+b_rs≤10`, applied to the actual simultaneous maximum, gives `a_r^max≤4`. This use does not require an improvement hypothesis or a finite unit-score result. Setting `β_r=6−a_r^max` consequently gives positive integers at least two and

\[
C_{\max}=\operatorname{diag}(\beta_r)-J.
\]

For `R=Σ_r 1/β_r≤1`, weighted Cauchy–Schwarz proves this matrix positive semidefinite, hence copositive. For `R>1`, the strictly positive rational vector with coordinates `1/β_r` gives the negative value `R−R²`. At equality, the same reciprocal vector is in the kernel, so equality is correctly retained as non-improving. Combining this exact test with diagonal domination proves the primary's equivalence for every legal internal completion of the fixed crossings.

The proof does not extend the reciprocal formula to other crossing counts. It also does not establish that an admissible all-six crossing assignment violates or always satisfies the criterion. The conditional construction statement is sound: an actual assignment with `R>1` would give positive rational improving row masses, after which the retained exact extension identity and prescribed certificate reception apply.

## Finite representation and control

The hand partition of old three-multisets is exhaustive: `4·27=108` occupy three rows; `4·3·6·3=216` occupy exactly two rows; and `4·10=40` occupy one row. Their total is 364. These count all triple positions, including absent old edges. They are not a claim to have executed the predicate on those positions.

For each fixed cross-admissible assignment, four local sets of at most 64 masks replace a raw product of `64^4` internal choices. The stated 256 local examinations describe a finite evaluation procedure; no execution or timing conclusion follows from them.

The all-zero-crossing control checks by hand. Every row can attain internal score five only through two ordinary pairs and their one compatible loop. The red masks are 19, 28, and 38, giving canonical mask 19; the blue masks are 14, 21, and 50, giving canonical mask 14. All are feasible because zero crossings satisfy every mixed clause. This control correctly demonstrates why the bound four belongs to the all-six corollary rather than arbitrary fixed crossings.

The primary keeps equal cell masses within each row, retains the old edges, adds one new label, and omits repeated-new-label edges. It neither assumes an unverified crossing-family outcome nor closes the broader counterexample question. Its final scope statement correctly allows a separate geometric exclusion to make a family's conditional corollary vacuous without affecting the general product theorem; this review does not supply or audit such an exclusion.

## Pin

| Reviewed artifact | SHA-256 |
| --- | --- |
| [Final primary](row-internal-factorization.md) | `1f7cb797074706cdb2cc8692d97112cdb53f9d21cc71271813b014292b4d083c` |
| [Literal model](row-link-model.py) | `2dd57647be2d0d5909e3b57ceb612ecda25eea78606e3fd2042702eef1762a17` |
| [Independent certificate checker](row-cone-certificate.py) | `211fcd1813d8b1cee14f38c739e2076bb8642500916eef3d76060d25020a1702` |
| [Template receiver](template.py) | `49c8a5263b4f00841aaa710c3155489fd2cefbecd481e4929114d8b52b1972db` |
| [Retained row-pair lemma source](row-mass-mechanism.md) | `c986ddf74433d838cd01adde98f73197ab5ab0e48254f085ab535fcd189c1afa` |
| [Retained row-pair review](row-mass-mechanism-review.md) | `e4855845ad92210198289427a3d03f4b81136053f61c00fa078fba2c536f8eed` |
