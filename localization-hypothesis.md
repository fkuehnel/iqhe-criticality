# Is there a signature of integer quantum Hall localization in the conductivity moments?

*A hypothesis for future work · December 2026*

In [our 2001 paper](https://doi.org/10.1103/PhysRevB.63.165326) we took a factor $|\omega|^{0.215}$ out of the conductivity before expanding the remainder in polynomials. We had obtained the exponent from a scaling argument. Twenty-six years after finishing my thesis I would like to ask the question the other way around. **Had we left the exponent out of the calculation, where in the moments would we have looked for it?**

At first sight the thirtieth moment seems a particularly poor place to look. At a tenth of the width of the Landau level, the factor $(\omega/\gamma)^{30}$ in the integral is already $10^{-30}$. Yet a regularity emerges when we ask what each successive moment adds to the preceding ones.

## Two nearly parallel lines

As in the [note on the calculation](note.md), put $x=\omega/\gamma$ and $f(x)=\tilde\sigma(\gamma x)$. We are considering the longitudinal conductivity of noninteracting, nondegenerate electrons in a Gaussian white-noise potential projected onto the lowest Landau level. The average extends over the entire level.

$$
d\rho(x)=\frac{f(x)}{2\pi}\,dx,\qquad
M_{2n}=\int x^{2n}\,d\rho(x),\qquad M_0=1.
$$

Orthogonalize $1,x,x^2,\ldots$ with this weight, keeping the leading coefficient of each polynomial equal to one. Since the conductivity is even, the resulting polynomials satisfy

$$
P_0=1,\qquad P_1=x,\qquad
xP_n=P_{n+1}+\Delta_n P_{n-1},\qquad
\Delta_n=\frac{\int P_n^2\,d\rho}{\int P_{n-1}^2\,d\rho}.
$$

For instance, $\Delta_1=M_2=3/8$ and $\Delta_2=M_4/M_2-M_2=281/432$. Each new even moment supplies one new coefficient of the Jacobi continued fraction. I put $b_n=4\Delta_n$ and subtracted the order $n$. The reason for the four will become apparent below.

| $n$ | $b_n-n$ for even $n$ | $b_n-n$ for odd $n$ |
|---:|---:|---:|
| 9  |          | 1.340658 |
| 10 | 1.139060 |          |
| 11 |          | 1.344045 |
| 12 | 1.132136 |          |
| 13 |          | 1.341656 |
| 14 | 1.126947 |          |
| 15 |          | 1.336932 |

The entries come from the [exact fractions](data/moments.tsv). Both columns drift. The difference between the entries at 13 and 14 is $0.214709$. Taking 15 and 14 gives $0.209986$. How much significance should one attach to the proximity of either number to $0.215$?

## A case in which we know the answer

Try a conductivity proportional to $|x|^\mu e^{-2x^2}$, with $\mu>-1$. Substituting $y=2x^2$ gives the [Laguerre weight](https://dlmf.nist.gov/18.3) with parameter $(\mu-1)/2$ for the even polynomials. Each odd polynomial has an extra factor of $x$. Squaring it supplies one more power of $y$ and raises the parameter by one. Taking the ratios of the monic norms gives exactly

$$
4\Delta_{2j}=2j,\qquad 4\Delta_{2j+1}=2j+1+\mu.
$$

In this example the Gaussian fixes the slope. **The power at the origin is the separation of the two lines.** We obtained this result without specifying any electron dynamics. The separation gives us something to measure. Its physical origin is a separate question.

## Predicting the next moment

While the calculation of $M_{28}$ was running, I tried allowing a common displacement $d$ of the two lines,

$$
b_n=n+d+\mu\,\mathbf{1}_{\{n\ \mathrm{odd}\}}.
$$

There is a simple way of eliminating $d$. On either line $b_{n+1}=b_{n-1}+2$, so $1+b_{n-1}b_{n+1}-b_n^2$ factors as $(1+b_{n-1}-b_n)(1+b_{n-1}+b_n)$. This suggests measuring

$$
\kappa_n=(-1)^n\frac{1+b_{n-1}b_{n+1}-b_n^2}{1+b_{n-1}+b_n}.
$$

For the two straight lines $\kappa_n=\mu$ for every $d$. For the conductivity moments I get

| Last available moment | $M_{20}$ | $M_{22}$ | $M_{24}$ | $M_{26}$ | $M_{28}$ | $M_{30}$ |
|:--|--:|--:|--:|--:|--:|--:|
| $n$ | 9 | 10 | 11 | 12 | 13 | 14 |
| $\kappa_n$ | 0.199433 | 0.203155 | 0.208134 | 0.210795 | 0.211913 | 0.212486 |

The last few values change slowly. Replacing the unknown $\kappa_n$ by the preceding $\kappa_{n-1}$ gives a nonlinear prediction for the next coefficient,

$$
\widehat b_{n+1}=
\frac{b_n^2-1+(-1)^n\kappa_{n-1}(1+b_{n-1}+b_n)}{b_{n-1}}.
$$

No value of $\mu$ enters the prediction. I chose the rule with the moments through $M_{26}$ available and recorded the prediction for $M_{28}$ before the result came in. The second line applies the same rule to the exact data through $M_{28}$. Errors are signed, with positive values indicating an overestimate.

| Target | Predicted | Calculated | Error in moment | Error in new coefficient |
|:--|--:|--:|--:|--:|
| $M_{28}$ | 17,806,092.278003 | 17,806,091.599502 | +38.1 parts per billion | +0.01603% |
| $M_{30}$ | 143,324,849.279542 | 143,324,850.566693 | −8.98 parts per billion | −0.00745% |

Why are the errors in the last two columns so different? Write $x^k=P_k+Q$ with $\deg Q<k$. Orthogonality gives

$$
M_{2k}=\int Q^2\,d\rho+\Delta_1\Delta_2\cdots\Delta_k.
$$

The earlier moments determine the first term. For $M_{30}$ it is already $143{,}307{,}567.415910\ldots$. That leaves $17{,}283.15078255\ldots$ to predict. The error of $1.287150\ldots$ on this part is the more informative comparison.

Simply adding two to the preceding coefficient of the same parity misses $M_{30}$ by $4.997429$. That simpler rule did better at each of the four orders from $M_{20}$ through $M_{26}$. If I use the predicted $M_{28}$ in place of the calculated one, the error in $M_{30}$ grows to $45.343364$.

For the record, the next prediction is $\widehat M_{32}\simeq 1{,}223{,}580{,}828.625$. The exact table ends at $M_{30}$.

There is a decisive objection to iterating the nonlinear rule indefinitely. It would keep $\kappa$ fixed. Starting from the exact data through $M_{30}$, this eventually gives $b_{696}$ between $-1.046$ and $-1.045$, whereas every ratio of squared norms must be positive. The interesting question is how the separation **evolves**.

## What would localization have to do with it?

In [Eqs. (21)–(27) of our paper](https://arxiv.org/pdf/cond-mat/0008416#page=5) we assumed that the localization length diverges as $\xi(E)\propto |E-E_c|^{-\nu}$ and that the mean square displacement grows diffusively until it reaches order $\xi^2$. At time $t$ the energy interval in which electrons can still diffuse then has width of order $t^{-1/(2\nu)}$. With a regular density of states and the assumed dynamical scaling, averaging over the level gives

$$
\langle |\mathbf R(t)-\mathbf R(0)|^2\rangle\ \propto\ t^{1-\mu},
\qquad f(x)\ \propto\ |x|^\mu,\qquad \mu=\frac{1}{2\nu}.
$$

Thus the energy average can vanish at zero frequency even if the conductivity at the critical energy stays finite. The value $\nu\simeq2.33$ used at the time gave $0.215$ after rounding. For comparison, [Dresselhaus, Sbierski and Gruzberg](https://arxiv.org/abs/2112.09847) obtained $\nu=2.609(7)$ from network conductance. The same conversion would give $0.192$. Fifteen coefficients give us no reliable way to choose between these numbers.

What about the fractal structure of the wave functions? [Multifractal moments](https://arxiv.org/abs/0804.2334) measure how the spatial intensities of a critical eigenstate scale with sample size. Here the power $2n$ weights the **frequency of a current transition**. Neither the moment calculation nor the prediction assumes a multifractal spectrum.

We can see where the wave functions do enter. Let $v$ be one component of the guiding center velocity and set $\mathcal L A=[H,A]/(\hbar\gamma)$ for the projected Hamiltonian $H$. With $\|A\|^2$ the disorder average of the trace of $A^\dagger A$ per Landau state, the [current correlation](https://arxiv.org/pdf/cond-mat/0008416#page=6) gives

$$
M_{2n}=\frac{\|\mathcal L^n v\|^2}{\|v\|^2}.
$$

In the energy basis each commutator multiplies the velocity matrix element by the energy difference in units of $\hbar\gamma$. Orthogonalizing $v,\mathcal L v,\mathcal L^2v,\ldots$ therefore gives the same $\Delta_n$ as the polynomials. This gives us a way of asking the question directly of the Hamiltonian.

## The hypothesis

For the projected white-noise Hamiltonian, do the following limits hold for some $0<\mu_J<1$?

$$
\frac{b_{2j}}{2j}\longrightarrow 1,\qquad
b_{2j}-b_{2j-1}\longrightarrow 1-\mu_J,\qquad
b_{2j+1}-b_{2j}\longrightarrow 1+\mu_J.
$$

These limits allow the two columns to drift together and imply $\kappa_n\to\mu_J$. The first two alone would give a power law, in the logarithmic sense, for the conductivity averaged over a Lorentzian of width $h$,

$$
D(h)=\int\frac{h}{h^2+x^2}\,d\rho(x),\qquad
\lim_{h\downarrow0}\frac{\log D(h)}{\log h}=\mu_J.
$$

In particular the mean DC response would vanish. The further physical hypothesis is that **$\mu_J=1/(2\nu)$**, with $\nu$ determined independently from localization in the same model. A pointwise asymptote with a definite prefactor would require more information.

The [finite moment argument](note.md#would-a-calculation-of-still-higher-order-settle-the-question) explains why every entry in our tables can be reproduced by conductivities with different limits at zero. The missing step is to control the difference of successive coefficients at arbitrarily large orders.

What I would like to understand is how interference between the different paths by which an electron returns to its starting point enters the successive commutators of the current with the Hamiltonian. **Does that interference maintain the separation between odd and even orders, and can one calculate it without assuming the localization law in advance?**

<details>
<summary>Why the first two limits would imply the logarithmic power law</summary>

Let $p_n$ be the orthonormal polynomials with positive leading coefficients. At zero the odd polynomials vanish. Evaluating the recurrence there gives

$$
w_j=p_{2j}(0)^2=\prod_{i=1}^j\frac{b_{2i-1}}{b_{2i}},\qquad w_0=1.
$$

This is where a small difference can accumulate. The logarithm of the $i$th factor is $-(1-\mu_J)/(2i)+o(1/i)$. Put $\alpha=(1-\mu_J)/2$. Then $w_j=j^{-\alpha+o(1)}$. Define

$$
c_j=\Delta_{2j+1}w_j,\qquad
W_N=\sum_{j=0}^{N-1}w_j=N^{1-\alpha+o(1)},\qquad
R_N=\sum_{j=0}^{N-1}\frac{1}{c_j}=N^{\alpha+o(1)}.
$$

To see how these sums enter the conductivity, minimize $\int (x^2+h^2)P^2\,d\rho$ over even polynomials with $\int P\,d\rho=1$. The infimum is $h/D(h)$ by Cauchy–Schwarz, with the minimizing function proportional to $1/(x^2+h^2)$ in the closure. Polynomial approximation here follows from $\Delta_n=O(n)$. Indeed, expanding $x^k$ by the recurrence gives $M_{2k}\le (C k)^k$ for some $C$, since each of $k$ steps has at most two terms with coefficients $O(\sqrt{k})$ in the orthonormal basis. Thus the weighted measure has exponential moments. A function orthogonal to all polynomials in its $L^2$ space has a weighted Fourier transform with all derivatives zero at the origin, hence vanishes by analyticity and uniqueness.

Write $P=\sum_j p_{2j}(0)u_j p_{2j}$ with $u_0=1$ and only finitely many nonzero terms. In $xP$ the two contributions to each odd coefficient have opposite signs. Squaring gives

$$
\frac{h}{D(h)}=\inf_{u_0=1}
\left(\sum_{j\ge0}c_j|u_j-u_{j+1}|^2+
h^2\sum_{j\ge0}w_j|u_j|^2\right).
$$

Take $u_j=1-R_j/R_N$ through $N$ and zero afterwards. This gives an upper bound $1/R_N+h^2 W_N$. For a lower bound, either $|u_j|\ge 1/2$ throughout $j<N$, or the sequence has moved at least $1/2$ from its starting value. In the second case Cauchy–Schwarz bounds the first sum below by $1/(4R_N)$. Therefore

$$
\frac14\min\left(h^2 W_N,\frac1{R_N}\right)
\le \frac h{D(h)} \le h^2 W_N+\frac1{R_N}.
$$

Choosing $N=\lceil h^{-2}\rceil$ makes both terms $h^{1-\mu_J+o(1)}$. This proves the conditional statement. It also gives $\rho([-h,h])\le 2hD(h)=o(h)$.

</details>

<details>
<summary>Reproduce the tables and test the iteration with Python</summary>

Run this block from the repository root with Python 3.10 or later. It reads the [moment table](data/moments.tsv) using [the existing reader](checks/moments.py). The predictions use rational arithmetic until display. The last loop encloses the iteration by rounding outwards to multiples of $10^{-350}$.

~~~python
from fractions import Fraction as F
from checks.moments import table

def parts(b):
    # b[0] is a placeholder. With b[1] ... b[k-1] known, expand x^k.
    row, norms = [F(1)], [F(1)]
    for i in range(len(b)):
        nxt = [F(0)] + row
        for j in range(1, len(row)):
            nxt[j-1] += b[j] * row[j] / 4
        row = nxt
        if i:
            norms.append(norms[-1] * b[i] / 4)
    # Omit the leading monic term. M_2k = lower + scale * b[k].
    return sum(h*v*v for h, v in zip(norms, row[:-1])), norms[-1]/4

def curvature(b, n):
    a, x, y = b[n-1:n+2]
    return (-1)**n * (1+a*y-x*x) / (1+a+x)

def predict(b):
    n = len(b)-1
    a, x = b[-2:]
    return (x*x-1 + (-1)**n * curvature(b, n-1) * (1+a+x)) / a

b = [F(0)]
for k, value in enumerate(table()[1:16], 1):
    lower, scale = parts(b)
    actual = (value-lower)/scale
    assert actual > 0
    if k >= 10:
        pred = predict(b)
        error = scale*(pred-actual)
        print(2*k, "prediction", float(value+error), "actual", float(value),
              "new contribution", float(value-lower), "ppb", float(10**9*error/value),
              "coefficient error (%)", float(100*(pred/actual-1)),
              "same-parity error", float(scale*(b[-2]+2-actual)))
    b.append(actual)
    if k >= 9:
        print("offset", k, float(actual-k))
    if k >= 10:
        print("kappa", k-1, float(curvature(b, k-1)))

trial = b[:14]  # Last input is M26.
trial.append(predict(trial))
lower, scale = parts(trial)
print("M30 from M26", float(lower+scale*predict(trial)))
lower, scale = parts(b)
print("M32 forecast", float(lower+scale*predict(b)))

# Reusing each prediction keeps kappa equal to its last measured value.
unit = 10**350
def enclose(v):
    return v*unit//1, -((-v)*unit//1)

kl, ku = enclose(curvature(b, 14))
a, x = map(enclose, b[14:16])
for n in range(15, 696):
    al, au = a
    xl, xu = x
    assert 0 < al <= au and 0 < xl <= xu and 0 < kl <= ku
    pl, pu = kl*(unit+al+xl), ku*(unit+au+xu)
    dl, du = (pl, pu) if n%2 == 0 else (-pu, -pl)
    lo, hi = xl*xl-unit*unit+dl, xu*xu-unit*unit+du
    a, x = x, (lo//(au if lo >= 0 else al), -((-hi)//(al if hi >= 0 else au)))
assert -1046*unit < 1000*x[0] <= 1000*x[1] < -1045*unit
print("The extrapolated b_696 is negative.")
~~~

</details>
