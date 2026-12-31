# Correlated entanglement dilution

Alice and Bob must approximate a long source of quantum pairs. Each pair in
the target has the same prescribed state. How much entanglement can they
save if the target may correlate different positions?

**Sublinear total correlation saves no Bell pairs per position**, even at
a fixed positive global fidelity. At a linear correlation budget a binary
mixture gives the exact rate. Its cheaper component is the part of the
target that the preparation can reproduce.

For a pair that is flagged as a Bell pair with probability 0.6 and a
product state otherwise, requiring squared fidelity 0.8 gives the following
example.

| Allowed correlation in bits per pair | Minimum ebits per pair |
| --- | --- |
| 0 | 0.6 |
| About 0.170951 or more | 0.5 |

One may choose a different target at each block length. Its marginals must
be exact. Only the global fidelity constrains the state actually prepared.
The general answer uses the ordinary regularized entanglement cost.

## Reading routes

- [The rate formula](science/README.md) defines the task and constructs an optimal target.
- [The sampling converse](science/converse.md) handles arbitrary correlations.
- [Flags and finite blocks](science/flags.md) derives the numbers above.
- [Thirty learning milestones](learning/README.md) start with the difference between a pair and a block.
- [Sources and attribution](references/README.md) identify the marginal cost inequality used in the proof.

## Reproduction

Run `python3 verification/check.py` from the repository root. The
[verification guide](verification/README.md) explains the exact rational
calculation and its scope. No extra package is required.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
