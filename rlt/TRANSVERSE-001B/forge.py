"""Limit L2: build a bundle without running any program and offer it to the offline check."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import json
from pathlib import Path
import strict_replay as S, verify_evidence as V
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
(dst / "outputs").mkdir(parents=True); (dst / "verdicts").mkdir()
records = {}
for n in S.PLAN["records"]:
    b = (src / f"verification/checks/{n}.txt").read_bytes()
    (dst / f"outputs/{n}.txt").write_bytes(b)
    records[n] = dict(exit_code=0, stdout_sha256=S.sha(b), stderr_bytes=0)
(dst / "verdicts/P1.json").write_text(json.dumps(dict(verdict="ACCEPTED", reasons=[], records=records)))
problems = []
n = V.check_records(dst, src, lambda *x: problems.append(x))
print("programs executed for this bundle: 0")
print("OFFLINE CHECK OF THE 25 RECORDS:", "accepted" if n == 25 and not problems else problems)
