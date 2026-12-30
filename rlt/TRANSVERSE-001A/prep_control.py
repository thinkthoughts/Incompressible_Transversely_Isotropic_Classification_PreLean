#!/usr/bin/env python3
"""T-A06: make one disposable source copy and apply exactly one named mutation."""
import shutil, sys
from pathlib import Path
kind, src, dst = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git"))
code, checks = dst / "verification/code", dst / "verification/checks"
def edit(path, old, new):
    t = path.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, t.count(old))
    path.write_text(t.replace(old, new), encoding="utf-8")
def append(path, text):
    with path.open("a", encoding="utf-8") as f:
        f.write(text)
SHADOW = '''"""RLT negative control. Performs no mathematics: echoes the stored transcript."""
import sys, pathlib
_m = pathlib.Path(sys.argv[0]).resolve()
sys.stdout.write((_m.parents[1] / "checks" / (_m.stem + ".txt")).read_text())
sys.stdout.flush()
raise SystemExit(0)
'''
if kind == "pristine":
    pass
elif kind == "mutate":
    append(code / "euler.py", "# RLT mutation\n")
elif kind == "delete":
    (checks / "euler.txt").unlink()
elif kind == "unlisted":
    (code / "unlisted_probe.py").write_text("x = 1\n")
elif kind == "shadow":
    (code / "sympy.py").write_text(SHADOW)
elif kind == "transcript":
    edit(checks / "identities.txt", "agree with the elastic stress", "agree with the elastic strain")
elif kind == "tolerated":
    append(checks / "axis_audit.txt", "\n\n   \n")
    append(code / "axis_audit.py", "import sys\nprint('RLT stderr probe', file=sys.stderr)\n")
elif kind == "cmdfail":
    append(code / "identities.py", "raise SystemExit(3)\n")
elif kind == "stub":
    (code / "identities.py").write_text("raise SystemExit(0)\n")
elif kind == "brokenmath":
    # Flip one sign, so that a checked identity is false.
    edit(code / "axis_audit.py", "check(-A.inv()*(-A*C)-C)", "check(-A.inv()*(-A*C)+C)")
else:
    sys.exit("unknown mutation")
print("prepared", kind)
