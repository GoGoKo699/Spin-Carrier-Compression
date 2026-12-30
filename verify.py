"""Run with Python 3 and NumPy. A direct two-spin calculation."""
import numpy as np

for n in (2, 4, 6, 8):
    j, dim = n/2, n+1
    z = np.diag(j - np.arange(dim))
    plus = np.diag(np.sqrt(np.arange(1, dim)*np.arange(n, 0, -1)), 1)
    generators = [(plus + plus.T)/2, (plus - plus.T)/(2j), z]
    identity = np.eye(dim)
    left = [np.kron(x, identity) for x in generators]
    total = [a + np.kron(identity, b) for a, b in zip(left, generators)]
    vals, vecs = np.linalg.eigh(sum(x @ x for x in total))
    spins = np.rint((np.sqrt(1+4*vals)-1)/2)
    for L in range(n//2+1):
        H = (vecs * np.maximum(1-spins/(L+1), 0)) @ vecs.conj().T
        hs = np.trace(H @ H).real
        tensor = H.reshape(dim, dim, dim, dim)
        gram = dim/hs * np.einsum("abic,abjc->ij", tensor.conj(), tensor)
        np.testing.assert_allclose(gram, identity, atol=1e-10)
        B = tensor[0, :, 0, :]
        fidelity = dim/hs * np.linalg.norm(B)**2
        probs = dim/hs * np.sum(abs(tensor[:, :, 0, :])**2, axis=(1, 2))
        np.testing.assert_allclose(fidelity, probs[0], atol=1e-10)
        deficit = np.dot(probs, np.arange(dim))
        comm = sum(np.linalg.norm(a@H-H@a)**2 for a in left)
        assert abs(deficit-comm/(2*hs*(j+1))) < 1e-10
        assert 1-fidelity <= deficit+1e-10
        if L == 0:
            assert abs(fidelity-1/dim) < 1e-10
    f = 1.
    mass = 1.
    for t in range(1, n+1):
        f *= (n+1-t)/(n+1+t)
        mass += (2*t+1)*f
    assert abs(mass-dim) < 1e-10
print("PASS spin sectors, isometry, fidelity and angular deficit")
