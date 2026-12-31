"""Strict replay of the 25 verification records.

Started as   python -I -S -B -X utf8 strict_replay.py --run RUN --out FILE [options]

Verdicts, written to FILE and used as the exit code:
  ACCEPTED (0)              every check passed with every protection on
  ACCEPTED_WITH_BYPASS (4)  the same, with a protection switched off for a control
  REJECTED (10)             a counterfeit or fault was found; the reasons are listed
  REFUSED (11)              the run may not start at all
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import argparse, hashlib, json, os, resource, shutil, signal, subprocess, tempfile, time, zipfile
from pathlib import Path
import sandbox

HERE = Path(__file__).resolve().parent
PLAN = json.loads((HERE / "plan.json").read_text(encoding="utf-8"))
FROZEN = PLAN["frozen"]
CONTROLS_ONLY = ("anchor", "source", "stage", "imports", "environment", "sandbox")
sha = lambda b: hashlib.sha256(b).hexdigest()

def file_sha(p):
    with open(p, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def walk(root):
    """Every directory entry below root: relative path -> 'file', 'link', 'dir' or 'other'."""
    out = {}
    for base, dirs, files in os.walk(root, followlinks=False):
        for n in dirs + files:
            p = os.path.join(base, n)
            out[os.path.relpath(p, root)] = ("link" if os.path.islink(p) else "dir" if os.path.isdir(p)
                                             else "file" if os.path.isfile(p) else "other")
    return out

class Reject(Exception):
    pass

class Replay:
    def __init__(self, a):
        self.a, self.run = a, Path(a.run)
        self.source = Path(a.source or self.run / "checkout")
        self.env = Path(a.env or self.run / "env")
        self.wheels = Path(a.wheels or self.run / "wheels")
        self.interp = Path(a.interp or self.run / "interp")
        self.pyc = Path(a.pyc or self.run / "pyc")
        self.mpl = self.run / "mpl"
        self.site = self.env / "lib/python3.12/site-packages"
        self.bypass = set(a.bypass)
        self.reasons, self.detail, self.started, self.candidate = [], [], 0, 0
        self.records = {}
        self.digests = {}          # verified file path -> sha256, for module provenance

    def bad(self, code, what=""):
        if code not in self.reasons:
            self.reasons.append(code)
        if len(self.detail) < 40:
            self.detail.append(f"{code} {what}".strip())

    def stop_if_bad(self):
        if self.reasons:
            raise Reject

    # 1. interpreter
    def interpreter(self):
        rows = []
        for top in ("usr/bin", "usr/lib/python3.12"):
            for rel, kind in walk(self.interp / top).items():
                p = f"{top}/{rel}"
                if kind == "link":
                    rows.append((p, f"link {os.readlink(self.interp / p)}  {p}\n"))
                elif kind == "file":
                    d = file_sha(self.interp / p)
                    self.digests[str(self.interp / p)] = d
                    rows.append((p, f"{d}  {p}\n"))
                name = rel.rsplit("/", 1)[-1].lower()
                if name.startswith(("sitecustomize", "usercustomize")) or name.endswith((".pth", "._pth", ".pyc")) \
                        or name in ("pyvenv.cfg", "__pycache__"):
                    self.bad("INTERP_HOOK", p)
        # The shell audit sorts bytewise and hashes the same lines.
        text = "".join(r for _, r in sorted(rows, key=lambda t: t[0].encode()))
        if sha(text.encode()) != FROZEN["interpreter_tree_sha256"]:
            self.bad("INTERP_TREE", str(self.interp))
        self.stop_if_bad()

    # 2. environment: wheel bytes are the anchor, never the installed RECORD
    def environment(self):
        have = {p.name for p in self.wheels.iterdir()}
        for name in sorted(have ^ set(FROZEN["wheels"])):
            self.bad("ENV_WHEEL", name)
        for name, want in FROZEN["wheels"].items():
            if name in have and file_sha(self.wheels / name) != want:
                self.bad("ENV_WHEEL", name)
        self.stop_if_bad()
        want = {}
        for name in FROZEN["wheels"]:
            with zipfile.ZipFile(self.wheels / name) as z:
                for i in z.infolist():
                    if not i.is_dir():
                        want["lib/python3.12/site-packages/" + i.filename] = sha(z.read(i))
        want["pyvenv.cfg"] = sha(FROZEN["pyvenv_cfg"].replace("$INTERP", str(self.interp)).encode())
        disk = walk(self.env)
        for rel, kind in sorted(disk.items()):
            if kind == "dir":
                continue
            if rel == "bin/python":
                if kind != "link" or os.readlink(self.env / rel) != str(self.interp / "usr/bin/python3.12"):
                    self.bad("ENV_HOOK", rel)
                continue
            name = rel.rsplit("/", 1)[-1].lower()
            if name.endswith(".pth") or name.split(".")[0] in ("sitecustomize", "usercustomize"):
                self.bad("ENV_HOOK", rel)
            if rel not in want:
                self.bad("ENV_EXTRA", rel)
            elif kind != "file":
                self.bad("ENV_EXTRA", rel)
            else:
                d = file_sha(self.env / rel)
                self.digests[str(self.env / rel)] = d
                if d != want[rel]:
                    self.bad("ENV_HOOK" if rel == "pyvenv.cfg" else "ENV_FILE", rel)
        for rel in sorted(set(want) - set(disk)):
            self.bad("ENV_MISSING", rel)
        self.stop_if_bad()

    # 3. derived bytecode, compiled in this run from verified sources
    def bytecode(self):
        note = self.run / "results/bytecode.sha256"
        if self.a.pyc or note.exists():
            if tree_digest(self.pyc) != note.read_text().strip():
                self.bad("PYC_DIGEST", str(self.pyc))
        self.stop_if_bad()

    # 4. source identity
    def identity(self):
        raw = (self.source / "SHA256SUMS").read_bytes()
        if "anchor" not in self.bypass and sha(raw) != FROZEN["manifest_sha256"]:
            self.bad("ANCHOR_MANIFEST", sha(raw))
            raise Reject
        listed = dict(reversed(r.split("  ", 1)) for r in raw.decode().splitlines())
        folders = {str(q) for n in listed for q in Path(n).parents} - {"."}
        disk = walk(self.source)
        for rel, kind in sorted(disk.items()):
            if rel == ".git" or rel.startswith(".git/") or rel == "SHA256SUMS":
                continue
            if kind == "link":
                self.bad("SOURCE_LINK", rel)
            elif kind == "dir":
                if rel not in folders:
                    self.bad("SOURCE_UNLISTED", rel + "/")
            elif rel not in listed or kind != "file":
                self.bad("SOURCE_UNLISTED", rel)
            elif file_sha(self.source / rel) != listed[rel]:
                self.bad("SOURCE_DIGEST", rel)
        for rel in sorted(set(listed) - set(disk)):
            self.bad("SOURCE_MISSING", rel)
        self.stop_if_bad()

    # 5. staging: only the 26 programs, read-only, without transcripts
    def make_stage(self):
        self.scratch = Path(self.a.scratch) if self.a.scratch else Path(tempfile.mkdtemp(dir=self.run / "tmp"))
        self.stage, self.tmp = self.scratch / "stage", self.scratch / "private"
        (self.stage / "code").mkdir(parents=True); self.tmp.mkdir()
        src = self.source / "verification/code"
        if "stage" in self.bypass:
            shutil.copytree(src, self.stage / "code", dirs_exist_ok=True)
        else:
            for n in FROZEN["programs"]:
                shutil.copyfile(src / n, self.stage / "code" / n)
        self.staged = {n: file_sha(self.stage / "code" / n) for n in FROZEN["programs"]}
        self.check_stage("before")
        for n in FROZEN["programs"]:
            self.digests[str(self.stage / "code" / n)] = self.staged[n]
        for base, dirs, files in os.walk(self.stage):
            for n in files: os.chmod(os.path.join(base, n), 0o444)

    def check_stage(self, when):
        if "stage" not in self.bypass:
            names = {k for k, v in walk(self.stage / "code").items()}
            for n in sorted(names ^ set(FROZEN["programs"])):
                self.bad("STAGE_EXTRA", f"{when} {n}")
        for n, d in self.staged.items():
            if file_sha(self.stage / "code" / n) != d or ("source" not in self.bypass and "anchor" not in self.bypass
                                                          and d != FROZEN["programs"][n]):
                self.bad("STAGE_DIGEST", f"{when} {n}")
        self.stop_if_bad()

    # 6. one process
    def execute(self, program, args, observe):
        a = self.a
        mode = ["-I"] if a.seed is None else ["-P", "-s"]
        env = dict(PATH="/nonexistent", HOME=str(self.tmp), TMPDIR=str(self.tmp), LANG="C.UTF-8", LC_ALL="C.UTF-8", TZ="UTC",
                   MPLBACKEND="Agg", MPLCONFIGDIR=str(self.mpl), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
        if a.seed is not None:
            env["PYTHONHASHSEED"] = str(a.seed)
        read = [self.interp / "usr", self.env, self.pyc, self.mpl, self.stage, HERE / "launcher.py", *HOST_LIBS]
        note = tempfile.TemporaryFile() if observe else None
        fd = note.fileno() if note else -1
        cmd = [str(self.interp / "usr/bin/python3.12"), *mode, "-S", "-B", "-X", "utf8", "-X", f"pycache_prefix={self.pyc}",
               str(HERE / "launcher.py"), str(self.site), program, str(fd), "open" if "imports" in self.bypass else "allow", *args]
        limit = a.timeout
        def child():
            resource.setrlimit(resource.RLIMIT_AS, (4 << 30,) * 2)
            resource.setrlimit(resource.RLIMIT_FSIZE, (1 << 29,) * 2)
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            if "sandbox" not in self.bypass:
                sandbox.restrict([str(p) for p in read], [str(self.tmp), "/dev/null"])
        self.started += 1; self.candidate += 1
        with tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
            t = time.monotonic()
            p = subprocess.Popen(cmd, cwd=self.stage, env=env, stdin=subprocess.DEVNULL, stdout=fo, stderr=fe,
                                 preexec_fn=child, start_new_session=True, pass_fds=(fd,) if note else ())
            late = False
            try:
                code = p.wait(limit)
            except subprocess.TimeoutExpired:
                late = True
                os.killpg(p.pid, signal.SIGKILL); code = p.wait()
            took = time.monotonic() - t
            fo.seek(0); fe.seek(0)
            out, err = fo.read(), fe.read()
        obs = None
        if note:
            note.seek(0); obs = note.read(); note.close()
        return dict(code=code, late=late, out=out, err=err, obs=obs, seconds=round(took, 2))

    # 7. one record
    def record(self, name):
        program = "code/layouts.py" if name == "paired" else f"code/{name}.py"
        args = ["--check"] if name == "paired" else []
        expected = (self.source / f"verification/checks/{name}.txt").read_bytes()
        r = self.execute(program, args, False)
        rec = self.records[name] = dict(exit_code=r["code"], timed_out=r["late"], stdout_bytes=len(r["out"]),
                                        stdout_sha256=sha(r["out"]), stderr_bytes=len(r["err"]), seconds=r["seconds"])
        if self.a.save_output:
            d = Path(self.a.save_output); d.mkdir(parents=True, exist_ok=True)
            (d / f"{name}.txt").write_bytes(r["out"])
        if r["err"]:
            rec["stderr_tail"] = r["err"].decode("utf-8", "replace")[-700:].replace(str(self.run), "$RUN")
        n = len(self.reasons)
        before = set(self.reasons)
        def bad(code, what=""):
            before.discard(code); self.bad(code, f"{name} {what}")
        ok = True
        if not expected.strip():
            bad("TRANSCRIPT_INVALID"); ok = False
        if r["late"]:
            bad("TIMEOUT"); ok = False
        elif r["code"] != 0:
            bad("EXIT_STATUS", str(r["code"])); ok = False
        if r["out"] != expected:
            bad("STDOUT_BYTES"); ok = False
        if r["err"]:
            bad("STDERR_NONEMPTY"); ok = False
        if ok and self.a.observe:
            o = self.execute(program, args, True)
            if (o["code"], o["out"], o["err"], o["late"]) != (r["code"], r["out"], r["err"], False):
                bad("OBSERVER_MISMATCH")
            ok = self.provenance(name, o["obs"], bad, rec) and ok

    def provenance(self, name, raw, bad, rec):
        if not raw:
            bad("OBSERVER_MISSING"); return False
        import ast
        o = ast.literal_eval(raw.decode("utf-8", "surrogateescape"))
        fine, files, dynamic = True, set(), 0
        own = str(HERE / "launcher.py")
        for f in o["execs"] + o["extensions"]:
            if f.startswith("<"):
                dynamic += 1
                continue
            p = os.path.normpath(os.path.join(self.stage, f))
            if p == own:
                continue
            real = p if p in self.digests else os.path.realpath(p)
            if real in self.digests:
                files.add(real)
            else:
                bad("PROV_MODULE_ORIGIN", p); fine = False
        for m in PLAN["required_modules"][name]:
            if m not in o["modules"]:
                bad("PROV_MISSING_MODULE", m); fine = False
        outside = set()
        roots = [str(x) for x in (self.interp, self.env, self.pyc, self.mpl, self.stage, self.tmp)]
        secret = [str(x) for x in (self.source, self.run / "results", self.run / "checkout", HERE.parents[1])]
        for f in o["opens"]:
            p = os.path.realpath(os.path.join(self.stage, f))
            under = lambda q: p == q or p.startswith(q + "/")
            if any(map(under, roots)) or p == own:
                continue
            outside.add(p)
            if any(map(under, secret)):
                bad("PROV_FILE_OPEN", p); fine = False
        rec["provenance"] = dict(files=len(files), modules=len(o["modules"]), dynamic_code=dynamic,
                                 opens=len(o["opens"]), outside_attempts=sorted(outside))
        if self.a.provenance:
            tag = lambda p: next(t + p[len(r):] for r, t in ((str(self.interp), "interp:"), (str(self.site), "site:"),
                                                              (str(self.stage), "stage:")) if p.startswith(r + "/"))
            self.table[name] = sorted((tag(p), self.digests[p]) for p in files)
        return fine

    def go(self):
        a = self.a
        self.table = {}
        try:
            self.interpreter()
            if "environment" not in self.bypass:
                self.environment()
            self.bytecode()
            if "source" not in self.bypass:
                self.identity()
            self.make_stage()
            names = PLAN["records"] if a.records == "all" else a.records.split(",")
            for n in names:
                self.record(n)
            self.check_stage("after")
            if "source" not in self.bypass:
                self.identity()
        except Reject:
            pass
        verdict = "REJECTED" if self.reasons else "ACCEPTED_WITH_BYPASS" if self.bypass else "ACCEPTED"
        if a.provenance:
            files = sorted({f for t in self.table.values() for f in t})
            index = {f: i for i, f in enumerate(files)}
            Path(a.provenance).write_text(json.dumps(dict(files=[list(f) for f in files],
                records={n: [index[f] for f in t] for n, t in self.table.items()}), separators=(",", ":")) + "\n")
        return dict(verdict=verdict, reasons=sorted(self.reasons), bypassed=sorted(self.bypass), detail=
                    [d.replace(str(self.run), "$RUN") for d in self.detail], programs_started=self.started,
                    landlock_abi=sandbox.abi(), hash_seed="random" if a.seed is None else a.seed, records=self.records)

def tree_digest(root):
    rows = [f"{file_sha(os.path.join(root, r))}  {r}\n" for r, k in sorted(walk(root).items()) if k != "dir"]
    return sha("".join(rows).encode())

HOST_LIBS = [p for p in ("/usr/lib/x86_64-linux-gnu", "/lib64", "/etc/ld.so.cache", "/dev/urandom") if os.path.exists(p)]
if os.path.exists("/etc/ld.so.preload"):      # a host facility: kept working and reported by preflight.sh
    HOST_LIBS += ["/etc/ld.so.preload", *[p for p in open("/etc/ld.so.preload").read().split() if os.path.exists(p)]]
if os.path.isdir("/usr/local/lib"):
    HOST_LIBS += [str(p) for p in Path("/usr/local/lib").glob("lib*.so*") if p.is_file()]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True); ap.add_argument("--out", required=True)
    for n in ("source", "env", "wheels", "interp", "pyc", "scratch", "save-output", "provenance"):
        ap.add_argument("--" + n)
    ap.add_argument("--records", default="all")
    ap.add_argument("--seed", type=int); ap.add_argument("--timeout", type=float, default=600)
    ap.add_argument("--observe", action=argparse.BooleanOptionalAction, default=True)
    ap.add_argument("--bypass", action="append", default=[], choices=CONTROLS_ONLY)
    a = ap.parse_args()
    why = ("ASSERT_DISABLED" if sys.flags.optimize or not __debug__ else
           "HARNESS_MODE" if not (sys.flags.isolated and sys.flags.no_site) else
           "SANDBOX_UNAVAILABLE" if sandbox.abi() < 1 and "sandbox" not in a.bypass else None)
    if why:
        v = dict(verdict="REFUSED", reasons=[why], bypassed=[], detail=[], programs_started=0, records={})
    else:
        v = Replay(a).go()
    Path(a.out).write_text(json.dumps(v, indent=1) + "\n", encoding="utf-8")
    print(v["verdict"], ",".join(v["reasons"]) or "-", "programs started:", v["programs_started"])
    return {"ACCEPTED": 0, "ACCEPTED_WITH_BYPASS": 4, "REJECTED": 10, "REFUSED": 11}[v["verdict"]]

if __name__ == "__main__":
    sys.exit(main())
