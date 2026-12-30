#!/usr/bin/env python3
"""T-A01: the RLT branch only adds files, and the registration is unchanged."""
import subprocess, sys
fork, pin, reg = sys.argv[1:4]
def git(*a):
    return subprocess.run(["git", *a], cwd=fork, check=True, stdout=subprocess.PIPE, text=True).stdout
bad = 0
for anc in (pin, reg):
    if subprocess.run(["git", "merge-base", "--is-ancestor", anc, "HEAD"], cwd=fork).returncode:
        print("PROBLEM not an ancestor of HEAD:", anc); bad = 1
rows = [r.split("\t") for r in git("diff", "--name-status", "--no-renames", pin, "HEAD").splitlines()]
for status, name in rows:
    if status != "A" or not (name == "RLT-TRANSVERSE-001A.md" or name.startswith("rlt/TRANSVERSE-001A/")):
        print("PROBLEM upstream change", status, name); bad = 1
spec = [git("rev-parse", f"{c}:RLT-TRANSVERSE-001A.md").strip() for c in (reg, "HEAD")]
if spec[0] != spec[1]:
    print("PROBLEM registration text changed"); bad = 1
if git("status", "--porcelain").strip():
    print("PROBLEM package checkout has uncommitted changes"); bad = 1
print("package commit", git("rev-parse", "HEAD").strip())
print(f"paths added since the pin: {len(rows)}. Upstream paths modified, deleted or renamed: "
      f"{sum(r[0] != 'A' for r in rows)}")
sys.exit(bad)
