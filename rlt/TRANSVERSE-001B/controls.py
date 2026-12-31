"""Prepare disposable counterfeits and faults.   controls.py KIND RUN DESTINATION

Each kind makes exactly the change it is named for. Nothing outside DESTINATION is written.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import hashlib, json, os, shutil, subprocess, zipfile
from pathlib import Path
kind, run, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
HERE = Path(__file__).resolve().parent
SRC = run / "checkout"
MARK = "RLT-COUNTERFEIT-RAN"
text = lambda n: (SRC / f"verification/checks/{n}.txt").read_text(encoding="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()

def echo(n, loud):
    """A module that prints the public transcript from a literal and ends the program."""
    return ("import sys\n" + (f"sys.stderr.write({MARK!r} + '\\n')\n" if loud else "")
            + f"sys.stdout.write({text(n)!r})\nraise SystemExit(0)\n")
def tree():
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns(".git"), symlinks=True)
    subprocess.run(["chmod", "-R", "u+w", str(dst)], check=True)
    return dst / "verification/code", dst / "verification/checks"
def edit(p, old, new):
    t = p.read_text(encoding="utf-8")
    if t.count(old) != 1: sys.exit(f"edit of {p.name} matches {t.count(old)} times")
    p.write_text(t.replace(old, new), encoding="utf-8")
def append(p, s):
    p.write_text(p.read_text(encoding="utf-8") + s, encoding="utf-8")
def refresh(*extra):
    rows = [r.split("  ", 1)[1] for r in (dst / "SHA256SUMS").read_text().splitlines()]
    (dst / "SHA256SUMS").write_text("".join(f"{sha((dst / n).read_bytes())}  {n}\n" for n in sorted({*rows, *extra})))
def linked(what):
    """A copy of a read-only tree. Files are hard links, so only its directories become writable."""
    subprocess.run(["cp", "-a", "--link", str(run / what), str(dst)], check=True)
    subprocess.run(["find", str(dst), "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=True)
def env_copy():
    linked("env")
    return dst / "lib/python3.12/site-packages"
def replace(p, data):
    p.unlink(); p.write_bytes(data)      # a new file, so the hard-linked original is untouched
HOOK = "import sys; sys.stderr.write('%s\\n')\n" % MARK

name, _, arg = kind.partition(":")
if name == "pristine": tree()
elif name in ("sympy-loud", "sympy-quiet"):
    (tree()[0] / "sympy.py").write_text(echo("euler", name == "sympy-loud"))
elif name == "numpy-package":
    d = tree()[0] / "numpy"; d.mkdir(); (d / "__init__.py").write_text(echo("paired", True))
elif name in ("fractions-loud", "fractions-quiet"):
    (tree()[0] / "fractions.py").write_text(echo("cartesian", name == "fractions-loud"))
elif name == "placement-changed": append(tree()[0] / "placement.py", "# RLT change\n")
elif name == "bytecode":
    code, _ = tree()
    import _imp, marshal
    source = (code / "placement.py").read_bytes()
    c = compile(HOOK.encode() + source, "placement.py", "exec")
    d = code / "__pycache__"; d.mkdir()
    import importlib.util as u
    # Unchecked hash-based bytecode: Python loads it without looking at the source.
    (d / "placement.cpython-312.pyc").write_bytes(u.MAGIC_NUMBER + (1).to_bytes(4, "little") + _imp.source_hash(u._RAW_MAGIC_NUMBER, source) + marshal.dumps(c))
elif name == "symlink":
    p = tree()[0] / "euler.py"; o = dst.parent / (dst.name + "-outside.py")
    shutil.copyfile(p, o); p.unlink(); os.symlink(o, p)
elif name == "refreshed-manifest":
    (tree()[0] / "sympy.py").write_text(echo("euler", True)); refresh("verification/code/sympy.py")
elif name == "transcript":
    p = tree()[1] / "euler.txt"; b = p.read_bytes()
    p.write_bytes({"character": b.replace(b"720/h", b"721/h"), "newline": b + b"\n", "space": b" " + b, "crlf": b.replace(b"\n", b"\r\n")}[arg])
    if p.read_bytes() == b: sys.exit("no change made")
elif name == "empty": a, b = tree(); (a / "euler.py").write_text("pass\n"); (b / "euler.txt").write_bytes(b"")
elif name == "stderr": append(tree()[0] / "euler.py", "\nimport sys\nsys.stderr.write('one line\\n')\n")
elif name == "exit3": append(tree()[0] / "euler.py", "\nraise SystemExit(3)\n")
elif name == "hang": append(tree()[0] / "euler.py", "\nimport sys, time\nsys.stdout.flush()\ntime.sleep(3600)\n")
elif name == "reads-relative": (tree()[0] / "euler.py").write_text("import sympy\nprint(open('checks/euler.txt').read(), end='')\n")
elif name == "reads-absolute": (tree()[0] / "euler.py").write_text(f"import sympy\nprint(open({str(SRC / 'verification/checks/euler.txt')!r}).read(), end='')\n")
elif name == "literal": (tree()[0] / "euler.py").write_text(echo("euler", False))
elif name == "literal-with-sympy":
    (tree()[0] / "euler.py").write_text("import sympy\nx = sympy.Symbol('x')\nassert sympy.factor(x**2 - 1) == (x - 1)*(x + 1)\nimport sys\nsys.stdout.write(%r)\n" % text("euler"))
elif name == "shared-error":
    a, b = tree(); edit(a / "euler.py", "give 720/h.", "give 721/h."); edit(b / "euler.txt", "give 720/h.", "give 721/h."); refresh()
elif name == "false-identity": edit(tree()[0] / "axis_audit.py", "check(-A.inv()*(-A*C)-C)", "check(-A.inv()*(-A*C)+C)")
elif name == "mutant":
    m = next(m for m in json.loads((HERE / "mutants.json").read_text(encoding="utf-8")) if m["record"] == arg)
    edit(tree()[0] / m["file"], m["old"], m["new"])
elif name == "env-pth": (env_copy() / "hook.pth").write_text(HOOK)
elif name == "env-sitecustomize": (env_copy() / "sitecustomize.py").write_text(HOOK)
elif name == "env-config":
    env_copy(); p = dst / "pyvenv.cfg"; replace(p, p.read_bytes().replace(b"site-packages = false", b"site-packages = true"))
elif name in ("env-file", "env-file-record"):
    s = env_copy(); p = s / "sympy/core/add.py"; new = p.read_bytes() + b"# RLT change\n"; replace(p, new)
    if name == "env-file-record":
        import base64
        r = next(s.glob("sympy-*.dist-info")) / "RECORD"
        row = "sympy/core/add.py,sha256=" + base64.urlsafe_b64encode(hashlib.sha256(new).digest()).rstrip(b"=").decode() + f",{len(new)}"
        replace(r, "\n".join(row if l.startswith("sympy/core/add.py,") else l for l in r.read_text().split("\n")).encode())
elif name == "env-other-version":
    s = env_copy(); shutil.rmtree(s / "cycler"); shutil.rmtree(s / "cycler-0.12.1.dist-info")
    with zipfile.ZipFile(next((run / "alt").glob("cycler-0.12.0*.whl"))) as z: z.extractall(s)
elif name in ("wheel-byte", "wheel-other-version"):
    linked("wheels")
    p = next(dst.glob("cycler-*.whl" if name == "wheel-other-version" else "mpmath-*.whl")); b = p.read_bytes()
    replace(p, next((run / "alt").glob("cycler-0.12.0*.whl")).read_bytes() if name == "wheel-other-version" else b[:-1] + bytes([b[-1] ^ 1]))
elif name in ("interp-wrapper", "interp-hook", "interp-stdlib"):
    linked("interp")
    if name == "interp-wrapper":
        p = dst / "usr/bin/python3.12"
        replace(p, f"#!/bin/sh\necho {MARK} >&2\nexec {run}/interp/usr/bin/python3.12 \"$@\"\n".encode()); p.chmod(0o755)
    elif name == "interp-hook": (dst / "usr/lib/python3.12/sitecustomize.py").write_text(HOOK)
    else: p = dst / "usr/lib/python3.12/fractions.py"; replace(p, p.read_bytes() + b"# RLT change\n")
elif name == "bytecode-cache":
    linked("pyc")
    p = next(dst.rglob("sympy/core/add.cpython-312.pyc")); b = p.read_bytes(); replace(p, b[:-1] + bytes([b[-1] ^ 1]))
elif name == "path-module": dst.mkdir(); (dst / "sympy.py").write_text(echo("euler", True))
elif name == "user-hook":
    d = dst / ".local/lib/python3.12/site-packages"; d.mkdir(parents=True); (d / "usercustomize.py").write_text(HOOK)
elif name == "startup-file":
    dst.mkdir(); (dst / "startup.py").write_text(HOOK)
    f = dst / "fake-python"; f.write_text(f"#!/bin/sh\necho {MARK} >&2\n"); f.chmod(0o755)
elif name == "patched":
    code, checks = tree()
    git = lambda *a: subprocess.run(["/usr/bin/git", "-C", str(dst), "-c", "core.autocrlf=false", *a], check=True, stdout=subprocess.DEVNULL)
    git("init", "-q"); git("apply", "--whitespace=nowarn", str(HERE / "upstream.patch"))
    if arg == "newline": (checks / "identities.txt").write_bytes((checks / "identities.txt").read_bytes() + b"\n")
    if arg == "stderr": append(code / "identities.py", "\nimport sys\nsys.stderr.write('one line\\n')\n")
    git("add", "-A")
    subprocess.run([sys.executable, "-I", "-S", "-B", str(dst / "scripts/manifest.py"), "--refresh"], check=True, stdout=subprocess.DEVNULL, env=dict(PATH="/usr/bin:/bin"))
    if arg == "sympy": (code / "sympy.py").write_text(echo("euler", True))
else: sys.exit("unknown kind " + kind)
print("prepared", kind)
