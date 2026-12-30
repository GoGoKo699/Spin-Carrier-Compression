# Storing a direction as quantum matter

Take n spin halves in the same unknown pure state. They carry a direction and also the fluctuations around it. A measurement of the direction followed by preparation of a new sample loses some of those fluctuations. Can a much smaller physical spin system retain them?

Let $j=n/2$, $D=n+1$ and let $H_j$ denote the spin-j irrep. The input is $|\psi\rangle^{\otimes n}$ in $H_j$. The memory consists of m physical spin halves. Encode by a channel E and retrieve by a channel R. Both intertwine rotations on their respective density operators. In particular,

```math
E(U_j(g)\rho U_j(g)^\dagger)
=g^{\otimes m} E(\rho)(g^\dagger)^{\otimes m}.
```

The decoder has the reverse covariance. The memory is the only link. No shared reference, classical message, correlated randomness, or entangled bypass connects the operations. Invariant local ancillas are allowed. No restriction is placed on the total spin of discarded systems. In particular a decoder can increase spin. It suffices to output in $H_j$ because a projection onto this sector with invariant replacement on failure never lowers fidelity.

Let $F(n,m)$ be the maximum squared overlap with the full original product after retrieval. Covariance makes it direction independent. Constants in the following estimates are absolute.

## The two regimes

For $0\le m\le n/2$,

```math
\begin{aligned}
 F(n,m)&=\Theta\!\left(\min\{1,(m+1)^2/n\}\right),\\
 1-F(n,m)&=\Theta\!\left(\min\{1,n/(m+1)^2\}\right).
\end{aligned}
```

Consequently asymptotically faithful storage as n grows requires and suffices that $m/\sqrt n$ diverge, including when m exceeds n/2. Extra spins may be filled invariantly and ignored. With no carriers the symmetric maximally mixed state gives fidelity $1/(n+1)$. With n carriers the identity works.

At $m=\lfloor n^{2/3}\rfloor$ the error drops as $n^{-1/3}$. By contrast the symmetric subspace has only n+1 dimensions, so an unrestricted device can compress perfectly to $\lceil\log_2(n+1)\rceil$ abstract qubits. That count allows rotations to act through an encoded spin-j representation. Here the actual tensor power fixes the rotation action.

Read [the construction and converse](result.md) and [the comparison with earlier protocols](../references/README.md).
