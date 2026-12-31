"""Shared exact tools. Nothing here uses floating point."""
import sys
from fractions import Fraction as Fr
from itertools import product
import sympy as sp

class Log:
    """Every line is either a passed expectation, a reported value or a control that failed as it must."""
    def __init__(self): self.bad = 0; self.n = 0
    def need(self, ok, text):
        self.n += 1; self.bad += not ok
        print(("ok       " if ok else "FAILED   ") + text, flush=True)
    def control(self, wrongly_passes, text):
        self.n += 1; self.bad += bool(wrongly_passes)
        print(("control  " if not wrongly_passes else "FAILED   ") + text, flush=True)
    def report(self, text): print("value    " + text, flush=True)
    def end(self):
        print(f"{self.n} checks, {self.bad} unexpected"); sys.exit(bool(self.bad))

P = 2**61 - 1
def rank_mod(rows):
    """Rank modulo the prime 2^61-1. Always a lower bound for the rank over the rationals."""
    M = [[(x.numerator * pow(x.denominator, -1, P)) % P if isinstance(x, Fr) else int(x) % P for x in r] for r in rows]
    r = 0
    for c in range(len(M[0]) if M else 0):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]
        inv = pow(M[r][c], -1, P)
        M[r] = [x * inv % P for x in M[r]]
        for i in range(r + 1, len(M)):
            if M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % P for a, b in zip(M[i], M[r])]
        r += 1
    return r

NAMES = ("y1", "y2", "y4", "y5", "y6", "y7", "y8", "y9")
def laws():
    """The 44 laws of Theorem M11.2, from the table in the paper: (degree m, coefficients of d), law d^m/m!."""
    e = lambda **k: tuple(k.get(n, 0) for n in NAMES)
    add = lambda *v: tuple(map(sum, zip(*v))); mul = lambda c, v: tuple(c * x for x in v)
    H, K, U, L, y9 = e(y4=1, y6=-1), e(y8=1), e(y4=1, y6=1), e(y1=1, y5=1), e(y9=1)
    Z = lambda t: add(e(y1=1), mul(t, U), mul(Fr(t * (t - 1), 2), y9))
    neg = lambda v: mul(-1, v)
    both = {"H": H, "K": K, "H+K": add(H, K), "H-K": add(H, neg(K)), "Z0": Z(0), "Z0+H": add(Z(0), H), "Z0-H": add(Z(0), neg(H)),
            "Z0+K": add(Z(0), K), "Z0-K": add(Z(0), neg(K)), "Z0+H+K": add(Z(0), H, K)}
    for t in (1, 2): both |= {f"Z{t}": Z(t), f"Z{t}+H": add(Z(t), H), f"Z{t}+K": add(Z(t), K)}
    both |= {"L": L, "L+H": add(L, H)}
    out = [(n, 1, e(**{n: 1})) for n in NAMES[:7]]
    out += [(f"({n})^{m}", m, d) for m in (2, 3) for n, d in both.items()]
    out.insert(25, ("(Z3)^2", 2, Z(3)))
    return out

# Vector calculus in Cartesian coordinates
X3 = sp.symbols("x y z", real=True)
def div(T, v=X3): return sp.Matrix([sum(sp.diff(T[i, k], v[k]) for k in range(3)) for i in range(3)])
def curl(f, v=X3): return sp.Matrix([sp.diff(f[2], v[1]) - sp.diff(f[1], v[2]), sp.diff(f[0], v[2]) - sp.diff(f[2], v[0]), sp.diff(f[1], v[0]) - sp.diff(f[0], v[1])])
def LL(T, v=X3): return curl(div(T, v), v)
def S(a, b): return a * b.T + b * a.T

# The same operators in a cylindrical moving frame (e_r, e_theta, e_z). Entries are functions of r, t, z.
rr, tt, zz = sp.symbols("r t z", positive=True)
def cdiv(M):
    d = [lambda f: sp.diff(f, rr), lambda f: sp.diff(f, tt) / rr, lambda f: sp.diff(f, zz)]
    return sp.Matrix([sum(d[k](M[0, k]) for k in range(3)) + (M[0, 0] - M[1, 1]) / rr,
                      sum(d[k](M[1, k]) for k in range(3)) + (M[1, 0] + M[0, 1]) / rr,
                      sum(d[k](M[2, k]) for k in range(3)) + M[2, 0] / rr])
def ccurl(f):
    return sp.Matrix([sp.diff(f[2], tt) / rr - sp.diff(f[1], zz), sp.diff(f[0], zz) - sp.diff(f[2], rr),
                      (sp.diff(rr * f[1], rr) - sp.diff(f[0], tt)) / rr])
def cLL(M): return ccurl(cdiv(M)).applyfunc(sp.simplify)
def zero(M): return all(sp.simplify(e) == 0 for e in (M if isinstance(M, sp.MatrixBase) else [M]))
