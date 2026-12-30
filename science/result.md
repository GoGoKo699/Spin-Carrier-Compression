# A spin filter and a limit on low angular momenta

We prove both [storage laws](model.md). A spin-J sector has dimension $`2J+1`$. The proof uses angular-momentum addition, in which two spin-j systems decompose into one copy of each integer spin from 0 through 2j.

## A deterministic encoding

Take $`L=\lfloor m/2\rfloor`$. Attach the invariant singlet of two auxiliary spin-j systems B and C. On the input A and B use the positive operator

```math
 H=\sum_{\ell=0}^L \left(1-\frac{\ell}{L+1}\right)\Pi_\ell,
 \qquad h=\mathrm{Tr}(H^2).
```

Here $`\Pi_\ell`$ projects onto total spin $`\ell`$. Apply H to AB, multiply the vector by $`D/\sqrt h`$ and discard C. This specifies a **linear isometry before the discard**, since $`\mathrm{Tr}_B H^2=(h/D)I_A`$ by rotation invariance and B is maximally mixed. No run is rejected. The operator H alone would instead be a filter requiring postselection.

The resulting AB support embeds equivariantly in 2L spins by using one copy of each available irrep. Pad a spare spin in the mixed state. The decoder undoes the embedding and discards B, with invariant replacement outside the image. It realizes

```math
 \mathcal T(\rho)=\frac{D}{h} \mathrm{Tr}_B[H(\rho\otimes I)H].
```

The auxiliary spins are temporary local systems. Only the compressed image crosses the memory cut.

## Bounding the infidelity

Write $`J_a`$ for the three generators acting on A. By covariance $`\mathcal T^*(J_a)=\lambda J_a`$, since vectors occur with multiplicity one in the operator representation. Expanding the square and using $`\sum_a J_a^2=j(j+1)I`$ gives

```math
 \sum_a\Vert [J_a,H]\Vert _2^2=2h j(j+1)(1-\lambda),
```

with unnormalized Hilbert–Schmidt norm. On a north-pole input the expected deficit of output magnetic number is $`j(1-\lambda)`$. This bounds infidelity above, because every wrong magnetic number costs at least one.

As a vector under joint rotations, $`J_a`$ connects only sectors differing by at most one. The neighboring coefficients of H differ by at most $`1/(L+1)`$, including the last step to zero. Every contributing input sector has spin at most $`L+1`$. Summing matrix-element squares over those sectors bounds the left side by $`j(j+1)(L+2)^2/(L+1)^2`$. Since $`h=\Theta((L+1)^2)`$ by summing the first half of the sectors, the error is $`O(n/(L+1)^2)`$.

## Retaining a small signal

The same channel also gives the required small-memory fidelity. Let $`|u\rangle=|j,j\rangle`$, $`B_u=\langle u|H|u\rangle`$ on B, and $`s=\mathrm{Tr}H`$. Directly,

```math
 F_{\mathcal T}=\frac{D}{h} \mathrm{Tr}(B_u^2),\qquad
 \mathrm{Tr}B_u=s/D.
```

In the state $`D B_u/s`$ the mean of $`j+J_{B,z}`$ is at most $`L(L+1)/(2(j+1))`$. To see this, put $`\mathbf K=\mathbf J_A+\mathbf J_B`$. The vector $`\mathrm{Tr}_B(H\mathbf K)`$ equals a constant times $`\mathbf J_A`$. Dot with $`\mathbf J_A`$ and take the trace, using $`\mathbf J_A\cdot\mathbf K=\mathbf K^2/2`$. Evaluating at u gives precisely $`\mathrm{Tr}(H\mathbf K^2)/(2s(j+1))`$ after normalization.

At least half the normalized mass thus lies in the first $`O(1+L^2/n)`$ magnetic levels of B, measured from its south pole. Cauchy–Schwarz for these diagonals and $`s,h=\Theta((L+1)^2)`$ now give

```math
 F_{\mathcal T}\ge c \frac{(L+1)^2}{n+1+L^2}
```

for an absolute positive c. This argument also works at $`L=0`$.

## A cap on every encoder

Take a normalized maximally entangled pair between the input and a conjugate reference. The joint state of reference and memory after encoding is invariant. It decomposes into a mixture of normalized spin-k identities tensored with pure multiplicity vectors. Every component has reference marginal $`I/D`$ by Schur's lemma, hence is itself a valid channel state. It suffices to bound each component for the same decoder.

For one such component $`k\ge j-m/2`$. In each memory spin-$`\ell`$ sector at most **one multiplicity direction** enters its support. Indeed coupling that sector with the reference to spin k is multiplicity free before adding memory multiplicities. A single vector in the resulting direct sum selects at most one vector per sector. Let P contain these copies. Its rank r is at most $`\sum_{\ell\le m/2}(2\ell+1)\le(m+2)^2`$, summing allowed spins in unit steps.

The encoded joint state is bounded above by $`I\otimes P/(2k+1)`$. After decoding, let $`p_t`$ be the probability of total spin t of conjugate reference and output. Positivity and $`\mathrm{Tr}_{\rm ref}\Pi_t=(2t+1)I/D`$ imply

```math
 p_t\le \frac{(2t+1)r}{D(2k+1)}
 \le C \frac{(2t+1)(m+1)^2}{n^2}.
```

The last inequality uses $`m\le n/2`$. The bound survives mixing. Ignoring the multiplicity reduction would incorrectly charge the whole exponential memory dimension.

## Turning the cap into both bounds

The decoded Choi state has one normalized identity per spin t. Evaluating the input-output fidelity at the north pole needs the squared Clebsch–Gordan coefficient for opposite extreme weights. The factorial formula has only one term at those weights and gives

```math
 \begin{aligned}
 F&=\sum_{t=0}^n p_t f_t,\\
 f_t&=\frac{n!(n+1)!}{(n-t)!(n+t+1)!}
 =\prod_{a=0}^{t-1}\frac{n-a}{n+2+a}
 \le e^{-t(t+1)/(2n+1)}.
 \end{aligned}
```

Specifically the coefficient squared is $`(2t+1) f_t/D`$, and the normalized Choi evaluation supplies $`D/(2t+1)`$. Since $`\sum_t(2t+1) f_t=D`$, the cap yields $`F=O((m+1)^2/n)`$.

To bound error, put $`x=n/(m+1)`$. For x above a sufficiently large constant, the cap allows at most half the mass at $`t\lt c x`$ for small enough c. On the complement $`1-f_t`$ is at least a constant times $`\min\{1,x^2/n\}`$. For bounded x use the exact rank bound $`r\le (m/2+1)^2`$ for even m or $`r\le (m+1)(m+3)/4`$ for odd m. Then $`p_0\le r/[(n+1)(n-m+1)]`$ stays bounded away from one and $`1-f_1=2/(n+2)`$. This supplies the same order. The proof covers arbitrary separately covariant operations, with no circuit-complexity guarantee.

[Return to the storage question](../README.md)
