"""Recover the moments from signed determinant sums using integer arithmetic."""
from csv import reader
from fractions import Fraction
from math import comb, gcd, lcm
from pathlib import Path
import sys

DATA = Path(__file__).resolve().parents[1] / "data"
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(50000)


def table():
    with (DATA / "moments.tsv").open(encoding="ascii") as source:
        rows = reader(source, delimiter="\t")
        assert next(rows) == ["order", "numerator", "denominator"]
        values = []
        for order, numerator, denominator in rows:
            n, p, q = map(int, (order, numerator, denominator))
            assert n == 2 * len(values) and p > 0 and q > 0 and gcd(p, q) == 1
            values.append(Fraction(p, q))
        assert len(values) == 17
        return values


def reduce_bins(n):
    with (DATA / "bins" / f"m{n}.tsv").open(encoding="ascii") as source:
        rows = reader(source, delimiter="\t")
        fields = next(rows)
        if n == 30:
            assert fields == ["determinant", "total_numerator"]
        else:
            assert fields == ["determinant", "paired_numerator", "unpaired_numerator"]
        bins = [tuple(map(int, row)) for row in rows]
    prev = 0
    common = 1
    for d, *weights in bins:
        assert prev < d <= 2**(n//2) and len(weights) == len(fields)-1
        common = lcm(common, d)
        prev = d
    assert bins and prev == 2**(n//2)
    assert sum(bins[-1][1:]) == prev * (1 + (-1)**(n//2)*comb(n+1, n//2))
    for channel in range(1, len(fields)):
        assert sum(row[channel] for row in bins) == (2 if n == 0 and channel == 1 else 0)
    numerator = sum(sum(weights)*(common//d)**2 for d, *weights in bins)
    return Fraction(numerator, 2**(n+1)*common**2), len(bins)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable exact checks.")
    m = table()
    assert m[:3] == [1, Fraction(3, 8), Fraction(443, 1152)]
    for j, expected in enumerate(m):
        value, count = reduce_bins(2*j)
        assert value == expected, f"mismatch at M{2*j}"
        p, q = len(str(value.numerator)), len(str(value.denominator))
        if j >= 14:
            assert (count, p, q) == {
                28: (8846, 7525, 7517),
                30: (17495, 14889, 14881),
                32: (34646, 29761, 29752),
            }[2*j]
        print(f"M{2*j:<2}  {count:>5} bins   {p:>5} numerator digits   {q:>5} denominator digits")
    print("All reduced fractions match.")
