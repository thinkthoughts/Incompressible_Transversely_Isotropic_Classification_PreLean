#!/usr/bin/env python3
"""T-A06: copy the evidence recorded so far, damage it in one named way, reseal if asked."""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path
kind, src, dst, pkg = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
T = "a04-rec-euler"
shutil.copytree(src, dst)
def seal():
    subprocess.run([sys.executable, "-I", str(pkg / "seal.py"), str(dst)], check=True)
f = dst / "receipts.json"
R = json.loads(f.read_text())
rec = next(r for r in R if r["id"] == T)
log = dst / rec["stdout"]["log"]
def save():
    f.write_text(json.dumps(R, indent=1) + "\n")
def refresh():
    b = log.read_bytes()
    rec["stdout"].update(bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
    save()
if kind == "pristine":
    seal()
elif kind == "missing-receipt":
    R.remove(rec); save(); seal()
elif kind == "missing-log":
    log.unlink(); seal()
elif kind == "altered-log":               # same length, receipt and seal untouched
    seal(); log.write_bytes(log.read_bytes().replace(b"720", b"721"))
elif kind == "altered-log-resealed":      # forged consistently in receipt and seal
    log.write_bytes(log.read_bytes().replace(b"720", b"721")); refresh(); seal()
elif kind == "false-exit":                # a failing command labelled as a success
    rec["exit_code"] = 1; save(); seal()
elif kind == "false-success":             # exit 0 with no output
    log.write_bytes(b""); refresh(); seal()
elif kind == "wrong-command":             # evidence from some other command
    rec["argv"] = ["true"]; save(); seal()
elif kind == "unsealed-edit":
    seal(); (dst / "environment.json").write_text("{}\n")
else:
    sys.exit("unknown damage")
print("prepared", kind)
