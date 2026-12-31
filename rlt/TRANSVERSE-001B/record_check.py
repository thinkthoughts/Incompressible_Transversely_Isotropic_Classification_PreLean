"""Liveness for N12: does an installed RECORD file vouch for a changed package?"""
import base64, csv, hashlib, sys
from pathlib import Path
site = Path(sys.argv[1]); r = next(site.glob("sympy-*.dist-info")) / "RECORD"
wrong = [n for n, h, _ in csv.reader(r.open()) if h and h.split("=")[1] != base64.urlsafe_b64encode(hashlib.sha256((site / n).read_bytes()).digest()).rstrip(b"=").decode()]
print("RECORD agrees with every installed SymPy file" if not wrong else f"RECORD disagrees: {wrong}")
sys.exit(bool(wrong))
