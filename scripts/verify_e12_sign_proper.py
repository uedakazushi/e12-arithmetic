"""Certify all seven-object deletions by exact Hochschild primitives."""
import verify_e12_sign_window as calc

verts = (0, 1, 6, 7, 14, 15, 20, 21)
for missing in verts:
    calc.WINDOW = tuple(j for j in verts if j != missing)
    f = calc.solve()
    for row, v in calc.equations():
        assert sum(k*f.get(i, 0) for i, k in row.items()) == v
    print("delete", missing+1, "=> 2 mu^4 = B_f with", len(f), "terms")
