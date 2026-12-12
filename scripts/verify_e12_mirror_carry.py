"""Check the finite certificate and logarithmic coefficients of Example ams-carry-235.

Run python3 scripts/verify_e12_mirror_carry.py.  No third-party dependencies.  The paper proves
the graph theorem and the direct path for primes above 45 independently.
"""
from fractions import Fraction
from math import factorial, gcd, isqrt

# Coordinates (m2,m3,delta) with m1=0.  Last two columns give lower bounds
# for the costs at 2 and 3 respectively.
CERTIFICATE = (
    (-1,-4,2,1,2), (-1,-4,3,3,3), (-1,-3,1,0,2), (-1,-3,2,1,1),
    (-1,-3,3,3,3), (-1,-2,1,0,2), (-1,-2,2,1,2), (0,-2,1,1,1),
    (0,-2,2,4,2), (0,-1,0,0,1), (0,-1,1,0,1), (0,-1,2,2,1),
    (0,0,0,0,0), (0,0,1,0,1),
)

def step(p, state, w):
    m2,m3,d=state
    b=w[3]
    assert w==(b,(2*b-m2)%p,(5*b-m3)%p,b) and 0<=b<p
    return (m2+w[1]-2*b)//p,(m3+w[2]-5*b)//p,(d+sum(w))//p

for p in (2,3):
    lower={row[:3]:row[p+1] for row in CERTIFICATE}
    assert lower[(0,0,0)]==0
    for s,c in lower.items():
        m2,m3,d=s
        for b in range(p):
            t=step(p,s,(b,(2*b-m2)%p,(5*b-m3)%p,b))
            assert max(0,c+t[2]-1)>=lower[t]
            if t[2]==0 and t!=(0,0,0):
                assert c>=1
    print(f"p={p}, verified all {len(lower)*p} transitions")

PATHS={
    7:((3,6,1,3),(1,2,0,1)),
    11:((3,6,4,3),(2,4,0,2)),
    13:((8,3,1,8),(2,5,0,2)),
    17:((7,14,1,7),(3,6,0,3)),
    31:((7,14,4,7),(6,12,0,6)),
}
for p in range(5,45):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    a=(p+4)//5
    path=PATHS.get(p,((a,2*a,5*a-p,a),))
    s=(0,0,0)
    for w in path:
        s=step(p,s,w)
        assert s[2]<=1
    assert s==(0,-1,0)
    print(f"p={p}, verified {len(path)}-digit path")

def harmonic(n):
    return sum(Fraction(1,j) for j in range(1,n+1))

def c(j,b):
    return factorial(9*j+b)//(factorial(j)**2*factorial(2*j)*factorial(5*j+b))

def H(j,b):
    return harmonic(9*j+b)-harmonic(5*j+b)

def moment(n):
    return sum(c(j,0)*c(n-j,1)*(H(n-j,1)-H(j,0)) for j in range(n+1))

assert (moment(1),moment(2))==(382,6097956)
assert gcd(382,6097956)==2
print("verified moments 382 and 6097956, gcd=2")

# First bad total degree from the carry graph. Use original r-coordinates.
# The only target here is m=-e3. Its lowest moments have degrees 1,10,19.
def first_degree(p, moment_degree):
    current = {((0, 0, 0), 0): 0}
    power, best = 1, None
    while best is None or power * p * moment_degree < best:
        following = {}
        for (s, cost), size in current.items():
            m2, m3, _ = s
            for b in range(p):
                w = (b, (2*b-m2) % p, (5*b-m3) % p, b)
                t = step(p, s, w)
                next_size = size + power * sum(w)
                if cost == 0 and t == (0, -1, 0):
                    hit = next_size + power * p * moment_degree
                    best = hit if best is None else min(best, hit)
                key = t, max(0, cost + t[2] - 1)
                following[key] = min(next_size, following.get(key, next_size))
        power *= p
        current = following
    return best


def exponential_coefficients(mult, bound):
    # Independent expansion in the single relation z=r1 r2^2 r3^5 r4.
    period = [c(j, 0) for j in range(bound + 1)]
    quotient = [Fraction(0)]
    result = [Fraction(1)]
    for n in range(1, bound + 1):
        num = period[n]*(harmonic(9*n)-harmonic(mult*n))
        quotient.append(num-sum(period[i]*quotient[n-i] for i in range(1, n+1)))
        result.append(sum(i*quotient[i]*result[n-i] for i in range(1, n+1))/n)
    return result


for mult, moment_degree in [(1, 1), (2, 1), (5, 10)]:
    expected = {p: first_degree(p, moment_degree) for p in (5, 7, 11, 13, 17, 31)}
    print(f"mult={mult}, first degrees {expected}")
    limit = max(expected.values())//9 if mult != 5 else expected[7]//9
    coeffs = exponential_coefficients(mult, limit)
    for p in (2, 3, *expected):
        observed = next((9*n for n, a in enumerate(coeffs) if a.denominator % p == 0), None)
        pred = expected.get(p)
        assert observed == (pred if pred and pred <= 9*limit else None)
    print(f"  checked n<={limit} by direct exponential expansion")
