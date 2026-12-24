"""Jacobi coefficients, predictions and failure of constant curvature.

The only inputs are the published moments through M32. All calculations
up to the long iteration use fractions. Only the printed numbers are rounded.
"""
from fractions import Fraction as F
from moments import table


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


def coefficients(m):
    """Each new moment determines one new squared link by orthogonality."""
    b = [F(0)]
    for value in m[1:]:
        lower, scale = parts(b)
        x = (value-lower)/scale
        assert x > 0
        b.append(x)
    return b


def forecast(b):
    lower, scale = parts(b)
    return lower + scale*predict(b)


def check_iteration(b):
    """Enclose the extrapolated b values by rounding outwards to 350 places."""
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


def main():
    m = table()
    b = coefficients(m)
    assert b[1:3] == [4*F(3,8), 4*F(281,432)]
    for n in range(9, len(b)):
        print(f"n={n:2d}  residual {float(b[n]-n):.9f}", end="")
        print(f"  kappa {float(curvature(b,n)):.9f}" if n+1 < len(b) else "")
    print("r13 - r14 and r15 - r14",
          float(b[13]-b[14]+1), float(b[15]-b[14]-1))
    print("r15 - r16", float(b[15]-b[16]+1))

    for k in range(10, len(m)):
        # The target coefficient b[k] and all later ones are withheld.
        prefix = b[:k]
        lower, scale = parts(prefix)
        prediction = lower + scale*predict(prefix)
        error = prediction-m[k]
        same = lower + scale*(b[k-2]+2)-m[k]
        assert (abs(error) < abs(same)) == (k >= 14)
        assert error/(m[k]-lower) == predict(prefix)/b[k]-1
        print(f"M{2*k}  predicted {float(prediction):,.6f}  actual {float(m[k]):,.6f}",
              f"error {float(error):+.6f}  {float(10**9*error/m[k]):+.3f} ppb",
              f"link error {float(100*error/(m[k]-lower)):+.5f}%",
              f"same-parity error {float(same):+.6f}  new part {float(m[k]-lower):,.6f}")

    trial = b[:14]
    trial.append(predict(trial))
    assert curvature(trial, 13) == curvature(trial, 12)
    print("M30 from M26", float(forecast(trial)), "error", float(forecast(trial)-m[15]))
    # The published forecast and the long iteration both started at M30.
    assert round(forecast(b[:16])*1000) == 1223580828625
    check_iteration(b[:16])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions by omitting -O.")
    main()
