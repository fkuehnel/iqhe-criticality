# Integer quantum Hall criticality

In 2000 I finished my thesis, *Magnetoconductivity of Two-Dimensional Electron Systems*, at Michigan State University. One question in Chapter 4 has brought me back to the calculation. How much of the small-frequency behavior of the conductivity could we have deduced from the moments alone?

[Six-page note (PDF)](note.pdf) · [Read on GitHub](note.md) · [Exact fractions](data/moments.tsv) · [Data and checks](data/README.md)

Through $M_{26}$ one can still fit a conductivity which decreases monotonically with frequency. **The exact value of $M_{28}$ rules this out.** It leaves the zero-frequency limit undetermined.

| Work | $M_{28}$ | $M_{30}$ |
|:--|--:|--:|
| Naive diagrams | 6.19 quadrillion | 191.90 quadrillion |
| Reduced matrix evaluations | 1.485 trillion | 39.992 trillion |
| Weighted updates | 607 trillion | 18.75 quadrillion |

The counts include all correction terms. The [exact fractions](data/moments.tsv) now extend through $M_{30}=143{,}324{,}850.566692717251\ldots$. The six-page note gives the bounds obtained from the first fifteen moments.

## A hypothesis for future work

[Is there a signature of integer quantum Hall localization in the conductivity moments?](localization-hypothesis.md) The odd and even coefficients of the continued fraction follow two nearly parallel lines. Their separation allowed a surprisingly accurate prediction of the next moment. Could it also tell us how the conductivity behaves as the frequency goes to zero?

## Reproducing the results

Run `make check` with Python 3.10 or later. It starts with the signed integer sums and requires no GPU. Run `make pdf` to regenerate the figures and typeset [note.md](note.md). I used Pandoc 3.13 and Typst 0.15.1 with its bundled fonts.
