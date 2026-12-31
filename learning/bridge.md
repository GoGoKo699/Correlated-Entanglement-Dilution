# Reading Plenio and Virmani with a variable target

The educational source is Martin B. Plenio and Shashank Virmani,
[An introduction to entanglement measures](https://arxiv.org/pdf/quant-ph/0504163v3),
version 3, 10 June 2006.

## The cost of a pair

Start on page 7 with the block definition of entanglement cost. Then read
the entries on entanglement cost and formation on pages 11–12 through
Eq. (24). Their maximally entangled state of dimension $`K`$ corresponds
to exactly $`m`$ Bell pairs when $`K=2^m`$. Their asymptotic formation
entropy is the quantity denoted by $`E_C`$ here. In this repository a
rate counts input Bell pairs divided by output positions.

A flagged example on page 11 motivates the one in
[our calculation](../science/flags.md). Reading an orthogonal label
locally can tell both parties which data pairs are useful. If 60 percent
of a long independent block are Bell positions on average, reserving a
little more than 60 percent as many Bell pairs succeeds with probability
approaching one. Conversely those positions can be distilled. No general
one-copy formation formula is needed.

## Where the task changes

Imagine ten positions and two possible target blocks. With probability
0.8 the block has five Bell flags at uniformly chosen positions. Otherwise
it has ten. The expected count is six, so every pair still has probability
0.6 of carrying a Bell flag. A preparation that always makes the first
kind of block already has squared fidelity 0.8.

The [new question](../science/README.md) holds fidelity at a prescribed
level and limits the dependence of the target across positions. The review
gives the ordinary cost entering the formula. The more recent
[marginal inequality](../references/README.md) and the
[conditional sampling argument](../science/converse.md) are additional
steps. The proof never assumes that formation entropy is additive on
arbitrary pairs of states.

Continue with [the learning map](README.md).
