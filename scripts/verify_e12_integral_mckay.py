#!/usr/bin/env python3
"""Finite exact checks for the integral E12 McKay comparison.
All-degree/global Morita and CY assertions are proved in the manuscript.
"""
from contextlib import redirect_stdout
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
spec=spec_from_file_location("unit_reducer", ROOT/"scripts/verify_e12_hh_sectors.py")
reducer=module_from_spec(spec)
spec.loader.exec_module(reducer)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(c,a): return tuple(c*x for x in a)
def det(a,b): return a[0]*b[1]-a[1]*b[0]

@lru_cache(None)
def cech_homology(n, allowed):
    bases=[]
    for size in range(1,n+1):
        group=[]
        for subset in combinations(range(n),size):
            common=set((subset[0],subset[0]+1))
            for i in subset[1:]: common.intersection_update((i,i+1))
            if all(allowed[j] for j in common): group.append(subset)
        bases.append(group)
    ds=[]
    for k in range(n-1):
        idx={s:j for j,s in enumerate(bases[k])}
        mat={j:{} for j in range(len(bases[k]))}
        for row,subset in enumerate(bases[k+1]):
            for pos in range(len(subset)):
                face=subset[:pos]+subset[pos+1:]
                if face in idx: mat[idx[face]][row]=1 if pos%2==0 else -1
        ds.append(mat)
    for k in range(len(ds)-1):
        for col in ds[k].values():
            out={}
            for mid,a in col.items():
                for row,b in ds[k+1][mid].items(): out[row]=out.get(row,0)+a*b
            assert not any(out.values())
    chain=[{j:{} for j in range(len(bases[-1]))}]+list(reversed(ds))
    with redirect_stdout(StringIO()):
        rem,_,pivots,maxentry=reducer.unit_reduce(chain,homology_degree=n-1)
    assert not any(col for mat in rem for col in mat.values())
    return tuple(reversed([len(mat) for mat in rem]))

def toric(n):
    charts=[((i+1,i+1-n),(-i,n-i)) for i in range(n)]
    transitions=0
    for i,(p,q) in enumerate(charts):
        assert det(p,q)==n
        assert add(p,q)==(1,1)
        assert add(scale(n-i,p),scale(n-i-1,q))==(n,0)
        assert add(scale(i,p),scale(i+1,q))==(0,n)
        if i+1<n:
            assert charts[i+1]==(add(scale(2,p),q),scale(-1,p))
            assert det((2,1),(-1,0))==1
        for r in range(n):
            frame=(r,0) if r<=i else (0,n-r)
            if i+1<n:
                nxt=(r,0) if r<=i+1 else (0,n-r)
                assert add(nxt,scale(-1,frame))==(p if r==i+1 else (0,0))
                transitions+=1
    count=0
    for r,s in product(range(n),repeat=2):
        for a,b in product(range(-n,n+1),repeat=2):
            if (a-b-s+r)%n: continue
            vals=[]
            for j in range(n+1):
                num=(n-j)*a+j*b+min(r*(n-j),(n-r)*j)-min(s*(n-j),(n-s)*j)
                assert num%n==0
                vals.append(num//n)
            slopes=[v-u for u,v in zip(vals,vals[1:])]
            assert all(v>=0 for v in slopes) or all(v<=0 for v in slopes)
            allowed=tuple(v>=0 for v in vals)
            assert all(allowed)==(a>=0 and b>=0)
            assert cech_homology(n,allowed)==(int(a>=0 and b>=0),)+(0,)*(n-1)
            count+=1
    return dict(n=n,charts=n,line_transitions=transitions,monomial_cech_complexes=count,exponent_window=[-n,n])

def polysum(*terms):
    out={}
    for coefficient,shift,poly in terms:
        for exponent,value in poly.items():
            e=add(shift,exponent)
            out[e]=out.get(e,0)+coefficient*value
    return {e:c for e,c in out.items() if c}

def cluster_syzygies(n):
    # Sparse polynomials over Z[x,y,p,q]; no reduction modulo n.
    x,y,p,q=(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)
    r0={add(x,y):1,add(p,q):-1}
    for i in range(n):
        r1={scale(i+1,x):1,add(p,scale(n-i-1,y)):-1}
        r2={scale(n-i,y):1,add(q,scale(i,x)):-1}
        # y*r1 + p*r2 = x^i*r0, q*r1 + x*r2 = y^(n-i-1)*r0.
        assert not polysum((1,y,r1),(1,p,r2),(-1,scale(i,x),r0))
        assert not polysum((1,q,r1),(1,x,r2),(-1,scale(n-i-1,y),r0))
    return dict(n=n,charts=n,integral_syzygies=2*n)

def derivative(poly,index):
    out={}
    for exponent,coefficient in poly.items():
        if exponent[index]:
            e=list(exponent)
            e[index]-=1
            out[tuple(e)]=coefficient*exponent[index]
    return out

def substitute_linear(poly,index,value):
    # Every coefficient variable in this certificate occurs with degree <=1.
    terms=[]
    for exponent,coefficient in poly.items():
        assert exponent[index] in (0,1)
        e=list(exponent)
        e[index]=0
        terms.append((coefficient,tuple(e),value if exponent[index]
                      else {(0,)*len(e):1}))
    return polysum(*terms)

def critical_unit_elimination():
    # f=z^2+A1*y*z+A3*z-y^3-A2*y^2-A4*y-A6 at w=1,
    # A6=x^7+sum_(j=0)^6 a6j*x^j; all 21 coefficients are independent.
    groups=((1,2),(2,3),(3,4),(4,5),(6,7))
    coefficients=[f"a{r}{j}" for r,size in groups for j in range(size)]
    assert len(coefficients)==21
    names=["x","y","z"]+coefficients
    index={name:i for i,name in enumerate(names)}
    zero=(0,)*len(names)
    one={zero:1}
    def monomial(**powers):
        e=list(zero)
        for name,power in powers.items(): e[index[name]]=power
        return tuple(e)
    f={monomial(z=2):1,monomial(y=3):-1,monomial(x=7):-1}
    yz_sign={1:(1,1,1),2:(2,0,-1),3:(0,1,1),4:(1,0,-1),6:(0,0,-1)}
    for r,size in groups:
        y_power,z_power,sign=yz_sign[r]
        for j in range(size):
            f[monomial(**{"x":j,"y":y_power,"z":z_power,f"a{r}{j}":1})]=sign
    equations=[derivative(f,index[v]) for v in ("x","y","z")]+[f]
    original_equations=list(equations)
    targets=["a61","a40","a30","a60"]
    units=[-1,-1,1,-1]
    solutions=[]
    for row,(target,unit) in enumerate(zip(targets,units)):
        variable=index[target]
        assert derivative(equations[row],variable)=={zero:unit}
        rest=polysum((1,zero,equations[row]),(-unit,monomial(**{target:1}),one))
        # Earlier variables were eliminated; later pivot variables are absent.
        assert all(not exponent[index[name]]
                   for exponent in rest for name in targets)
        solution=polysum((-unit,zero,rest))
        solutions.append(solution)
        equations=[substitute_linear(eq,variable,solution) for eq in equations]
        assert not equations[row]
    assert not any(equations)
    # Check the resulting polynomial inverse in all four original equations.
    for equation in original_equations:
        for target,solution in zip(targets,solutions):
            equation=substitute_linear(equation,index[target],solution)
        assert not equation
    remaining=[name for name in names if name not in targets]
    assert len(remaining)==20
    return dict(ambient_variables=len(names),independent_coefficients=len(coefficients),
                equation_order=["fx","fy","fz","f"],eliminated_coefficients=targets,
                pivot_units=units,remaining_polynomial_variables=len(remaining),
                solution_monomials=[len(solution) for solution in solutions],
                original_equations_checked=len(original_equations))

def critical():
    zero=(0,0,0)
    f={(0,0,2):1,(0,3,0):-1,(7,0,0):-1}
    g2,g3,g7={(0,0,1):2},{(0,2,0):3},{(6,0,0):7}
    x7=polysum((1,(1,0,0),g7),(-3,(0,0,1),g2),(2,(0,1,0),g3),(6,zero,f))
    assert x7=={(7,0,0):1}
    y3=polysum((1,(0,1,0),g3),(-1,(0,0,1),g2),(2,zero,x7),(2,zero,f))
    assert y3=={(0,3,0):1}
    z2=polysum((1,zero,f),(1,zero,x7),(1,zero,y3))
    assert z2=={(0,0,2):1}
    assert polysum((1,zero,z2),(-1,zero,y3),(-1,zero,x7))==f
    counts={"free":0,"2":0,"3":0,"7":0}
    support=[]
    for i,j,k in product(range(7),range(3),range(2)):
        ann=0
        for condition,value in [(k>=1,2),(j>=2,3),(i>=6,7)]:
            if condition: ann=gcd(ann,value)
        if ann==1: continue
        counts[str(ann) if ann else "free"]+=1
        support.append((i,j,k))
    assert counts==dict(free=12,**{"2":12,"3":6,"7":2})
    assert len(support)==32
    assert max(6*i+14*j+21*k for i,j,k in support)==65
    return dict(integral_generators=32,maximum_weight=65,central_summands=counts,
                fiber_length_bounds={"char_2":24,"char_3":18,"char_7":14,"others":12})

if __name__=="__main__":
    report=dict(toric=[toric(n) for n in (2,3,7)],
                cluster_syzygies=[cluster_syzygies(n) for n in (2,3,7)],
                critical_algebra=critical(),critical_unit_elimination=critical_unit_elimination(),
                distinct_cech_patterns=cech_homology.cache_info().currsize,status="PASS",
                scope="Finite exact checks; all-degree/global proofs are in the manuscript.")
    print(json.dumps(report,ensure_ascii=False,indent=2))
