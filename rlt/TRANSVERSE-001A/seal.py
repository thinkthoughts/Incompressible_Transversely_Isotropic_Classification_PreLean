#!/usr/bin/env python3
"""T-A07: write EVIDENCE_SHA256SUMS over every file under a directory."""
import hashlib, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
files = sorted(p for p in root.rglob("*") if p.is_file() and p != root / "EVIDENCE_SHA256SUMS")
rows = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n" for p in files]
(root / "EVIDENCE_SHA256SUMS").write_text("".join(rows), encoding="utf-8", newline="\n")
print(f"sealed {len(rows)} files")
