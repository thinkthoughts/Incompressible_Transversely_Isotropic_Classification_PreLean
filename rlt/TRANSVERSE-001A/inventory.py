#!/usr/bin/env python3
"""T-A01/T-A07: independent audit of a source tree against its SHA256SUMS.

Shares no code with upstream scripts/manifest.py. Unlike that script it also
reports files that are present but unlisted, and with --git it compares every
file with the blob recorded in the commit. Exit 0 only when nothing is found.
"""
import argparse, collections, hashlib, os, re, stat, subprocess, sys
from pathlib import Path, PurePosixPath

ap = argparse.ArgumentParser()
ap.add_argument("root")
ap.add_argument("--git", action="store_true", help="also compare with the commit at HEAD")
ap.add_argument("--rows", type=int, default=273)
ap.add_argument("--out", help="write a TSV inventory here")
a = ap.parse_args()
root = Path(a.root).resolve()
found = []
def problem(kind, detail):
    found.append(kind)
    print(f"PROBLEM {kind} {detail}")

raw = (root / "SHA256SUMS").read_bytes()
if b"\r" in raw or not raw.endswith(b"\n"):
    problem("FORMAT", "SHA256SUMS line endings")
rows = raw.decode("utf-8").split("\n")[:-1]
listed = collections.OrderedDict()
for n, row in enumerate(rows, 1):
    m = re.fullmatch(r"([0-9a-f]{64})  (.+)", row)
    if not m:
        problem("FORMAT", f"line {n}")
        continue
    name = m[2]
    p = PurePosixPath(name)
    if (p.is_absolute() or ".." in p.parts or "." in name.split("/") or "" in name.split("/")
            or "\\" in name or any(ord(c) < 32 or ord(c) == 127 for c in name)):
        problem("UNSAFE_PATH", repr(name))
        continue
    if name in listed:
        problem("DUPLICATE", name)
    listed[name] = m[1]
if len(rows) != a.rows:
    problem("ROW_COUNT", f"{len(rows)} (registered {a.rows})")
if list(listed) != sorted(listed):
    problem("ORDER", "rows are not sorted by path")
folded = collections.Counter(n.casefold() for n in listed)
for n in listed:
    if folded[n.casefold()] > 1:
        problem("CASE_COLLISION", n)

# Walk the tree without following links.
disk = {}
for base, dirs, files in os.walk(root, followlinks=False):
    if Path(base) == root:
        dirs[:] = [d for d in dirs if d != ".git"]
        files = [f for f in files if f != ".git"]
    for d in list(dirs):
        if (Path(base) / d).is_symlink():
            problem("SYMLINK", str((Path(base) / d).relative_to(root)))
    for f in files:
        q = Path(base) / f
        rel = q.relative_to(root).as_posix()
        mode = q.lstat().st_mode
        if not stat.S_ISREG(mode):
            problem("NOT_REGULAR", rel)
            continue
        disk[rel] = q
out = []
for name, want in listed.items():
    if name not in disk:
        problem("MISSING", name)
        continue
    data = disk[name].read_bytes()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        problem("DIGEST", name)
    out.append((name, len(data), want, got, hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()))
for name in sorted(set(disk) - set(listed) - {"SHA256SUMS"}):
    problem("UNLISTED", name)

if a.git:
    tree = subprocess.run(["git", "ls-tree", "-r", "-z", "HEAD"], cwd=root, check=True,
                          stdout=subprocess.PIPE).stdout.decode("utf-8").split("\0")[:-1]
    blobs = {}
    for t in tree:
        meta, name = t.split("\t", 1)
        mode, kind, oid = meta.split()
        blobs[name] = oid
        if mode != "100644" or kind != "blob":
            problem("GIT_MODE", f"{mode} {kind} {name}")
    for name in sorted(set(blobs) - set(listed) - {"SHA256SUMS"}):
        problem("OMITTED_FROM_MANIFEST", name)
    for name in sorted(set(listed) - set(blobs)):
        problem("NOT_IN_COMMIT", name)
    for name, _, _, _, oid in out:
        if blobs.get(name) != oid:
            problem("GIT_BLOB", name)
    if hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() != blobs.get("SHA256SUMS"):
        problem("GIT_BLOB", "SHA256SUMS")
    print(f"commit tree entries {len(blobs)}, manifest itself is the only one unlisted: "
          f"{set(blobs) - set(listed) == {'SHA256SUMS'}}")
if a.out:
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("path\tbytes\tmanifest_sha256\tcomputed_sha256\tgit_blob_sha1\n")
        for r in out:
            f.write("\t".join(map(str, r)) + "\n")
print(f"rows {len(rows)}, distinct paths {len(listed)}, digests recomputed {len(out)}, problems {len(found)}")
print("manifest sha256", hashlib.sha256(raw).hexdigest())
sys.exit(1 if found else 0)
