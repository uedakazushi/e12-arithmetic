"""Mod-two tests for the six-letter determinant probes and weight-four scalar."""
from itertools import combinations, product

# Three-block tensor after matrix multiplication and cyclic trace.
# Test only e,f,w,z. Every other term has no e or f.
def checkprobe(probe, expected):
    words = [a+b for a,b in product(probe,repeat=2)]
    def trace(word):
        return sum(word==a[k:]+a[:k] for a in words for k in range(3))%2
    value = (trace('efwefw'),trace('fewfew'),
             sum(trace(a+b) for a,b in product(['wef','ewf'],repeat=2))%2)
    assert value==expected,(probe,value)
for p,v in [(['efw'],(1,0,1)),(['few'],(0,1,1)),(['efw','few'],(1,1,0))]:
    checkprobe(p,v)

# e_i restrict to a basis for i=0,1,3,4 and e_2=e_0+e_1.
# z=v_0+v_1+v_2. Although alpha_z vanishes, R(z) survives.
def wedge(a,b):
    c=set()
    for i,j in product(a,b):
        if not i&j:
            c.symmetric_difference_update([i|j])
    return c
e=[{1},{2},{1,2},{4},{8}]
assert e[0]^e[1]^e[2]==set()
r=set()
for i,j in combinations(range(3),2):
    r ^= wedge(e[i],e[j])
assert wedge(r,wedge(e[3],e[4]))=={15}

# In the nondegenerate four-plane, d(u_i) = tau_{i xor 1} f.
# D^2 and all 64 possible curvature corrections.
ext=[{1<<i} for i in range(4)]
c=set()
for i in range(4):
    c ^= wedge(ext[i],ext[i^1])
assert not c
for k in range(64):
    form=set()
    eta=[set() for _ in range(4)]
    for j,(a,b) in enumerate(combinations(range(4),2)):
        if (k>>j)&1:
            form.add((1<<a)|(1<<b))
            eta[a^1] ^= ext[b]
    for i in range(4):
        form ^= wedge(ext[i^1],eta[i])
    assert not form

# Polynomial equalities are tested formally, not on the two-element field.
from sympy import symbols, Poly
a,b,c,d,t=symbols('a b c d t')
basis=[a**4,a*a*b,a*c,b*b,d]
good=[]
for i in range(32):
    p=sum((x for j,x in enumerate(basis) if i>>j&1),a*0)
    if Poly(p-p.subs({b:b+t*t+t*a,d:d+t*c}),a,b,c,d,t,modulus=2).is_zero:
        if Poly(p-p.subs(c,c+t*a),a,b,c,d,t,modulus=2).is_zero:
            good.append(i)
assert good==[0,1]
print("three traces, restriction, D^2, 64 corrections and 32 polynomials OK")
