"""Recompute every conclusion from the raw logs, verdict files, frozen plan and pinned source.

Stages: final     everything, plus the seal and the unchanged 001A directory
        unsealed  everything, no seal yet (used by the harness)
        control   as unsealed, receipts E1 to E4 not yet required (used by those controls)
Exit 0 only if no problem is found. This check reads files. It cannot tell a genuine run
from a forged one (limit L2): that takes an independent rerun.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import argparse, collections, json
from pathlib import Path
from judge import judge
import strict_replay as S
PKG = Path(__file__).resolve().parent
PLAN, F = S.PLAN, S.FROZEN

def check_records(res, src, problem):
    """The 25 saved outputs against the anchored transcripts and against the P1 verdict."""
    raw = (src / "SHA256SUMS").read_bytes()
    if S.sha(raw) != F["manifest_sha256"]: problem("ANCHOR_MANIFEST")
    rows = dict(reversed(r.split("  ", 1)) for r in raw.decode().splitlines())
    v = json.loads((res / "verdicts/P1.json").read_text())
    if sorted(p.name for p in (res / "outputs").iterdir()) != sorted(n + ".txt" for n in PLAN["records"]): problem("OUTPUT_SET")
    equal = 0
    for n in PLAN["records"]:
        rel = f"verification/checks/{n}.txt"
        want, got = (src / rel).read_bytes(), (res / f"outputs/{n}.txt").read_bytes()
        if S.sha(want) != rows[rel]: problem("SOURCE_DIGEST", rel)
        r = v["records"].get(n, {})
        if got != want or not want.strip(): problem("OUTPUT_BYTES", n)
        elif r.get("stdout_sha256") != S.sha(got) or r.get("exit_code") != 0 or r.get("stderr_bytes") != 0: problem("OUTPUT_RECEIPT", n)
        else: equal += 1
    return equal

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", default=str(PKG / "results")); ap.add_argument("--source", default=str(PKG.parents[1]))
    ap.add_argument("--stage", choices=("final", "unsealed", "control"), default="final"); ap.add_argument("--write-summary", action="store_true")
    a = ap.parse_args()
    res, src = Path(a.results), Path(a.source)
    problems = []
    def problem(*x): problems.append(x); print("PROBLEM", *x)
    info = json.loads((res / "run.json").read_text())
    if info["plan_sha256"] != S.file_sha(PKG / "plan.json"): problem("PLAN_CHANGED")
    for n, d in info["harness"].items():
        if not (PKG / n).is_file() or S.file_sha(PKG / n) != d: problem("HARNESS_CHANGED", n)
    rows = [json.loads(l) for l in (res / "receipts.jsonl").read_text().splitlines()]
    count = collections.Counter(r["id"] for r in rows); R = {r["id"]: r for r in rows}
    steps = {s["id"]: s for s in PLAN["steps"]}
    for i, c in count.items():
        if i not in steps: problem("UNKNOWN_RECEIPT", i)
        if c > 1: problem("DUPLICATE_RECEIPT", i)
    table, good = collections.defaultdict(collections.Counter), {}
    for i, s in steps.items():
        if a.stage == "control" and i.startswith("E"): continue
        table[s["cls"]]["registered"] += 1
        r = R.get(i)
        if not r: problem("MISSING_RECEIPT", i); continue
        for k in ("argv", "cwd", "env", "prep"):
            if r[k] != s[k]: problem("COMMAND", i, k)
        text = {}
        for k in ("stdout", "stderr"):
            b = (res / f"logs/{i}.{k}.txt").read_bytes(); text[k] = b.decode("utf-8", "replace")
            if S.sha(b) != r[k + "_sha256"]: problem("LOG_DIGEST", i, k)
        f = res / f"verdicts/{i}.json"; v = f.read_bytes() if f.exists() else None
        if (S.sha(v) if v is not None else None) != r["verdict_sha256"]: problem("VERDICT_DIGEST", i)
        why = judge(s, r["exit_code"], r["timed_out"], text["stdout"], text["stderr"], v.decode() if v else None)
        good[i] = not why
        if why: problem("OUTCOME", i, *why)
        else: table[s["cls"]]["as_registered"] += 1
        if r["as_registered"] != (not why): problem("STORED_STATUS", i)
    equal = check_records(res, src, problem) if "P1" in R else 0
    if "P1" in R:
        one = json.loads((res / "verdicts/P1.json").read_text())["records"]
        for i in ("P3-0", "P3-1", "P4"):
            other = json.loads((res / f"verdicts/{i}.json").read_text())["records"]
            if {n: x["stdout_sha256"] for n, x in other.items()} != {n: x["stdout_sha256"] for n, x in one.items()}: problem("REPEAT_DIFFERS", i)
        prov = json.loads((res / "provenance.json").read_text())
        for n in PLAN["records"]:
            files = {tuple(prov["files"][k]) for k in prov["records"].get(n, [])}
            p = "layouts.py" if n == "paired" else n + ".py"
            staged = {f for f in files if f[0].startswith("stage:")}
            want = {p, "placement.py"} if n == "paired" else {p}
            if staged != {(f"stage:/code/{q}", F["programs"][q]) for q in want}: problem("PROVENANCE", n)
            if any(not f[0].startswith(("stage:/", "site:/", "interp:/")) for f in files): problem("PROVENANCE", n)
    if a.stage == "final":
        for folder, want in ((PKG, None), (PKG.parent / "TRANSVERSE-001A", F["evidence_001a"])):
            seal = folder / "EVIDENCE_SHA256SUMS"
            if want and S.file_sha(seal) != want: problem("SEAL_001A")
            listed = dict(reversed(r.split("  ", 1)) for r in seal.read_text().splitlines())
            disk = {k for k, v in S.walk(folder).items() if v != "dir"} - {"EVIDENCE_SHA256SUMS"}
            for n in sorted(disk ^ set(listed)): problem("SEAL_SET", folder.name, n)
            for n in sorted(disk & set(listed)):
                if S.file_sha(folder / n) != listed[n]: problem("SEAL_DIGEST", folder.name, n)
    ob = collections.defaultdict(lambda: [0, 0])
    for i, s in steps.items():
        ob[s["obligation"]][0] += 1; ob[s["obligation"]][1] += bool(good.get(i))
    for c, t in table.items(): print(f"{c:12} {t['as_registered']} of {t['registered']} as registered")
    print(f"records: {equal} of 25 byte-equal to the anchored transcripts")
    if a.write_summary:
        (res / "summary.json").write_text(json.dumps(dict(registration=PLAN["registration"], amendment=PLAN["amendment"], pin=F["pin"], problems=len(problems),
            records_byte_equal=equal, classes={k: dict(v) for k, v in table.items()}, obligations={k: dict(registered=v[0], as_registered=v[1]) for k, v in sorted(ob.items())}), indent=1) + "\n")
    print("EVIDENCE OK" if not problems else f"EVIDENCE NOT OK: {len(problems)} problems")
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
