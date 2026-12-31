"""Run the frozen plan. Started by preflight.sh with the audited private interpreter.

    python -I -S -B -X utf8 run_001b.py RUN [STEP_ID ...]     (ids: development on toy steps only)
"""
import sys
if sys.flags.optimize or not __debug__:
    sys.exit("REFUSED ASSERT_DISABLED")
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import datetime, hashlib, json, os, shutil, signal, subprocess, time
from pathlib import Path
from judge import judge
import strict_replay as S
PKG = Path(__file__).resolve().parent
RUN = Path(sys.argv[1]).resolve(); only = sys.argv[2:]
RES = RUN / "results"
PLAN, F = S.PLAN, S.FROZEN
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.umask(0o022)
if os.geteuid() == 0: sys.exit("run as an unprivileged user")
for d in ("logs", "verdicts"): (RES / d).mkdir(exist_ok=True)
(RUN / "tmp").mkdir(exist_ok=True)
PY = str(RUN / "interp/usr/bin/python3.12")
NET = {k: v for k, v in os.environ.items() if k in ("HTTPS_PROXY", "https_proxy", "GIT_SSL_CAINFO")}
BASE = dict(PATH="/usr/local/bin:/usr/bin:/bin", LANG="C.UTF-8", LC_ALL="C.UTF-8", TZ="UTC", GIT_TERMINAL_PROMPT="0")

def setup():
    c = RUN / "checkout"; c.mkdir()
    env = {**BASE, **NET, "HOME": str(RUN)}
    for a in (["init", "-q"], ["remote", "add", "origin", F["upstream"]], ["fetch", "-q", "--depth", "1", "origin", F["pin"]],
              ["-c", "core.autocrlf=false", "checkout", "-q", "--detach", F["pin"]]):
        subprocess.run(["/usr/bin/git", "-C", str(c), *a], check=True, env=env)
    with (RES / "setup.txt").open("w") as f:
        r = subprocess.run([PY, "-I", "-S", "-B", "-X", "utf8", str(PKG / "setup_env.py"), str(RUN)], env={**BASE, "HOME": str(RUN)}, stdout=f, stderr=subprocess.STDOUT)
    text = (RES / "setup.txt").read_text().replace(str(RUN), "$RUN"); (RES / "setup.txt").write_text(text); print(text)
    if r.returncode: sys.exit("setup failed")
    # From here on every input is read-only.
    subprocess.run(["chmod", "-R", "a-w", *(str(RUN / d) for d in ("checkout", "interp", "env", "wheels", "alt", "pyc"))], check=True)

def main():
    if not (RUN / "env").exists(): setup()
    commit = subprocess.run(["/usr/bin/git", "-C", str(PKG), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    state = subprocess.run(["/usr/bin/git", "-C", str(PKG), "status", "--porcelain"], capture_output=True, text=True).stdout
    info = dict(registration=PLAN["registration"], commit=commit, worktree_clean=state == "", plan_sha256=S.file_sha(PKG / "plan.json"),
                harness={p.name: S.file_sha(p) for p in sorted(PKG.iterdir()) if p.suffix in (".py", ".sh", ".json", ".tsv", ".sha256", ".patch")},
                started=now(), preregistered_steps=len(PLAN["steps"]))
    receipts = RES / "receipts.jsonl"
    if not only and receipts.exists(): sys.exit("receipts exist: use a new work directory")
    wrong = 0
    for s in PLAN["steps"]:
        if only and s["id"] not in only: continue
        T = RUN / "tmp" / s["id"]
        T.mkdir()
        names = {"$RESULTS": str(RES), "$OUT": str(T / "verdict.json"), "$ENVPY": str(RUN / "env/bin/python"), "$RUN": str(RUN), "$PKG": str(PKG),
                 "$FORK": str(PKG.parents[1]), "$PY": PY, "$T": str(T)}
        def sub(t):
            for k, v in names.items(): t = t.replace(k, v)
            return t
        def hide(b):
            for k in ("$PKG", "$FORK", "$T", "$RUN"): b = b.replace(names[k].encode(), k.encode())
            return b
        why = []
        for kind, target in s["prep"]:
            r = subprocess.run([PY, "-I", "-S", "-B", "-X", "utf8", str(PKG / "controls.py"), kind, str(RUN), sub(target)], env={**BASE, "HOME": str(RUN)}, capture_output=True, text=True)
            if r.returncode: why.append("preparation failed: " + (r.stderr or r.stdout)[-300:])
        started, t, late, code, out, err = now(), time.monotonic(), False, None, b"", b""
        if not why:
            env = {**BASE, "HOME": str(T), **{k: sub(v) for k, v in s["env"].items()}}
            p = subprocess.Popen([sub(a) for a in s["argv"]], cwd=sub(s["cwd"]), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
            try: out, err = p.communicate(timeout=s["timeout_s"])
            except subprocess.TimeoutExpired:
                late = True; os.killpg(p.pid, signal.SIGKILL); out, err = p.communicate()
            code = p.returncode
        out, err = hide(out), hide(err)
        v = T / "verdict.json"
        verdict = hide(v.read_bytes()) if v.exists() else None
        dec = lambda b: b.decode("utf-8", "replace")
        why = why or judge(s, code, late, dec(out), dec(err), dec(verdict) if verdict else None)
        for ext, b in (("stdout", out), ("stderr", err)): (RES / f"logs/{s['id']}.{ext}.txt").write_bytes(b)
        if verdict: (RES / f"verdicts/{s['id']}.json").write_bytes(verdict)
        rec = dict(id=s["id"], argv=s["argv"], cwd=s["cwd"], env=s["env"], prep=s["prep"], exit_code=code, timed_out=late, started=started, seconds=round(time.monotonic() - t, 1),
                   stdout_sha256=S.sha(out), stderr_sha256=S.sha(err), verdict_sha256=S.sha(verdict) if verdict else None, as_registered=not why, differences=why)
        with receipts.open("a") as f: f.write(json.dumps(rec) + "\n")
        wrong += bool(why)
        print(f"{'ok      ' if not why else 'DIFFERS '}{s['id']:12} {rec['seconds']:7.1f}s {s['title']}", *(f"\n         {w}" for w in why), flush=True)
        for q in (RUN / "tmp").iterdir():
            subprocess.run(["find", str(q), "-type", "d", "-exec", "chmod", "u+w", "{}", "+"]); shutil.rmtree(q)
        info.update(ended=now(), steps_run=info.get("steps_run", 0) + 1, differing=wrong)
        (RES / "run.json").write_text(json.dumps(info, indent=1) + "\n")
    print(f"{info['steps_run']} steps, {wrong} different from the registration")
    if only: return wrong
    return subprocess.run([PY, "-I", "-S", "-B", "-X", "utf8", str(PKG / "verify_evidence.py"), "--results", str(RES), "--source", str(RUN / "checkout"), "--stage", "unsealed", "--write-summary"]).returncode

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
