"""P5: upstream's own replay output is the 25 saved outputs in order, plus its final line."""
import json, sys
from pathlib import Path
here = Path(__file__).resolve().parent
names = json.loads((here / "plan.json").read_text())["records"]
got = Path(sys.argv[1]).read_bytes()
want = b"".join(Path(sys.argv[2], n + ".txt").read_bytes() for n in names)
i = got.find(want)
rest = (got[:i], got[i + len(want):]) if i >= 0 else None
print("25 outputs in order:", i >= 0, "| other text:", rest)
sys.exit(not (rest and rest[1].startswith(b"Reproduced twenty-four groups") and rest[1].count(b"\n") == 1))
