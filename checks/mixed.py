"""Recover every mixed current moment from the signed position tables."""
from collections import defaultdict
import csv
from fractions import Fraction
import gzip
from math import gcd, lcm
from pathlib import Path
import sys

from drift import determinant, matchings
import moments

DATA = Path(__file__).resolve().parents[1] / "data"
MIXED = DATA / "mixed"
LIMIT = {"white": 30, "smooth": 20}
L = {"white": 1, "smooth": 2}


def read_table(law):
    """Return exact fractions keyed by (gap power, midpoint power)."""
    result = {}
    with (MIXED / f"{law}.tsv").open(encoding="ascii") as f:
        reader = csv.reader(f, delimiter="\t")
        assert next(reader) == ["gap_power", "midpoint_power", "degree",
                                "numerator", "denominator", "value"]
        for row in reader:
            p, k, degree, a, b = map(int, row[:-1])
            assert len(row) == 6 and p + k == degree and (p, k) not in result
            assert a > 0 and b > 0 and gcd(a, b) == 1
            result[p, k] = Fraction(a, b)
            assert row[-1] == format(float(result[p, k]), ".17g")
    return result


def weights(p, k):
    """Coefficients of (1-z)^p (1+z)^k folded at the middle position."""
    row = [1]
    for sign in [-1] * p + [1] * k:
        row = [a + sign*b for a, b in zip(row + [0], [0] + row)]
    assert row == row[::-1]
    return [a if 2*j == p+k else 2*a for j, a in enumerate(row[:1+(p+k)//2])]


def check_ordinary_bins(degree, signed):
    # The earlier M30 release stored the sum of the two columns.
    with (DATA / "bins" / f"m{degree}.tsv").open(encoding="ascii") as f:
        reader = csv.reader(f, delimiter="\t")
        next(reader)
        reference = [tuple(map(int, r)) for r in reader]
    if degree == 30:
        signed = [(d, a+b) for d, a, b in signed if a+b]
    assert signed == reference, ("ordinary determinant sums", degree)


def cofactor(matrix, r, s):
    minor = [v[:s]+v[s+1:] for j, v in enumerate(matrix) if j != r]
    return (-1)**(r+s) * determinant(minor)


def direct_positions(law, degree):
    """Enumerate small Wick pairings with the last current at D+1."""
    count = 1 + degree//2
    bins = defaultdict(lambda: [[0]*count, [0]*count])
    for chords in matchings(tuple(range(degree+2))):
        matrix = [[L[law]*int(a == c) + int(a < c < b < e) - int(c < a < e < b)
                   for c, e in chords] for a, b in chords]
        d = determinant(matrix)
        t = next(i for i, (_, b) in enumerate(chords) if b == degree+1)
        for i, (a, b) in enumerate(chords):
            # The two cofactors are the entries of adj(B) + adj(B)^T.
            value = cofactor(matrix, i, t) + cofactor(matrix, t, i)
            column = bins[d][int(i != t)]
            if a < count:
                column[a] += value
            if b < count:
                column[b] -= value
    return [(d, a, b) for d, (a, b) in sorted(bins.items()) if any(a) or any(b)]


def reduce_degree(law, degree):
    """Compute all powers at this degree with one common denominator."""
    path = MIXED / "positions" / f"{law}-positions{degree:02d}.tsv.gz"
    count = 1 + degree//2
    common = 1
    rows = []
    with gzip.open(path, "rt", encoding="ascii") as f:
        header = ["determinant"] + [f"{kind}{j}" for j in range(count) for kind in "pu"]
        assert f.readline().split() == header
        previous = 0
        for line in f:
            d, *v = map(int, line.split())
            assert previous < d and len(v) == 2*count and any(v)
            previous = d
            common = lcm(common, d)
            rows.append((d, v[::2], v[1::2]))
    assert rows
    if degree <= 6:
        assert rows == direct_positions(law, degree), (law, degree, "direct pairings")
    common *= common
    arcs = [0] * count
    ordinary = []
    w = weights(degree, 0)
    for d, paired, unpaired in rows:
        scale = common // (d*d)
        for j, (a, b) in enumerate(zip(paired, unpaired)):
            arcs[j] += (a+b) * scale
        if law == "white":
            a, b = (sum(x*y for x, y in zip(col, w)) for col in (paired, unpaired))
            if a or b:
                ordinary.append((d, a, b))
    if law == "white":
        check_ordinary_bins(degree, ordinary)
    for k in range(0, degree+1, 2):
        p = degree-k
        total = sum(a*b for a, b in zip(arcs, weights(p, k)))
        yield (p, k), Fraction(total * L[law]**(degree//2+2), common * 2**(degree+k+1))


def display_tables():
    """Keep the GitHub preview narrow and derive it from the reduced fractions."""
    lines = [
        "# Mixed current moments at a glance", "",
        "[Definitions and checks](README.md) · [White fractions](white.tsv) · [Smooth fractions](smooth.tsv)", "",
        "Rows give the gap power $p$ and columns the midpoint power $k$ in $M_{p,k}$. "
        "Values are rounded to ten significant digits. A dash means that the moment is unavailable.", "",
    ]
    for law in LIMIT:
        values = read_table(law)
        lines += [f"## {law.capitalize()} disorder", ""]
        for left in range(0, LIMIT[law]+1, 8):
            columns = range(left, min(left+8, LIMIT[law]+1), 2)
            lines.append("| $p$ | " + " | ".join(f"$k={k}$" for k in columns) + " |")
            lines.append("|---:|" + "---:|" * len(columns))
            for p in sorted({p for p, k in values if k in columns}):
                cells = [format(float(values[p, k]), ".10g") if (p, k) in values else "—"
                         for k in columns]
                lines.append(f"| {p} | " + " | ".join(cells) + " |")
            lines.append("")
    return "\n".join(lines)


def check():
    if not __debug__:
        raise SystemExit("Run without -O to enable the integer checks.")
    baseline = moments.table()
    expected_files = set()
    for law, limit in LIMIT.items():
        values = read_table(law)
        expected = []
        for degree in range(0, limit+1, 2):
            expected_files.add(f"{law}-positions{degree:02d}.tsv.gz")
            for key, value in reduce_degree(law, degree):
                assert values[key] == value, (law, key)
                expected.append(key)
        if law == "white":
            # Only the original frequency moment is available at degree 32.
            assert values[32, 0] == moments.reduce_bins(32)[0]
            expected.append((32, 0))
            assert [values[2*i, 0] for i in range(len(baseline))] == baseline
        assert list(values) == expected
        assert values[0, 0] == 1
        print(f"{law}: verified {len(values)} exact moments", flush=True)
    assert {p.name for p in (MIXED / "positions").glob("*.tsv.gz")} == expected_files
    assert (MIXED / "values.md").read_text(encoding="utf-8") == display_tables()


if __name__ == "__main__":
    check()
