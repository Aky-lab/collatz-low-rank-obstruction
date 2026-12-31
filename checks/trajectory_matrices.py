"""Exact controls for trajectory matrices. Standard Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import comb, floor


def shortcut_tests():
    cases = 0
    for L in (1, 2):
        n = 8*L
        q = 2**n
        X = 2**32
        U = X+q-1
        assert 3**(5*L)*(U+q) < q*X
        words = set()
        above = 0
        for x in range(X,U+1):
            w = x
            mask = 0
            for i in range(n):
                if w % 2:
                    w = (3*w+1)//2
                    mask |= 1 << i
                else:
                    w //= 2
            words.add(mask)
            k = mask.bit_count()
            assert 0 <= q*w-3**k*x <= 3**k*(q-1)
            if w >= X:
                assert k >= 5*L
                above += 1
            cases += 1
        assert len(words) == q
        tail = sum(comb(n,k) for k in range(5*L,n+1))
        assert above <= tail
        assert tail * 5**(5*L) * 3**(3*L) <= 8**n
        assert tail**25 <= 2**(192*L)
    assert 8**200 < (5**5*3**3)**25 * 2**192
    print("shortcut residues:", cases, "starts, two exact floor and mass bounds")


def incidences():
    tests = 0
    # Repeated column choices are essential. Also test zero and full rows.
    R = range(3)
    C = range(4)
    for bits in range(1 << (len(R)*len(C))):
        masks = [sum(((bits >> (4*i+t)) & 1) << i for i in R) for t in C]
        total = sum(m.bit_count() for m in masks)
        for k in range(1,5):
            common = 0
            for ts in product(C, repeat=k):
                rows = (1 << len(R))-1
                for t in ts:
                    rows &= masks[t]
                common += rows.bit_count()
            assert total**k <= len(R)**(k-1)*common
            tests += 1
        anchor = max(sum(m.bit_count() for m in masks if m >> i & 1) for i in R)
        assert total**2 <= len(R)*len(C)*anchor
    print("incidences:", tests, "tuple bounds and 4096 two-row bounds")


def dep(cols):
    # Return one dependence scaled by a largest coefficient. Includes
    # zero columns and coincident or proportional columns.
    def det(x,y):
        return x[0]*y[1]-x[1]*y[0]
    a,b,c = cols
    v = [det(b,c),det(c,a),det(a,b)]
    if not any(v):
        for i,j in product(range(3),range(2)):
            if cols[i][j]:
                k = (i+1) % 3
                v[i],v[k] = cols[k][j],-cols[i][j]
                break
        else:
            v[0] = 1
    s = max(range(3),key=lambda j: abs(v[j]))
    return s,[F(-v[j],v[s]) for j in range(3) if j != s]


def fits():
    alphabet = [(0,0),(2,3),(4,6),(-1,5),(12,-4),(11,19)]
    a = F(17,11)
    E = F(1,11)
    D = F(2,7)
    T = 600
    cases = 0
    for cols in product(alphabet,repeat=3):
        s,c = dep(cols)
        rest = [j for j in range(3) if j != s]
        assert max(map(abs,c)) <= 1
        for l in range(2):
            assert sum(v*cols[j][l] for v,j in zip(c,rest)) == cols[s][l]
        rounded = [floor(v/E)*E for v in c]
        x = [2**120*cols[j][0]+2**90*cols[j][1] for j in rest]
        y = [a*v + 3*cols[j][0]-7*cols[j][1] for j,v in zip(rest,x)]
        assert all(abs(w-a*v) <= T for v,w in zip(x,y))
        for sx,sy in product((-D,D),repeat=2):
            X = sum(b*u for b,u in zip(c,x))+sx
            Y = sum(b*u for b,u in zip(c,y))+sy
            u = sum(b*(w-a*v) for b,v,w in zip(rounded,x,y))
            assert abs(Y-a*X-u) <= 3*D + 2*E*T
            cases += 1
    # Rounding the fit before differencing has no such error bound.
    assert abs(F(1,21)*2**120) > 3*D+2*E*T
    print("column fits:", cases, "coarse subtractions, early rounding rejected")


def controls():
    N = 35
    v = [2**N*t-1 for t in range(1,21)]
    for j in range(N):
        assert len(set(v)) == len(v)
        assert all(x == (3**j)*(2**(N-j))*t-1 for t,x in enumerate(v,1))
        if j+1 < N:
            assert all((3*x+1) % 4 == 2 for x in v)
            v = [(3*x+1)//2 for x in v]
    for n in range(8,501):
        h = n//4
        counts = sorted(min(i+1,h,n-i) for i in range(n))
        mass = 0
        for k,w in enumerate(counts,1):
            mass += w
            assert k*k <= 16*mass
    print("controls: high rank-two example and all 493 segment end losses")


if __name__ == "__main__":
    shortcut_tests()
    incidences()
    fits()
    controls()
