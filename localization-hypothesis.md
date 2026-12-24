# Is there a signature of integer quantum Hall localization in the conductivity moments?

*A hypothesis for future work · December 2026*

In [our 2001 paper](https://doi.org/10.1103/PhysRevB.63.165326) Leonid Pryadko, Mark Dykman and I used the localization length exponent to reconstruct the conductivity. I would now like to turn the calculation around.

**Could we have recovered the exponent from the moments themselves?**

Of the sixteen recurrence coefficients we can calculate, the [last eight](#what-does-one-more-moment-tell-us) fall on two nearly parallel lines. [My hypothesis](#the-hypothesis) is that their separation persists and measures how rapidly the range of conducting states shrinks.

## Which electrons are still moving?

At the center of a broadened Landau level a critical state can conduct even if the conductivity **averaged over the level** goes to zero. Imagine plotting the conductivity against initial electron energy. As the frequency decreases the peak can keep its height and lose nearly all its area.

[Our argument in 2001](https://arxiv.org/pdf/cond-mat/0008416#page=5) was simple. The localization length grows as $\xi(E)\propto |E-E_c|^{-\nu}$. Suppose an electron diffuses until its root mean square displacement reaches that length. After time $t$, only states with $\xi$ of order $\sqrt{t}$ or larger can still diffuse. They occupy an energy window of width proportional to $t^{-1/(2\nu)}$.

With a regular density of states this scaling picture predicts

```math
\tilde{\sigma}(\omega)\propto |\omega|^\mu,
\qquad \boxed{\mu=\frac{1}{2\nu}}.
```

**How fast does that window narrow?** That is the information I would like to recover.

| 2001 · Reconstruct the conductivity | 2026 · Look for localization |
|---|---|
| Start with an estimate of the localization exponent $\nu$. | Start with the projected Hamiltonian and calculate the moments. |
| Infer the power $\mu$ at small frequencies. | Look for a persistent difference $\mu_J$ between odd and even orders of a recurrence. |
| Take out that power and reconstruct the conductivity. | Can we infer $\nu$ from $1/(2\mu_J)$? |

## What does one more moment tell us?

We consider the longitudinal conductivity of noninteracting, nondegenerate electrons in the lowest Landau level. With $x=\omega/\gamma$ in units of the disorder broadening, [our moments](note.md) are

```math
d\rho(x)=\frac{\tilde{\sigma}(\gamma x)}{2\pi}\,dx,
\qquad M_{2n}=\int x^{2n}\,d\rho(x),\qquad M_0=1.
```

At $x=0.1$ the weight $x^{30}$ is only $10^{-30}$. The interesting quantity is how much the thirtieth moment adds to what the lower moments tell us.

Orthogonalize $1,x,x^2,\ldots$ with weight $d\rho$, keeping each leading coefficient equal to one. Evenness of the conductivity gives

```math
xP_n=P_{n+1}+\Delta_n P_{n-1},
\qquad P_0=1,\quad P_1=x.
```

Each new even moment fixes one new coefficient. For example, $\Delta_1=M_2=3/8$ and $\Delta_2=M_4/M_2-M_2=281/432$. I multiplied each coefficient by four and subtracted its index,

```math
b_n=4\Delta_n,\qquad r_n=b_n-n.
```

![The four odd residuals lie near 1.34 and the four even residuals near 1.13.](figures/jacobi-offsets.svg)

These eight points come from the [exact moments](data/moments.tsv) through $M_{32}$. The even entry at 14 lies **0.214709** below its left neighbor and **0.209986** below its right neighbor. The new entry at 16 lies **0.213716** below its left neighbor. Both sequences drift a little.

### Why subtract a straight line?

Try a conductivity proportional to $|x|^\mu e^{-2x^2}$. In this example we know the answer exactly. Substituting $y=2x^2$ gives a [Laguerre weight](https://dlmf.nist.gov/18.3) for the even polynomials. Each odd polynomial has an extra factor of $x$. Its square raises the power of $y$ in the weight by one. The ratios of the squared polynomial norms give

```math
4\Delta_{2j}=2j,\qquad
4\Delta_{2j+1}=2j+1+\mu.
```

**The Gaussian wings fix the slope. The power at the origin fixes the separation.** Here the growth of the coefficients reflects large energy transfers, while the small alternating correction tells us about arbitrarily small transfers.

## The hypothesis

**First, does the separation survive?** As $j$ increases, do the two odd neighbors of an even entry both stay above it by the same limiting amount?

```math
r_{2j\pm 1}-r_{2j}\longrightarrow\mu_J,
\qquad 0<\mu_J<1.
```

**If so, what sets its size?** Could this gap measure how fast the conducting window shrinks?

```math
\boxed{\displaystyle
\lim_{j\to\infty}(b_{2j+1}-b_{2j}-1)
\ \stackrel{?}{=}\ \frac{1}{2\nu}}.
```

The value of $\nu$ must come from an independent localization measurement in the same model. The [finite moment table](note.md#what-happens-at-very-small-frequencies) leaves the DC response undetermined.

### How a small difference accumulates

Normalize the polynomials to unit norm and call them $p_n$. At zero frequency the odd polynomials vanish. The recurrence then gives a particularly simple product,

```math
p_{2N}(0)^2=\prod_{j=1}^{N}\frac{b_{2j-1}}{b_{2j}}.
```

The two proposed limits imply $b_{2j}\sim 2j$, since successive even entries differ by $2+o(1)$. Each factor in the product approaches one,

```math
\frac{b_{2j-1}}{b_{2j}}
=1-\frac{1-\mu_J}{2j}+o(1/j).
```

But the sum of $1/j$ grows like $\log N$. Taking logarithms and adding gives a power law,

```math
p_{2N}(0)^2=N^{-(1-\mu_J)/2+o(1)}.
```

Let $D(h)$ denote half the reduced conductivity averaged over a normalized Lorentzian of half-width $h$ centered at zero,

```math
D(h)=\int\frac{h}{h^2+x^2}\,d\rho(x).
```

The [argument below](#from-the-product-to-the-conductivity) gives the conditional result

```math
\lim_{h\downarrow0}\frac{\log D(h)}{\log h}=\mu_J.
```

**If the two gaps have the proposed positive limit, the mean DC response vanishes.** This implication requires no assumption about $\nu$. What remains open is whether the Hamiltonian produces those gaps.

## Where could the separation come from?

[Sinova, Meden and Girvin (2000)](https://arxiv.org/pdf/cond-mat/0002202#page=8) extracted $\nu=2.33\pm0.05$ numerically from an energy-integrated density correlation. Their self-consistent Born approximation gave ordinary diffusion. What did that approximation leave out?

Project a Gaussian white-noise potential onto the lowest Landau level and call the resulting Hamiltonian $H$. For one component $v$ of the guiding center velocity, form successive commutators using the Liouvillian

```math
\mathcal L A=\frac{[H,A]}{\hbar\gamma}.
```

In the energy basis it multiplies each matrix element by the energy difference in units of $\hbar\gamma$. Use the disorder average of the trace of $A^\dagger B$ per Landau state as the inner product. The [current correlation](https://arxiv.org/pdf/cond-mat/0008416#page=6) then gives

```math
M_{2n}
=\frac{\langle v,\mathcal L^{2n}v\rangle}{\langle v,v\rangle}
=\frac{\lVert\mathcal L^n v\rVert^2}{\lVert v\rVert^2}.
```

Orthogonalize $v,\mathcal L v,\mathcal L^2 v,\ldots$ in this inner product. On this Krylov subspace the Liouvillian becomes a tridiagonal matrix with links $a_n=\sqrt{\Delta_n}$. This is the [Lanczos construction for operator dynamics](https://arxiv.org/pdf/1812.08657#page=3).

![The current starts the Jacobi chain. Each link connects two consecutive steps in the orthogonalization.](figures/current-chain.svg)

The sites count steps in the calculation. The spectral measure at the first site of the full chain is exactly $d\rho$. A persistent gap in $4a_n^2-n$ gives an alternating correction to $a_n$ that decreases as $1/\sqrt n$.

### Two paths with the same final translation

Write $R=(X,Y)$ for the guiding center and $\ell$ for the magnetic length. Each Fourier component of the projected potential carries a magnetic translation $T_q=\exp(iq\cdot R)$,

```math
H=\int\frac{d^2q}{(2\pi)^2}\,V_q\,e^{-|q|^2\ell^2/4}T_q.
```

With [our convention](note.md#motion-along-an-equipotential) $[X,Y]=-i\ell^2$, interchanging two translations reverses the sign of the phase,

```math
T_qT_k=e^{i\phi}T_{q+k},\qquad
T_kT_q=e^{-i\phi}T_{q+k},
```

```math
\phi=\frac{\ell^2}{2}(q_xk_y-q_yk_x).
```

The final translation is the same. The phase difference is proportional to the oriented area spanned by the two wave vectors. Subtracting the amplitudes gives $2i\sin\phi$ times the final translation. Each commutator introduces another sine. Gaussian averaging pairs the disorder amplitudes but retains this dependence on the ordering. Could interference between differently ordered paths maintain the gap?

The moments incorporate the velocity matrix elements. They require no assumption about $\xi$, $\nu$ or [wave function multifractality](https://arxiv.org/abs/0804.2334). The latter concerns spatial intensities. Our moments weight transition frequencies.

## What I would test first

**Compare the full problem with the Born approximation.** Keep the disorder and frequency scale fixed. Check the leading growth of the coefficients separately in each model before comparing their odd and even parts. Restore further groups of interfering paths in a controlled expansion. At which step, if any, does a persistent gap appear?

| Independent check | What to look for |
|:--|:--|
| Numerical Lanczos calculation | Recover the first sixteen coefficients. Check whether the gap persists as the order, area and number of samples increase. |
| Direct transport | Compare the narrowing of the energy window with the gap and with an independent measurement of $\nu$. |
| Further exact moments | Test the next prediction without fitting an exponent. |

For Lanczos one must average over disorder **in the inner product at each step**. Computing the coefficients separately for each sample and then averaging generally gives a different result.

### What would we see in time?

Let $S(t)$ be the mean square guiding center displacement. Let $C_v(t)$ be the symmetrized velocity autocorrelation summed over the two directions. Stationarity gives

```math
S(t)=2\int_0^t(t-s)C_v(s)\,ds.
```

The original scaling argument predicts $S(t)\sim At^{1-\mu}$. If this asymptote can be differentiated twice, it predicts a **negative** long-time correlation,

```math
C_v(t)\sim-\frac{A\mu(1-\mu)}{2}\,t^{-1-\mu}.
```

Since $S'(t)$ then tends to zero, negative correlations must cancel positive ones in the time integral. The moments alone leave this long-time cancellation open.

## Predicting the next moment

While $M_{28}$ was being calculated, I asked what would happen if the odd and even coefficients lay on two parallel lines of slope one. On either line $b_{n+1}=b_{n-1}+2$. Then $1+b_{n-1}b_{n+1}-b_n^2$ factors as $(1+b_{n-1}-b_n)(1+b_{n-1}+b_n)$. Dividing out the second factor and alternating the sign gives a measure of the separation,

```math
\kappa_n=(-1)^n
\frac{1+b_{n-1}b_{n+1}-b_n^2}{1+b_{n-1}+b_n}.
```

For straight lines this gives the separation exactly. Under the proposed limits it would tend to $\mu_J$.

![The separation estimate rises from 0.199433 to 0.212486 through order 30 and falls to 0.211724 at order 32. The two comparison levels are 0.215 and 0.192.](figures/jacobi-curvature.svg)

Through $M_{30}$ each successive estimate in the figure was a little larger. **The next one is smaller.** With $M_{32}$ we get $\kappa_{15}=0.211724$ to six decimal places, down from $\kappa_{14}=0.212486$.

The upper dashed line uses the rounded power from my thesis, based on $\nu\simeq2.33$. The lower dashed line uses the same conversion for the network estimate $\nu=2.609\pm0.007$ of [Dresselhaus, Sbierski and Gruzberg](https://arxiv.org/abs/2112.09847). Neither line was fitted. Sixteen coefficients cannot distinguish convergence to either value from a separation that eventually vanishes.

Replacing the unknown $\kappa_n$ by $\kappa_{n-1}$ gives the nonlinear prediction

```math
\widehat b_{n+1}=
\frac{b_n^2-1+(-1)^n\kappa_{n-1}(1+b_{n-1}+b_n)}{b_{n-1}}.
```

I chose the rule with the moments through $M_{26}$ available and recorded the prediction for $M_{28}$ before its calculation finished. Each row uses the exact moments up to the preceding order. I [posted the prediction for order 32](https://github.com/fkuehnel/iqhe-criticality/blob/598862334af3a8063056b9bc9e4e574dfa386093/localization-hypothesis.md#predicting-the-next-moment) when the exact table ended at $M_{30}$.

| Moment | Predicted | Calculated | Error in new coefficient |
|:--|--:|--:|--:|
| $M_{28}$ | 17,806,092.278003 | 17,806,091.599502 | +0.01603% |
| $M_{30}$ | 143,324,849.279542 | 143,324,850.566693 | −0.00745% |
| $M_{32}$ | 1,223,580,828.624940 | 1,223,580,835.693576 | −0.00955% |

The prediction for $M_{32}$ was low by **5.78 parts per billion**. How much did we actually predict? Write $x^k=P_k+Q$, with $Q$ of lower degree. Orthogonality gives

```math
M_{2k}=\int Q^2\,d\rho+\Delta_1\Delta_2\cdots\Delta_k.
```

The first term is already known. At order 32 it leaves only $73{,}985.78$ to predict. The error of $-7.07$ relative to this amount gives the percentage in the table. From order 30 to 32 the relative error in the whole moment went down, while the relative error in the new coefficient went up.

Simply adding two to the last coefficient of the same parity misses $M_{30}$ by $4.99743$ and $M_{32}$ by $16.11630$. This simpler rule did better at each of the four orders from 20 through 26. Using the predicted $M_{28}$ instead of the exact one increases the nonlinear prediction error in $M_{30}$ to $45.34336$.

What if we had kept going from $M_{30}$ without using the calculated $M_{32}$? Iterating the rule holds $\kappa$ fixed at $\kappa_{14}$ and eventually gives $b_{696}$ between $-1.046$ and $-1.045$. A squared link cannot be negative. **The local prediction fails as an all-order law.** The question about the limiting separation survives.

## From the product to the conductivity

Here is the conditional argument. Put $\alpha=(1-\mu_J)/2$ and $w_j=p_{2j}(0)^2$. The product above gives $w_j=j^{-\alpha+o(1)}$. With $c_j=\Delta_{2j+1}w_j$ form the sums

```math
W_N=\sum_{j=0}^{N-1}w_j=N^{1-\alpha+o(1)},
\qquad R_N=\sum_{j=0}^{N-1}\frac{1}{c_j}=N^{\alpha+o(1)}.
```

Minimize the weighted squared norm of a real even polynomial $P$ subject to unit mean,

```math
\frac{h}{D(h)}
=\inf_{\int P\,d\rho=1}\int(x^2+h^2)P(x)^2\,d\rho(x).
```

Cauchy–Schwarz gives the lower bound, with equality in the closure for a function proportional to $1/(x^2+h^2)$. To justify polynomial approximation, the assumed linear growth of $\Delta_n$ bounds each step in the orthonormal recurrence through order $k$ by $O(\sqrt{k})$ with at most two terms. Hence $M_{2k}\le (Ck)^k$ for some $C$. The weighted measure has exponential moments. Any square-integrable function orthogonal to every polynomial has a weighted Fourier transform whose derivatives all vanish at zero. Analyticity and uniqueness give density, and symmetry allows even polynomials.

Write $P=\sum_j p_{2j}(0)u_j p_{2j}$ with $u_0=1$ and finite support. In $xP$ the two contributions to each odd coefficient have opposite signs by the recurrence at zero. The quantity being minimized becomes

```math
\sum_{j\ge0}c_j|u_j-u_{j+1}|^2
+h^2\sum_{j\ge0}w_j|u_j|^2.
```

Take $u_j=1-R_j/R_N$ through $N$ and zero thereafter. The first sum is $1/R_N$ and the second term is at most $h^2W_N$. Conversely, either the first $N$ entries all have magnitude at least $1/2$, or some entry differs from $u_0$ by at least $1/2$. In the latter case Cauchy–Schwarz bounds the first sum below by $1/(4R_N)$. Thus

```math
\frac14\min\left(h^2W_N,\frac1{R_N}\right)
\le\frac h{D(h)}\le h^2W_N+\frac1{R_N}.
```

Taking $N=\lceil h^{-2}\rceil$ makes both terms $h^{1-\mu_J+o(1)}$. This proves the logarithmic power law for $D(h)$ and gives $\rho([-h,h])\le 2hD(h)=o(h)$. A pointwise asymptote with a definite prefactor would require more information.

## Reproducing the observations

Run `python3 -B checks/localization.py` from the repository root. The [calculation](checks/localization.py) uses the published fractions, keeps the predictions rational until display and checks the long iteration with outward rounding to 350 decimal places. Run `make check` for all checks and `make figures` to redraw the plots.
