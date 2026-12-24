"""Count the work by dihedral symmetry, including the adjacent-pair corrections."""
from math import comb, gcd, prod


def size(n):
    return prod(range(1,n,2))


def orbit_count(n):
    """Burnside count for unlabelled base diagrams on n points, including flips."""
    def fixed(cycles, length):
        # Either pair a cycle to another cycle with a choice of relative shift,
        # or use its antipodes, which requires even cycle length.
        prev, total = 0, 1
        for j in range(1, cycles + 1):
            prev, total = total, length*(j-1)*prev + (length % 2 == 0)*total
        return total

    rotations = sum(fixed(gcd(n, j), n//gcd(n, j)) for j in range(n))
    k = n//2
    reflections = k*(fixed(k-1, 2) + fixed(k, 2))
    return (rotations + reflections)//(2*n)


def bare_orbits(n):
    """Burnside count with adjacent partners forbidden, including across the cut."""
    from functools import lru_cache
    assert n>=4 and n%2==0
    # Identity. Mark m disjoint edges of the n-cycle, then pair the rest freely.
    total = sum((-1)**m * n * comb(n-m,m)//(n-m) * size(n-2*m) for m in range(n//2+1))

    def fixed(step, origin):
        seen = set()
        cycles = []
        for t in range(n):
            cycle = []
            while t not in seen:
                seen.add(t)
                cycle.append(t)
                t = (origin+step*t)%n
            if cycle:
                cycles.append(cycle)

        def allowed(x,y):
            return (x-y)%n not in (1,n-1)
        # An equivariant involution pairs cycles of equal length by a
        # cyclic shift, or matches antipodes in one even cycle. Checking a
        # single edge suffices since the symmetry preserves adjacency.
        singles = [int(len(c)%2==0 and allowed(c[0],c[len(c)//2])) for c in cycles]
        joins = [[sum(allowed(c[0],x) for x in d) if len(c)==len(d) else 0
                  for d in cycles] for c in cycles]

        @lru_cache(None)
        def count(mask):
            if not mask:
                return 1
            i = mask.bit_length()-1
            rest = mask ^ (1<<i)
            out = singles[i]*count(rest)
            for j in range(i):
                if rest & (1<<j) and joins[i][j]:
                    out += joins[i][j]*count(rest^(1<<j))
            return out
        return count((1<<len(cycles))-1)

    total += sum(fixed(1,t) for t in range(1,n))
    total += (n//2)*(fixed(-1,0)+fixed(-1,1))
    assert total%(2*n)==0
    return total//(2*n)


def counts(order):
    """All matrix stages, including the smaller inclusion-exclusion terms."""
    stages = {n: bare_orbits(n) if n == order else orbit_count(n)
              for n in range(order, 0, -2)}
    # One coincident gap or two distinct gaps. At most two of the m
    # removed chords can be split by the restored ends of the current.
    updates = sum(r * (1 + comb(n, 2)) * (1 + min((order-n)//2, 2))
                  for n, r in stages.items())
    result = (size(order+2), sum(stages.values()), updates)
    print(f"M{order} pairings, matrices and weighted updates:", *result)
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable checks.")
    work28 = counts(28)
    work30 = counts(30)
    work32 = counts(32)
    assert work28 == (6190283353629375, 1484625109123, 607261117636317)
    assert work30 == (191898783962510625, 39992325488146, 18749142102427568)
    assert work32 == (6332659870762850625, 1157586055487785, 616524557169964532)
