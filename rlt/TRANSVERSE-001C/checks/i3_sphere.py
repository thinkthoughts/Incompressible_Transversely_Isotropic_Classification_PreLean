"""K8, K9, K10: spherical layouts, their equation, and counts of free derivatives."""
from itertools import combinations_with_replacement as cwr
from common import *
log = Log()
R, P_, Q_ = sp.symbols("R Phi Theta", positive=True)             # radius, colatitude, azimuth
sP, cP, sQ, cQ = sp.sin(P_), sp.cos(P_), sp.sin(Q_), sp.cos(Q_)
eR, eP, eQ = sp.Matrix([sP * cQ, sP * sQ, cP]), sp.Matrix([cP * cQ, cP * sQ, -sP]), sp.Matrix([-sQ, cQ, 0])
FR = ((eR, 1, R), (eP, R, P_), (eQ, R * sP, Q_))
D = lambda f, j: sum(e[j] * sp.diff(f, q) / h for e, h, q in FR)   # Cartesian derivative by the chain rule
sdiv = lambda T: sp.Matrix([sum(D(T[i, k], k) for k in range(3)) for i in range(3)])
scurl = lambda f: sp.Matrix([D(f[2], 1) - D(f[1], 2), D(f[0], 2) - D(f[2], 0), D(f[1], 0) - D(f[0], 1)])
comp = lambda f: [sp.simplify(sp.expand_trig(sp.expand(f.dot(e)))) for e in (eR, eP, eQ)]
psi = sp.Function("psi")(R, P_, Q_)
N = sp.cos(psi) * eP + sp.sin(psi) * eQ; M = eR.cross(N)
log.need(zero((N * N.T + M * M.T + eR * eR.T - sp.eye(3)).applyfunc(sp.simplify)), "K8 the three dyads of the frame add up to the identity")
log.need(zero((sdiv(eR * eR.T) - 2 * eR / R).applyfunc(sp.simplify)), "   div(eR eR) = grad(2 log R)")
f = comp(sdiv(N * N.T))
w1, w2 = sp.diff(psi, P_), (sp.diff(psi, Q_) + cP) / sP            # turning rate of N along e_Phi, e_Theta on the unit sphere
c, s = sp.cos(psi), sp.sin(psi)
wN, wM = c * w1 + s * w2, -s * w1 + c * w2
al = [wN * (-s) + wM * c, wN * c + wM * s]                          # components of the one-form on the unit sphere
log.need(zero(f[0] + 1 / R) and all(zero(sp.expand_trig(R * f[i + 1] - al[i])) for i in (0, 1)), "   div(NN) = -eR/R + (1/R)[w(N) M + w(M) N], w the turning rate: no derivative in R enters")
p = sp.Function("p")(P_, Q_)
p1, p2 = sp.diff(p, P_), sp.diff(p, Q_) / sP
pN, pM = c * p1 + s * p2, -s * p1 + c * p2
log.need(zero(sp.expand(al[0] * c + al[1] * s - wM)) and zero(sp.expand(-al[0] * s + al[1] * c - wN)), "   so dp = alpha reads p_N = w(M), p_M = w(N): (N+M)(p - psi) and (N-M)(p + psi) are given functions")
# Integrability: solve for the derivatives of psi and equate the mixed ones
g1 = -s * pN + c * pM                                             # w(e_Phi)   from w(N) = p_M, w(M) = p_N
g1 = sp.expand(c * pM - s * pN); g2 = sp.expand(s * pM + c * pN)
psP, psQ = g1, sP * g2 - cP
mix = sp.diff(psP, Q_) - sp.diff(psQ, P_)
mix = mix.subs(sp.diff(psi, P_), psP).subs(sp.diff(psi, Q_), psQ)
h11 = sp.diff(p, P_, 2); h22 = sp.diff(p, Q_, 2) / sP**2 + cP / sP * p1; h12 = (sp.diff(p, P_, Q_) - cP / sP * sp.diff(p, Q_)) / sP
dH = sp.cos(2 * psi) * (h11 - h22) + sp.sin(2 * psi) * 2 * h12
ident = 2 * (p1**2 + p2**2) + dH
t = sp.Symbol("t")
chk = sp.simplify(sp.expand(sp.expand_trig((mix / sP + ident + 1).subs(psi, t))))
chk2 = sp.simplify(sp.expand(sp.expand_trig((mix / sP - ident - 1).subs(psi, t))))
log.need(chk == 0 or chk2 == 0, "   integrability is exactly 2|grad p|^2 + Hess p(N,N) - Hess p(M,M) = -1 on the unit sphere")
log.control(sp.simplify(sp.expand(sp.expand_trig((mix / sP + ident - 1).subs(psi, t)))) == 0 or sp.simplify(sp.expand(sp.expand_trig((mix / sP - ident + 1).subs(psi, t)))) == 0, "the same identity with +1 on the right is false")
for name, ang, pot in (("meridians", 0, sp.log(sP)), ("circles of latitude", sp.pi / 2, -sp.log(sP))):
    A = [sp.simplify(a.subs(psi, ang).doit()) for a in al]
    log.need(zero(A[0] - sp.diff(pot, P_)) and zero(A[1]) and zero(sp.trigsimp((ident + 1).subs(p, pot).doit().subs(psi, ang))), f"   {name}: potential {pot}, and the identity holds")
# Independent route, plane: same computation with zero curvature
x1, x2 = sp.symbols("x1 x2"); q = sp.Function("q")(x1, x2); ps = sp.Function("psi")(x1, x2); cc, ss = sp.cos(ps), sp.sin(ps)
q1, q2 = sp.diff(q, x1), sp.diff(q, x2); qN, qM = cc * q1 + ss * q2, -ss * q1 + cc * q2
a1, a2 = cc * qM - ss * qN, ss * qM + cc * qN
m0 = (sp.diff(a1, x2) - sp.diff(a2, x1)).subs(sp.diff(ps, x1), a1).subs(sp.diff(ps, x2), a2)
id0 = 2 * (q1**2 + q2**2) + sp.cos(2 * ps) * (sp.diff(q, x1, 2) - sp.diff(q, x2, 2)) + sp.sin(2 * ps) * 2 * sp.diff(q, x1, x2)
log.need(any(sp.simplify(sp.expand(sp.expand_trig((m0 + k * id0).subs(ps, t)))) == 0 for k in (1, -1)), "   in the plane the right side is 0, so p constant is allowed and the direction may then change from plane to plane")

# K9. Stronger statements
a = sp.Symbol("alpha", real=True)
lox = comp(scurl(sdiv((sp.cos(a) * eP + sp.sin(a) * eQ) * (sp.cos(a) * eP + sp.sin(a) * eQ).T)))
log.need(zero(sum(v**2 for v in lox) - sp.sin(2 * a)**2 / R**4), f"K9 X3.1 loxodromes: curl {lox}, size |sin 2a|/R^2")
b = sp.Symbol("beta", real=True); er, et, ez = sp.eye(3)[:, 0], sp.eye(3)[:, 1], sp.eye(3)[:, 2]
cone = lambda v: cLL(v * v.T)
T1, T2, nn = et, sp.cos(b) * er + sp.sin(b) * ez, -sp.sin(b) * er + sp.cos(b) * ez
log.need(zero(cone(T1)) and zero(cone(T2) - sp.Matrix([0, sp.sin(b) * sp.cos(b) / rr**2, 0])) and zero(cone(T2) + cone(nn)), "   X3.2 cones: E_Theta passes, the perpendicular tangent has curl sin b cos b / r^2, the normal the opposite")
G = sp.Function("G")(R)
v1 = scurl(sdiv(G * N * N.T)); v0 = scurl(sdiv(N * N.T))
cr = comp(v1 - G * v0)
log.need(zero(cr[0]) and zero(sp.expand_trig(cr[1] + sp.diff(G, R) / R * al[1])) and zero(sp.expand_trig(cr[2] - sp.diff(G, R) / R * al[0])), "   X3.4 L(G(R) NN) - G L(NN) = (G'/R) eR x alpha for every tangent field")
kill = sp.simplify(sp.diff((0 * P_), Q_) - sp.diff(-cP, P_))
log.need(sp.simplify(kill / sP) in (1, -1), "   alpha = 0 would need d(turning rate) = 0, but its curl is the curvature, of size 1")
E3 = LL(S(sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0])))
cp = comp(scurl(sdiv(S(eP, eQ))))
log.need(zero(sum(v**2 for v in cp) - 4 / R**4), "   X3.3 coupling of meridians and circles: size 2/R^2")
# Second route in Cartesian coordinates at an exact point
x, y, z = X3; rh = sp.sqrt(x**2 + y**2); RR = sp.sqrt(x**2 + y**2 + z**2); pt = {x: 2, y: 3, z: 6}
e_r = sp.Matrix([x, y, z]) / RR; e_t = sp.Matrix([-y, x, 0]) / rh; e_p = e_t.cross(e_r); th = sp.pi / 6
lx = sp.cos(th) * e_p + sp.sin(th) * e_t
L6 = LL(lx * lx.T).subs(pt).applyfunc(sp.simplify)
log.need(sp.simplify(L6.dot(L6) - sp.Rational(3, 4) / 7**4) == 0, "   second route, Cartesian at (2,3,6), angle 30 degrees: size sin 60 / 49")
w = sp.Matrix([x, y, z / 2]); nrm = w / sp.sqrt(w.dot(w)); tt_ = e_t; mm = nrm.cross(tt_)
log.need(zero(LL(tt_ * tt_.T).subs(pt)), "   on ellipsoids of revolution the circles still pass")
log.control(zero(LL(mm * mm.T).subs(pt).applyfunc(sp.simplify)), "but their perpendicular tangent fails there: completion is special to the sphere")

# K10. Free derivatives of each order: kernel of the principal part. Frame N1, N2, N3 = axes, by rotation invariance.
def free(k, dyads, axes):
    xi = sp.symbols("k1 k2 k3"); I = sp.eye(3)
    mon = lambda d: list(cwr(range(3), d))
    if k < 2: return len(axes) * len(mon(k))
    cols, eqs = [], {}
    xv = sp.Matrix(xi); sym = []
    for ax in axes:
        col = []
        for i in dyads:
            d = I[:, ax].cross(I[:, i]); T = S(d, I[:, i]); col += list(xv.cross(T * xv))
        sym.append([sp.Poly(e, *xi) for e in col])
    # derivative of order k: unknowns u_{ax,m}, |m| = k. Equation for each multi-index of order k-2.
    idx = {(ax, m): n for n, (ax, m) in enumerate((ax, m) for ax in range(len(axes)) for m in mon(k))}
    rows = []
    for n in mon(k - 2):
        for e in range(3 * len(dyads)):
            row = [0] * len(idx)
            for ax in range(len(axes)):
                for ex, co in sym[ax][e].terms():
                    if co == 0: continue
                    m = tuple(sorted(n + sum(((i,) * ex[i] for i in range(3)), ())))
                    row[idx[ax, m]] += int(co)
            rows.append(row)
    return len(idx) - rank_mod(rows)
K = 9
line = [free(k, (0,), (1, 2)) for k in range(K + 1)]; frame = [free(k, (0, 1, 2), (0, 1, 2)) for k in range(K + 1)]
import math
known = [3 * math.comb(k + 2, 2) - 1 for k in range(K + 1)]
cum = lambda v: [sum(v[:k + 1]) for k in range(len(v))]
log.report(f"K10 free derivatives of order 0..{K}: single line {line}, orthonormal frame {frame}")
log.report(f"   cumulative: frame at most {cum(frame)}")
log.report(f"   single line, exact number from Theorem T14.2: {known}")
log.need(all(a >= b for a, b in zip(cum(line), known)), "   consistency: the bound for the single line is not below its exact number")
first = next((k for k in range(K + 1) if cum(frame)[k] < known[k]), None)
log.need(first is not None, f"   from order {first} on the frames have fewer parameters than the lines, so some passing line has no passing completion")
log.end()
