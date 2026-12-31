# A coherent decoder helps even after the optimal direction report

An encoder receives $`n`$ identical pure qubits on a uniform unknown ray $`u`$. It reports a direction $`v`$ to an auditor at optimal mean single-qubit fidelity $`(n+1)/(n+2)`$. Only $`m`$ physical spin halves go to the decoder. Both maps respect rotations, with no separate frame, common random seed, entanglement or message. The decoder's score is the expected overlap with the **entire** original block. Compare unrestricted decoding with measuring the carriers and preparing any output state, including entangled states.

For $`m=\lfloor c\sqrt n\rfloor`$ and all sufficiently small fixed $`c\gt0`$, the unrestricted optimum exceeds the measurement optimum by a **positive limiting lower gap**. Write $`z=c^2/4`$. More precisely, taking $`n`$ to infinity first and then $`z`$ down to zero,

```math
\liminf_n F_{\rm coh}\ge z-(3/2+o(1))z^2,
\qquad
\limsup_n F_{\rm meas}\le z-(2-o(1))z^2.
```

The exact finite comparisons at $`(n,m)=(2,1)`$ and $`(4,2)`$ are $`1/2`$ versus $`5/12`$ and $`3/7`$ versus $`53/245+8\sqrt{1821}/2205`$.

## The first measurement is forced

Write $`s(u,v)=(1-u\cdot v)/2`$ on the Bloch sphere, and $`|u^n\rangle`$ for a parallel block. Use normalized area throughout. The report score operator at fixed $`v`$, scaled by $`n+1`$, is diagonal in the Dicke basis counting spins opposite $`v`$. Its eigenvalues $`(n+1-t)/(n+2)`$ follow by integrating $`(n+1)\binom nt s^t(1-s)^{n-t+1}`$ in $`s`$. Equality forces the report effect to be supported on $`|v^n\rangle`$. Covariance and trace fix the effect density to $`(n+1)|v^n\rangle\langle v^n|`$. A rank-one input effect makes the conditional carrier state independent of the input given $`v`$. It rotates from an axial seed, and by linearity it suffices to consider a pure seed of fixed magnetic number $`q`$ (the stabilizer eigenspaces).

We may project decoder outputs to the symmetric spin $`J=n/2`$ and replace leakage by invariant noise. The conditional return test at the north pole has Dicke eigenvalues

```math
b_t=\frac{n+1}{2n+1}\frac{\binom nt}{\binom{2n}t},\qquad 0\le t\le n,
```

by integrating against the posterior $`(n+1)(1-s)^n`$. They sum to one and approach $`2^{-t-1}`$ at fixed $`t`$.

## A coherent realization

Use $`2L=2\lfloor m/2\rfloor`$ carriers, padding a spare spin with the mixed state. Put $`R=(L+1)^2`$. Encode the report as the rotation of

```math
R^{-1/2}\sum_{l=0}^L \sqrt{2l+1}\,|l,0\rangle
```

using one copy of each spin. Embed these irreducible spaces in $`J\otimes J`$ by angular momentum addition and discard the second factor. Choose each intertwiner phase so the coefficient at opposite extreme weights is positive. Unused spaces can be handled by invariant replacement.

Write $`C_{lt}`$ for the coefficient of $`|J,J-t\rangle|J,-J+t\rangle`$ in the embedded $`|l,0\rangle`$. The extreme-weight Clebsch–Gordan formula gives

```math
C_{l0}=\sqrt{\frac{2l+1}{n+1} f_l},\qquad
f_l=\prod_{a=0}^{l-1}\frac{n-a}{n+2+a}.
```

For $`d_t=(-1)^t C_{lt}/C_{l0}`$ the total-spin Casimir in the opposite-weight basis gives

```math
(n-t)(t+1)(d_t-d_{t+1})=l(l+1)\sum_{i=0}^t d_i .
```

Indeed the off-diagonal magnitudes are $`(n-t)(t+1)`$ between neighbors and the diagonal is the sum of the two adjacent magnitudes. Alternating signs and summing the eigenvalue equations gives the recurrence.

For $`t\le K=\lfloor1/(4z)\rfloor`$ and small fixed $`z`$, induction gives $`1\ge d_t\ge 1-t l(l+1)/(n-K)\gt0`$ for large $`n`$. The product formula gives $`\sqrt{f_l}\ge 1-(1/2+o_n(1))l(l+1)/n`$ uniformly by taking logarithms, since $`L=O(\sqrt n)`$. The weighted mean of $`l(l+1)`$ with weights $`(2l+1)/R`$ is $`(R-1)/2`$. Thus for each such $`t`$ the returned probability is

```math
\frac{R}{n+1}\left(\sum_l\frac{2l+1}{R}\sqrt{f_l}\,d_t\right)^2
\ge \frac{R}{n+1}\left(1-(t+1/2+o_n(1))\frac{R-1}{n}\right).
```

Weight by $`b_t`$ and keep these terms only. Since $`R/n\to z`$, the geometric tail past $`K`$ is $`o(z)`$ as $`z\downarrow0`$, and the limiting geometric mean of $`t`$ is one. This proves the stated lower estimate.

## Bounding every measurement and preparation

Now $`L=m/2`$ may be half-integral. For magnetic number $`q`$, put $`R=(L+1)^2-q^2`$ and let $`e_v`$ be the rotation taking north to $`v`$ applied to

```math
R^{-1/2}\sum_{l=|q|}^L\sqrt{2l+1}\,|l,q\rangle.
```

Only its ray matters. In each spin sector a pure seed selects one multiplicity vector, so its orbit lives in this direct sum. A rank-one measurement outcome has likelihood proportional to $`|\langle w,e_v\rangle|^2`$ for some unit $`w`$, by absorbing the seed coefficients in the measuring vector. Its normalized likelihood under uniform reports is $`R|\langle w,e_v\rangle|^2`$ by Schur orthogonality. Refining outcomes includes all measurements. Conversely any $`w`$ is possible for a covariant scheme: take seed amplitudes equal to the norms of its spin components and a rotated measurement vector with component norms $`\sqrt{2l+1}`$ in their chosen directions. Haar averaging gives completeness on the selected copies, with any zero components filled arbitrarily. Rotate the prepared state by the same outcome.

For an arbitrary symmetric prepared state $`\tau`$, define a probability law $`\nu`$ on reports. Draw $`u`$ with density $`(n+1)\langle u^n|\tau|u^n\rangle`$, then $`v`$ with density $`(n+1)(1-s(u,v))^n`$. Swapping the integrals shows the conditional score is bounded by

```math
\frac{R}{n+1}\|G\|,\qquad G=\int |e_v\rangle\langle e_v|\,d\nu(v).
```

This bound optimizes over the output state as well as the measuring vector. We use $`\|G\|^2\le\mathrm{Tr}(G^2)=\mathbb E|\langle e_v,e_{v'}\rangle|^2`$ for independent draws.

### Blurring forces spread

For any center $`a`$, the mass of a cap $`s(a,v)\le t`$ is maximized by $`\tau=|a^n\rangle\langle a^n|`$. Indeed the second draw's probability of landing in the cap decreases with $`s(a,u)`$. Reflect the sphere through the plane exchanging two candidate axes $`u_1,u_2`$ with $`a`$ on the first side. On that side each point has at least the cap indicator of its reflection and larger kernel for $`u_1`$ than for $`u_2`$. Pairing points proves the assertion about monotonicity. Azimuthal integration of the first draw gives a mixture of beta densities proportional to $`s^t(1-s)^{n-t}`$ for Dicke indices $`t`$. These increase stochastically with $`t`$ by the increasing likelihood ratios. The coherent state selects index zero.

In that centered case the two successive steps each have mean cosine $`n/(n+2)`$, so the expected $`s(a,v)`$ is $`(1-(n/(n+2))^2)/2`$. Its second moment is $`O(1/n^2)`$ by the triangle inequality for $`\sqrt{s}`$ and the beta law. Consequently for any $`\tau,a`$ and fixed $`M`$,

```math
\mathbb E\min(s(a,v),M/n)\ge (2-O(1/M)-o_n(1))/n.
```

It follows uniformly as $`B\to\infty`$ after $`n\to\infty`$ that

```math
\mathbb E\min(s(v,v'),B/n)\ge (4-o(1))/n.
```

To verify this, assume the left side is below $`4/n`$. Some center then has the same upper bound for the single-draw truncated moment. Restrict to its cap of radius $`s\le B/(4n)`$, losing mass at most $`16/B`$. On two retained draws truncation is inactive. For the normalized restricted distribution of mean vector $`b`$, the pair mean is $`(1-|b|^2)/2`$, equal to $`1+|b|`$ times the single-draw mean about $`b/|b|`$. Here $`|b|\to1`$ at fixed $`B`$. The previous single-draw inequality at that center loses at most $`16M/(Bn)`$ by restriction before normalization. Multiply by the squared retained mass and take $`M=\sqrt B`$ to obtain the claim.

### Bandwidth converts spread to a score loss

For $`|q|\le L/2`$ and any $`\epsilon\gt0`$ there exists $`\delta\gt0`$ independent of $`L,q`$ such that for all large $`L`$,

```math
1-|\langle e_v,e_{v'}\rangle|^2
\ge (1-\epsilon)R\min(s(v,v'),\delta/R).
```

Here are details controlling even distant sidelobes. For angular distance $`\theta`$, the overlap modulus is that of the north seed's expectation of $`\exp(-i\theta J_y)`$. Its second moment of $`J_y`$ is $`(R-1)/4`$ by summing $`(l(l+1)-q^2)/2`$ with weights $`(2l+1)/R`$. Odd moments vanish by axial symmetry and the fourth moment is at most $`L^4`$. Taylor expansion thus gives the inequality without truncation up to $`\theta=\alpha/L`$ for sufficiently small fixed $`\alpha`$ and large $`L`$, since $`R`$ is comparable to $`L^2`$.

For $`\alpha/L\le\theta\le\pi-\alpha/L`$, two points both at distance $`\theta`$ from north can be separated by $`\alpha/L`$. The triangle inequality for pure-state trace distance, the square root of the left side, gives at least half the local distance. Within $`\alpha/L`$ of the antipode the overlap modulus is at most its antipodal value plus $`\alpha`$ by the generator norm. That value is zero for $`q\ne0`$ and $`1/(L+1)`$ for $`q=0`$ by the alternating weighted sum. Thus outside the local interval the deficit is uniformly positive, permitting a sufficiently small $`\delta`$.

Write $`x=R/n`$. Using $`B=\delta n/R`$ in the spread estimate and taking the square root of the purity bound gives score at most $`x-(2-o(1))x^2`$ in the successive limits, since $`x\le z+o_n(1)`$. More explicitly one may use $`B=\delta/(2z)`$, let $`z`$ decrease at fixed $`\epsilon`$, then let $`\epsilon`$ decrease. The bound increases with $`x`$ in this range. For $`|q|\gt L/2`$ the trivial bound $`R/(n+1)\le 3z/4+o_n(1)`$ suffices. This proves the assertion uniformly over all seeds and decoders of measurement type.

## Two explicit small cases

For unrestricted decoding use a covariant Stinespring isometry into output spin $`J`$ and an environment. One obtains such an isometry by rotating a minimal Kraus family, which changes it by a unitary on its index by covariance. Resolving environment spin $`K`$ and multiplicity gives a mixture of embeddings into $`J\otimes K`$. In each embedding the input spin $`l`$ appears at most once. For fixed $`q`$ the score matrix indexed by allowed $`l,l'`$ has entries

```math
\sum_{t=0}^n b_t
\langle J,J-t; K,q-J+t|l,q\rangle
\overline{\langle J,J-t; K,q-J+t|l',q\rangle}.
```

The largest eigenvalue over these blocks is attainable by choosing the corresponding seed and extending the isometry on unused spaces by a separate environment.

For $`(2,1)`$ the best scores at $`K=1/2,3/2`$ are respectively $`1/2,5/12`$. For $`(4,2)`$ the best scores at $`K=1,2,3`$ are $`3/7,(24+\sqrt{401})/105,251/735`$. The middle case includes the coupled singlet and triplet at $`q=0`$, with diagonals $`1/5,9/35`$ and off-diagonal magnitude $`2\sqrt2/15`$.

For measurement and preparation, write $`\mu=\mathbb E_\nu v`$ and $`Q=\mathbb E_\nu vv^T`$. Cap dominance gives $`|\mu|\le(n/(n+2))^2`$. With one carrier the eigenvalue of $`2G`$ is at most $`1+|\mu|`$, attained with coherent preparation. For four inputs, evaluating the beta moments along any axis gives $`41/147\le a^TQa\le 19/49`$ for unit $`a`$. Indeed the first draw has axial second moment between $`1/7`$ and $`11/21`$ and the second draw multiplies its deviation from $`1/3`$ by $`2/7`$. With two carriers and $`q=0`$, in the scalar plus Cartesian vector basis,

```math
4G=\begin{pmatrix}1&\sqrt3\mu^T\\ \sqrt3\mu&3Q\end{pmatrix}.
```

The bounds on the mean and maximum second moment are attained along the same axis by coherent preparation. The largest eigenvalue divided by five gives the claimed score. For $`|q|=1`$, the circular polarization projector gives $`3G=(3/2)(I-Q\pm i[\mu]_\times)`$ where the bracket denotes cross product. Thus the score is at most $`3(1-41/147+4/9)/10`$, strictly smaller.

Related foundations include [Bagan, Baig and Muñoz-Tapia on directional spin carriers](https://arxiv.org/abs/quant-ph/0106155), [Werner on universal cloning](https://arxiv.org/abs/quant-ph/9804001) and [Yang and Chiribella on global cloning comparisons](https://arxiv.org/abs/1306.6427). Here the report fixes the first measurement but its result is unavailable to the decoder. The proof does not determine the optimal limiting curves at general fixed $`c`$.

## Reproducing the example

Run `python3 verification/check_direction_retention.py` from the repository root. The [check](../verification/check_direction_retention.py) tests finite identities used above. The proof gives the asymptotic or uniform guarantee.

This derivation combines the [first model](https://github.com/GoGoKo699/Spin-Carrier-Compression/tree/a24d0cc553679da5b71493b8e3e7de520576f699/science) and the [second model](https://github.com/GoGoKo699/Quantum-Measurement-Retention/tree/231373d9f1e265a93c9a7f48b137f2061244fe1f/science). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
