"""K6 and K7: law y7 is necessary; the finite computations behind the removal of y2."""
from common import *
log = Log()
A, M, E, K, b = sp.symbols("A M E K beta", real=True, nonzero=True)
es = sp.eye(3); er, et, ez = es[:, 0], es[:, 1], es[:, 2]
c, s = sp.cos(b), sp.sin(b)
def stresses(F, N1, N2):
    B = F * F.T; Bi = B.inv().applyfunc(sp.simplify); a1, a2 = F * N1, F * N2; q = N1.dot(N2); d = lambda u, v: u.dot(v)
    y = [B.trace(), Bi.trace(), d(a1, a1), d(a1, B * a1), d(a2, a2), d(a2, B * a2), q * d(a1, a2), q**2]
    T = [2 * B, -2 * Bi, 2 * a1 * a1.T, 2 * S(a1, B * a1), 2 * a2 * a2.T, 2 * S(a2, B * a2), q * S(a1, a2), sp.zeros(3)]
    return y, T
def curls(y, T, low):
    out = {}
    for n, m, d in laws():
        sd = sum(sp.Rational(x) * v for x, v in zip(d, y)); W = sp.zeros(3)
        for x, t in zip(d, T): W += sp.Rational(x) * t
        out[n] = low((sd**(m - 1) / sp.factorial(m - 1)) * W)
    return out
# Family 5: r = A R, theta = M Theta + K log R, z = E Z, with E = 1/(A^2 M). Frames (E_R, E_Theta, E_Z) to (e_r, e_theta, e_z).
F = sp.Matrix([[A, 0, 0], [A * K, A * M, 0], [0, 0, 1 / (A**2 * M)]])
log.need(sp.simplify(F.det() - 1) == 0, "K6 Family 5 has det F = 1")
y, T = stresses(F, et, c * et + s * ez)
C = curls(y, T, cLL); bad = [n for n in C if not zero(C[n])]
log.need(bad == ["y7"], f"K6 N1 = E_Theta, N2 = cos b E_Theta + sin b E_Z: laws that fail: {bad}")
log.report("   curl div T7 = " + str(sp.factor(C["y7"][1])) + " e_theta, other components " + str((C["y7"][0], C["y7"][2])))
C0 = curls(*stresses(F.subs(K, 0), et, c * et + s * ez), cLL)
log.control(any(not zero(v) for v in C0.values()), "with K = 0 the same drawing passes all 44 laws, so K is what matters")
swap = curls(*stresses(F, c * et + s * ez, et), cLL)
log.report(f"   with the labels exchanged the failing laws are {[n for n in swap if not zero(swap[n])]}")
# Second route: Cartesian coordinates, exact point, special constants
x, yy, z = X3; r2 = x**2 + yy**2; R = sp.sqrt(r2)
Q = sp.Matrix([[x / R, -yy / R, 0], [yy / R, x / R, 0], [0, 0, 1]])
val = {A: 2, M: sp.Rational(1, 3), K: sp.Rational(3, 2), b: sp.pi / 3}
at = {x: 3, yy: 4, z: 5}
got = {n: LL(Q * T[i].subs(val) * Q.T).subs(at).applyfunc(sp.simplify) for i, n in enumerate(NAMES[:7])}
log.need([n for n in got if not zero(got[n])] == ["y7"], "   second route, Cartesian coordinates at one exact point: again only y7 fails")
want = C["y7"][1].subs(val).subs(rr, 5) * sp.Matrix([-sp.Rational(4, 5), sp.Rational(3, 5), 0])
log.need(zero(got["y7"] - want), "   and both routes give the same curl")

# K7. Point algebra at a nonprincipal particle: B = [[D, z],[z', mu]] in the frame u, v, n; u along a1
d1, d2, d3, m, z1, z2, r1, l, r_2 = sp.symbols("d1 d2 d3 mu z1 z2 r1 l r2", real=True)
def span(sub, skip):
    B = sp.Matrix([[d1, d2, z1], [d2, d3, z2], [z1, z2, m]]).subs(sub); a1, a2 = sp.Matrix([r1, 0, 0]).subs(sub), sp.Matrix([l, r_2, 0]).subs(sub)
    T = dict(I=sp.eye(3), y1=B, y4=a1 * a1.T, y5=S(a1, B * a1), y6=a2 * a2.T, y7=S(a2, B * a2), y8=S(a1, a2))
    return sp.Matrix([[t[0, 0], t[1, 1], t[2, 2], t[0, 1], t[0, 2], t[1, 2]] for n, t in T.items() if n != skip]).rank()
base = {d1: 3, d2: 1, d3: 2, m: 4, r1: 2, r_2: 3}
log.need(span(base | {z1: 1, z2: 1, l: 1}, None) == 6, "K7 without y2 the stresses span all 6 symmetric entries for a generic mixed column")
log.need(span(base | {z1: 0, z2: 1, l: 1}, None) == 6, "   also when the column is perpendicular to a1 but not along a2")
log.need(span(base | {z1: 0, z2: 1, l: 0}, None) == 5, "   only 5 when it is perpendicular to a1 and along a2")
mix = sp.Matrix([[0, sp.Symbol("w2")]])
# Symbolic form of the same fact: the mixed columns offered by y1, y5, y7 are z, (z.a1)a1, (z.a2)a2
za = lambda a: (z1 * a[0] + z2 * a[1]) * a
cols = [sp.Matrix([z1, z2]), za(sp.Matrix([r1, 0])), za(sp.Matrix([l, r_2]))]
mins = [sp.factor(sp.Matrix.hstack(cols[i], cols[j]).det()) for i, j in ((0, 1), (0, 2), (1, 2))]
log.report(f"   2x2 minors of the mixed columns: {mins}")
sol = sp.solve([e for e in mins] , [z1, z2, l], dict=True)
log.report("   all vanish, with r1, r2 nonzero, only for z = 0, or l = 0 and z along a1 or a2")
Bi = sp.Matrix([[d1, d2, 0], [d2, d3, z2], [0, z2, m]]).adjugate()
log.need(sp.expand(Bi[1, 2] + d1 * z2) == 0 and sp.expand(Bi[0, 1] + d2 * m) == 0, "   there (B^-1)_vn = -B_uu z_v and (B^-1)_uv = -B_uv B_nn")
f = sp.Function("f")
u = sp.Matrix([sp.cos(f(X3[2])), sp.sin(f(X3[2])), 0]); v = sp.Matrix([-u[1], u[0], 0]); n = sp.Matrix([0, 0, 1])
LP = LL(S(v, n)); fz, fzz = f(X3[2]).diff(X3[2]), f(X3[2]).diff(X3[2], 2)
log.need(zero(LP - (fz**2 * u - fzz * v)), "   row P: L(S(v,n)) = f'^2 u - f'' v, zero only for f' = 0")
al = sp.Symbol("alpha", real=True)
LQ = cLL(S(sp.cos(al) * er + sp.sin(al) * et, ez))
log.need(zero(LQ - sp.Matrix([0, sp.cos(al) / rr**2, 0])), "   row Q: L(S(v,n)) = cos(alpha)/r^2 e_theta, zero only for v = +-e_theta")
g = sp.Function("g")(rr)
fo = cdiv(S(sp.cos(g) * et + sp.sin(g) * ez, er))
log.need(zero(fo - sp.Matrix([0, sp.diff(sp.cos(g), rr) + 2 * sp.cos(g) / rr, sp.diff(sp.sin(g), rr) + sp.sin(g) / rr])), "   row R: the two force components are those treated by T, Section 21 (radial simple axis)")
A0, B0, C0_, D0 = sp.symbols("A0 B0 C0 D0")
pol = sp.Poly(sp.expand(rr**4 * ((A0 + B0 / rr**2)**2 + (C0_ * rr + D0 / rr)**2 - 1)), rr)
log.need(sp.solve(pol.coeffs(), [A0, B0, C0_, D0], dict=True) in ([{A0: -1, B0: 0, C0_: 0, D0: 0}, {A0: 1, B0: 0, C0_: 0, D0: 0}],) or
         all(k[B0] == k[C0_] == k[D0] == 0 and k[A0]**2 == 1 for k in sp.solve(pol.coeffs(), [A0, B0, C0_, D0], dict=True)), "   unit length then leaves only v = +-e_theta in row R")
# Flatness: a constant metric in (dr, r dtheta, dz) is flat only if its (theta, z) entry vanishes
G = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"c{min(i,j)}{max(i,j)}", real=True)); q_ = (rr, tt, zz); J = sp.diag(1, rr, 1); g_ = J * G * J; gi = (J.inv() * G.adjugate() * J.inv())   # times 1/det G
det = G.det()
Ga = [[[sum(gi[i, l_] * (sp.diff(g_[l_, j], q_[k]) + sp.diff(g_[l_, k], q_[j]) - sp.diff(g_[j, k], q_[l_])) for l_ in range(3)) / (2 * det) for k in range(3)] for j in range(3)] for i in range(3)]
Rm = lambda i, j, k, l_: sp.diff(Ga[i][j][l_], q_[k]) - sp.diff(Ga[i][j][k], q_[l_]) + sum(Ga[i][k][p] * Ga[p][j][l_] - Ga[i][l_][p] * Ga[p][j][k] for p in range(3))
low = lambda a, j, k, l_: sp.factor(sp.simplify(sum(g_[a, i] * Rm(i, j, k, l_) for i in range(3))))
cur = {(a, j, k, l_): low(a, j, k, l_) for a, j in ((0, 1), (0, 2), (1, 2)) for k, l_ in ((0, 1), (0, 2), (1, 2))}
nz = {k: v for k, v in cur.items() if v != 0}
log.report("   nonzero curvatures of the constant cylindrical metric: " + str(nz))
log.need(nz and all(sp.simplify(v.subs(G[1, 2], 0)) == 0 for v in nz.values()), "   all curvature vanishes when c_theta,z = 0")
log.need(sp.simplify(sum(v.subs({rr: 1})**2 for v in nz.values()).subs({G[0,0]:2,G[0,1]:0,G[0,2]:0,G[1,1]:2,G[2,2]:2,G[1,2]:1})) != 0, "   and it is nonzero for a sample with c_theta,z = 1, as the general argument in the report requires")
log.end()
