# 30 milestones

The first eleven steps build the rotation and channel language. The next nineteen follow one filter from its physical implementation through a converse for all admissible encoders.

Within each phase, the preceding step supplies the starting point for the next question. The second phase uses the whole first phase. Each target identifies the inference to carry forward.

## Background and preliminaries

Use [Watrous, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), the [worked bridge](BRIDGE.md) and the [model](../science/model.md).

**M01 · What does a spin direction specify?** Translate a pure qubit into a Bloch vector and identify rotations leaving its ray invariant.

**M02 · Why do n aligned spins occupy one sector?** Connect symmetry of the product with the highest-weight state at spin n/2.

**M03 · What does the score test?** Identify the rank-one projector on the entire sample and distinguish it from one-spin accuracy.

**M04 · What does a smaller carrier do under rotation?** Compare its physical tensor representation with the abstract dimension needed for the input.

**M05 · How can spin values repeat?** Separate a spin irrep from the space counting identical copies of that irrep.

**M06 · How are two spins added?** List the allowed total spins of two equal irreps and recover their product dimension.

**M07 · Why is an invariant marginal simple?** Use irreducibility to constrain a matrix commuting with every rotation.

**M08 · How does a singlet supply a mixed spin?** Trace one partner and recover a uniform spectrum.

**M09 · What does a Choi state remember?** Reconstruct output overlaps from projections on the conjugate reference and the output.

**M10 · How does covariance constrain this state?** Identify joint rotation invariance and the reference normalization.

**M11 · Which degrees of freedom may cross the cut?** Explain why the representation on the memory fixes a physical cost even with unlimited local work.

## Mechanism and result

Follow [the proof](../science/result.md) in the order below. Use [the finite checks](../verification/README.md) to test examples and [the source comparison](../references/README.md) to place the contribution.

**M12 · How is the filter chosen?** Assign decreasing amplitudes to successive total spins up to the carrier cutoff.

**M13 · Why is the filter deterministic?** Calculate its squared norm after adjoining the singlet and show independence from the input.

**M14 · Where is the compressed state stored?** Embed each retained irrep once and identify the role of padding at odd width.

**M15 · What is discarded?** Trace the two auxiliary partners at their respective stages to derive the effective channel.

**M16 · How does a vector observable transform?** Use the unique spin-one operator sector to reduce the response to a scalar.

**M17 · Why measure a commutator?** Expand its square to quantify the loss of mean angular momentum.

**M18 · Which sectors can contribute?** Apply the vector selection rule and the slope of the taper.

**M19 · How does this control fidelity?** Bound the wrong-weight probability by the mean magnetic deficit.

**M20 · What if the memory is small?** Condition one factor of the filter on an extreme magnetic state and read the fidelity from its squared norm.

**M21 · Where does the remaining mass sit?** Compute the mean distance from the opposite pole using the total-spin Casimir.

**M22 · Why does concentration help?** Apply a dimension bound to the low magnetic levels and recover a lower bound on overlap.

**M23 · How general can an encoder be?** Split its invariant Choi state into normalized irreducible components.

**M24 · Why do multiplicities fail to defeat the bound?** Track the one vector chosen per memory spin in each pure multiplicity component.

**M25 · What can a decoder change?** Propagate the operator cap through positivity and take the reference partial trace of a spin projector.

**M26 · How is an extreme direction evaluated?** Insert the opposite-weight Clebsch–Gordan coefficient and normalize the Choi measurement.

**M27 · Why do high spins have little fidelity?** Compare the factorial product to a Gaussian tail.

**M28 · What caps the total recovery?** Sum the low-spin envelope against the fidelity weights.

**M29 · Why is infidelity bounded below?** Force finite mass outside a small spin interval, handling the bounded-ratio case separately.

**M30 · Where is faithful compression possible?** Combine the bounds, monotonicity in carrier count and the large-memory check against the identity protocol.

[Return to the question](../README.md)

## Applying the final milestone to [decoding without the direction report](../science/direction-retention.md)

Use John Watrous, [*The Theory of Quantum Information*, chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (Cambridge, 2018) for unitary averaging and the symmetric subspace. Resolve the rotational sectors of a physical carrier and check which angular frequencies survive. Compare your calculation with the [finite check](../verification/check_direction_retention.py).
