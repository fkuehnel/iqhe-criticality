#!/usr/bin/env python3
"""Exact Gaussian drift calculation by product differentiation and Wick pairing."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

# A pair (i,j) denotes the derivative d_x^i d_y^j of the random potential U.
# A term is (integer coefficient, tuple of derivative factors).
v = [[(-1, ((0, 1),))], [(1, ((1, 0),))]]


def advect(poly):
    """Apply (-U_y d_x + U_x d_y) by the product rule."""
    out = []
    for c, factors in poly:
        for axis, velocity in enumerate(v):
            for w, u in velocity:
                for k, (i, j) in enumerate(factors):
                    derivative = (i+1-axis, j+axis)
                    out.append((c*w, u+factors[:k]+(derivative,)+factors[k+1:]))
    return out


@lru_cache(None)
def wick(factors):
    """Return a polynomial in spectral tensor entries S_ij = integral k_x^i k_y^j."""
    if not factors:
        return {(): 1}
    (i, j), *rest = factors
    out = Counter()
    for k, (r, s) in enumerate(rest):
        a, b = i+r, j+s
        if (a+b) % 2:
            continue
        sign = (-1)**((a+b)//2+r+s)
        minor = tuple(rest[:k]+rest[k+1:])
        for term, coefficient in wick(minor).items():
            out[tuple(sorted(((a, b),)+term))] += sign*coefficient
    return out


def squared_norm(vector):
    result = Counter()
    for component in vector:
        for (x, f), (y, g) in product(component, repeat=2):
            for monomial, c in wick(f+g).items():
                result[monomial] += x*y*c
    return {m: c for m, c in result.items() if c}


def norms():
    vec = v
    for k in range(3):
        yield squared_norm(vec)
        vec = [advect(component) for component in vec]


def quarter_turn(poly):
    # A rotation by 90 degrees gives S_ij = (-1)^i S_ji. Reflection is not assumed.
    labels = {(0, 2): "a", (0, 4): "A", (2, 2): "B", (1, 3): "d",
              (0, 6): "C", (2, 4): "D", (1, 5): "e"}
    result = Counter()
    for factors, coefficient in poly.items():
        monomial = []
        for i, j in factors:
            if i == j and i % 2:
                coefficient = 0
                break
            if i > j:
                coefficient *= (-1)**i
                i, j = j, i
            monomial.append(labels[i, j])
        result["".join(sorted(monomial))] += coefficient
    return {m: c for m, c in result.items() if c}


def symbolic_check(forms):
    p0, p2, p4 = map(quarter_turn, forms)
    assert p0 == {"a": 2}
    assert p2 == {"Aa": 2, "Ba": 2}
    # Compare all coefficients with the claimed identity
    # p4/(2a) = 3 a (C+3D) - (A+B)^2/4 + 5 (A-3B)^2/4 + 20 d^2.
    target = Counter({"Caa": 6, "Daa": 18, "add": 40})
    for f, weights in [(F(-1, 2), [1, 1]), (F(5, 2), [1, -3])]:
        for i, j in product(range(2), repeat=2):
            target["".join(sorted("a"+"AB"[i]+"AB"[j]))] += f*weights[i]*weights[j]
    assert p4 == dict(target)
    print("Raw velocity, acceleration and second derivative norms")
    print(p0, p2, p4, sep="\n")


def fourier_check(spectrum, forms):
    # Second route for finite spectra. The multiplier for the derivative of a
    # wave q along the velocity of wave p is -det(p,q). Contract in Fourier space.
    @lru_cache(None)
    def tensor(i, j):
        return sum(w*p[0]**i*p[1]**j for p, w in spectrum.items())

    def multiplier(modes):
        x, y = modes[-1]
        vx, vy = -y, x   # omit the common factor i
        for a, b in reversed(modes[:-1]):
            f = b*x-a*y
            vx, vy = vx*f, vy*f
            x, y = x+a, y+b
        return vx, vy

    raw = []
    for j in range(3):
        n = j+1
        total = F(0)
        for pairs in matchings(tuple(range(2*n))):
            for ks in product(spectrum, repeat=n):
                modes = [None]*(2*n)
                weight = F(1)
                for (i, r), k in zip(pairs, ks):
                    modes[i], modes[r] = k, (-k[0], -k[1])
                    weight *= spectrum[k]
                u = multiplier(modes[:n])
                w = multiplier(modes[n:])
                total -= weight*(u[0]*w[0]+u[1]*w[1])  # i*i = -1
        reference = F(0)
        for term, c in forms[j].items():
            value = c
            for i, r in term:
                value *= tensor(i, r)
            reference += value
        assert total == reference
        raw.append(total)
    s2, s4, s6 = (sum(w*(x*x+y*y)**r for (x, y), w in spectrum.items())
                  for r in (1, 2, 3))
    real = tensor(4, 0)-6*tensor(2, 2)+tensor(0, 4)
    imag = 4*(tensor(3, 1)-tensor(1, 3))
    expected = 3*s2*s6/s4**2-F(1, 4)+F(5, 4)*(real**2+imag**2)/s4**2
    actual = raw[0]*raw[2]/raw[1]**2
    assert actual == expected >= F(11, 4)
    return actual


def orbit(x, y, mass):
    return {k: F(mass, 4) for k in ((x, y), (-y, x), (-x, -y), (y, -x))}


def matchings(indices):
    if not indices:
        yield ()
    else:
        for j in range(1, len(indices)):
            for rest in matchings(indices[1:j]+indices[j+1:]):
                yield ((indices[0], indices[j]),)+rest


def determinant(a):
    # The largest matrix here is 3 by 3.
    if not a:
        return 1
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def quantum(j):
    # Recompute the published quantum inputs using the crossing matrix formula.
    # Orient each chord (a,b) from its smaller to its larger endpoint.
    from math import comb
    weights = [(-1)**r*comb(2*j, r) for r in range(2*j+1)]+[0]
    result = F(0)
    for pairs in matchings(tuple(range(2*j+2))):
        a = [[int(x < z < y < w)-int(z < x < w < y)+int(x == z)
              for z, w in pairs] for x, y in pairs]
        h = [weights[x]-weights[y] for x, y in pairs]
        t = next(i for i, (_, y) in enumerate(pairs) if y == 2*j+1)
        row = [h if i == t else r for i, r in enumerate(a)]
        column = [h if i == t else list(r) for i, r in enumerate(zip(*a))]
        result += F(determinant(row)+determinant(column), determinant(a)**2)
    return result/(2*4**j)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without the -O flag to enable exact checks.")
    forms = list(norms())
    symbolic_check(forms)
    ring = {**orbit(5, 0, F(527, 1152)), **orbit(4, 3, F(625, 2304)),
            **orbit(3, 4, F(625, 2304))}
    assert sum(ring.values()) == 1
    bound = fourier_check(ring, forms)
    assert bound == F(11, 4)
    print("12-mode equality case", bound)
    assert fourier_check(orbit(1, 0, 1), forms) == 4
    # This example has a nonzero imaginary fourth harmonic and two radii.
    two = {**orbit(1, 2, F(2, 3)), **orbit(0, 1, F(1, 3))}
    print("Two-radius check", fourier_check(two, forms))
    # The actual projected Gaussian covariance has S_2r = 2^r r! / 4.
    assert 3*F(2*48, 8**2)-F(1, 4) == F(17, 4)
    m0, m2, m4 = map(quantum, range(3))
    assert (m0, m2, m4) == (1, F(3, 8), F(443, 1152))
    q = m0*m4/m2**2
    assert bound-q == F(5, 324) and bound*m2**2-m4 == F(5, 2304)
    print("Quantum moments", m0, m2, m4)
    print("Quantum ratio", q, "  classical minimum", bound, "  gap", bound-q)
    print("All exact checks passed.")
