"""T-B02: the Git tree at the pin, the manifest rows and the files on disk are one set with one content."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import hashlib, subprocess
from pathlib import Path
import strict_replay as S
root = Path(sys.argv[1]); F = S.FROZEN
git = lambda *a: subprocess.run(["/usr/bin/git", "-C", str(root), *a], check=True, capture_output=True).stdout
blobs = {}
for row in git("ls-tree", "-r", "-z", F["pin"]).decode().split("\0")[:-1]:
    meta, name = row.split("\t"); mode, kind, oid = meta.split()
    blobs[name] = (mode, kind, oid)
raw = (root / "SHA256SUMS").read_bytes()
rows = dict(reversed(r.split("  ", 1)) for r in raw.decode().splitlines())
disk = {k for k, v in S.walk(root).items() if v != "dir" and not k.startswith(".git/")}
facts = {
    "commit": git("rev-parse", "HEAD").decode().strip() == F["pin"],
    "tree": git("rev-parse", "HEAD^{tree}").decode().strip() == F["tree"],
    "manifest anchor": S.sha(raw) == F["manifest_sha256"],
    "same names in Git, manifest and disk": set(blobs) == set(rows) | {"SHA256SUMS"} == disk,
    "every blob matches the disk": all(k == "blob" and hashlib.sha1(b"blob %d\0" % len(b := (root / n).read_bytes()) + b).hexdigest() == o for n, (m, k, o) in blobs.items()),
    "every manifest digest matches the disk": all(S.file_sha(root / n) == d for n, d in rows.items()),
    "no links in Git": all(m in ("100644", "100755") for m, _, _ in blobs.values()),
}
for k, v in facts.items(): print("ok  " if v else "FAIL", k)
print(len(blobs), "files in Git,", len(rows), "manifest rows")
sys.exit(not all(facts.values()))
