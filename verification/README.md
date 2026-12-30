# Reproduce the finite checks

From the project root, with Python 3.10 or newer and NumPy installed, run

```sh
python3 verify.py
```

The checks build the two-spin Casimir matrix and compare fidelity loss with the normalized commutator cost. For n equal to 2, 4, 6 and 8 they diagonalize the total-spin operator, verify the input Gram matrix against identity and sum the extreme-weight fidelity factors. Precision for the isometry test is 10⁻¹⁰ in absolute error.

The last line begins with `PASS`. Run without the Python optimization flag so assertions remain active. The [analytic proof](../science/result.md) supplies the general claim.

[Source](../verify.py) · [Overview](../README.md)
