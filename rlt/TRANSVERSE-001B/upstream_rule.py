"""Liveness: would upstream's comparison, which strips outer whitespace, notice this transcript?"""
import sys
from pathlib import Path
a, b = (Path(p, "verification/checks/euler.txt").read_text() for p in sys.argv[1:3])
print("raw text equal:", a == b, "| equal after upstream's strip():", a.strip() == b.strip())
sys.exit(a.strip() != b.strip())
