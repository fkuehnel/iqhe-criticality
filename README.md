# Integer quantum Hall criticality

In 2000 I finished my thesis, *Magnetoconductivity of Two-Dimensional Electron Systems*, at Michigan State University. One question in Chapter 4 has brought me back to the calculation. How much of the small-frequency behavior of the conductivity could we have deduced from the moments alone?

[Six-page note (PDF)](note.pdf) · [Read on GitHub](note.md) · [Exact fractions](data/moments.tsv) · [Data and checks](data/README.md)

Through $M_{26}$ one can still fit a conductivity which decreases monotonically with frequency. **The exact value of $M_{28}$ rules this out.** It leaves the zero-frequency limit undetermined.

The [exact fractions](data/moments.tsv) now extend through **$M_{32}=1{,}223{,}580{,}835.693575984939\ldots$**. The [six-page note](note.pdf) gives the bounds obtained from the first fifteen moments, through $M_{28}$.

| Calculation | $M_{28}$ | $M_{30}$ | $M_{32}$ |
|:--|--:|--:|--:|
| Naive diagrams | 6.19 quadrillion | 191.90 quadrillion | 6.33 quintillion |
| Reduced matrix evaluations | 1.485 trillion | 39.992 trillion | 1.158 quadrillion |
| Weighted updates | 607 trillion | 18.75 quadrillion | 616.52 quadrillion |
| Signed determinant sums | [8,846](data/bins/m28.tsv) | [17,495](data/bins/m30.tsv) | [34,646](data/bins/m32.tsv) |
| Numerator digits | 7,525 | 14,889 | 29,761 |
| Denominator digits | 7,517 | 14,881 | 29,752 |

The [work counts](checks/work.py) include the correction terms. Each weighted update counts a placement before combining terms with the same determinant. The [data notes](data/README.md) describe how I checked the sums.

## Where in the Landau level does a transition occur?

The [mixed current moments](data/mixed/README.md) keep track of the midpoint energy as well as the frequency. The [tables](data/mixed/values.md) give all even powers through total degree 30 for white disorder and 20 for smooth disorder. The white table also includes the original frequency moment at order 32.

## A hypothesis for future work

[Is there a signature of integer quantum Hall localization in the conductivity moments?](localization-hypothesis.md) In 2001 we used the localization exponent to reconstruct the conductivity. Could we go the other way and recover that exponent from the moments? The first question is whether the separation we see between odd and even orders persists.

Using the moments through $M_{30}$, I [predicted $M_{32}$](localization-hypothesis.md#predicting-the-next-moment) to within 5.78 parts per billion. The new coefficient still shows the odd-even separation. The estimate of its size has dipped slightly.

## Reproducing the results

Run `make check` with Python 3.10 or later. It starts with the signed integer sums and requires no GPU. Run `make pdf` to regenerate the figures and typeset [note.md](note.md). I used Pandoc 3.13 and Typst 0.15.1 with its bundled fonts.
