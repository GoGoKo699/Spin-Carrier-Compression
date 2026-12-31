"""Finite checks with exact SymPy angular-momentum coefficients."""
import sympy as sp
from sympy.physics.wigner import clebsch_gordan


def scores(n, m):
    J, L = sp.S(n)/2, sp.S(m)/2
    b = [sp.S(n+1)*sp.binomial(n, t)/(2*n+1)/sp.binomial(2*n, t) for t in range(n+1)]
    assert sum(b) == 1
    for offset in range(m+1):
        K = J-L+offset
        values = []
        for i in range(m+1):
            q = i-L
            spins = [L-j for j in range(m//2+1) if L-j >= max(abs(q), abs(J-K))]
            matrix = sp.zeros(len(spins))
            for t in range(n+1):
                v = sp.Matrix([clebsch_gordan(J, K, l, J-t, q-J+t, q) for l in spins])
                matrix += b[t]*v*v.T
            values.extend(matrix.eigenvals())
        yield max(values, key=float)


def check():
    assert list(scores(2, 1)) == [sp.S(1)/2, sp.S(5)/12]
    assert list(scores(4, 2)) == [sp.S(3)/7, (24+sp.sqrt(401))/105, sp.S(251)/735]
    assert (1+(sp.S(2)/4)**2)/3 == sp.S(5)/12
    mean = sp.S(4)/9
    moment = sp.S(19)/49
    off = sp.sqrt(3)*mean
    matrix = sp.Matrix([[1, off], [off, 3*moment]])/5
    optimum = max(matrix.eigenvals(), key=float)
    assert optimum == sp.S(53)/245 + 8*sp.sqrt(1821)/2205
    assert 3*(1-sp.S(41)/147+mean)/10 < optimum < sp.S(3)/7
    print("Exact coherent and measurement benchmarks checked for (2,1) and (4,2).")


if __name__ == "__main__":
    check()
