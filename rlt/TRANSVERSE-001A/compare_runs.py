#!/usr/bin/env python3
"""T-A08 helper: compare a reviewer's results directory with the sealed developer results.

Applies only the normalization declared in required.json. Exit 0 if every
`exact` invocation and all 25 records agree. Verify both runs separately first.
"""
import hashlib, json, sys
from pathlib import Path
PKG = Path(__file__).resolve().parent
PLAN = json.loads((PKG / "required.json").read_text(encoding="utf-8"))
dirs = [PKG / "results", Path(sys.argv[1])]
runs = [json.loads((d / "run.json").read_text(encoding="utf-8")) for d in dirs]
recs = [{r["id"]: r for r in json.loads((d / "receipts.json").read_text(encoding="utf-8"))} for d in dirs]
bad = 0
if runs[0]["required_json_sha256"] != runs[1]["required_json_sha256"]:
    print("DIFFERS required.json"); bad += 1
def text(k, i, raw=False):
    b = (dirs[k] / recs[k][i]["stdout"]["log"]).read_bytes()
    if not raw:
        for name in ("$PY", "$PKG", "$FORK", "$RUN"):
            b = b.replace(runs[k]["paths"][name].encode(), name.encode())
    return b
tally = dict(exact=0, status=0, report=0)
for item in PLAN["invocations"]:
    i, mode = item["id"], item["compare"]
    if any(i not in r for r in recs):
        print("DIFFERS missing", i); bad += 1; continue
    tally[mode] += 1
    if recs[1][i]["status"] != "AS_EXPECTED" or recs[0][i]["status"] != "AS_EXPECTED":
        print("DIFFERS outcome", i); bad += 1
    raw = i.startswith("a04-rec-")
    x, y = text(0, i, raw), text(1, i, raw)
    if mode == "exact" and x != y:
        print("DIFFERS stdout", i); bad += 1
    if mode == "report" and x != y:
        for l in sorted(set(x.splitlines()) ^ set(y.splitlines())):
            print("NOTE", i, ("developer " if l in x.splitlines() else "reviewer ") + l.decode())
if (dirs[0] / "inventory.tsv").read_bytes() != (dirs[1] / "inventory.tsv").read_bytes():
    print("DIFFERS inventory.tsv"); bad += 1
print(f"compared {tally}, differences {bad}")
sys.exit(1 if bad else 0)
