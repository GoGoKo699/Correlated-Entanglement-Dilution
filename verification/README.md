# Verifying the flag example and sampling identity

Use Python 3.10 or newer with its standard library. From the repository root
run the following command with assertions enabled.

```sh
python3 verification/check.py
```

The columns show block length, best squared fidelity for an unrestricted
flag-count distribution, and squared fidelity for independent flags.
Expected values rounded for display are

| Positions | Optimized | Independent |
| --- | --- | --- |
| 10 | 0.806250 | 0.563881 |
| 20 | 0.800195 | 0.400958 |
| 40 | 0.800000 | 0.224491 |
| 80 | 0.800000 | 0.080475 |

The [finite formula](../science/flags.md#an-exact-finite-check-without-a-correlation-ceiling)
is evaluated with rational arithmetic at every vertex. The separate
entropy calculation uses base-two logarithms and a tolerance of 1e-12.

A second check conditions on each binary histogram for lengths 2 through
20 and samples at most half the block. It sums the hypergeometric law
directly and compares the squared sample-to-remainder error to the exact
variance used in the [sampling proof](../science/converse.md#a-sample-predicts-a-remaining-marginal).
The final line confirms that those comparisons passed.

These finite tests cover neither general entanglement cost evaluation nor
the full asymptotic theorem.
