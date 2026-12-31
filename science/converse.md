# Extracting a binary choice from a correlated target

Consider the [block task](README.md#operational-task) at a finite rate
$`R`$. A small sample of pairs sorts measurement histories according to
whether the remaining pairs could have low entanglement cost. No
independence assumption is made about either state.

## Cost facts

We use the [marginal product inequality](../references/README.md)
of Lami et al., Theorem 1 and Eq. (18). A state $`\gamma`$ on $`l`$
bipartite pairs with equal pair marginals $`\tau`$ satisfies

```math
E_C(\gamma)\ge E_C(\tau^{\otimes l})=l E_C(\tau).
```

The equality is extensivity on powers of one state by ordinary
regularization. There is no assumption of additivity on different states.

We also use three properties of ordinary cost.

- If a state is a mixture of pure states of Schmidt rank at most
  $`2^m`$, formation entropy is at most $`m`$, so regularization gives
  cost at most $`m`$. LOCC preserves that rank bound on every conditional
  state by refining its local operations into Kraus branches. A mixture
  remains admissible, including limits by compactness in finite dimension.
- Cost is convex. For a binary mixture generate independent public labels
  for a long block. Reserve dilution supplies for each component at its
  mean count plus a sublinear margin larger than its standard deviation.
  Atypical counts cost vanishing error. Permuting the prepared pairs into
  their labelled slots achieves the average cost.
- Cost is continuous in fixed pair dimension by Winter's Corollary 4.
  This is used only after reducing to one pair.

## A sample predicts a remaining marginal

Average the target and preparation over simultaneous permutations of the
pairs. This LOCC map preserves the target constraints by invariance and
relative entropy monotonicity, and can only increase fidelity. We may
therefore study permutation-invariant states. The prepared state has the
Schmidt rank ensemble bound with $`m=m_n`$.

Measure $`k=\lfloor\sqrt n\rfloor`$ pairs by an informationally complete
product measurement. Each laboratory may use any fixed finite local POVM
whose effects span its Hermitian matrices. For instance, take the coordinate
basis and the bases formed by replacing each pair of basis vectors in turn
by their real or imaginary balanced superpositions. Choose a basis at
random and include its identity in the outcome. Real and imaginary matrix
entries are recovered by differences of probabilities.

For a history $`h`$, denote the empirical outcome vector by $`x_h`$.
Apply a fixed linear reconstruction to obtain $`\widehat\tau_h`$, which
may fail positivity. Let $`\tau_h`$ be a one-pair marginal of the residual
state conditional on that history. All unmeasured pairs have the same
marginal. For either initial state, a fixed constant $`L`$ satisfies

```math
\mathbb E\|\widehat\tau_h-\tau_h\|_1^2\le L^2/k .
```

To prove this, imagine measuring every pair. Write $`x,y,z`$ for the
outcome frequencies in the sample, the remainder and the whole block.
Given the full histogram, exchangeability makes the sample
hypergeometric. For each coordinate $`j`$,

```math
x_j-y_j=\frac{n}{n-k}(x_j-z_j),\qquad
\mathbb E[(x_j-z_j)^2\mid z]=
\frac{n-k}{k(n-1)}z_j(1-z_j).
```

When $`k\le n/2`$ the sum of these mean squares for $`x-y`$ is
$`O(1/k)`$. Given the sample, the conditional expectation of $`y`$ is
the probability vector of $`\tau_h`$. Conditional Jensen followed by the
finite Euclidean-to-trace norm of the reconstruction proves the bound.

## The accepted part has low cost

Let $`C_n`$ consist of one-pair states of cost at most $`m_n/(n-k)`$.
It is a closed convex set. Under the preparation every residual state has
cost at most $`m_n`$ even after conditioning on a local measurement
history. The marginal inequality therefore places its marginal in $`C_n`$.

Accept a history if the reconstructed matrix lies within trace norm
$`\zeta=k^{-1/4}`$ of $`C_n`$. This defines a mathematical test on finitely
many histories. It requires no procedure for computing the cost.
The preparation rejection probability is at most $`L^2/(k\zeta^2)`$.
Write $`p`$ for the target acceptance probability. Fidelity monotonicity
under the binary test and the two-outcome classical formula give

```math
\sqrt{F(\sigma_n,\omega_n)}
\le \sqrt p+\frac{L}{\sqrt k\,\zeta}.
```

Consequently the lower limit of $`p`$ is at least $`f`$.

On the target let $`a,b`$ be mean remaining marginals conditional on
acceptance and rejection. For a zero-probability event choose any dummy
state. Forgetting the sample leaves each remaining marginal unchanged, so

```math
\rho=pa+(1-p)b .
```

For accepted histories average the closest points of $`C_n`$. Convexity,
the triangle inequality and the unconditional reconstruction bound give

```math
\operatorname{dist}_1(a,C_n)
\le \zeta+\frac{L}{p\sqrt k}
```

whenever $`p>0`$. The distance tends to zero since $`f>0`$.

## The target pays for the binary information

Apply the sample measurement to the target and to the reference
$`\rho^{\otimes n}`$, retaining the binary decision and all unmeasured
pairs. For the reference the remaining state is always the same product.
Relative entropy monotonicity, the classical-label decomposition of
relative entropy and subadditivity give

```math
\begin{aligned}
D(\omega_n\Vert\rho^{\otimes n})
&\ge (n-k)\big[pD(a\Vert\rho)+(1-p)D(b\Vert\rho)\big]\\
&=(n-k)\big[S(\rho)-pS(a)-(1-p)S(b)\big].
\end{aligned}
```

The omitted classical term is nonnegative. For each conditional residual
state the divergence from a product dominates the sum of its one-pair
divergences, since the sum of marginal entropies dominates joint entropy.
This charges the target alone.

Take a converging subsequence of $`p,a,b`$ using compactness. In the
limit the accepted mass is at least $`f`$, the accepted marginal has cost
at most $`R`$ by the distance bound and continuity, and the binary
information is at most $`c`$. If the limiting mass exceeds $`f`$,
independently retain a fraction $`f/p`$ of accepted outcomes. This
preserves the accepted marginal. The new binary information cannot grow
under a stochastic map on the label. If $`f=1`$ the rejected term vanishes.

The two limiting marginals after thinning are feasible in the
[rate formula](README.md#binary-rate-formula). Their accepted cost is at
most the proposed rate, proving necessity.
