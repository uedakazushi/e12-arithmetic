"""Top-stratum oriented incidence checks for GS 2511.04498v1 section 7.
Each orientation has the inward pointing normal at the end.
These are checks on real parameters only, not on moduli of maps.
"""
from itertools import permutations, product

def determinant(matrix):
    if not matrix:
        return 1
    return sum((-1)**j * v * determinant([r[:j]+r[j+1:] for r in matrix[1:]])
               for j,v in enumerate(matrix[0]))

t, theta, phi = (1,0,0), (0,1,0), (0,0,1)
sectors = {
    "S_vee": [t,phi,(0,-1,0)],
    "U_vee": [t,theta,phi],
    "H2wedge_B": [t,(0,1,1),(0,0,-1)],
    "OCwedge_J": [phi,theta,(-1,0,0)],
}
signs = {name:determinant(rows) for name, rows in sectors.items()}
assert signs == dict(S_vee=1,U_vee=1,H2wedge_B=-1,OCwedge_J=1)
print(signs)

# theta,phi are between a fixed cut 0 and 1. Move base to delta.
def sector(cut,theta,phi):
    return int((phi-cut)%4 < (theta-cut)%4)
for delta,th,ph in permutations((1,2,3)):
    assert sector(0,th,ph)-sector(delta,th,ph)==(ph<delta)-(th<delta)
print("All six interior cyclic orders checked.")

# delta H1, H2 as in (29),(30), but use the full d=b+uB Hom differential.
# normalize delta H3 so the seam S is cancelled, delta H4 so U is cancelled.
# unknown coefficients of u H2 B (in H3), u O J, u D(O).
solutions = [(b,a,c) for b,a,c in product((1,-1),repeat=3)
             if (1+b,a+1,c+1) == (0,0,0)]
assert solutions == [(-1,-1,-1)]
print('Boundary-square test',solutions)
