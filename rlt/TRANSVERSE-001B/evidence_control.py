"""E1 to E4: offer a damaged copy of the results to the evidence verifier."""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path
kind, res, src, dst = sys.argv[1], *map(Path, sys.argv[2:5])
shutil.copytree(res, dst)
f = dst / "receipts.jsonl"; rows = [json.loads(l) for l in f.read_text().splitlines()]
if kind == "missing": rows = [r for r in rows if r["id"] != "N22"]
if kind == "log":
    p = dst / "outputs/euler.txt"; p.write_bytes(p.read_bytes().replace(b"720/h", b"721/h"))
if kind == "flipped":
    p = dst / "verdicts/N22.json"; v = json.loads(p.read_text()); v.update(verdict="ACCEPTED", reasons=[]); p.write_text(json.dumps(v))
    for r in rows:
        if r["id"] == "N22": r.update(exit_code=0, verdict_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
f.write_text("".join(json.dumps(r) + "\n" for r in rows))
sys.exit(subprocess.run([sys.executable, "-I", "-S", "-B", "-X", "utf8", str(Path(__file__).with_name("verify_evidence.py")), "--results", str(dst), "--source", str(src), "--stage", "control"]).returncode)
