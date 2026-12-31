"""K13: bounded search for X2.3. Undeformed body, constant angle, N1 = e_z uniform,
N2 = cos b e_z + sin b M with M horizontal at angle phi(x,y,z). Does N2 passing force M (hence the normal) to pass?
Formal power series at a point where M = e_x. t = cot b."""
from itertools import combinations_with_replacement as cwr
from common import *
log = Log(); x, y, z = X3; phi = sp.Function("phi")(x, y, z); TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 4
t = sp.Integer(1)                                        # b = 45 degrees; other angles below
def system(t):
    M = sp.Matrix([sp.cos(phi), sp.sin(phi), 0]); ez = sp.Matrix([0, 0, 1])
    return list(LL(M * M.T + t * S(ez, M))), list(LL(M * M.T))
name = lambda m: sp.Symbol("p_" + "".join("xyz"[i] for i in m))
def jet(e):
    rep = {}
    for d in e.atoms(sp.Derivative):
        m = tuple(sorted({x: 0, y: 1, z: 2}[v] for v, c in d.variable_count for _ in range(c))); rep[d] = name(m)
    return sp.expand(e.xreplace(rep).subs(phi, 0))
def study(t):
    E, goal = system(t); goal = [jet(g) for g in goal]
    low = []; solved = {}; cur = [((), e) for e in E]; level = {(): E}
    for order in range(2, TOP + 1):
        eqs = []
        for m in cwr(range(3), order - 2):
            if m and m not in level: level[m] = [sp.diff(e, X3[m[-1]]) for e in level[m[:-1]]]
            eqs += [jet(e) for e in level[m]]
        top = [name(m) for m in cwr(range(3), order)]
        A = sp.Matrix([[e.coeff(v) for v in top] for e in eqs]); rest = sp.Matrix([sp.expand(e - sum(e.coeff(v) * v for v in top)) for e in eqs])
        assert not A.free_symbols
        rk = A.rank(); new = [sp.expand((n.T * rest)[0].subs(solved, simultaneous=True)) for n in A.T.nullspace()]
        # solve the top derivatives that are determined
        R, piv = A.rref(); aug = A.row_join(-rest); Rr = None
        sol = sp.solve(list(A * sp.Matrix(top) + rest), top, dict=True) if not A.T.nullspace() else None
        if sol is None:
            ind = list(A.T.rref()[1]); sol = sp.solve(list(A.extract(ind, list(range(len(top)))) * sp.Matrix(top) + rest.extract(ind, [0])), top, dict=True)
        for k, v in sol[0].items(): solved[k] = sp.expand(v.subs(solved, simultaneous=True))
        new = [n for n in new if n != 0]; low += new
        log.report(f"t = {t}, order {order}: {len(eqs)} equations, {len(top)} new derivatives, rank {rk}, {len(new)} conditions on lower orders")
        yield order, low, [sp.expand(g.subs(solved, simultaneous=True)) for g in goal]
for tv in (sp.Integer(1), sp.Rational(1, 2)):
    for order, low, goal in study(tv):
        if not low: continue
        gens = sorted({v for e in low + goal for v in e.free_symbols}, key=str)
        log.report(f"   variables {gens}")
        prim = [sp.factor_list(e)[1] for e in low]
        for e in low[:6]: log.report("   condition: " + str(sp.factor(e))[:300])
        log.report("   target L(MM): " + str([sp.factor(g) for g in goal])[:300])
        if order == 3:                                        # deeper elimination exceeds the bound set for this attempt
            s = sp.Symbol("s")
            for g in goal:
                if g == 0: continue
                gb = sp.groebner(low + [1 - s * g], s, *gens, order="grevlex")
                log.report(f"   target component {str(g)[:60]} forced to vanish on complex solutions: {gb.exprs == [1]}")
log.end()
