#!/usr/bin/env python3
"""T-A05: check that every pointer in scope_map.json exists in the pinned source.

This validates linkage only. The judgments in the map are written by a reader.
"""
import hashlib, json, re, sys
from pathlib import Path
data, root = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2])
bad = 0
def need(ok, *what):
    global bad
    if not ok:
        bad += 1
        print("PROBLEM", *what)
driver = (root / "verification/verify.py").read_text()
names = re.findall(r"'([a-z_0-9]+)'", re.search(r"for name in \[(.*?)\]", driver)[1])
need([g["record"] for g in data["groups"]] == names, "record order differs from the driver")
need(len(names) == 25 and len(set(names)) == 25, "25 distinct records")
index = {}
for row in (root / "docs/Source_index.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| (.+?) \| \[(\w+)\]\(\.\./release/Transverse_Isotropy\.pdf#page=(\d+)\) \| `(.+?)` \| \[.+?\]\(\.\./(.+?)#L(\d+)\)", row)
    if m:
        index[m[4]] = dict(printed=m[1], page=m[2], file=m[5], line=int(m[6]))
used = 0
def label(key):
    global used
    used += 1
    need(key in index, "label", key)
    if key in index:
        i = index[key]
        line = (root / i["file"]).read_text(encoding="utf-8").splitlines()[i["line"] - 1]
        # Figures made by a macro are indexed at the placement, not at a \label.
        need("{" + key + "}" in line or key.split(":")[-1] in line, "source line for", key)
        return i
register = (root / "verification/README.md").read_text(encoding="utf-8")
for g in data["groups"]:
    prog, rec = root / "verification" / g["program"], root / "verification" / g["transcript"]
    need(prog.is_file() and rec.is_file(), "files for", g["record"])
    need(f"({g['program']})" in register, "register entry for", g["record"])
    need(hashlib.sha256(prog.read_bytes()).hexdigest() == g["program_sha256"], "program digest", g["record"])
    need(hashlib.sha256(rec.read_bytes()).hexdigest() == g["transcript_sha256"], "transcript digest", g["record"])
    need(g["kind"] in data["kinds"], "kind", g["record"])
    need(g["labels"], "labels", g["record"])
    for k in g["labels"]:
        label(k)
for c in data["claims"]:
    i = label(c["label"])
    if i:
        need((i["printed"], i["page"], f"{i['file']}#L{i['line']}") == (c["printed"], c["page"], c["source"]), "claim", c["label"])
    for k in c.get("also", []):
        label(k)
    need(c["records"] and set(c["records"]) <= set(names), "records of", c["label"])
    for f in ("claim", "computed", "sampled_or_asserted", "open"):
        need(c[f], f, "for", c["label"])
print(f"records {len(names)}, claims {len(data['claims'])}, label pointers checked {used}, problems {bad}")
sys.exit(1 if bad else 0)
