#!/usr/bin/env python3
"""Finite independent check of integral Hom lattices of explicit E12 MFs.

Only checks H^0 and H^1 for twists 0,1 using Hom degrees -1..2.
All-degree statements and the interpretation as matrix factorizations are
separate mathematical inputs. Coefficients are exact integers.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("hh_unit_reducer",
    ROOT/"scripts"/"verify_e12_hh_sectors.py")
reducer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reducer)
H = 42
WEIGHTS = (6,14,21)
EXPONENTS = (7,3,2)
POTENTIAL_SIGNS = (-1,-1,1)

def parity(mask):
    return mask.bit_count() % 2

def shift(exponents, mask, degree):
    k = mask.bit_count()
    assert (degree+k) % 2 == 0
    return H*((degree+k)//2) - sum(
        WEIGHTS[i]*exponents[i] for i in range(3) if mask>>i&1)

@lru_cache(None)
def monomials(weight):
    if weight < 0:
        return ()
    answer=[]
    for c in range(weight//21+1):
        for b in range((weight-21*c)//14+1):
            rest=weight-21*c-14*b
            if rest%6==0:
                answer.append((rest//6,b,c))
    return tuple(sorted(answer))

def delta(exponents, mask):
    """Homogeneous differential from the mask in any matching degree."""
    for i in range(3):
        sign = (-1)**((mask & ((1<<i)-1)).bit_count())
        power = [0,0,0]
        if mask>>i&1:  # contraction by t_i^{a_i}
            power[i] = exponents[i]
        else:         # wedge by sign_i*t_i^{n_i-a_i}
            power[i] = EXPONENTS[i]-exponents[i]
            sign *= POTENTIAL_SIGNS[i]
        yield mask^(1<<i),tuple(power),sign

def add_exponents(a,b):
    return tuple(x+y for x,y in zip(a,b))

def hom_basis(source, target, degree, twist):
    answer=[]
    for sm in range(8):
        r=parity(sm)
        ss=shift(source,sm,r)
        for tm in range(8):
            if parity(tm)!=(r+degree)%2:
                continue
            ts=shift(target,tm,r+degree)+twist
            answer.extend((sm,tm,a) for a in monomials(ts-ss))
    return sorted(answer)

def hom_complex(source,target,twist):
    degrees=(-1,0,1,2)
    bases={q:hom_basis(source,target,q,twist) for q in degrees}
    indices={q:{v:i for i,v in enumerate(bs)} for q,bs in bases.items()}
    d={}
    for q in degrees[:-1]:
        mat={}
        for j,(sm,tm,a) in enumerate(bases[q]):
            column={}
            # target differential after f
            for nt,b,sign in delta(target,tm):
                row=indices[q+1][(sm,nt,add_exponents(a,b))]
                column[row]=column.get(row,0)+sign
            # minus (-1)^q f after source differential
            for i in range(3):
                ns=sm^(1<<i)
                target_terms=[(n,b,s) for n,b,s in delta(source,ns) if n==sm]
                assert len(target_terms)==1
                _,b,sign=target_terms[0]
                row=indices[q+1][(ns,tm,add_exponents(a,b))]
                column[row]=column.get(row,0)-(1 if q % 2 == 0 else -1)*sign
            mat[j]={row:c for row,c in column.items() if c}
            assert all(type(c) is int for c in mat[j].values())
        d[q]=mat
    for q in (-1,0):
        for col in d[q].values():
            result={}
            for j,c in col.items():
                for i,b in d[q+1][j].items():
                    result[i]=result.get(i,0)+c*b
            assert not any(result.values())
    # Reverse degrees to a homological chain complex for exact unit reduction.
    chain=[{i:{} for i in range(len(bases[2]))},d[1],d[0],d[-1]]
    with redirect_stdout(StringIO()):
        residual,_,pivots,maxentry=reducer.unit_reduce(chain,homology_degree=1)
    assert not any(col for mat in residual for col in mat.values())
    return {
        "ranks": [len(bases[q]) for q in degrees],
        "H0":len(residual[2]),"H1":len(residual[1]),
        "unit_cancellations":len(pivots),"max_entry":maxentry,
    }

def interval_data(n,i,j):
    return {
       0:range(max(0,j-i),min(j,n-i)),
       1:range(max(-i,j-n),min(0,j-i)),
    }

def interval_prediction(source,target,twist):
    answer=[]
    ranges=[interval_data(n,i,j) for n,i,j in
            zip(EXPONENTS,source,target)]
    for eps in product((0,1),repeat=3):
        for aa in product(*(ranges[i][eps[i]] for i in range(3))):
            weight=sum(a*w for a,w in zip(aa,WEIGHTS))
            if (weight-twist)%42==0:
                ell=(weight-twist)//42
                answer.append((2*ell+sum(eps),eps,aa))
    return answer


def clifford_matrices():
    # Integral 16x16 matrices on the exterior algebra of four generators.
    size=16
    eps=[]; iota=[]
    for i in range(4):
        e=[[0]*size for _ in range(size)]
        c=[[0]*size for _ in range(size)]
        for mask in range(size):
            sign=1 if (mask & ((1<<i)-1)).bit_count()%2==0 else -1
            if mask>>i&1:
                c[mask^(1<<i)][mask]=sign
            else:
                e[mask^(1<<i)][mask]=sign
        eps.append(e); iota.append(c)
    return eps, iota

def check_clifford_relations():
    eps, iota = clifford_matrices()
    size = 16
    def anticommutator(a,b):
        ab=reducer.matrix_product(a,b); ba=reducer.matrix_product(b,a)
        return [[ab[i][j]+ba[i][j] for j in range(size)] for i in range(size)]
    zero=[[0]*size for _ in range(size)]
    for i in range(4):
        for j in range(4):
            assert anticommutator(eps[i],eps[j])==zero
            assert anticommutator(iota[i],iota[j])==zero
            desired=[[int(i==j and r==c) for c in range(size)] for r in range(size)]
            assert anticommutator(iota[i],eps[j])==desired
    return "PASS: 48 exact integral Clifford matrix identities"

def main():
    clifford=check_clifford_relations()
    objects=[(i,j,1) for i in range(1,7) for j in range(1,3)]
    summary=[]
    for twist in (0,1):
        pairs=[]
        for source in objects:
            for target in objects:
                pred=interval_prediction(source,target,twist)
                desired = [(0,(0,0,0),(0,0,0))] if (
                    twist==0 and all(a>=b for a,b in zip(source,target))) else (
                    [(1,(1,1,1),(-1,-1,-1))] if (
                    twist==1 and all(a<=b for a,b in zip(source,target))) else [])
                assert pred==desired, (source,target,twist,pred,desired)
                got=hom_complex(source,target,twist)
                assert (got["H0"],got["H1"])==(
                    int(bool(desired) and twist==0),
                    int(bool(desired) and twist==1)), (source,target,twist,got)
                pairs.append({"source":source,"target":target,**got})
        summary.append({
          "twist":twist,"pairs":len(pairs),
          "sum_H0":sum(p["H0"] for p in pairs),
          "sum_H1":sum(p["H1"] for p in pairs),
          "maximum_chain_dimension":max(max(p["ranks"]) for p in pairs),
          "maximum_entry_during_cancellation":max(p["max_entry"] for p in pairs),
          "total_unit_cancellations":sum(p["unit_cancellations"] for p in pairs),
        })
        print(summary[-1],flush=True)
    output={"coefficient_ring":"Z","objects":12,"checked_hom_degrees":[0,1],
            "complex_window":[-1,2],"twists":summary,
            "all_degree_interval_predictions":"PASS",
            "all_differential_squares":"PASS",
            "clifford_relations":clifford,
            "formal_proof_assistant_used":False}
    (ROOT/"build").mkdir(exist_ok=True)
    (ROOT/"build"/"ams_central_mf_check.json").write_text(json.dumps(output,indent=2)+"\n")
    print("PASS")
if __name__=="__main__":
    main()
