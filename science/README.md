# Entanglement cost at fixed global fidelity

A specification of every pair can leave the whole block undetermined.
With a fixed fraction of infidelity allowed, a source might spend its
entanglement unevenly across possible blocks. The question is how much
dependence across pairs is needed for that arrangement to work.

## Operational task

Fix a state $`\rho`$ on finite-dimensional systems $`A B`$.
A designer chooses a target $`\omega_n`$ on $`A^n B^n`$. For every position
its reduced state on the pair $`A_i B_i`$ must equal $`\rho`$. Require

```math
D(\omega_n\Vert\rho^{\otimes n}) \le n c
```

for a prescribed $`c\ge 0`$. Logs are base two. The left side is total
correlation because the exact marginals give

```math
D(\omega_n\Vert\rho^{\otimes n})=nS(\rho)-S(\omega_n).
```

Here $`S`$ is von Neumann entropy and $`D`$ is quantum relative entropy.
The target lies in the tensor power of the support of the marginal.
One can see this by testing its orthogonal complement separately at each
site.

The two laboratories start with $`m_n`$ Bell pairs. They prepare a state
$`\sigma_n`$ by local operations and classical communication (LOCC), with
no other shared entanglement. This is a fixed input supply across all
branches. The only output requirement is

```math
\liminf_{n\to\infty} F(\sigma_n,\omega_n)\ge f,\qquad
F(x,y)=\|\sqrt{x}\sqrt{y}\|_1^2,\qquad 0\lt f\le 1 .
```

The fidelity is **squared** and compares the entire block. The prepared
state may have different marginals. The rate is the upper limit of
$`m_n/n`$ in ebits per position. We minimize over designs and protocols.

Write $`E_C(\tau)`$ for ordinary entanglement cost, the rate needed to
prepare independent copies of $`\tau`$ with fidelity tending to one.

## Binary rate formula

The minimum rate is

```math
R(\rho,f,c)=
\min_{\alpha,\beta}\ E_C(\alpha)
```

over pairs of density operators satisfying

```math
\begin{aligned}
\rho &= f\alpha+(1-f)\beta,\\
\chi &= S(\rho)-fS(\alpha)-(1-f)S(\beta)\le c .
\end{aligned}
```

The number $`\chi`$ is the Holevo information between a binary label and
one pair. Compactness and fixed-dimensional continuity of cost give a
minimum. A feasible choice always exists, namely $`\alpha=\beta=\rho`$.
The same minimum holds if the upper limit of the total correlation per
position is at most $`c`$.

Three cases clarify the formula.

- For unit fidelity the accepted component is the entire marginal.
- At zero rate of correlation, $`\chi=0`$ forces all positive-weight
  components to be $`\rho`$, by positivity and the equality case of
  relative entropy. Thus even sublinear dependence preserves the full cost.
- Without a correlation cap the sole test on the density operator
  $`\alpha`$ is $`f\alpha\le\rho`$. For $`f<1`$ the unused part then
  determines $`\beta`$.

## An optimal target

Use a common binary choice for the target block,

```math
\omega_n=f\alpha^{\otimes n}+(1-f)\beta^{\otimes n}.
```

Its marginal is exact. Entropy concavity bounds its total correlation by
$`n\chi`$. The upper entropy bound for a mixture also shows that its
total correlation is at least $`n\chi-h_2(f)`$, with $`h_2`$ binary
entropy. Thus this target spends the indicated budget to leading order.

Use ordinary dilution to prepare the first product state approximately.
The operator inequality $`\omega_n\ge f\alpha^{\otimes n}`$ gives

```math
F(\sigma_n,\omega_n)\ge f F(\sigma_n,\alpha^{\otimes n}).
```

Indeed sandwich both sides by $`\sqrt{\sigma_n}`$, take the monotone
square root and then the trace, and square. Dilution at rates approaching
the cost from above gives a single sequence with vanishing product error
by increasing the block threshold at each precision.

No label needs to be delivered to the laboratories. The mixture defines
what they are asked to approximate. The [converse](converse.md) extracts
an equally good binary choice from any feasible sequence. The
[flag example](flags.md) reduces the optimization to a scalar.
