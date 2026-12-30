# Earlier results and the present question

How small can a spin memory be if its encoder and decoder must each respect rotations?

### Yang2015 · Yuxiang Yang, Giulio Chiribella and Daniel Ebler

[Efficient Quantum Compression for Ensembles of Identically Prepared Mixed States](https://arxiv.org/abs/1506.03542)

The discussion of pure states counts the dimension of the encoded system. The converse for covariant encoding in Theorem 3 adds preservation of total-spin magnitude by the decoder. Here the representation on m carriers is prescribed, while spin magnitude may change.

### Bagan2001 · E. Bagan, M. Baig and R. Muñoz-Tapia

[Communicating a direction using spin states](https://arxiv.org/abs/quant-ph/0106155)

Direction communication exploits multiple spin sectors to estimate a classical axis. In the present problem the sender has only the quantum sample and the receiver must return the entire product state. Estimating the axis first can lose global fidelity even with arbitrarily many signal spins.

## Related scientific accounts

[Quantum-Gyroscope-Backaction](https://github.com/GoGoKo699/Quantum-Gyroscope-Backaction) uses the same coherent reference family to study disturbance during readout of another signal. Here no signal is read and the reference must cross a smaller physical register.

[Quantum-Compression-Fluctuations](https://github.com/GoGoKo699/Quantum-Compression-Fluctuations) prices Bell-test success with a dimension bound and forward classical communication. Its input and communication resources differ from covariant spin storage.

## Scope of the comparison

Input symmetry fixes the reference marginal. The spin decomposition then limits how much low angular momentum can survive an intermediate physical memory. The proof derives that cap and constructs a deterministic tapered filter to match its order. This is a focused comparison with the sources listed here.

John Watrous, [*The Theory of Quantum Information*, 2018, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) supplies the [educational starting point](../learning/BRIDGE.md).

[Structured bibliography](sources.json) · [Return to the proof](../science/result.md)
