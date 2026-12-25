# Current moments in two energy coordinates

[Browse the values](values.md) · [White fractions](white.tsv) · [Smooth fractions](smooth.tsv) · [Signed integer tables](positions/) · [Exact checks](../../checks/mixed.py)

The [ordinary moments](../moments.tsv) measure powers of the energy difference between two states. The mixed moments also record where the transition lies in the lowest Landau level. For two energies $a,b$ in units of $\hbar\gamma$, measured from the center of the unperturbed level, put

$$
x=a-b,\qquad E=\frac{a+b}{2},\qquad M_{p,k}=\int x^p E^k\,d\rho(E,x).
$$

The measure weights transitions by the squared current matrix element. For each disorder law I divide the disorder-averaged measure by its total mass, so $M_{0,0}=1$. The midpoint refers to the same band center in every realization. Both indices are the actual powers. For example, $M_{2,2}$ is the average of $x^2 E^2$.

Exchanging the two states reverses $x$ and preserves $E$ and the current weight. Reversing the sign of the potential and exchanging the states reverses $E$ and preserves $x$. Since the disorder is centered Gaussian, all moments with either power odd vanish. The tables give all the even powers in the ranges below.

| Disorder | Complete range for even $p,k$ | Additional value | Entries |
|---|---|---|---:|
| [White](white.tsv) | $p+k\le 30$ | $M_{32,0}$ | 137 |
| [Smooth](smooth.tsv) | $p+k\le 20$ | — | 66 |

The white potential is delta-correlated. For smooth disorder I use a Gaussian covariance with correlation length $\ell_B$. Its power spectrum relative to white noise is $2\exp(-q^2\ell_B^2/2)$. The projected energy variance is $1/4$ in both cases. The two calculations use Gaussian disorder on the plane.

## Reading a fraction

Each tab-separated row gives the gap power, midpoint power, total degree $D=p+k$, numerator, denominator and a decimal approximation. Use the two integer columns for exact arithmetic. Some integers have tens of thousands of digits. The decimal column uses 17 significant digits to represent a floating-point approximation.

| Moment | White | Smooth |
|---|---:|---:|
| $M_{2,0}$ | $3/8$ | $9/50$ |
| $M_{0,2}$ | $5/32$ | $41/200$ |
| $M_{2,2}$ | $239/4608$ | $751/17640$ |

For example, from the repository root in Python 3.10 or later,

```python
import csv
from fractions import Fraction
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(50000)

with open("data/mixed/white.tsv", encoding="ascii") as f:
    moments = {
        (int(r["gap_power"]), int(r["midpoint_power"])):
        Fraction(int(r["numerator"]), int(r["denominator"]))
        for r in csv.DictReader(f, delimiter="\t")
    }
assert moments[2, 2] == Fraction(239, 4608)
```

## Recovering the moments from integer sums

At a fixed total degree $D$, the same Wick contractions enter all midpoint powers. The two current insertions split the trace into arcs containing $j$ and $D-j$ Hamiltonians. Both currents are themselves linear in the potential, so the full contraction has $D+2$ endpoints. Expanding $(a-b)^p[(a+b)/2]^k$ gives the integer weights

$$
c_j=[z^j]\,(1-z)^p(1+z)^k
$$

and a common factor $2^{-k}$. For even $p$ the weights obey $c_j=c_{D-j}$.

The [position files](positions/) are gzip-compressed TSVs named by disorder law and total degree. For each determinant $d$ the columns for position $j$ give the signed numerators $P_{d,j},U_{d,j}$ for paired and unpaired current insertions. For example, `p2` and `u2` give these two contributions at $j=2$. The paired term contracts the two currents with one another. Reflection gives the other half of the positions. Count $j=D/2$ once and every earlier position twice.

With $L=1$ for white disorder and $L=2$ for smooth disorder the normalized fraction is

$$
M_{p,k}=\frac{L^{D/2+2}}{2^{D+k+1}}
\sum_d \frac{1}{d^2}
\sum_{j=0}^{D/2}(2-\delta_{2j,D})c_j(P_{d,j}+U_{d,j}).
$$

## How to check the signed sums

For a small example, pair the positions $0,\ldots,D+1$ and orient each chord from its smaller to its larger endpoint. Let $t$ be the chord ending at $D+1$. For two chords $i=(a,b)$ and $r=(c,e)$, set $S_{ir}=1$ if $a<c<b<e$, $S_{ir}=-1$ if $c<a<e<b$, and $S_{ir}=0$ otherwise. Put

$$
B=LI+S,\qquad d=\det B,\qquad A=\operatorname{adj} B+(\operatorname{adj} B)^T.
$$

For chord $i$, add $A_{it}$ at position $a$ and subtract it at $b$. Accumulate these terms in the row for $d$, using the paired column when $i=t$ and the unpaired column otherwise. Keep only positions $0$ through $D/2$. The function `direct_positions` in [mixed.py](../../checks/mixed.py) does this for every pairing through $D=6$ for both disorder laws.

The white tables at degrees 28 and 30 combine 270 and 4,110 parts respectively. I restored the contributions from adjacent chords using the lower-degree tables. At degree 28 the frequency-only projection reproduces both signed columns of the original calculation. At degree 30 their sum reproduces the original single column at each determinant. At degree 32 the sole entry comes from the existing [frequency calculation](../README.md#order-32).

Run `python3 -B checks/mixed.py` from the repository root. In addition to the small direct checks, the program uses a common denominator to recover every fraction from the assembled integers, compares the white frequency moments to the original data, and checks the rounded tables. It needs only the Python standard library.
