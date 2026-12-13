"""Low-weight invariant lifts of U^12 g_252 on the ordinary slice at 2.
Run python3 verify_e12_so_ordinary.py. No external libraries or persistent data.
Monomials in ten variables have six-bit slots, i.e. radix 64. Seed products
have weight at most 54 (so each exponent <=9). Each determinant term is a
product of twelve factors of degree at most four. No slot can overflow.
"""
from functools import lru_cache
from collections import Counter
from collections import defaultdict
from math import comb
# u=1, Laurent scalar. B := A2, H=A3,D=A4, G0..G6=A6. coordinates.
order = ['g0','g1','g2','g3','g4','g5','d','h','b','g6']
v={x:1<<(6*(9-i)) for i,x in enumerate(order)}
b,h,d=v['b'],v['h'],v['d']
g=[v['g'+str(i)] for i in range(7)]+[0]
C=[{2*b:16,d:-48},{h:-24},{b:8},{},{0:1}]
# c6=-(x²+4b)^3+36(x²+4b)(xh+2d)-216(h²+4G)
D=[{3*b:-64,b+d:288,2*h:-216},{b+h:144},{2*b:-48,d:72},{h:36},{b:-12},{},{0:-1},{}]
for i in range(8): D[i][g[i]]=-864
seeds=[]
for L,A,B in [(4,28,C),(7,42,D)]:
 for i in range(5 if L==4 else 6):
  p=defaultdict(int)
  for j in range(i,L+1):
   for m,a in B[j].items():
    for k in range(j-i+1):
     p[m+k*g[6]]+=a*comb(j,i)*6048**(L-j)*comb(j-i,k)*(-1)**(j-i)*864**k
  seeds.append((A-6*i,{x:y for x,y in p.items() if y}))
# Delta=E(X²)+X O(X²) on ordinary u=1, J=h
E=[{4*h},set(),{2*h+b,2*d},{g[0]},{g[2]},{g[4]},{g[6]}]
O=[set(),{3*h},{h+d},{g[1]},{g[3]},{g[5]},{0}]
def det(rows,n):
 acc={0:{0}}
 for row in rows:
  b=defaultdict(set)
  for a,p in acc.items():
   for j,r in enumerate(row):
    if a>>j&1 or not r:continue
    for t in r:b[a|(1<<j)]^={m+t for m in p}
  acc=b
 return acc[(1<<n)-1]
P=det([[set()]*i+row+[set()]*(5-i) for row in (E,O) for i in range(6)],12)
assert all(m//h%64>=12 for m in P)
P={m-12*h for m in P}
wt=dict(zip(order,[42,36,30,24,18,12,28,21,14,6]))
def deg(m):return sum(m//v[x]%64*wt[x] for x in order)
def nice(m):return ''.join(x+'^'+str(m//v[x]%64)+' ' for x in order if m//v[x]%64)
assert len(P)==1300
assert min(map(deg,P))==231 and max(map(deg,P))==252

# All seed monomials, restricted to u=1, represented by coefficient dicts.
def mul(q,p):
 a=defaultdict(int)
 for x,s in q.items():
  for y,t in p.items():a[x+y]+=s*t
 return dict(a)
def gens(w,i=0):
 if w==0:
  yield {0:1}
  return
 for k in range(i,len(seeds)):
  z,p=seeds[k]
  if z<=w:
   for q in gens(w-z,k):yield mul(q,p)
def pivots(w):
 out={}
 for v in gens(w):
  q=v
  e=512
  while True:
   p=max((x for x,a in q.items() if a&1),default=None)
   if p is None:
    o=0
    for n in q.values():o|=n
    assert o
    j=(o&-o).bit_length()-1
    assert 0<j<e
    e-=j
    q={k:n>>j for k,n in q.items() if n>>j}
    continue
   if p not in out:
    m=1<<e
    s=pow(q[p],-1,m)
    out[p]=(e,{x:z*s%m for x,z in q.items() if z%m})
    break
   f,a=out[p];e=min(e,f)
   t=q.pop(p)
   for x,z in a.items():
    if x!=p:q[x]=(q.get(x,0)-t*z)%(1<<e)
 return {p:{x for x,z in q.items() if z&1} for p,(e,q) in out.items()}
# Each stored row is an integral lift modulo 2^e. A division by 2^j
# is allowed when j<e and every coefficient is divisible by this power.
# Additions use the smaller precision of both rows, and odd pivot
# normalization is by a precomputed integer inverse modulo 2^e.
memo={}
terms=[]
for k in range(4,54+1,2):
 if k not in memo:memo[k]=pivots(k)
 u=memo[k]
 for m in u:
  if not m: continue
  s={m}
  while s and max(s) in u:s^=u[max(s)]
  if not s:terms.append((m,k))
mask=sum(1<<(6*k+5) for k in range(10))
@lru_cache(None)
def cost(m):
 if m==0:return (0,10)
 best=[999,999]
 assert m&mask==0
 for a,w in terms:
  if ((m|mask)-a)&mask!=mask: continue
  lo,hi=cost(m-a)
  if w%4:lo,hi=hi,lo
  best[0]=min(best[0],lo+w);best[1]=min(best[1],hi+w)
 return tuple(best)
# cost(m)[r] minimizes total weight in residue class 2*r modulo 4 among
# these monomial lifts. The mask simultaneously tests ten divisibilities.
assert all((a&mask)==0 and deg(a)<=w for a,w in terms)
assert len(terms)==334
data=[Counter(cost(x)[r] for x in P) for r in (0,1)]
assert max(data[0])==300
print('Sylvester monomials after removing h^12:',len(P))
print('Available nonconstant monomial/weight pairs:',len(terms))
for r in (0,1):
 print('weights ==',2*r,'mod 4:',sorted(data[r].items()))
