"""Compare a second run with the sealed results.   compare_runs.py OTHER_RESULTS

Compared: every exit code and verdict, reasons, programs started, and the 25 outputs byte for byte.
Not compared: times, dates, host facts and wording of error messages.
"""
import json, sys
from pathlib import Path
a, b = Path(__file__).resolve().parent / "results", Path(sys.argv[1])
diff = []
def rows(p): return {r["id"]: r for r in map(json.loads, (p / "receipts.jsonl").read_text().splitlines())}
x, y = rows(a), rows(b)
for i in sorted(x.keys() | y.keys()):
    if i not in x or i not in y: diff.append(f"{i} receipt in one run only"); continue
    if (x[i]["exit_code"], x[i]["argv"]) != (y[i]["exit_code"], y[i]["argv"]): diff.append(f"{i} exit or command")
    p, q = a / f"verdicts/{i}.json", b / f"verdicts/{i}.json"
    if p.exists() != q.exists(): diff.append(f"{i} verdict file"); continue
    if p.exists():
        v, w = json.loads(p.read_text()), json.loads(q.read_text())
        for k in ("verdict", "reasons", "programs_started", "hash_seed", "bypassed"):
            if v.get(k) != w.get(k): diff.append(f"{i} {k}")
        out = lambda z: {n: (r["exit_code"], r["stdout_sha256"]) for n, r in z["records"].items()}
        if out(v) != out(w): diff.append(f"{i} record outputs")
for p in sorted((a / "outputs").iterdir()):
    if p.read_bytes() != (b / "outputs" / p.name).read_bytes(): diff.append(f"output {p.name}")
pa, pb = (json.loads((p / "provenance.json").read_text()) for p in (a, b))
for n in pa["records"]:
    s, t = ({tuple(q["files"][i]) for i in q["records"][n]} for q in (pa, pb))
    if s != t: print(f"NOTE {n}: {len(s ^ t)} loaded files differ")
print(len(x), "steps compared,", len(diff), "differences"); print(*diff, sep="\n")
sys.exit(bool(diff))
