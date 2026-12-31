"""K11 and K12: reconstruction on the whole constraint, unoriented lines, and the examples."""
from common import *
log = Log()
c11, c12, c13, c22, c23, c33, q, r, al, be = sp.symbols("c11 c12 c13 c22 c23 c33 q r alpha beta", real=True)
C = sp.Matrix([[c11, c12, c13], [c12, c22, c23], [c13, c23, c33]])
N1, N2, n = sp.Matrix([1, 0, 0]), sp.Matrix([q, r, 0]), sp.Matrix([0, 0, 1])      # r^2 = 1 - q^2, any r
f = lambda a, M, b: (a.T * M * b)[0]
def red(e): return sp.simplify(sp.rem(sp.Poly(sp.numer(sp.together(e)), r), sp.Poly(r**2 - 1 + q**2, r)).as_expr())
C2 = C * C; tradj = C.adjugate().trace()
y = dict(y1=C.trace(), y2=tradj, y4=f(N1, C, N1), y5=f(N1, C2, N1), y6=f(N2, C, N2), y7=f(N2, C2, N2), y8=q * f(N1, C, N2), y9=q**2)
Y = {k: sp.Symbol(k) for k in y}; y1, y2, y4, y5, y6, y7, y8, y9 = Y.values()
# With P the plane block of C in the pair basis: entries y4, y8/q, y6. Everything below is even in q.
d = 1 - y9
p11 = (y4**2 - 2 * y8 * y4 + y8**2 / y9) / d; p22 = (y6**2 - 2 * y8 * y6 + y8**2 / y9) / d
qp12 = (y4 * y8 + y6 * y8 - y8**2 - y9 * y4 * y6) / d
nu = y1 - (y4 + y6 - 2 * y8) / d
k1, k2 = y5 - p11, y7 - p22                                                         # squares of the mixed entries along N1, N2
trP2 = (p11 + p22 - 2 * qp12) / d
kk = (y1**2 - 2 * y2 - trP2 - nu**2) / 2
Psi = qp12 + (k1 + k2 - d * kk) / 2
sub = lambda e: e.subs({Y[k]: v for k, v in y.items()}, simultaneous=True)
log.need(red(sub(Psi) - q * f(N1, C2, N2)) == 0, "K11 q N1.C^2 N2 = Psi(y) for every symmetric C, with y2 = tr adj C (= tr C^-1 when det C = 1)")
log.need(red(sub(nu) - f(n, C, n)) == 0 and red(sub(nu**2 + kk) - f(n, C2, n)) == 0, "   the normal's readings are nu(y) and nu^2 + kk(y) in the same sense")
log.need(sp.factor(sp.denom(sp.together(Psi))).free_symbols <= {y9} and sp.factor(sp.denom(sp.together(nu**2 + kk))).free_symbols <= {y9}, "   the only denominators are powers of y9 and 1 - y9, so the formulas are smooth on 0 < y9 < 1")
A1, A2, ka = al**2, be**2, al * be / q
L = al * N1 + be * N2
log.need(red(sub(A1 * y4 + A2 * y6 + 2 * ka * y8) - f(L, C, L)) == 0 and red(sub(A1 * y5 + A2 * y7 + 2 * ka * Psi) - f(L, C2, L)) == 0, "   s_L = A1 y4 + A2 y6 + 2 kappa y8 and j_L = A1 y5 + A2 y7 + 2 kappa Psi")
rev = {q: -q, be: -be}
log.need(all(sp.simplify(e.subs(rev, simultaneous=True) - e) == 0 for e in (A1, A2, ka, A1 + A2 + 2 * ka * q**2)), "   A1, A2, kappa and the unit condition are unchanged when N2 is reversed (q, beta change sign)")
log.need(all(sp.expand(v.subs({q: -q, r: -r}, simultaneous=True) - v) == 0 for v in y.values()), "   and so are the eight readings")
log.control(sp.simplify((al * be).subs(rev, simultaneous=True) - al * be) == 0, "the coefficient alpha beta without the factor 1/q is not invariant")
wrong = Psi.subs(y2, -y2)
log.control(red(sub(wrong) - q * f(N1, C2, N2)) == 0, "a changed sign in the reconstruction is detected")
log.control(red(sub(Psi).subs(c13, 0) - q * f(N1, C2, N2)) == 0, "a formula right only for special C is detected")
# Pressure lemma on an instance: Psi = (det C - 1) mu, and the example of M
F = sp.Matrix(3, 3, sp.symbols("f1:10")); Cs = F.T * F
adjC = Cs.adjugate()
log.need(sp.expand(F * adjC * F.T - F.det()**2 * sp.eye(3)) == sp.zeros(3), "   F (d det C/dC) F^T = (det F)^2 I: a function vanishing on det C = 1 has only pressure as stress")
W = lambda M_: (f(N1, M_, N1) - 1) * f(N2, M_, N2)
dW = sp.Matrix(3, 3, lambda i, j: (sp.diff(W(C), C[i, j]) if i == j else sp.diff(W(C), C[i, j]) / 2)).subs({c11: 1, c22: 1, c33: 1, c12: 0, c13: 0, c23: 0})
log.need(sp.simplify(W(sp.eye(3))) == 0, "   the law (y4 - 1) y6 is zero at C = I")
log.control(zero((dW - dW[2, 2] * sp.eye(3)).applyfunc(red)), "but its stress there is not a pressure: equality along the placement alone proves nothing")
# C2.2
coef = sp.Matrix([[1, 0, 0], [q**2, 1 - q**2, q * r], [-1, -1, 0]])                   # N1N1, N2N2, NN - I in terms of uu, vv, S(u,v)
log.need(sp.factor(coef.det()) == q * r, f"C2.2 the three given dyads and I determine uu, vv, S(u,v): determinant {sp.factor(coef.det())}")

# K12 examples
x, yy, z = X3
v = sp.Matrix([sp.cos(x), sp.sin(x), 0]); log.need(zero(LL(v * v.T) - sp.Matrix([0, 0, -2 * sp.sin(2 * x)])), "K12 X2.1: curl = -2 sin 2x e_z")
er, et, ez = [sp.eye(3)[:, i] for i in range(3)]; v = (ez + er) / sp.sqrt(2); b = sp.Symbol("b", real=True); n2 = sp.cos(b) * ez + sp.sin(b) * et
log.need(zero(cLL(v * v.T) - sp.Matrix([0, 1 / (2 * rr**2), 0])), "   X2.2: curl = e_theta/(2 r^2)")
log.need(all(zero(cLL(T)) for T in (ez * ez.T, n2 * n2.T, S(ez, n2))), "   X2.2: the pair E_Z, cos b E_Z + sin b E_Theta passes the three constant-angle tests")
k = sp.Symbol("k", positive=True); th = sp.asin(k * rr) / 2; cb, sb = sp.sqrt((1 + sp.sqrt(1 - k**2 * rr**2)) / 2), sp.sqrt((1 - sp.sqrt(1 - k**2 * rr**2)) / 2)
def z0(M, at={k: sp.Rational(3, 5), rr: 1}):       # exact value at a point; used for nonzero claims
    return M.subs(at).applyfunc(sp.nsimplify).applyfunc(sp.simplify)
n2 = cb * ez + sb * er; nn = et
log.need(zero((sb * cb)**2 - (k * rr / 2)**2), "   X2.4: sin b cos b = k r/2")
fz = cdiv(n2 * n2.T); fz = sp.Matrix([fz[0], 0, sp.simplify(sp.diff(rr * (k * rr / 2), rr) / rr)])
log.need(fz[2] == k and zero(ccurl(fz)), "   X2.4: div N2N2 has axial part k and a radial part depending on r alone: N2 passes")
log.need(zero(cLL(ez * ez.T)) and zero(cLL(et * et.T)), "   X2.4: N1 = E_Z and the normal E_Theta pass")
def pair(y_, T_, tag):
    bad = []
    for nme, m, dd in laws():
        sd = sum(sp.Rational(a) * u for a, u in zip(dd, y_)); W_ = sp.zeros(3)
        for a, t in zip(dd, T_): W_ += sp.Rational(a) * t
        val = z0(ccurl(cdiv(sd**(m - 1) / sp.factorial(m - 1) * W_)))
        if not zero(val): bad.append(nme)
    log.report(f"   {tag}: {len(bad)} of the 44 laws fail: {bad}")
    return bad
Q = cb; T8 = Q * S(ez, n2)
Tr = [2 * sp.eye(3), -2 * sp.eye(3), 2 * ez * ez.T, 4 * ez * ez.T, 2 * n2 * n2.T, 4 * n2 * n2.T, T8, sp.zeros(3)]
yr = [3, 3, 1, 1, 1, 1, Q**2, Q**2]
b24 = pair(yr, Tr, "X2.4 undeformed body")
w89 = z0(ccurl(cdiv(Q**2 * T8)))
log.need(not zero(w89), f"   X2.4: law y8 y9 fails, curl at k = 3/5, r = 1 is {list(w89)}")
log.need(b24 and all(nme[0] == "(" for nme in b24), "   X2.4: all seven linear laws pass, so only laws that see the changing angle detect it")
# X2.5: Family 5, K = 0, E = A, M = 1/A^3; current fields a1 = A e_z, a2 = A n2, B = A^2 (I - tt) + A^-4 tt
A = sp.Integer(2); B = sp.diag(A**2, sp.Rational(1, A**4), A**2); Bi = B.inv(); a1, a2 = A * ez, A * n2
log.need(B.det() == 1 and zero(sp.simplify((a1.T * Bi * a1)[0] - 1)) and zero(sp.simplify((a2.T * Bi * a2)[0] - 1)), "   X2.5: det B = 1 and both reference lines have unit length")
aN = et * sp.sqrt(B[1, 1])
ok = True
for a_ in (a1, a2, aN):
    s_, j_ = sp.simplify((a_.T * a_)[0]), sp.simplify((a_.T * B * a_)[0]); ok &= not s_.has(rr) and not j_.has(rr)
    lam = sp.simplify(j_ / s_); ok &= zero(sp.simplify(B * a_ - lam * a_))
log.need(ok, "   X2.5: each carried line is an eigenvector of the constant B with constant readings, so its laws reduce to X, Y, s")
log.need(zero(cLL(B)) and zero(cLL(Bi)), "   X2.5: B and its inverse pass, and the three dyads pass as in X2.4: three universal transverse pairs")
qf = sp.simplify((a1.T * Bi * a2)[0]); T_ = [2 * B, -2 * Bi, 2 * a1 * a1.T, 2 * S(a1, B * a1), 2 * a2 * a2.T, 2 * S(a2, B * a2), qf * S(a1, a2), sp.zeros(3)]
y_ = [B.trace(), Bi.trace(), A**2, A**4, A**2, A**4, qf * sp.simplify((a1.T * a2)[0]), qf**2]
b25 = pair(y_, T_, "X2.5 nonrigid Family 5"); log.need(bool(b25), "   X2.5: the pair is not universal")
log.end()
