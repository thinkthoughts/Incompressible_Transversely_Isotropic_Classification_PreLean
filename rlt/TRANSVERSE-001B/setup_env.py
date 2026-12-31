"""Build the package environment directly from digest-verified wheels.

No installer runs. Every file is written from the bytes of a wheel whose SHA-256
is in the frozen plan. Then warm two caches inside the sandbox: bytecode compiled
from these verified sources, and Matplotlib's font list.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import json, os, shutil, subprocess, zipfile
from pathlib import Path
import sandbox, strict_replay as S
run = Path(sys.argv[1])
env, interp, site = run / "env", run / "interp", run / "env/lib/python3.12/site-packages"
site.mkdir(parents=True); (env / "bin").mkdir()
os.symlink(interp / "usr/bin/python3.12", env / "bin/python")
(env / "pyvenv.cfg").write_text(S.FROZEN["pyvenv_cfg"].replace("$INTERP", str(interp)))
count = 0
for name, want in S.FROZEN["wheels"].items():
    if S.file_sha(run / "wheels" / name) != want:
        sys.exit("ENV_WHEEL " + name)
    with zipfile.ZipFile(run / "wheels" / name) as z:
        for i in z.infolist():
            p = Path(i.filename)
            if p.is_absolute() or ".." in p.parts:
                sys.exit("unsafe wheel path " + i.filename)
            if i.is_dir():
                continue
            t = site / p
            t.parent.mkdir(parents=True, exist_ok=True)
            with z.open(i) as f, t.open("xb") as o:
                shutil.copyfileobj(f, o)
            count += 1
print(f"{len(S.FROZEN['wheels'])} verified wheels unpacked, {count} files, no installer used")
for d in ("pyc", "mpl", "warm", "warm/private"):
    (run / d).mkdir()

def warm(script, write):
    def child():
        sandbox.restrict([str(p) for p in (interp / "usr", env, run / "pyc", run / "mpl", S.HERE / "launcher.py", S.HERE / script,
                                           *S.HOST_LIBS)], [str(write), str(run / "warm/private"), "/dev/null"])
    e = dict(PATH="/nonexistent", HOME=str(run / "warm/private"), TMPDIR=str(run / "warm/private"), LANG="C.UTF-8", LC_ALL="C.UTF-8",
             MPLBACKEND="Agg", MPLCONFIGDIR=str(run / "mpl"), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    r = subprocess.run([str(interp / "usr/bin/python3.12"), "-I", "-S", "-B", "-X", "utf8", "-X", f"pycache_prefix={run / 'pyc'}",
                        str(S.HERE / "launcher.py"), str(site), str(S.HERE / script), "-1", "allow", str(site)],
                       cwd=run / "warm", env=e, preexec_fn=child, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print(script, "exit", r.returncode, r.stdout.strip()[-300:])
    if r.stderr.strip():
        print("  stderr:", r.stderr.strip()[-300:].replace(str(run), "$RUN"))
    if r.returncode:
        sys.exit(1)
warm("warm_bytecode.py", run / "pyc")
warm("warm_fonts.py", run / "mpl")
d = S.tree_digest(run / "pyc")
(run / "results/bytecode.sha256").write_text(d + "\n")
print("bytecode cache sha256", d)
import platform
(run / "results/environment.json").write_text(json.dumps(dict(
    python=sys.version, interpreter_sha256=S.file_sha(interp / "usr/bin/python3.12"), interpreter_tree=S.FROZEN["interpreter_tree_sha256"],
    flags=str(sys.flags), wheels=S.FROZEN["wheels"], platform=platform.platform(), landlock_abi=sandbox.abi(),
    tcp_refused_by_sandbox=sandbox.abi() >= 4, uid_is_root=os.geteuid() == 0, host_paths_readable_in_sandbox=S.HOST_LIBS), indent=1) + "\n")
