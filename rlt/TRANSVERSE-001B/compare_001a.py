"""P2: the saved outputs of P1 against the digests sealed in 001A."""
import hashlib, json, sys
from pathlib import Path
out, pkg = Path(sys.argv[1]), Path(sys.argv[2])
want = {r["record"]: r["stdout_sha256"] for r in json.loads((pkg / "results/summary.json").read_text())["records"]}
got = {n: hashlib.sha256((out / f"{n}.txt").read_bytes()).hexdigest() for n in want}
n = sum(got[k] == want[k] for k in want)
print(n, "of", len(want), "outputs equal the digests sealed in 001A")
sys.exit(not (n == len(want) == 25 and len(list(out.iterdir())) == 25))
