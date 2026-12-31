# A source with readable flags

Give each laboratory a flag bit and one data qubit per position. With
probability $`r`$ both flags equal one and the data are a Bell pair. With
probability $`1-r`$ both flags equal zero and the data are a fixed product
pair. Call the resulting mixture $`\rho_r`$.

## From states to a scalar

Every positive-weight component of $`\rho_r`$ lies in the span of the
two flagged vectors. Dephasing the flags locally preserves $`\rho_r`$.
It cannot increase either the cost or the binary Holevo information, the
latter by data processing on the quantum system. We may optimize over
diagonal mixtures.

The ordinary cost of $`\rho_q`$ equals $`q`$. Generate typical flags and
allocate that many Bell pairs per position asymptotically. Conversely,
read the flags and keep the Bell positions. This distills any rate below
$`q`$ without disturbing the surviving pairs. Distillation cannot exceed
the supply because a Schmidt rank bound of $`2^m`$ permits squared overlap
at most $`2^{m-j}`$ with $`j>m`$ perfect Bell pairs.

By the [rate formula](README.md#binary-rate-formula) the answer is the
least $`q`$ for which some $`0\le u\le 1`$ satisfies

```math
r=fq+(1-f)u,\qquad h_2(r)-f h_2(q)-(1-f)h_2(u)\le c .
```

Here $`h_2`$ is binary entropy. For $`r=3/5`$ and $`f=4/5`$ the least
possible value is $`q=1/2`$, reached with $`u=1`$. It costs
$`h_2(3/5)-4/5`$ bits of total correlation per position to leading order.
At zero budget the rate is $`3/5`$. For intermediate budgets the
boundary runs continuously between those two values because
$`h_2'`$ decreases and $`q\le r\le u`$.

When $`r\le 1-f`$ the unrestricted answer is zero. A pure pair
marginal instead permits just the product over positions, so it admits
no such saving.

## An exact finite check without a correlation ceiling

Consider diagonal flagged targets with uniformly located Bell flags given
their number $`j`$. Let $`w_j`$ be the law of this number, with mean
$`nr`$. For a fixed supply of $`m`$ Bell pairs the best squared fidelity is

```math
\sum_{j=0}^n w_j\min(1,2^{m-j}).
```

To see this, one may measure both sets of flags first and communicate the
outcomes. This leaves the target invariant and can only improve fidelity.
For a fixed pattern with $`j`$ Bell positions, the best squared overlap
is the sum of the largest $`2^m`$ Schmidt weights, attained by retaining
the first Schmidt terms. It can be prepared from the given supply by
using $`\min(j,m)`$ Bell pairs and local basis choices.

If a target pattern has weight $`w`$, prepared weight $`v`$ and
conditional squared overlap $`a`$, it contributes $`\sqrt{wva}`$ to
root fidelity. Cauchy–Schwarz gives the displayed optimum by choosing
prepared weights proportional to $`wa`$. Rejected flag patterns of zero
target mass need no prepared weight.

The formula is linear in $`w_j`$ with two linear constraints, mass and
mean. Every vertex has at most two nonzero entries, since three positive
entries admit a nonzero perturbation preserving both constraints in
either direction. This gives a short [exact enumeration](../verification/README.md).

At ten positions and five Bell pairs the weights 0.8 on five flags and
0.2 on ten flags achieve squared fidelity 0.80625. Independent flags give
about 0.56388. This finite construction does not impose the entropy cap.
The [asymptotic construction](README.md#an-optimal-target) uses a mixture
of products to meet that cap at every length.
