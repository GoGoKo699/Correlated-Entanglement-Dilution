# A route through the argument

The first eleven milestones start with a Bell pair and end with a
specification of a whole source. The other nineteen follow the construction,
the sampling argument and its operational consequences. The
[reading bridge](bridge.md) explains the notation in the selected review.

## Background and preliminaries

### M01 · What can two laboratories share?

Recognize a Bell pair as a pure joint state with a random local outcome.
This is the unit of entanglement charged to each protocol.

Prerequisites — None · [Bell pairs and rates](bridge.md#the-cost-of-a-pair)

### M02 · What does a local operation allow?

Separate local quantum processing and exchanged classical records from sending
a quantum system. A public coin can coordinate a choice of states.

Prerequisites — M01 · [Bell pairs and rates](bridge.md#the-cost-of-a-pair)

### M03 · Why does Schmidt rank count a resource?

Relate the number of nonzero Schmidt coefficients to the largest dimension
a fixed supply can support in a pure branch.

Prerequisites — M01, M02 · [Cost facts](../science/converse.md#cost-facts)

### M04 · How is an ordinary preparation rate measured?

Count Bell pairs per position as the block length grows.
Explain why approximation error must disappear for ordinary cost.

Prerequisites — M02, M03 · [Bell pairs and rates](bridge.md#the-cost-of-a-pair)

### M05 · Why regularize a formation cost?

Distinguish an ensemble for one state from ensembles for long tensor powers.
This explains which quantity can be multiplied by the block length.

Prerequisites — M03, M04 · [Cost facts](../science/converse.md#cost-facts)

### M06 · What does a pair marginal say?

Compare independent flags with a single shared flag.
The statistics at one position can agree while block statistics diverge.

Prerequisites — M01 · [What changes](bridge.md#where-the-task-changes)

### M07 · How can dependence be charged?

Expand relative entropy against a product of marginals.
The resulting entropy deficit measures correlations across positions.

Prerequisites — M06 · [Task](../science/README.md#operational-task)

### M08 · What does fidelity compare?

Identify the two full block states and distinguish squared fidelity
from its square root before using any probability threshold.

Prerequisites — M04, M06 · [Task](../science/README.md#operational-task)

### M09 · How much information does a label reveal?

Read the Holevo quantity as entropy before learning a binary label
less the average entropy after learning it.

Prerequisites — M06, M07 · [Binary rate](../science/README.md#binary-rate-formula)

### M10 · Who must meet the marginal specification?

Assign exact pair constraints to the chosen target and the supply bound
to the preparation. This avoids imposing extra tasks.

Prerequisites — M04, M08 · [Task](../science/README.md#operational-task)

### M11 · Why can ordinary cost leave a question open?

Explain how fixed fidelity, a changing target and prescribed marginals
combine into an optimization beyond dilution of a fixed product.

Prerequisites — M05, M07, M09, M10 · [What changes](bridge.md#where-the-task-changes)

## Narrative and implications

### M12 · What do the two candidate states represent?

Interpret their probabilities as accepted and remaining mass.
Their weighted marginal must reproduce the prescribed pair.

Prerequisites — M09, M11 · [Binary rate](../science/README.md#binary-rate-formula)

### M13 · How can one choice correlate many positions?

Condition the whole block on a single label.
Its entropy lies between the average product entropy and that average plus one bit.

Prerequisites — M12 · [Construction](../science/README.md#an-optimal-target)

### M14 · Why prepare just one component?

Use operator order inside root fidelity and then square.
This converts weight in the target into an achievable fidelity.

Prerequisites — M08, M13 · [Construction](../science/README.md#an-optimal-target)

### M15 · Which marginal inequality is needed?

Apply the product bound to equal pair marginals and invoke extensivity.
Distinct-state additivity would be a stronger assumption.

Prerequisites — M05, M11 · [Cost facts](../science/converse.md#cost-facts)

### M16 · What survives a measurement branch?

Trace local Kraus operators through a Schmidt decomposition.
Postselection still leaves a cost bound on the remaining block.

Prerequisites — M03, M15 · [Cost facts](../science/converse.md#cost-facts)

### M17 · Why permute the positions?

A common permutation average preserves the constraints and makes
the classical outcome sequence exchangeable.

Prerequisites — M06, M08 · [Sampling](../science/converse.md#a-sample-predicts-a-remaining-marginal)

### M18 · What can a local sample reveal?

Use local measurement bases sensitive to both real and imaginary entries.
Their outcome frequencies determine a linear estimate of a pair state.

Prerequisites — M02, M17 · [Sampling](../science/converse.md#a-sample-predicts-a-remaining-marginal)

### M19 · Why sample without replacement?

Condition on the full histogram. This gives a hypergeometric law
even when all positions were originally correlated.

Prerequisites — M17, M18 · [Sampling](../science/converse.md#a-sample-predicts-a-remaining-marginal)

### M20 · Which marginal does the estimate predict?

Average the unseen frequencies conditionally on the observed sample.
Jensen turns their error into a bound for the residual marginal.

Prerequisites — M19 · [Sampling](../science/converse.md#a-sample-predicts-a-remaining-marginal)

### M21 · How is low cost recognized mathematically?

Compare the reconstructed matrix to a convex set of affordable states.
Every prepared conditional marginal belongs to that set.

Prerequisites — M15, M16, M20 · [Acceptance](../science/converse.md#the-accepted-part-has-low-cost)

### M22 · How much target mass must be accepted?

Bound the preparation rejection probability and coarse-grain to
a binary fidelity. Its square forces the required accepted mass.

Prerequisites — M08, M21 · [Acceptance](../science/converse.md#the-accepted-part-has-low-cost)

### M23 · Why average accepted histories?

Convexity preserves affordability for nearby comparison states.
A fixed positive accepted mass keeps the conditional error small.

Prerequisites — M20, M22 · [Acceptance](../science/converse.md#the-accepted-part-has-low-cost)

### M24 · Where does the correlation budget enter?

Retain the binary record and residual pairs in a divergence comparison.
The product reference leaves those pairs independent of the record.

Prerequisites — M07, M22 · [Information charge](../science/converse.md#the-target-pays-for-the-binary-information)

### M25 · Why does one conditional marginal suffice?

Use subadditivity on each residual block. This bounds label information
per unmeasured pair by the available budget.

Prerequisites — M09, M24 · [Information charge](../science/converse.md#the-target-pays-for-the-binary-information)

### M26 · How can excess accepted mass be discarded?

Take a compact limit in fixed dimension, then thin the label independently.
The accepted marginal survives and the information cannot increase.

Prerequisites — M23, M25 · [Information charge](../science/converse.md#the-target-pays-for-the-binary-information)

### M27 · When is a saving impossible?

Combine the two rate bounds. At vanishing correlation per pair,
every positive-weight component must be the original marginal.

Prerequisites — M14, M26 · [Binary rate](../science/README.md#binary-rate-formula)

### M28 · Why are readable flags useful?

Use local flag dephasing and Bell distillation to reduce both cost
and the entropy constraint to scalar quantities.

Prerequisites — M12, M27 · [Flag source](../science/flags.md#from-states-to-a-scalar)

### M29 · What does a finite block reveal?

Optimize the prepared flag distribution by Cauchy–Schwarz.
Compare independent flags with a two-point count distribution at fixed mean.

Prerequisites — M08, M28 · [Finite check](../science/flags.md#an-exact-finite-check-without-a-correlation-ceiling)

### M30 · Which specification buys the saving?

Explain the drop from 0.6 to 0.5 ebits and the required entropy budget.
Distinguish the finite uncapped check from the full asymptotic guarantee.

Prerequisites — M26, M28, M29 · [Flag source](../science/flags.md#from-states-to-a-scalar)
