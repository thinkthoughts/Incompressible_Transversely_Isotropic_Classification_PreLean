"""EXPLORATORY, written after the 001C freeze and seal. Not registered evidence.

Explicit orthonormal frames whose three lines each occur in Table 5 or 6 of the transverse
manuscript. For each, all 83 monomial orthotropic laws of degree 1 to 3 in
(I1, I2, s1, j1, s2, j2) are tested: curl div of the exact stress must vanish.
Examples illustrate the proposition. They do not prove it."""
from itertools import combinations_with_replacement as cwr
import sympy as sp
r = sp.Symbol("r", positive=True)
Q = sp.Rational
er, et, ez = [sp.eye(3)[:, i] for i in range(3)]
D = lambda a, b: a * b.T
def low(T):
    """curl div in the frame (e_r, e_theta, e_z) for entries depending on r alone."""
    ft = sp.diff(T[0, 1], r) + 2 * T[0, 1] / r
    fz = sp.diff(T[0, 2], r) + T[0, 2] / r
    return [sp.simplify(sp.diff(fz, r)), sp.simplify(sp.diff(r * ft, r) / r)]
def test(name, F, N, expect):
    assert sp.simplify(F.det() - 1) == 0 and sp.simplify(sp.Matrix.hstack(*N).T * sp.Matrix.hstack(*N) - sp.eye(3)) == sp.zeros(3)
    B = F * F.T; Bi = B.inv(); a = [F * n for n in N]
    y = [B.trace(), Bi.trace()]; T = [B, -Bi]
    lines = []
    for v in a:
        lines.append(low(D(v, v)) == [0, 0] and low(D(v, B * v) + D(B * v, v)) == [0, 0])
    for v in a[:2]:
        y += [(v.T * v)[0], (v.T * B * v)[0]]; T += [D(v, v), D(v, B * v) + D(B * v, v)]
    y = [sp.simplify(e) for e in y]; t = sp.symbols("t0:6"); bad = n = 0
    for k in (1, 2, 3):
        for c in cwr(range(6), k):
            n += 1; W = sp.Mul(*[t[i] for i in c]); S = sp.zeros(3)
            for i in set(c): S += sp.diff(W, t[i]).subs(dict(zip(t, y))) * T[i]
            bad += low(S) != [0, 0]
    varying = any(e.has(r) for e in y)
    good = (bad == 0) == expect
    print(f"{'ok     ' if good else 'FAILED '} {name}: lines whose own stresses balance {lines}, varying readings {varying}, {n - bad} of {n} laws balance")
    return good
c, s = (1 - r**2) / (1 + r**2), 2 * r / (1 + r**2)          # a genuinely varying inclination
p, m = c * et + s * ez, -s * et + c * ez
u, v = Q(3, 5) * er + Q(4, 5) * et, -Q(4, 5) * er + Q(3, 5) * et
g = sp.asin(r / 2) / 2; mer, per = sp.cos(g) * ez + sp.sin(g) * er, -sp.sin(g) * ez + sp.cos(g) * er
ok = [
 test("Family 0, double stretch, two tilted helices and the radius", sp.diag(2, 2, Q(1, 4)), (p, m, er), True),
 test("Family 3, torsion, two shell lines and the radius", sp.Matrix([[1, 0, 0], [0, 1, r], [0, 0, 1]]), (p, m, er), True),
 test("Family 5, K = 3/2, two polar lines and the axis", sp.Matrix([[2, 0, 0], [3, 1, 0], [0, 0, Q(1, 2)]]), (u, v, ez), True),
 test("Family 5, K = 0, two shell lines and the radius", sp.diag(2, 1, Q(1, 2)), (p, m, er), True),
 test("Family 5, K = 0, equal radial and axial stretch, two meridian lines and the circle", sp.diag(2, Q(1, 4), 2), (mer, per, et), True),
 test("undeformed body, two shell lines and the radius", sp.eye(3), (p, m, er), True),
 test("CONTROL Family 5, K = 3/2, shell lines not allowed there", sp.Matrix([[2, 0, 0], [3, 1, 0], [0, 0, Q(1, 2)]]), (p, m, er), False),
 test("CONTROL undeformed body, constant cones", sp.eye(3), (Q(3, 5) * er + Q(4, 5) * ez, -Q(4, 5) * er + Q(3, 5) * ez, et), False),
]
print(f"{len(ok)} frames, {ok.count(False)} unexpected"); raise SystemExit(not all(ok))
