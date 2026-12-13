#!/usr/bin/env python3
"""Radial inversion and all monomials in the six characteristic-two tests."""
from fractions import Fraction as Q
from math import factorial as fac, comb, prod
from collections import defaultdict


def half(n, k):
    return Q(prod(2*n+1-2*i for i in range(k)), 2**k*fac(k))


def radial(m, h, ell, xy, const, u, v, k):
    """[r^h b^ell] sqrt(-2G) w_m (-tau)^(m-h), before binomial factor.
    x=t*w,y=t/w. CT_w [t^(2m)] (A+B*t+C*t^5)^(-m-1) by inversion.
    """
    total = 0
    for c in range(0,2*m//5+1,3):
        a = (2*m-5*c+7*c//3)//2
        d = 2*m-5*c-a
        if min(a,d) < 0 or a+c > h or d > ell:
            continue
        assert -3*a+3*d+7*c == 0
        j = a+d+c
        part = ((-1)**j * comb(m+j, j) * comb(j,c) * comb(a+d,a)
                * (-1)**(a+c) * v**d)
        for g in range(m-h+1):
            left, right = h-a-c-g, ell-d-(m-h-g)
            if min(left,right) < 0:
                continue
            shift = comb(m-h,g)*(-const)**g*(-k)**(m-h-g)
            e = left+right
            unit = (-1)**e*comb(m+j+e, e)*comb(e,left)*xy**left*u**right
            total += part*unit*shift
    return Q(total*2**m*fac(m), prod(range(1,2*m+2,2)))


def normalized(h, ell, parameters):
    period = sum(half(m,m-h)*radial(m,h,ell,*parameters)
                 for m in range(h,2*h+ell+1))
    j = period*Q(2*h+1, 4**h)
    assert j.denominator == 1
    return j.numerator


def check_suspension(parameters, max_n):
    xy, const, u, v, k = parameters
    # Independent coefficient multiplication for (-f)^n.
    terms = {(0,0,2):-1, (7,0,0):1, (0,3,0):1, (1,1,0):-xy, (0,0,0):-const,
             (1,1,1):-u, (3,0,1):-v, (0,0,1):-k}
    p = {(0,0,0):1}
    checks = 0
    for n in range(max_n+1):
        total = 0
        for h in range(n//2+1):
            ell = n-2*h
            total += (-1)**h*comb(2*h,h)*normalized(h,ell,parameters)
            checks += 1
        assert total == p.get((n,n,n), 0), (parameters,n,total,p.get((n,n,n),0))
        if n == max_n:
            break
        out = defaultdict(int)
        for (a,b,c), value in p.items():
            for (x,y,z), coeff in terms.items():
                if coeff and max(a+x,b+y,c+z) <= max_n:
                    out[a+x,b+y,c+z] += value*coeff
        p = out
    print('radial inverse',parameters, 'N <=',max_n, 'integral coefficients',checks)


def terms_at(n, allowed):
    def visit(idx, weight, x, y, ell, den, key):
        if not weight:
            if x%7 or y%3 or (n-ell)%2:
                return
            h = (n-ell)//2
            a, b = x//7, y//3
            assert len(key)+a+b == h+ell
            count, rem = divmod(fac(h)*fac(ell),den*fac(a)*fac(b))
            assert rem == 0
            avg = sum(Q((-1)**i*comb(n,i),2*i+1) for i in range(n+1))
            period = (-1)**(h+ell+a+b)*avg*comb(h+ell,h)*half(n,h+ell)*count
            value = Q(2*h+1,4**h)*period
            assert value.denominator == 1
            yield tuple(sorted(key)), h, ell, value.numerator
            return
        if idx == len(allowed):
            return
        name,i,j,l = allowed[idx]
        degree = 42-6*i-14*j-21*l
        for e in range(weight//degree+1):
            if x<i*e or y<j*e:
                break
            yield from visit(idx+1,weight-e*degree,x-e*i,y-e*j,ell+e*l,
                             den*fac(e),key+[name]*e)
    yield from visit(0,n,n,n,0,1,[])


def check_two():
    terms = [('U',1,1,1),('V',3,0,1),('B',0,1,1),('A',1,0,1),
             ('H',2,0,1),('K',0,0,1)]
    terms += [(f'f{i}',i,1,0) for i in range(5)] + [(f'g{i}',i,0,0) for i in range(6)]
    for step in range(1,7):
        n = 2**step-1
        target = [{u} for u in 'UVBA'] + [{'H f1','K f3'},
                  {'K K K','H K K g5','H H K g3','H H H g1'}]
        extra = set()
        if step == 6:
            for a in target[4]:
                for b in ('f4 '*8,'f2 f2','f1 f3'):
                    extra.add(' '.join(sorted((a+' '+b).split())))
        answer, all_terms, seen = set(), set(), set()
        for monomial,h,ell,value in terms_at(n,terms[min(step-1,4):]):
            assert monomial not in seen
            seen.add(monomial)
            word = ' '.join(monomial)
            if step == 6 and ell == 3:
                assert value % 2 == 0
                if value % 4:
                    answer.add(word)
            elif step < 6 and ell == 1 and value % 2:
                answer.add(word)
            q, rem = divmod((-1)**h*comb(2*h,h)*value, 2**(step-1))
            assert rem == 0
            if q % 2:
                all_terms.add(word)
        assert answer == target[step-1]
        assert all_terms == answer | extra
        print('two',step,len(seen),'monomials',sorted(answer))
    j = normalized(30,3,(0,0,0,0,1))
    assert j%4 == 2 and normalized(31,1,(0,0,0,0,1)) == 0
    print('J(30,3) at P1=1:',j)


if __name__ == '__main__':
    for row in [(1,2,-3,1,4),(-1,-1,1,-2,3),(0,0,0,1,0)]:
        check_suspension(row,20)
    check_two()
