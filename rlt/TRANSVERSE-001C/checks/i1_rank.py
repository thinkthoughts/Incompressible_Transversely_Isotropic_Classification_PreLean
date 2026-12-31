"""K1 to K5: ranks of the 44 laws, by three independent routes."""
import csv, math, random, sys
from itertools import combinations, combinations_with_replacement as cwr
from common import *
log = Log(); LAWS = laws(); random.seed(20261231)
with open(sys.argv[1], encoding="utf-8") as f: rows = list(csv.reader(f, delimiter="\t"))[1:]
log.need(sorted((int(r[0]), tuple(Fr(x) for x in r[1:])) for r in rows) == sorted((m, tuple(map(Fr, d))) for _, m, d in LAWS), "the 44 laws rebuilt from the printed table equal research/laws44.tsv")

# Polynomials as coefficient vectors over monomials of degree 1..3 in eight variables
MON = [c for k in (1, 2, 3) for c in cwr(range(8), k)]
def poly(m, d):
    out = dict.fromkeys(MON, Fr(0))
    for c in cwr(range(8), m):
        mult = math.factorial(m)
        for i in set(c): mult //= math.factorial(c.count(i))
        v = Fr(mult, math.factorial(m))
        for i in c: v *= d[i]
        out[c] = v
    return [out[c] for c in MON]
V = {n: poly(m, d) for n, m, d in LAWS}
exact = lambda names: sp.Matrix([V[n] for n in names]).rank()
names = [n for n, _, _ in LAWS]
rank = exact(names)
by = {m: (len(q := [n for n, k, _ in LAWS if k == m]), exact(q)) for m in (1, 2, 3)}
log.need(rank == 40 and by == {1: (7, 7), 2: (19, 15), 3: (18, 18)}, f"K1 linear rank {rank}; (laws, rank) by degree {by}")
sq = [n for n, m, _ in LAWS if m == 2]
from sympy.polys.matrices import DomainMatrix
qq = {n: [sp.QQ(x.numerator, x.denominator) for x in map(Fr, V[n])] for n in names}
def rq(ns): return DomainMatrix([qq[n] for n in ns], (len(ns), len(MON)), sp.QQ).rank()
good = [c for c in combinations(sq, 4) if rq([n for n in sq if n not in c]) == 15]
log.report(f"K1 deletable sets of four squares: {len(good)} of {math.comb(19, 4)}")
log.need(("(H-K)^2", "(Z0-H)^2", "(Z0-K)^2", "(Z0+H+K)^2") in [tuple(c) for c in good] or {"(H-K)^2", "(Z0-H)^2", "(Z0-K)^2", "(Z0+H+K)^2"} in [set(c) for c in good], "   the set named in C1.3 is one of them")
never = [n for n in sq if not any(n in c for c in good)]
log.report(f"   squares in no deletable set: {', '.join(never)}")
log.need(not any(rq([n for n in sq if n not in c]) == 15 for c in [tuple(set(g) | {n}) for g in good for n in sq if n not in g]), "   no five squares are deletable")
FORTY = [n for n in names if n not in ("(H-K)^2", "(Z0-H)^2", "(Z0-K)^2", "(Z0+H+K)^2")]
log.need(len(FORTY) == 40 == exact(FORTY), "   the 40 remaining laws are linearly independent")
log.control(any(exact([n for n in FORTY if n != x]) == 40 for x in ("y1", "(Z3)^2", "(L+H)^3")), "dropping one of the 40 lowers the rank")

# Attainable readings, exact rational points: C = F^T F with det F = 1, unit rational N1, N2
def unit():
    a, b = Fr(random.randint(-9, 9), random.randint(1, 7)), Fr(random.randint(-9, 9), random.randint(1, 7)); w = 1 + a * a + b * b
    return [2 * a / w, 2 * b / w, (1 - a * a - b * b) / w]
def point(rigid=False):
    F = [[Fr(i == j) for j in range(3)] for i in range(3)]
    if not rigid:
        for _ in range(5):
            i, j = random.sample(range(3), 2); c = Fr(random.randint(-5, 5), random.randint(1, 5))
            F[i] = [a + c * b for a, b in zip(F[i], F[j])]
    C = [[sum(F[k][i] * F[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    mv = lambda M, v: [sum(a * b for a, b in zip(r, v)) for r in M]; dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    while True:
        n1, n2 = unit(), unit(); q = dot(n1, n2)
        if 0 < q * q < 1: break
    c1, c2 = mv(C, n1), mv(C, n2); t = sum(C[i][i] for i in range(3)); t2 = sum(C[i][j] ** 2 for i in range(3) for j in range(3))
    return [t, (t * t - t2) / 2, dot(n1, c1), dot(c1, c1), dot(n2, c2), dot(c2, c2), q * dot(n1, c2), q * q]
ev = lambda y: [Fr(1)] + [math.prod((y[i] for i in c), start=Fr(1)) for c in MON]
pts = [point() for _ in range(230)]
r165 = rank_mod([ev(y) for y in pts])
log.need(r165 == 165, f"K2 the 165 monomials of degree <= 3 have rank {r165} on attainable readings: no relation of degree <= 3")
log.control(rank_mod([ev(point(True)) for _ in range(230)]) == 165, "in the undeformed body alone the same test does find relations")
nine = [[Fr(c == (7,) * k) for c in MON] for k in (1, 2, 3)]
log.need(sp.Matrix([V[n] for n in names] + nine).rank() == 43, "K3 the span of the 44 meets polynomials in y9 only in 0")
log.report("   so the effective rank modulo relations and pressure (route A) is exactly 40")
log.report(f"   the full space of 164 nonconstant monomials has effective rank 164 - 3 = 161 at most")

# K4, route B: curl div of each stress at a point, from truncated power series
ORDER = 3
EXP = [e for e in product(range(ORDER + 1), repeat=3) if sum(e) <= ORDER]
def smul(a, b, k):
    o = {}
    for e, x in a.items():
        for f, y in b.items():
            g = (e[0] + f[0], e[1] + f[1], e[2] + f[2])
            if sum(g) <= k: o[g] = o.get(g, 0) + x * y
    return o
def sadd(*s):
    o = {}
    for a in s:
        for e, x in a.items(): o[e] = o.get(e, 0) + x
    return o
sc = lambda c, a: {e: c * x for e, x in a.items()}
def d(a, i): return {tuple(x - (k == i) for k, x in enumerate(e)): e[i] * v for e, v in a.items() if e[i]}
one, O = {(0, 0, 0): Fr(1)}, (0, 0, 0)
def inv(a, k):
    c = a[O]; h = sc(-1 / c, {e: x for e, x in a.items() if e != O}); s = t = one
    for _ in range(k): t = smul(t, h, k); s = sadd(s, t)
    return sc(1 / c, s)
rnd = lambda lo, hi, scale=3: {e: Fr(random.randint(-4, 4), random.randint(1, scale)) for e in EXP if lo <= sum(e) <= hi}
def sample(shears=4):
    x = [{tuple(int(k == i) for k in range(3)): Fr(1)} for i in range(3)]
    for s in range(shears):                       # x_i -> x_i + polynomial in the other two coordinates: det = 1
        i = s % 3; j, k = [t for t in range(3) if t != i]; add = {}
        for a in range(ORDER + 1):
            for b in range(ORDER + 1 - a):
                if a + b:
                    t = one
                    for _ in range(a): t = smul(t, x[j], ORDER)
                    for _ in range(b): t = smul(t, x[k], ORDER)
                    add = sadd(add, sc(Fr(random.randint(-3, 3), random.randint(1, 3)), t))
        x[i] = sadd(x[i], add)
    F = [[d(x[i], A) for A in range(3)] for i in range(3)]
    m = lambda a, b: smul(a, b, 2)
    G = [[None] * 3 for _ in range(3)]            # inverse = adjugate since det F = 1
    for i in range(3):
        for j in range(3):
            a, b = [t for t in range(3) if t != j], [t for t in range(3) if t != i]
            G[i][j] = sc((-1) ** (i + j), sadd(m(F[a[0]][b[0]], F[a[1]][b[1]]), sc(-1, m(F[a[0]][b[1]], F[a[1]][b[0]]))))
    det = sadd(*[m(F[0][j], G[j][0]) for j in range(3)])
    assert {e: v for e, v in det.items() if v} == one
    def line():
        a, b = rnd(0, 2), rnd(0, 2); s = sadd(m(a, a), m(b, b)); w = inv(sadd(one, s), 2)
        return [m(sc(2, a), w), m(sc(2, b), w), m(sadd(one, sc(-1, s)), w)]
    dot = lambda a, b: sadd(*[m(p, q) for p, q in zip(a, b)])
    N1, N2 = line(), line(); q = dot(N1, N2)
    a1, a2 = ([dot(F[i], N) for i in range(3)] for N in (N1, N2))
    B = [[dot(F[i], F[j]) for j in range(3)] for i in range(3)]
    Bi = [[sadd(*[m(G[k][i], G[k][j]) for k in range(3)]) for j in range(3)] for i in range(3)]
    b1, b2 = ([dot(B[i], a) for i in range(3)] for a in (a1, a2))
    tr = lambda M: sadd(*[M[i][i] for i in range(3)])
    y = [tr(B), tr(Bi), dot(a1, a1), dot(a1, b1), dot(a2, a2), dot(a2, b2), m(q, dot(a1, a2)), m(q, q)]
    sy = lambda a, b, i, j: sadd(m(a[i], b[j]), m(b[i], a[j]))
    T = [lambda i, j: sc(2, B[i][j]), lambda i, j: sc(-2, Bi[i][j]), lambda i, j: sc(2, m(a1[i], a1[j])), lambda i, j: sc(2, sy(a1, b1, i, j)),
         lambda i, j: sc(2, m(a2[i], a2[j])), lambda i, j: sc(2, sy(a2, b2, i, j)), lambda i, j: m(q, sy(a1, a2, i, j)), lambda i, j: {}]
    T = [[[t(i, j) for j in range(3)] for i in range(3)] for t in T]
    dx = lambda f, j, k: sadd(*[smul(d(f, A), G[A][j], k) for A in range(3)])
    def low(coef):                                # coef: series W_j; returns curl div of sum W_j T_j at the point
        M = [[sadd(*[m(c, T[n][i][j]) for n, c in coef.items()]) for j in range(3)] for i in range(3)]
        f = [sadd(*[dx(M[i][j], j, 1) for j in range(3)]) for i in range(3)]
        g = [[dx(f[i], j, 0).get(O, Fr(0)) for j in range(3)] for i in range(3)]
        return [g[2][1] - g[1][2], g[0][2] - g[2][0], g[1][0] - g[0][1]]
    return y, low
def col(y, low, deg, form):
    s = sadd(*[sc(Fr(c), y[j]) for j, c in enumerate(form) if c])
    p = one if deg == 1 else s if deg == 2 else sc(Fr(1, 2), smul(s, s, 2))
    return low({j: sc(Fr(c), p) for j, c in enumerate(form) if c})
rowsB, rel, triv = [], [], []
for _ in range(20):
    y, low = sample()
    cols = [col(y, low, k, form) for _, k, form in LAWS]
    rowsB += [list(r) for r in zip(*cols)]
    c = {n: v for (n, _, _), v in zip(LAWS, cols)}
    rel += [a + b - 2 * h - 2 * k for a, b, h, k in zip(c["(H+K)^2"], c["(H-K)^2"], c["(H)^2"], c["(K)^2"])]
    # A law equal to a function of q^2 plus a multiple of the pressure-trivial det relation cannot be written in low degree; y9 itself:
    triv += low({7: one})
rB = rank_mod(rowsB)
log.need(rB == 40, f"K4 route B: the 44 balances have rank {rB} on 20 explicit pairs, so no combination of the 40 balances for every pair")
log.need(not any(rel), "   the parallelogram relation holds numerically at every sample")
log.need(not any(triv), "   the law y9 has zero stress")
i40 = [names.index(n) for n in FORTY]
log.need(rank_mod([[r[i] for i in i40] for r in rowsB]) == 40, "   the 40 chosen laws alone already have rank 40")
log.control(rank_mod([[r[i] for i in i40[:-1]] for r in rowsB]) == 40, "39 columns cannot reach rank 40")

# K5: boundary cases
def fixq(vec):                                     # y9 = constant symbolically: use the value 1/3, then drop the constant term
    out = {}
    for c, v in zip(MON, vec):
        k = tuple(i for i in c if i != 7)
        if k: out[k] = out.get(k, Fr(0)) + v * Fr(1, 3) ** (len(c) - len(k))
    return out
fq = {n: fixq(V[n]) for n in names}; keys = sorted({k for p in fq.values() for k in p})
rk = lambda ns: rank_mod([[fq[n].get(k, Fr(0)) for k in keys] for n in ns])
log.report(f"K5 constant angle: rank {rk(names)}, by degree of the law " + str({m: rk([n for n, k, _ in LAWS if k <= m]) for m in (1, 2, 3)}) + " (cumulative)")
def rigid(y9):                                      # W_j at the undeformed readings; stress coefficients of N1N1, N2N2, qS(N1,N2)
    y = [Fr(3), Fr(3), Fr(1), Fr(1), Fr(1), Fr(1), y9, y9]; out = []
    for _, m, dd in LAWS:
        s = sum(Fr(a) * b for a, b in zip(dd, y)); w = [Fr(c) * s ** (m - 1) / math.factorial(m - 1) for c in dd]
        out.append([2 * w[2] + 4 * w[3], 2 * w[4] + 4 * w[5], w[6]])
    return out
log.need(sp.Matrix(rigid(Fr(1, 4))).rank() == 3, "   undeformed body, constant angle: the 44 laws impose 3 independent balances")
fam = [sum(p, []) for p in zip(*[rigid(Fr(k, 23)) for k in range(1, 12)])]
fam_r = rank_mod(fam)
coloops = [n for i, n in enumerate(names) if n in FORTY and rank_mod([fam[names.index(m)] for m in FORTY if m != n]) < fam_r]
log.report(f"   laws of the 40 that are irreplaceable already in the undeformed body: {coloops or 'none'}")
log.report(f"   undeformed body, variable angle: rank {rank_mod(fam)} as functions of the angle")
log.end()
