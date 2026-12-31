"""Decide one plan step from its raw receipt. Used by the harness and again by the verifier."""
import json
def judge(step, exit_code, timed_out, stdout, stderr, verdict_text):
    """Return the list of differences from the registered outcome. Empty means as registered."""
    e, bad = step["expect"], []
    if timed_out: bad.append("step timed out")
    if e["exit"] == "nonzero":
        if exit_code == 0: bad.append("exit 0, nonzero registered")
    elif exit_code != e["exit"]: bad.append(f"exit {exit_code}, registered {e['exit']}")
    everything = "\n".join((stdout, stderr, verdict_text or ""))
    for t in e.get("has", []):
        if t not in everything: bad.append(f"text absent: {t!r}")
    for t in e.get("hasnt", []):
        if t in everything: bad.append(f"text present: {t!r}")
    if "verdict" in e:
        v = json.loads(verdict_text) if verdict_text else {}
        if v.get("verdict") != e["verdict"]: bad.append(f"verdict {v.get('verdict')}, registered {e['verdict']}")
        if v.get("reasons") != sorted(e["reasons"]): bad.append(f"reasons {v.get('reasons')}, registered {sorted(e['reasons'])}")
        if "started" in e and v.get("programs_started") != e["started"]:
            bad.append(f"programs started {v.get('programs_started')}, registered {e['started']}")
        if "records" in e and len(v.get("records", {})) != e["records"]:
            bad.append(f"{len(v.get('records', {}))} records, registered {e['records']}")
        if "seed" in e and v.get("hash_seed") != e["seed"]: bad.append("hash seed differs")
    if e.get("genuine_failure"):
        # A sensitivity edit counts only if the mathematics failed, not the edit's syntax.
        tail = "".join(r.get("stderr_tail", "") for r in json.loads(verdict_text or "{}").get("records", {}).values())
        last = tail.strip().splitlines()[-1] if tail.strip() else ""
        if last.split(":")[0] in ("SyntaxError", "NameError", "ImportError", "ModuleNotFoundError", "TypeError", "AttributeError", "IndentationError", "MemoryError"):
            bad.append("failed for a technical reason: " + last)
    return bad
