#!/usr/bin/env python3
"""RLT-TRANSVERSE-001A acceptance harness. Standard library only.

    python3.12 run_baseline.py --work NEW_DIRECTORY

Runs every invocation in required.json, in order, as an unprivileged user and
under resource limits. Each one gets a receipt with its command, directory,
exit code, timeout, log digests and sizes. There is no partial mode: the run
continues after a failure so that failures are recorded, and it succeeds only
when every invocation has its preregistered outcome.

Exit codes: 0 all as expected, 1 at least one unexpected outcome, 2 cannot start.
"""
import argparse, datetime as dt, hashlib, json, os, resource, shutil, signal, subprocess as sp, sys, time
from pathlib import Path

PKG = Path(__file__).resolve().parent
PLAN = json.loads((PKG / "required.json").read_text(encoding="utf-8"))
NETWORK_ENV = ("HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "http_proxy", "https_proxy", "no_proxy", "SSL_CERT_FILE",
               "PIP_CERT", "PIP_INDEX_URL", "GIT_SSL_CAINFO", "REQUESTS_CA_BUNDLE")

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")

def subst(text, names):
    for k in ("$RUN", "$PKG", "$FORK", "$PY", "$SYS"):
        text = text.replace(k, names[k])
    return text

def outcome(item, exit_code, timed_out, out, err, names):
    """List the ways in which one result differs from its registration."""
    why = []
    want = item["expect"]
    if want == "timeout":
        if not timed_out:
            why.append("expected a timeout")
    elif timed_out:
        why.append("timed out")
    elif (exit_code == 0) != (want == "zero"):
        why.append(f"exit {exit_code}, expected {want}")
    text = (out + b"\n" + err).decode("utf-8", "replace")
    why += [f"missing text: {w}" for w in item.get("contains", []) if subst(w, names) not in text]
    why += [f"unexpected text: {w}" for w in item.get("absent", []) if subst(w, names) in text]
    if item.get("stdout_empty") and out:
        why.append("stdout is not empty")
    return why

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", required=True)
    run = Path(ap.parse_args().work).resolve()
    if sys.version_info[:2] != (3, 12) or not __debug__ or sys.implementation.name != "cpython":
        print("CPython 3.12 with assertions enabled is required", file=sys.stderr); return 2
    if os.geteuid() == 0:
        print("run as an unprivileged user", file=sys.stderr); return 2
    if run.exists() or run.is_relative_to(PKG.parents[1]):
        print("--work must be a new directory outside this repository", file=sys.stderr); return 2
    for t in ("git", "make", "sha256sum"):
        if not shutil.which(t):
            print(t, "is missing", file=sys.stderr); return 2
    for d in ("results/logs", "home/mpl", "tmp", "controls"):
        (run / d).mkdir(parents=True)
    names = {"$RUN": str(run), "$PKG": str(PKG), "$FORK": str(PKG.parents[1]),
             "$PY": str(run / "venv/bin/python"), "$SYS": sys.executable}
    base = dict(PLAN["environment"], HOME=str(run / "home"), TMPDIR=str(run / "tmp"), MPLCONFIGDIR=str(run / "home/mpl"))
    lim = PLAN["limits"]
    res, receipts, bad = run / "results", [], 0
    started = now()
    for n, item in enumerate(PLAN["invocations"], 1):
        env = dict(base, **item.get("env", {}))
        if item.get("network"):
            env.update({k: os.environ[k] for k in NETWORK_ENV if k in os.environ})
        def limits(t=item["timeout_s"]):
            resource.setrlimit(resource.RLIMIT_AS, (lim["address_space_bytes"],) * 2)
            resource.setrlimit(resource.RLIMIT_FSIZE, (lim["file_size_bytes"],) * 2)
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            resource.setrlimit(resource.RLIMIT_CPU, (t, t))
        logs = {k: res / "logs" / f"{item['id']}.{k}.txt" for k in ("stdout", "stderr")}
        t0, begin, timed_out, usage, error = time.monotonic(), now(), False, None, None
        with logs["stdout"].open("wb") as fo, logs["stderr"].open("wb") as fe:
            try:
                p = sp.Popen([subst(a, names) for a in item["argv"]], cwd=subst(item["cwd"], names), env=env,
                             stdin=sp.DEVNULL, stdout=fo, stderr=fe, start_new_session=True, preexec_fn=limits)
                while True:
                    pid, st, usage = os.wait4(p.pid, os.WNOHANG)
                    if pid:
                        break
                    if time.monotonic() - t0 > item["timeout_s"]:
                        timed_out = True
                        os.killpg(p.pid, signal.SIGKILL)
                        _, st, usage = os.wait4(p.pid, 0)
                        break
                    time.sleep(0.02)
                p.returncode = code = os.waitstatus_to_exitcode(st)
            except OSError as e:
                code, error = 127, f"{type(e).__name__}: {e.strerror}"
        data = {k: f.read_bytes() for k, f in logs.items()}
        why = outcome(item, code, timed_out, data["stdout"], data["stderr"], names)
        r = dict(id=item["id"], obligation=item["obligation"], argv=item["argv"], cwd=item["cwd"],
                 env=item.get("env", {}), exit_code=code, timed_out=timed_out, timeout_s=item["timeout_s"],
                 started_utc=begin, ended_utc=now(), wall_s=round(time.monotonic() - t0, 2),
                 cpu_s=round(usage.ru_utime + usage.ru_stime, 2) if usage else None,
                 max_rss_mb=round(usage.ru_maxrss / 1024, 1) if usage else None,
                 **{k: dict(log=f"logs/{logs[k].name}", bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
                    for k, b in data.items()},
                 expected=item["expect"], status="AS_EXPECTED" if not why else "UNEXPECTED", reasons=why)
        if error:
            r["start_error"] = error
        receipts.append(r)
        bad += bool(why)
        # Written after every step: the evidence controls read it during the run.
        (res / "receipts.json").write_text(json.dumps(receipts, indent=1) + "\n", encoding="utf-8")
        (res / "run.json").write_text(json.dumps(dict(
            registration=PLAN["registration"], pin=PLAN["pin"], started_utc=started, ended_utc=now(), paths=names,
            required_json_sha256=hashlib.sha256((PKG / "required.json").read_bytes()).hexdigest(),
            invocations=len(receipts), unexpected=[x["id"] for x in receipts if x["reasons"]]), indent=1) + "\n",
            encoding="utf-8")
        print(f"[{n}/{len(PLAN['invocations'])}] {r['status']:11} exit {code} {r['wall_s']:8.1f}s {item['id']} {'; '.join(why)}", flush=True)
    v = sp.run([sys.executable, "-I", str(PKG / "verify_evidence.py"), "--results", str(res), "--source",
                str(run / "checkout"), "--stage", "unsealed", "--write-summary"])
    print(f"{len(receipts)} receipts, {bad} unexpected, verifier exit {v.returncode}. Evidence: {res}")
    return 1 if bad or v.returncode else 0

if __name__ == "__main__":
    sys.exit(main())
