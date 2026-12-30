#!/usr/bin/env python3
"""Recompute every conclusion from logs, receipts, required.json and the pinned source.

Stored status fields are checked against the recomputation and never trusted.
Stages: final     every required receipt and an intact seal over this package
        unsealed  every required receipt, no seal yet (used by the harness)
        baseline  receipts of T-A01 to T-A05 and a seal inside --results (used by the controls)
Exit 0 only if no problem is found.
"""
import argparse, collections, hashlib, json, sys
from pathlib import Path
PKG = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--results", default=str(PKG / "results"))
ap.add_argument("--source", default=str(PKG.parents[1]), help="tree holding the upstream files")
ap.add_argument("--stage", choices=("final", "unsealed", "baseline"), default="final")
ap.add_argument("--write-summary", action="store_true")
a = ap.parse_args()
res, src = Path(a.results).resolve(), Path(a.source).resolve()
planfile = PKG / "required.json"
PLAN = json.loads(planfile.read_text(encoding="utf-8"))
problems = []
def problem(kind, *detail):
    problems.append(kind)
    print("PROBLEM", kind, *detail)
sha = lambda b: hashlib.sha256(b).hexdigest()

# 1. Seal
sealed = {"final": PKG, "baseline": res}.get(a.stage)
if sealed:
    f = sealed / "EVIDENCE_SHA256SUMS"
    listed = {}
    if not f.is_file():
        problem("SEAL_MISSING")
    else:
        listed = {r.split("  ", 1)[1]: r.split("  ", 1)[0] for r in f.read_text(encoding="utf-8").splitlines()}
    disk = {p.relative_to(sealed).as_posix(): p for p in sealed.rglob("*") if p.is_file() and p != f
            and "__pycache__" not in p.parts}
    for n in sorted(set(listed) | set(disk)):
        if n not in disk: problem("SEAL_FILE_MISSING", n)
        elif n not in listed: problem("SEAL_UNLISTED", n)
        elif sha(disk[n].read_bytes()) != listed[n]: problem("SEAL_DIGEST", n)

# 2. Pinned upstream inputs used below are the ones in the manifest.
manifest = {r.split("  ", 1)[1]: r.split("  ", 1)[0] for r in (src / "SHA256SUMS").read_text(encoding="utf-8").splitlines()}
def transcript(name):
    rel = f"verification/checks/{name}.txt"
    b = (src / rel).read_bytes()
    if sha(b) != manifest.get(rel):
        problem("SOURCE_DIGEST", rel)
    return b

# 3. Receipts: complete, unique, of the registered command, with intact logs and expected outcome
rows = json.loads((res / "receipts.json").read_text(encoding="utf-8"))
runinfo = json.loads((res / "run.json").read_text(encoding="utf-8"))
if runinfo["required_json_sha256"] != sha(planfile.read_bytes()):
    problem("PLAN_CHANGED")
names = runinfo["paths"]
def subst(t):
    for k in ("$RUN", "$PKG", "$FORK", "$PY", "$SYS"):
        t = t.replace(k, names[k])
    return t
count = collections.Counter(r["id"] for r in rows)
R = {r["id"]: r for r in rows}
plan = {i["id"]: i for i in PLAN["invocations"]}
required = [i for i in plan if a.stage != "baseline" or plan[i]["obligation"] not in ("T-A06", "T-A07")]
for i in count:
    if i not in plan: problem("UNKNOWN_RECEIPT", i)
    if count[i] > 1: problem("DUPLICATE_RECEIPT", i)
out, table, verdict = {}, [], {}
for i in required:
    before = len(problems)
    item, r = plan[i], R.get(i)
    if r is None:
        problem("MISSING_RECEIPT", i); verdict[i] = False
        continue
    for k in ("argv", "cwd", "timeout_s", "obligation"):
        if r[k] != item[k]: problem("COMMAND", i, k)
    if r["env"] != item.get("env", {}): problem("COMMAND", i, "env")
    data = {}
    for k in ("stdout", "stderr"):
        p = res / r[k]["log"]
        if r[k]["log"] != f"logs/{i}.{k}.txt" or not p.is_file():
            problem("MISSING_LOG", i, k); data[k] = b""
            continue
        data[k] = p.read_bytes()
        if (len(data[k]), sha(data[k])) != (r[k]["bytes"], r[k]["sha256"]): problem("LOG_DIGEST", i, k)
    out[i] = data["stdout"]
    want, code, late = item["expect"], r["exit_code"], r["timed_out"]
    fine = late if want == "timeout" else (not late and (code == 0) == (want == "zero"))
    text = (data["stdout"] + b"\n" + data["stderr"]).decode("utf-8", "replace")
    if not fine: problem("OUTCOME", i, f"exit {code}, timed_out {late}, expected {want}")
    for w in item.get("contains", []):
        if subst(w) not in text: problem("TEXT", i, "missing:", w)
    for w in item.get("absent", []):
        if subst(w) in text: problem("TEXT", i, "unexpected:", w)
    if item.get("stdout_empty") and data["stdout"]: problem("TEXT", i, "stdout is not empty")
    if "transcript" in item:
        t = transcript(item["transcript"])
        same = data["stdout"].strip() == t.strip() and bool(t.strip())
        if not same: problem("TRANSCRIPT", i)
        if i.startswith("a04-rec-"):
            table.append(dict(record=item["transcript"], exit_code=code, strip_equal=same, raw_equal=data["stdout"] == t,
                              stdout_sha256=sha(data["stdout"]), transcript_sha256=sha(t), stderr_bytes=len(data["stderr"]),
                              cpu_s=r["cpu_s"], wall_s=r["wall_s"], max_rss_mb=r["max_rss_mb"]))
    if (r["status"] == "AS_EXPECTED") != (len(problems) == before): problem("STATUS_FIELD", i)
    verdict[i] = len(problems) == before

# 4. The driver printed exactly the 25 individually captured outputs, in release order.
if "a04-driver" in out:
    text = out["a04-driver"]
    body = b"".join(out.get(f"a04-rec-{n}", b"") for n in PLAN["records"])
    head = b"$PY -B verification/verify.py\n".replace(b"$PY", names["$PY"].encode())
    tail = b"Reproduced twenty-four groups of algebraic checks and the six paired-view checks.\n"
    if text != head + body + tail: problem("DRIVER_CONCATENATION")
if len(table) != 25: problem("RECORD_COUNT", len(table))

obligations = {}
for i in required:
    o = obligations.setdefault(plan[i]["obligation"], dict(required=0, as_expected=0))
    o["required"] += 1; o["as_expected"] += verdict.get(i, False)
obligations = dict(sorted(obligations.items()))
summary = dict(registration=PLAN["registration"], pin=PLAN["pin"], problems=len(problems),
               strip_equal=sum(t["strip_equal"] for t in table), raw_equal=sum(t["raw_equal"] for t in table),
               obligations=obligations, records=table,
               controls=[dict(id=i, expected=plan[i]["expect"], exit_code=R[i]["exit_code"], as_expected=verdict[i],
                              meaning=plan[i]["note"]) for i in required if "note" in plan[i] and i in R])
if a.write_summary:
    (res / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
elif a.stage == "final" and json.loads((res / "summary.json").read_text(encoding="utf-8")) != summary:
    problem("SUMMARY_FIELD", "summary.json differs from the recomputation")
for o, c in obligations.items():
    print(f"{o}: {c['as_expected']} of {c['required']} as registered")
print(f"records strip-equal {summary['strip_equal']}/25, byte-equal {summary['raw_equal']}/25")
print("EVIDENCE OK" if not problems else f"EVIDENCE REJECTED, {len(problems)} problems")
sys.exit(1 if problems else 0)
