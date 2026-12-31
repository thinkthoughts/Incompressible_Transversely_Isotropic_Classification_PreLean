"""Added after the freeze: checks behind X3.7 and the link found in the literature review."""
from common import *
log = Log()
f = [sp.Function(n)(rr) for n in ("a", "b", "c", "d")]
T = sp.Matrix([[f[0], 0, 0], [0, f[1], f[3]], [0, f[3], f[2]]])
log.need(zero(cLL(T)), "X3.7 a stress depending on r alone that keeps the cylinders' normal always balances")
Tp = T.subs(rr, X3[0]); log.need(zero(LL(Tp)), "   and so does its analogue on parallel planes")
T2 = T.copy(); T2[0, 1] = T2[1, 0] = sp.Function("e")(rr); log.control(zero(cLL(T2)), "a shear with the normal breaks this")
A, B, d = sp.symbols("A B d", positive=True)
log.need(sp.simplify(sp.diff(sp.log(A + B - d**2), A, B) + 1 / (A + B - d**2)**2) == 0, "   log(A + B - d^2) has nonzero mixed derivative: circles about two centers give no product form")
x, y = sp.symbols("x y", positive=True); k = sp.Symbol("k", positive=True)
g1, g2 = k * x**2, 1 / (k * (x**2 + y**2)); s1, s2 = g1 / (1 + g1), g2 / (1 + g2)
log.need(sp.simplify(x**2 / (x**2 + y**2) - g1 * g2) == 0 and sp.simplify(1 - s1 - s2 - k * y**2 / ((1 + k * x**2) * (1 + k * (x**2 + y**2)))) == 0, "   parallels and circles do admit a pair with varying tilt, so the third line is needed in the argument")
# Orthogonal equiareal patterns: metric E dx^2 + G dy^2, N along dx. Turning rate of N: w = -(sqrt E)_y/sqrt G dx + (sqrt G)_x/sqrt E dy
x, y = sp.symbols("x y", real=True); e, g = sp.Function("e")(x, y), sp.Function("g")(x, y)      # sqrt E, sqrt G
wN, wM = -sp.diff(e, y) / (e * g), sp.diff(g, x) / (e * g)
alpha = [e * wM, g * wN]                                    # p_N = w(M), p_M = w(N), as components on dx, dy
log.need(zero(alpha[0] - sp.diff(sp.log(g), x)) and zero(alpha[1] + sp.diff(sp.log(e), y)), "C3.5 alpha = (log sqrt G)_x dx - (log sqrt E)_y dy")
log.need(zero(sp.diff(alpha[0], y) - sp.diff(alpha[1], x) - sp.diff(sp.log(e * g), x, y)), "   d alpha = 0 exactly when sqrt(EG) = u(x) v(y), that is EG = 1 after rescaling x and y: an orthogonal equiareal pattern")
z = sp.Function("z")(x, y); E1, G1 = z, 1 / z; se, sg = sp.sqrt(E1), sp.sqrt(G1)
K = -(sp.diff(sp.diff(sg, x) / se, x) + sp.diff(sp.diff(se, y) / sg, y)) / (se * sg)
log.need(zero(sp.simplify(-2 * K - (sp.diff(z, y, 2) + sp.diff(1 / z, x, 2))).subs(z, z)) , "   curvature 1 is then z_yy + (1/z)_xx + 2 = 0, the constant astigmatism equation of the literature")
zz_ = 1 / (1 - x**2); log.need(zero(sp.diff(zz_, y, 2) + sp.diff(1 / zz_, x, 2) + 2), "   meridians and circles of latitude are the solution z = 1/(1 - x^2), x = cos Phi")
log.control(zero(sp.diff(zz_ + x, y, 2) + sp.diff(1 / (zz_ + x), x, 2) + 2), "a perturbed z fails")
log.end()
