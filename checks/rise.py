#!/usr/bin/env python3
"""Two exact certificates bracketing the longest possible nonincreasing initial interval.

Only the fifteen moments, evenness and positivity enter. All decimals are rational
witnesses. No root finder or optimizer is trusted in either certificate.
"""
from fractions import Fraction as F
from moments import table


def polynomial(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def solve(matrix, right):
    """Exact elimination for the small nonsingular systems here."""
    rows = [list(row) + [b] for row, b in zip(matrix, right)]
    n = len(rows)
    for i in range(n):
        pivot = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        rows[i] = [a / scale for a in rows[i]]
        for j in range(n):
            if i != j and rows[j][i]:
                factor = rows[j][i]
                rows[j] = [a - factor * b for a, b in zip(rows[j], rows[i])]
    return [row[-1] for row in rows]


def positive_pivots(matrix):
    """Exact LDL pivots. Positive pivots certify positive definiteness."""
    trailing = [row[:] for row in matrix]
    pivots = []
    for i, row in enumerate(trailing):
        pivot = row[i]
        if pivot <= 0:
            raise ValueError("moment matrix is not strictly positive definite")
        pivots.append(pivot)
        for j in range(i + 1, len(trailing)):
            for k in range(i + 1, len(trailing)):
                trailing[j][k] -= trailing[j][i] * row[k] / pivot
    return pivots


def product(p, q):
    r = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def outward(x,lower,places=8):
    scale = 10**places
    k = x*scale//1 if lower else -((-x)*scale//1)
    return ('-' if k<0 else '')+str(abs(k)//scale)+'.'+str(abs(k)%scale).zfill(places)


def atan_interval(x):
    # First omitted term is positive. The terms decrease for both arguments.
    lo = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(36))
    return lo, lo+x**73/73


# Machin's identity gives a rational lower bound for pi.
PI_LO = 16*atan_interval(F(1, 5))[0]-4*atan_interval(F(1, 239))[1]

# A centered uniform has moments r^(2j)/(2j+1). A symmetric point pair
# has r^(2j). The two columns meet at the trial endpoint of the interval.
LO = F("1.01650497373369979528")
HI = F("1.01650497373369979529")
CENTERS = tuple(map(F, ("0.74062704410692402447", "1.42253022520325610004",
    "1.85800704630914644845", "2.30927071430479591419", "2.79633602773615299126",
    "3.36952676758842306617")))


def boxes():
    """Moment columns for the density of |x|."""
    # Split each of six centers. Use thin, positive-width boxes outside the
    # interval, so the witness itself is an even, bounded density.
    step, width = F(1,10**12), F(1,10**24)
    centers = [v+d for v in CENTERS for d in (-step,step)]
    inner = [F(1,10), *centers[:2], LO]
    outer = [LO, *centers[2:]]
    assert sorted(inner) == inner and sorted(outer) == outer and min(inner) > 0
    def row(j):
        n = 2*j+1
        return [x**(n-1)/n for x in inner] + [
            ((x+width)**n-x**n)/(n*width) for x in outer]
    return [row(j) for j in range(15)]


def feasible(m):
    matrix = boxes()

    weights = solve(matrix,m)
    assert len(weights) == 15 and min(weights)>0 and sum(weights)==1
    assert all(sum(a*b for a,b in zip(w,weights))==v for w,v in zip(matrix,m))
    print("15 positive boxes through R =", outward(LO,True,20))
    print("Smallest weight exceeds",outward(min(weights),True,26))


# Centers in thousandths. Their derivation is immaterial to the check.
# Each center supplies two uniform densities. The fifteenth starts at 1/5.
TEMPLATES = (
    ("gap", 0, F(0), (600, 1007, 1438, 1875, 2324, 2810, 3381)),
    ("plateau", 1, F(0), (516, 930, 1376, 1827, 2286, 2777, 3354)),
    ("power", 1, F(1, 5), (533, 941, 1384, 1832, 2290, 2781, 3357)),
)


def central_examples(m):
    """Three nonnegative densities of |x|. Each fits M0 through M28."""
    epsilon, width = F(1, 5), F(1, 40)
    for name, height, power, centers in TEMPLATES:
        # g(x) = height * (x/epsilon)**power on (0,epsilon).
        central = [height*epsilon**n/(n+power) for n in range(1, 30, 2)]
        intervals = [(epsilon,epsilon+width)]
        for c in centers:
            for shift in (-80,80):
                x = F(c+shift,1000)
                intervals.append((x-width/2,x+width/2))
        assert len(intervals)==15 and min(a for a,b in intervals)==epsilon
        assert all(b-a == width for a,b in intervals)
        matrix = [[(b**n-a**n)/(n*width) for a,b in intervals]
                  for n in range(1, 30, 2)]
        weights = solve(matrix, [v-c for v,c in zip(m,central)])
        assert min(weights) > F(1, 10**9)
        assert all(sum(a*b for a,b in zip(row,weights))+c == v
                   for row,c,v in zip(matrix,central,m))
        print(name, "on (0,1/5), all 15 weights positive, all 15 moments exact")


def test_polynomial(k, radii):
    """G'(x) = A(x^2) B(x^2). Force G(r_i)=0 for i<=k."""
    assert len(radii)==7 and all(a<b for a,b in zip([F(0),*radii],radii))
    a = [F(1)]
    for r in radii+radii[k:]:
        a = product(a,[1,-1/r**2])
    def avg(p,x):
        return sum(c*x**(2*j)/(2*j+1) for j,c in enumerate(p))
    mat = [[avg([0]*j+a,r) for j in range(k+1)] for r in radii[:k]]
    b = [F(1)]+solve([v[1:] for v in mat],[-v[0] for v in mat])
    q = product(a,b)
    assert len(q)==15
    assert all(avg(q,r)==0 for r in radii[:k])
    return q, b


RISE_RADII = [F(x,1000) for x in (681,1114,1575,1895,2332,2813,3383)]


def certificate(m, k, radii):
    q, b = test_polynomial(k, radii)
    assert len(q)==len(m)
    # One sign change in each successive interval accounts for all k roots
    # of B. Thus G returns to zero after each maximum, then grows forever.
    maxima = []
    for i,(l,r) in enumerate(zip([F(0),*radii],radii[:k])):
        def sign(x):
            return (-1)**i*polynomial(b,x*x)
        assert sign(l)>0>sign(r)
        for _ in range(48):
            x=(l+r)/2
            if sign(x)>0: l=x
            else: r=x
        # Outward upper enclosure of the primitive at this maximum.
        height = sum(c*(r if c>0 else l)**(2*j+1)/(2*j+1) for j,c in enumerate(q))
        assert height>0
        maxima.append(height)
    deficit = -sum(c*x for c,x in zip(q,m))
    assert deficit>0
    bound = PI_LO*deficit/sum(maxima)
    print("R =", outward(radii[k-1],True,20),
          "negative expectation magnitude >",outward(deficit,True,26),
          "rise >",outward(bound,True,24))
    return bound


def main():
    m = table()[:15]
    # M0,...,M26 alone admit a globally nonincreasing mixture of uniforms.
    s = [(2*j+1)*v for j,v in enumerate(m[:-1])]
    for shift in (0,1):
        positive_pivots([s[j+shift:j+shift+7] for j in range(7)])
    print("Both order-26 slope Gram matrices are positive definite.")
    feasible(m)
    central_examples(m)
    assert certificate(m,2,[CENTERS[0],HI,*CENTERS[1:]])>0
    assert certificate(m,2,[F(x,1000) for x in
        (689,1166,1455,1877,2323,2807,3378)])>F(80,1000)
    assert certificate(m,3,RISE_RADII)>F(10643,100000)
    print("All sign, weight, normalization and moment checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks are active.")
    main()
