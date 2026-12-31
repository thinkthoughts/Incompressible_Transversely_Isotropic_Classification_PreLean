"""Write EVIDENCE_SHA256SUMS over every file of this directory."""
import hashlib
from pathlib import Path
root = Path(__file__).resolve().parent
files = sorted(p for p in root.rglob("*") if p.is_file() and p.name != "EVIDENCE_SHA256SUMS")
(root / "EVIDENCE_SHA256SUMS").write_bytes("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root).as_posix()}\n" for p in files).encode())
print("sealed", len(files), "files")
