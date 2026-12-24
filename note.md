# Low-frequency magnetoconductivity in two dimensions

**Frank Kuehnel** · December 2026

In Fig. 4.3 of my thesis I plotted the conductivity twice. The lower graph was simply an enlargement of the central portion of the upper one. I have repeated the calculation here, twenty-six years later, with seven more terms in the expansion.

At the time, Leonid Pryadko, Mark Dykman and I had calculated the frequency moments of the conductivity of a two-dimensional electron gas in the lowest Landau level up to and including $M_{14}$. Since the conductivity falls off essentially as a Gaussian at large frequencies, it was quite natural to expand it in Hermite polynomials.

Put $x=\omega/\gamma$, where $\gamma$ is the disorder broadening in frequency units, and denote the reduced longitudinal conductivity by $f(x)=\tilde{\sigma}(\gamma x)$. In the normalization of [Eq. (32) of our paper](https://arxiv.org/pdf/cond-mat/0008416#page=7),

$$
M_{2j}=\frac{1}{2\pi}\int_{-\infty}^{\infty} x^{2j}f(x)\,dx,\qquad
M_0=1,\quad M_2=\frac{3}{8},\quad M_4=\frac{443}{1152}.
$$

![Successive approximations to the reduced conductivity. Only positive frequencies are shown. The last curve includes the seven additional moments calculated in 2026.](figures/hermite.svg)

Here the curves are successive partial sums of the expansion in $H_{2j}(\sqrt{2}x)\exp(-2x^2)$, where $H_n$ are the Hermite polynomials in the physicists’ convention. The coefficient of order $2j$ requires the moments only through $M_{2j}$.

If one were primarily interested in the absorption in the wings of the band, one might well have stopped in 2000. The situation is quite different for small frequencies. At $\omega=0$ the expansion through $M_{14}$ gives 3.333 and the expansion through $M_{28}$ gives 3.165. How seriously should one take either number?

In [our 2001 paper](https://doi.org/10.1103/PhysRevB.63.165326) we made use of an additional result. From scaling arguments we expected the conductivity to go to zero as a small power of the frequency. We therefore took this power out of the function to be expanded. For positive frequencies the resulting curve had a single maximum, at about $0.26\gamma$.

I would like to put the question somewhat differently. Had we known nothing about the small-frequency asymptote, could we have inferred from the moments that the conductivity increases with frequency over some interval?

Up to and including $M_{26}$ the answer is no. With $M_{28}$ it is yes.

# The relation to the integer quantum Hall effect

Consider first an electron in a strong perpendicular magnetic field and a potential which varies slowly on the scale of the magnetic length $\ell$. The center of the cyclotron orbit drifts along an equipotential. Near a saddle point two otherwise widely separated portions of the orbit may come within a distance of order $\ell$ of one another. The electron can tunnel from one to the other.

![The arrows on the left indicate the direction of drift. On the right two partial waves arrive at the same point after traversing different paths.](figures/saddle.svg)

[Fertig and Halperin](https://doi.org/10.1103/PhysRevB.36.7969) calculated the transmission through a saddle in 1987. The following year [Chalker and Coddington](https://doi.org/10.1088/0022-3719/21/14/008) connected such scattering centers by directed paths. An important feature of their network is that one keeps the phase accumulated between successive scattering events. If the amplitudes in the figure are $a$ and $b$, the probability contains the interference term $2\operatorname{Re}(a^*b)$.

The network is still very much in use. Even the interpretation of the size dependence of the localization length has led to quite different conclusions. Compare the conventional scaling analysis of [Slevin and Ohtsuki (2009)](https://doi.org/10.1103/PhysRevB.80.041304) with the marginal scaling considered by [Dresselhaus, Sbierski and Gruzberg (2021)](https://doi.org/10.1016/j.aop.2021.168676). In 2026 [Li and Saberi](https://doi.org/10.1103/wzs6-3s61) used an open network to study the maximum wave function amplitude.

It is worth distinguishing two uses of the word moment here. [Evers, Mildenberger and Mirlin](https://doi.org/10.1103/PhysRevLett.101.116803) found deviations from a parabolic dependence of the multifractal exponents on the order of the moment. In a [2026 preprint, Mu, Saberi and Zirnbauer](https://arxiv.org/abs/2606.21679) reconsider how the local intensity enters the conformal field theory and report agreement with a level-four current algebra. These moments describe spatial fluctuations of a critical wave function. A theory of the critical point alone need give no value for $M_{28}$. An exact theory of the conductivity for the same microscopic Hamiltonian must reproduce it.

## Which electrons contribute to the conductivity?

For the moment calculation we chose a particularly simple model of disorder. Before projection onto the lowest Landau level the Gaussian potential is delta correlated, $\langle V(\mathbf r)V(\mathbf r')\rangle=v^2\delta^{(2)}(\mathbf r-\mathbf r')$. The width of the level in our notation is $\hbar\gamma=\sqrt{2/\pi}\,v/\ell$. The smooth potential above served to illustrate the mechanism of tunneling.

We consider noninteracting, nondegenerate electrons with $\hbar\gamma\ll k_BT\ll\hbar\omega_c$, where $\omega_c$ is the cyclotron frequency. Initially all states within the level are practically equally populated. For very small frequencies, however, the overlap of the wave functions becomes important. States in a progressively narrower energy interval about the critical energy can then account for the absorption. The conductivity averaged over the level may thus go to zero even if the conductivity at the critical energy remains finite.

In comparing with experiment there is a further difficulty. The very low frequencies at which one would like to test the single-electron result are also those at which one has to ask whether the interaction between electrons can still be disregarded. I would attach more significance to the moments as a test of the theory than to the experimental determination of the position of this one maximum.

# Can one do the calculation classically?

Suppose we go to the trouble of tracing the equipotentials in a very large sample. In addition to finding out which points are connected, let us keep track of the time it takes the electron to get from one point to another. Could we obtain the conductivity in this way by making the mesh sufficiently fine?

There is a simple test which requires no tracing of trajectories. Form the ratio $R=M_0M_4/M_2^2$. We can change the units of time and multiply the conductivity by an arbitrary constant without changing $R$. From the first three moments we find

$$
R_{\mathrm{quantum}}=\frac{443}{162}=2.73456790\ldots
$$

## Motion along an equipotential

Let $\dot{\mathbf r}=(-U_y,U_x)$, as in the [classical drift problem considered by Gurarie and Zee](https://doi.org/10.1142/S0217979201004794). Here $x,y$ are spatial coordinates. We allow an arbitrary smooth stationary Gaussian potential $U$ whose statistics are invariant under a rotation by $\pi/2$. We require a finite sixth spectral moment and a nonzero mean square gradient.

Take one component of the velocity, $u=U_x$. Differentiation along the orbit amounts to applying $D=-U_y\partial_x+U_x\partial_y$. The motion preserves area. With uniformly distributed initial positions and stationary, mean-square differentiable velocities through second order, the first three moments of the velocity spectrum are therefore

$$
N_0=\langle u^2\rangle,\qquad N_2=\langle (Du)^2\rangle,\qquad
N_4=\langle (D^2u)^2\rangle .
$$

Denote the spatial spectral measure of $U$ by $\Lambda$. Put $s_j=\int |k|^j\,d\Lambda$, $S_{ij}=\int k_x^i k_y^j\,d\Lambda$, $A=S_{04}$, $B=S_{22}$ and $d=S_{13}$. Differentiating the potential and averaging the products in pairs gives

$$
\frac{N_0 N_4}{N_2^2}-\frac{11}{4}
=3\left(\frac{s_2s_6}{s_4^2}-1\right)
+\frac{5(A-3B)^2+80d^2}{4(A+B)^2}.
$$

The first term is nonnegative by the Schwarz inequality. Both terms vanish for an isotropic distribution of wave vectors of a single length.

![The smallest possible discrepancy in the ratio is 5/324. For classical drift in the potential smoothed by the lowest Landau level form factor the ratio is 17/4.](figures/gap.svg)

Why should there be a discrepancy even in the continuum? The guiding center coordinates satisfy $[X,Y]=-i\ell^2$. For two Fourier components of the projected potential the commutator consequently contains the factor

$$
2\sin\!\left[\frac{\ell^2}{2}(k_xq_y-k_yq_x)\right].
$$

In the classical equations of motion one keeps the term linear in the argument of the sine. Reducing the size of a mesh will hardly make this a better approximation if both wave numbers are of order $1/\ell$. The inequality excludes agreement in the three moments for this class of drift models, however large the sample and however fine the mesh. It leaves open how much of the large-scale geometry one can learn from classical percolation.

# Calculating the higher moments

The even moments are particularly convenient since they require the current correlation function at one instant only. In terms of the dimensionless time $s=\gamma t$ we have

$$
C(s)=\frac{1}{2\pi}\int_{-\infty}^{\infty} f(x)\cos(sx)\,dx,
\qquad M_{2j}=(-1)^j C^{(2j)}(0).
$$

Each differentiation introduces a commutator with the projected potential. The two currents themselves are linear in the potential. Consequently, to calculate $M_{2j}$ we have to average a product of $2j+2$ random variables. For $M_{28}$ there are $29!!=6{,}190{,}283{,}353{,}629{,}375$ ways of pairing them.

## The second moment

Expanding a commutator places a potential to the left or to the right of a current. After summation over pairings, terms with $p$ insertions on one side have the common weight $w_p=(-1)^p\binom{2j}{p}$. For $M_2$ these weights are $1,-2,1$.

![The three pairings after expanding the commutators. The numbers give the determinant and the contribution before division by eight.](figures/chords.svg)

The first two integrals give 2 each. In the third, the crossing changes the determinant from 1 to 2. Thus $M_2=(2+2-4/2^2)/8=3/8$. A diagram which vanishes before the commutators are expanded can give rise to several nonvanishing terms in this arrangement of the calculation.

## Keeping the answer rational

Number the positions from 0 to $2j+1$. For chords $r=(a,b)$ and $s=(c,e)$ with their ends in increasing order, let $S_{rs}$ be 1 for $a<c<b<e$, $-1$ for $c<a<e<b$, and zero otherwise. Write $d=\det(I+S)$ and $J=\operatorname{adj}(I+S)$. If chord $t$ ends at the last position, set $w_{2j+1}=0$ and $h_r=w_a-w_b$. The Gaussian integrals give the numerator $h^T(J+J^T)e_t$, where $e_t$ is the corresponding unit vector. Summing these integers separately for each $d$ gives $C_j(d)$ and

$$
M_{2j}=\frac{1}{2^{2j+1}}\sum_d\frac{C_j(d)}{d^2}.
$$

Removing the current chord allows us to use the same matrix for many insertions. Rotations, reflections and a separate summation over adjacent pairs reduce the work further. The counts include the correction terms. Each update counts a weighted placement before combining equal determinants.

| Calculation | $M_{28}$ | $M_{30}$ | $M_{32}$ |
|:--|--:|--:|--:|
| Naive diagrams | $6.19\times10^{15}$ | $1.919\times10^{17}$ | $6.33\times10^{18}$ |
| Matrix evaluations | $1.485\times10^{12}$ | $3.999\times10^{13}$ | $1.158\times10^{15}$ |
| Weighted updates | $6.07\times10^{14}$ | $1.875\times10^{16}$ | $6.165\times10^{17}$ |
| Determinant sums | 8,846 | 17,495 | 34,646 |
| Moment (rounded) | 17,806,091.600 | 143,324,850.567 | 1,223,580,835.694 |

In lowest terms the numerator of $M_{32}$ has 29,761 digits and the denominator has 29,752. The following bounds use only the moments through $M_{28}$.

# Does the conductivity have to increase?

One might suspect from the two maxima in Fig. 4.3 of the thesis that the answer follows from the first few moments. In fact, it is possible to reproduce every moment up to $M_{26}$ with a conductivity which decreases in steps as $|\omega|$ increases.

To see this, write $f/(2\pi)$ as a sum of rectangular bands. Consider a band of unit area extending from $-r$ to $r$. Its moment of order $2j$ is $r^{2j}/(2j+1)$. Superposing such bands with positive weights gives a function of the required shape. We need only find a distribution of the squared half-widths with moments

$$
s_j=(2j+1)M_{2j},\qquad j=0,\ldots,13 .
$$

Both matrices $(s_{i+j})$ and $(s_{i+j+1})$, $0\le i,j\le6$, are positive definite. The seven-point Gaussian quadrature formula therefore supplies seven positive squared half-widths and positive weights. It integrates polynomials through degree 13 exactly.

## How far can the conductivity keep decreasing?

Let us now include $M_{28}$. Allow any even nonnegative density with the specified moments. Denote by $R_*$ the supremum of the numbers $R$ for which such a density can be nonincreasing on $0<x<R$, apart from sets of measure zero. We impose no condition on its shape beyond $R$. I find

$$
1.01650497373369979528\le R_*\le 1.01650497373369979529 .
$$

The accuracy here refers to a question about a family of functions. This calculation gives neither the position of the maximum nor the number of maxima.

For the lower bound one can use four centered rectangular bands and eleven symmetric pairs of narrow bands outside the interval. All fifteen weights obtained by solving the moment equations are positive.

For the upper bound form a polynomial $Q(t)=\sum_{j=0}^{14}c_jt^j$ and let $G(x)=\int_0^x Q(u^2)\,du$. Choose $G$ to rise from zero and return to zero twice, the second time at the proposed upper bound. Beyond this point $G'\ge0$. On each excursion the positive and negative areas under $G'$ are equal, the positive area coming first. A decreasing conductivity must give at least as much weight to the positive area. Instead, the moments give

$$
\frac{1}{\pi}\int_0^\infty G'(x)f(x)\,dx=\sum_{j=0}^{14}c_j M_{2j}<0 .
$$

How large an increase is required? For this purpose I used a second polynomial with three excursions. If the increase never exceeds $D$, the integral of $G'f$ on each excursion is bounded below by $-D$ times the height of that excursion.

![The function used to bound the increase. The height of each maximum is the area under the preceding positive part of the derivative.](figures/primitive.svg)

Dividing the magnitude of the integral of $G'f$ by the sum of the three heights gives the following lower bound in the units of the first figure.

$$
\operatorname*{ess\,sup}_{0<a<b<1.575}\,[f(b)-f(a)]>0.10643 .
$$

# What happens at very small frequencies?

The interval in which the conductivity has to increase is rather wide. It includes frequencies of the order of the width of the Landau level. How much can we say about the much smaller frequencies of interest in the localization problem?

For positive $x$ put $g(x)=f(x)/\pi$, so that $\int_0^\infty g(x)\,dx=1$. I tried prescribing the conductivity over the entire interval $0<x<1/5$ in three different ways.

![Each of these functions can be continued beyond 0.2 so as to give exactly the same fifteen moments. I chose the power 1/5 for convenience.](figures/limits.svg)

For $g(x)=H(5x)^\mu$ the contribution from this interval to $M_{2j}$ is $H(1/5)^{2j+1}/(2j+1+\mu)$. Subtract this number from each moment and distribute the remainder over fifteen rectangular bands of width $1/40$ above $1/5$. In each example all fifteen weights are positive. These are examples of functions satisfying the moment equations. There is no reason to identify any one of them with the actual conductivity.

## The long-time part of the integral

For these examples the Schwinger representation of the resolvent gives, with a convergence factor $\eta>0$,

$$
\int_0^\infty e^{-\eta s} C(s)\,ds
=\int_0^\infty \frac{\eta\,g(x)}{\eta^2+x^2}\,dx
\ \longrightarrow\ \frac{\pi}{2}g(0+)\qquad(\eta\to0+).
$$

For the three examples the limits are 0, $\pi/2$ and 0. For the first spectrum the integral goes to zero linearly in $\eta$, for the third as $\eta^{1/5}$. All derivatives of $C$ through order 28 agree.

## Would a calculation of still higher order settle the question?

The difficulty persists at any finite order. For a density $g$ on the positive half-axis with moments through $M_{2n}$, choose $n+1$ disjoint, ordered intervals $I_j$ of positive mass away from zero. The columns of $A_{ij}=\int_{I_j} x^{2i}g(x)\,dx$, $0\le i,j\le n$, are independent. Indeed, by linearity in each column, the determinant is the integral of $\prod_{i<j}(x_j^2-x_i^2)$ with one frequency in each interval, weighted by the density. Every factor is positive.

Replacing the density in a sufficiently small neighborhood of zero by any bounded nonnegative profile makes an arbitrarily small change in the moments. Small changes in the weights of the chosen intervals then compensate it exactly, keeping all weights positive.

A finite list of diagrams giving these derivatives can therefore constrain the shape of the absorption band very accurately and still leave the large-$s$ part of the Schwinger integral undetermined. Including $M_{30}$ and $M_{32}$ leaves this difficulty with us.

We know how to calculate the probability for an electron to tunnel at a saddle point. What I would like to calculate is the contribution to the current correlation from an electron which has passed a great many such points and returns to the vicinity of its starting point. How does the interference of the returning waves change the absorption as $\omega$ goes to zero?
