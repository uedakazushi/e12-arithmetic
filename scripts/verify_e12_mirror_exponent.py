"""Check the distinguished exponent -b over v=(1,-1), Laurent F=1-tx-u/x."""
from fractions import Fraction as Q
from math import factorial

for b in range(1,8):
    E=[Q(1)]; P=[Q(1)]; B=[Q(0)]
    for n in range(1,38):
        P.append(Q(factorial(b+2*n-1),factorial(b-1)*factorial(n)**2))
        B.append(-P[n]*sum(Q(1,b+j) for j in range(2*n))-sum(P[j]*B[n-j] for j in range(1,n)))
        E.append(sum(j*B[j]*E[n-j] for j in range(1,n+1))/n)
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        first=next((i for i,a in enumerate(E) if a.denominator%p==0),0)
        if b==1:
            assert not first
        elif p>max(b,2):
            assert first==p,(b,p,first)
    print("b =",b,"success")
