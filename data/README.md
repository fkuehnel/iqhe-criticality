# Conductivity moments in the lowest Landau level

For moments of both the energy difference and the midpoint energy, see the [mixed current moments](mixed/README.md) for white and smooth disorder.

The ordinary frequency moments below refer to the longitudinal intraband conductivity of noninteracting, nondegenerate electrons in a delta-correlated Gaussian potential. The energy average extends over the lowest Landau level. We use the normalization of [Kuehnel, Pryadko and Dykman, Phys. Rev. B **63**, 165326 (2001)](https://doi.org/10.1103/PhysRevB.63.165326). The eight entries from $M_0$ through $M_{14}$ are the moments of [Eq. (32)](https://arxiv.org/pdf/cond-mat/0008416#page=7). Nine additional moments extend the calculation through $M_{32}$.

## Reading the files

Each row in [moments.tsv](moments.tsv) gives the order $N$, numerator and denominator of $M_N$ in lowest terms. Read the integers as text before converting them to arbitrary-precision integers. A spreadsheet can discard thousands of digits. The fraction for $M_{28}$ begins $17{,}806{,}091.599501728793\ldots$ and has 7,525 numerator digits and 7,517 denominator digits.

The files in [bins](bins/) collect signed integers by determinant $d$. In the paired column the two current insertions are contracted with each other. The unpaired column sums the other contractions. Calling these entries $P_d$ and $U_d$, respectively, we have

$$
M_N = \frac{1}{2^{N+1}}\sum_d \frac{P_d+U_d}{d^2}.
$$

For example, [m2.tsv](bins/m2.tsv) gives $(4-4/4)/8=3/8$. The [order-28 file](bins/m28.tsv) has 8,846 rows of data. Before publication I checked the hashes of the 175 saved parts of the order-28 run, reassembled both columns and compared the integer reduction with an independent PARI/GP sum. This repository begins with the assembled columns. It omits the production checkpoints and the CUDA enumeration.

At order 30 the original frequency calculation combined the two current contributions before storage. The [order-30 file](bins/m30.tsv) therefore gives a single signed integer $P_d+U_d$ per determinant. The 17,495 signed sums give $M_{30}=143{,}324{,}850.566692717251\ldots$. The reduced numerator has 14,889 digits and the denominator has 14,881. I checked all 2,351 parts and reduced the sum both by adding fractions and by forming a common denominator. An independent PARI/GP sum gave the same fraction.

### Order 32

The [order-32 file](bins/m32.tsv) again gives the paired and unpaired contributions separately. The 34,646 determinant sums give $M_{32}=1{,}223{,}580{,}835.693575984939\ldots$. In lowest terms the numerator has 29,761 digits and the denominator has 29,752.

I assembled the two columns from 5,565 parts, using 5,555 saved parts and ten calculated on GPUs. I checked those ten against CPU calculations. Seven came from the original run. For the other three I used a separate CPU implementation that split each part into 128 pieces. Both signed columns and all four integer counts agreed for each of the ten parts. The original run stopped three parts short, so there is only one complete assembly.

Starting from the published columns, I obtained the same fraction by adding the fractions in pairs and by forming a common denominator. The checks below start with these columns. They do not repeat the diagram enumeration.

## What the programs check

From the top directory, `make check` runs six programs offline with the Python standard library.

- [mixed.py](../checks/mixed.py) recovers all 203 entries in the two [mixed tables](mixed/README.md) and checks the white frequency projections against the original sums.
- [moments.py](../checks/moments.py) forms a common denominator from the least common multiple of the determinants. It checks the cancellations, the highest determinant and every reduced fraction.
- [localization.py](../checks/localization.py) recovers the Jacobi coefficients from the exact fractions, reproduces the [predictions](../localization-hypothesis.md#predicting-the-next-moment) and checks where iterating the prediction first gives a negative squared coefficient.
- [drift.py](../checks/drift.py) differentiates the classical velocity, evaluates the Gaussian pairings symbolically and checks the lower bound, including an equality case. It sums the quantum pairings directly through $M_4$.
- [rise.py](../checks/rise.py) verifies the positive moment matrices through $M_{26}$, constructs the rectangular bands and checks the polynomial inequalities with rational arithmetic. The decimals bracketing $R_*$ are rational endpoints. The program also constructs the three examples in the last figure.
- [work.py](../checks/work.py) counts the pairings and the dihedral orbits including adjacent-pair corrections. With $n=N-2m$ remaining endpoints each matrix has $1+\binom n2$ distinct choices of gaps, each with $1+\min(m,2)$ possible numbers of split marked pairs. The weighted count precedes cancellation and the combination of equal determinants in the GPU program.
