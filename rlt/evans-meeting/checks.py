#!/usr/bin/env python3
"""Exact checks behind the statements in BRIEF.md. SymPy only.

    python checks.py PATH/TO/Incompressible_Monoclinic_Classification/research/laws44.tsv
"""
import csv, sys
import sympy as S

def need(ok, text):
    if not ok:
        sys.exit("FAILED " + text)
    print("ok  " + text)

# 1. Finite lists. laws44.tsv: degree m, then the coefficients of a linear form d; the law is d^m/m!.
y = S.symbols("y1 y2 y4 y5 y6 y7 y8 y9")
rows = list(csv.reader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"))[1:]
laws = [(int(r[0]), S.expand(sum(S.Rational(c) * v for c, v in zip(r[1:], y)) ** int(r[0]))) for r in rows]
def rank(polys):
    monomials = sorted({m for p in polys for m in S.Poly(p, *y).monoms()})
    return S.Matrix([[S.Poly(p, *y).coeff_monomial(m) for m in monomials] for p in polys]).rank()
counts = {d: (sum(k == d for k, _ in laws), rank([p for k, p in laws if k == d])) for d in (1, 2, 3)}
need(counts == {1: (7, 7), 2: (19, 15), 3: (18, 18)}, f"44 laws, (count, rank) by degree {counts}: total rank 40")
Z, H, K = y[0], y[2] - y[4], y[6]
sq = lambda f: S.expand(f ** 2)
relations = [sq(H + K) + sq(H - K) - 2 * sq(H) - 2 * sq(K), sq(Z + H) + sq(Z - H) - 2 * sq(Z) - 2 * sq(H),
             sq(Z + K) + sq(Z - K) - 2 * sq(Z) - 2 * sq(K),
             sq(Z + H + K) - sq(Z + H) - sq(Z + K) - sq(H + K) + sq(Z) + sq(H) + sq(K)]
need(all(S.expand(r) == 0 for r in relations), "four linear relations among the squares of Z, H, K and their sums")
quad = [p for k, p in laws if k == 2]
drop = [sq(H - K), sq(Z - H), sq(Z - K), sq(Z + H + K)]
need(all(p in quad for p in drop), "the squares of H-K, Z-H, Z-K, Z+H+K are entries of the list")
need(rank([p for k, p in laws if not (k == 2 and p in drop)]) == 40, "the other 40 laws span all 44")
X, Y, s, j = y[0], y[1], y[2], y[3]
iso = [X, Y, (X**2 - Y**2) / 2, X * Y, (X**3 - 3 * X * Y**2) / 6, (3 * X**2 * Y - Y**3) / 6]
sixteen = iso + [s, s**2, s**3, X * s, X * s**2, X**2 * s, j, j**2, X * j, X * j**2]
need(rank(sixteen) == 16, "the 16 transverse laws are linearly independent")
base = [p for _, p in laws]
inside = [str(p) for p in sixteen if rank(base + [S.expand(p)]) == 40]
need(inside == ["y1", "y2", "y4", "y5"], f"with N = N1, only the linear laws {inside} of the 16 lie in the span of the 44")

# 2. Restriction. C in an orthonormal frame with N1 = e1, N2 = q e1 + r e2, r^2 = 1 - q^2, normal n = e3.
c11, c12, c22, k1, k2, c33, q, r = S.symbols("c11 c12 c22 k1 k2 c33 q r")
C = S.Matrix([[c11, c12, k1], [c12, c22, k2], [k1, k2, c33]])
N1, N2, n = S.Matrix([1, 0, 0]), S.Matrix([q, r, 0]), S.Matrix([0, 0, 1])
form = lambda a, M, b: (a.T * M * b)[0]
zero = lambda e: S.simplify(S.expand(S.expand(e).subs(r, S.sqrt(1 - q**2)))) == 0
C2 = C * C
I4, I5, I6, I7 = form(N1, C, N1), form(N1, C2, N1), form(N2, C, N2), form(N2, C2, N2)
m = form(N1, C, N2)                      # = y8/q
t1, t2 = C.trace(), C2.trace()           # t2 = y1^2 - 2 y2, since tr C^-1 = (t1^2 - t2)/2 when det C = 1
need(S.expand(C.adjugate().trace() - (t1**2 - t2) / 2) == 0, "tr adj C = ((tr C)^2 - tr C^2)/2")
G, P = S.Matrix([[1, q], [q, 1]]), S.Matrix([[I4, m], [m, I6]])
P2 = P * G.inv() * P
nCn = t1 - (G.inv() * P).trace()
kk = (t2 - (G.inv() * P2).trace() - nCn**2) / 2
cross = P2[0, 1] + ((I5 - P2[0, 0]) + (I7 - P2[1, 1]) - (1 - q**2) * kk) / (2 * q)
need(zero(cross - form(N1, C2, N2)), "N1.C^2 N2 is a function of the eight readings for 0 < q < 1")
need(zero(nCn - form(n, C, n)) and zero(nCn**2 + kk - form(n, C2, n)), "so are n.C n and n.C^2 n for the normal n")

# 3. Concentric spheres, undeformed body: e_phi (meridians), e_theta (circles), e_r.
x1, x2, x3 = v = S.symbols("x y z", positive=True)
R, rho = S.sqrt(x1**2 + x2**2 + x3**2), S.sqrt(x1**2 + x2**2)
er = S.Matrix(v) / R
et = S.Matrix([-x2, x1, 0]) / rho
ep = et.cross(er)
div = lambda T: S.Matrix([sum(S.diff(T[i, k], v[k]) for k in range(3)) for i in range(3)])
grad = lambda p: S.Matrix([S.diff(p, a) for a in v])
curl = lambda f: S.Matrix([S.diff(f[2], x2) - S.diff(f[1], x3), S.diff(f[0], x3) - S.diff(f[2], x1),
                           S.diff(f[1], x1) - S.diff(f[0], x2)])
same = lambda a, b: all(S.simplify(e) == 0 for e in a - b)
need(same(div(ep * ep.T), grad(S.log(rho / R**2))), "meridians: div(N N) = grad log(rho/R^2)")
need(same(div(et * et.T), grad(-S.log(rho))), "circles of latitude: div(N N) = grad(-log rho)")
need(same(div(er * er.T), grad(2 * S.log(R))), "radii: div(N N) = grad(2 log R)")
w = curl(div(ep * et.T + et * ep.T))
need(S.simplify(w.dot(w) - 4 / R**4) == 0, "mixed dyad: |curl div| = 2/R^2, so this third test fails everywhere")
print("all checks passed")
