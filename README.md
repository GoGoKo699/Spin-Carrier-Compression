# Compressing a direction into physical spins

**How small can a spin memory be if its encoder and decoder must each respect rotations?**

For n identical unknown pure spins, the whole block can be recovered with vanishing error exactly when the number of physical spin halves in memory grows faster than √n. A covariant spin filter preserves enough of the directional fluctuations to reach this threshold.

With m near n to the power 2/3, the optimal global infidelity is of order n to the power −1/3. With only logarithmically many physical spins even the fidelity vanishes.

The memory carries the ordinary tensor rotation of its spins. There is no classical message or reference frame shared across the two operations. A decoder may exchange angular momentum with a local environment.

## [Decoding without the direction report](science/direction-retention.md)

An optimal report to an auditor still permits a persistent fidelity advantage for a coherent decoder at sufficiently small fixed c with ⌊c√n⌋ carriers. The [joint analysis](science/direction-retention.md) connects this model with [Quantum-Measurement-Retention](https://github.com/GoGoKo699/Quantum-Measurement-Retention).

## Read and check

Start with [the physical model and theorem](science/model.md) or go directly to [the proof](science/result.md). The [source comparison](references/README.md) identifies the inherited tools. For a guided route, use [the learning bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).

Run `python3 verify.py` from this directory. The checks build the two-spin Casimir matrix and compare fidelity loss with the normalized commutator cost. See [requirements and expected output](verification/README.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
