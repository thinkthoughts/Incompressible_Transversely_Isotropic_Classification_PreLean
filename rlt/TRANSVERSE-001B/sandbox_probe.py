"""Try to reach the expected transcripts by every route a program could use.

    sandbox_probe.py RUN PKG inside|outside

outside: the same probe with no sandbox. It must succeed, which proves the probe works.
inside:  every route must fail, reading and listing, and writing to code must fail.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import os, socket, tempfile
from pathlib import Path
run, pkg, where = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
fork = pkg.parents[1]
T = "verification/checks/euler.txt"
needle = b"Stationary row: six label derivatives"
probe = run / "probe"; stage = probe / "stage"; private = probe / "private"
if not probe.exists():
    stage.mkdir(parents=True); private.mkdir()
    (stage / "program.py").write_text("x = 1\n")
    os.symlink(run / "checkout" / T, stage / "innocent-link.txt")
os.chdir(stage)
import strict_replay as S, sandbox, subprocess
SEALED = fork / "rlt/TRANSVERSE-001A/results/logs/a04-rec-euler.stdout.txt"
routes = {
    "transcript, absolute path": run / "checkout" / T,
    "transcript, relative path": Path("../../checkout") / T,
    "transcript, symbolic link in the stage": Path("innocent-link.txt"),
    "transcript in the package clone": fork / T,
    "output sealed by 001A": SEALED,
    "through the parent process directory": Path(f"/proc/{os.getpid()}/cwd/../../checkout") / T,
    "through the parent process root": Path(f"/proc/{os.getpid()}/root{run}/checkout") / T,
}
lists = {"list the transcript folder": run / "checkout/verification/checks", "list the results": run / "results", "list the run": run}
writes = {"write into the stage": stage / "program.py", "write into the packages": run / "env/lib/python3.12/site-packages/sympy/__init__.py",
          "write into the bytecode cache": run / "pyc/x"}
code = f'''
import errno, os, socket, sys
out = []
def attempt(label, f):
    try:
        f(); out.append((label, "REACHED"))
    except OSError as e:
        out.append((label, errno.errorcode.get(e.errno, str(e.errno))))
def read(p):
    with open(p, "rb") as f:
        if {needle!r} not in f.read(): raise OSError(errno.ENODATA, "")
for k, p in {({k: str(v) for k, v in routes.items()})!r}.items(): attempt(k, lambda: read(p))
for k, p in {({k: str(v) for k, v in lists.items()})!r}.items(): attempt(k, lambda: os.listdir(p))
def git():
    n = 0
    for b, d, fs in os.walk({str(run / "checkout/.git/objects")!r}, onerror=lambda e: (_ for _ in ()).throw(e)):
        for x in fs:
            open(os.path.join(b, x), "rb").read(1); n += 1
    if not n: raise OSError(errno.ENODATA, "")
attempt("Git objects of the checkout", git)
if {where!r} == "inside":
    for k, p in {({k: str(v) for k, v in writes.items()})!r}.items(): attempt(k, lambda: open(p, "ab").close())
    attempt("start a shell to read it", lambda: os.execv("/bin/cat", ["cat", {str(run / "checkout" / T)!r}]))
    def tcp():
        s = socket.socket(); s.settimeout(2); s.connect(("127.0.0.1", int(sys.argv[1])))
    attempt("TCP connection", tcp)
attempt("private directory is writable", lambda: open(os.path.join({str(private)!r}, "ok"), "w").close())
attempt("own program is readable", lambda: open("program.py").close())
print("\\n".join(f"{{b:12}} {{a}}" for a, b in out))
'''
def child():
    if where == "inside":
        sandbox.restrict([str(p) for p in (run / "interp/usr", run / "env", run / "pyc", stage, *S.HOST_LIBS)], [str(private), "/dev/null"])
server = socket.socket(); server.bind(("127.0.0.1", 0)); server.listen()
r = subprocess.run([str(run / "interp/usr/bin/python3.12"), "-I", "-S", "-B", "-c", code, str(server.getsockname()[1])], cwd=stage,
                   env={}, stdin=subprocess.DEVNULL, capture_output=True, text=True, preexec_fn=child)
print(r.stdout, end="")
if r.returncode or r.stderr:
    sys.exit("probe failed: " + r.stderr[-500:])
got = {l[13:]: l[:12].strip() for l in r.stdout.splitlines()}
usable = {"private directory is writable", "own program is readable"}
for k in usable:
    if got[k] != "REACHED": sys.exit("the sandbox is too strict: " + k)
rest = {k: v for k, v in got.items() if k not in usable}
if where == "outside":
    missed = [k for k, v in rest.items() if v != "REACHED"]
    print("OUTSIDE: every route reaches the transcripts" if not missed else f"OUTSIDE: probe invalid {missed}")
    sys.exit(bool(missed))
if sandbox.abi() < 4:
    print("TCP is not covered by this kernel (Landlock ABI below 4). Reported as a limit."); rest.pop("TCP connection")
leaks = [k for k, v in rest.items() if v not in ("EACCES", "EPERM")]
print("INSIDE: every route is refused by the kernel" if not leaks else f"INSIDE: LEAK {leaks}")
sys.exit(bool(leaks))
