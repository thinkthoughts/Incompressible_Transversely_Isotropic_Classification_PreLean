#!/usr/bin/env python3
"""Generate required.json, the frozen list of required invocations and expected outcomes.

`python3.12 plan.py --write` regenerates it. The harness and the verifier read
only required.json. Placeholders: $RUN work directory, $PKG this directory,
$FORK package checkout, $PY virtual environment interpreter, $SYS system Python 3.12.
"""
import json, sys
from pathlib import Path
PIN = "6e3f80b2442050d3077cdab017c21ac150a6e907"
TREE = "663ba4b83d6e77646d9b33b038303ada42529cd1"
REG = "ea1afca464e04f8e2f3b3da722c085c025bb0aca"
UP = "https://github.com/johndtuesday/Incompressible_Transversely_Isotropic_Classification_PreLean"
RECORDS = ("identities atlas_checks cartesian sheet branches geometry rows euler saddle twist shear "
           "compatibility round_audit three axis_audit orbits exceptional cone_checks links one disk_audit "
           "review_links comparisons continuation paired").split()
FINAL = "Reproduced twenty-four groups of algebraic checks and the six paired-view checks."
C, MK = "$RUN/checkout", ["make", "PYTHON=$PY"]
items = []

def add(ident, argv, cwd=C, expect="zero", timeout=600, compare="exact", **kw):
    items.append(dict(id=ident, obligation="T-A0" + ident[2], argv=argv, cwd=cwd, expect=expect,
                      timeout_s=timeout, compare=compare, **kw))

def tool(name, *args):
    return ["$SYS", "-I", f"$PKG/{name}", *args]

# T-A01 intake and custody
add("a01-clone", ["git", "clone", "--no-checkout", UP, C], cwd="$RUN", compare="status", network=True)
add("a01-checkout", ["git", "-c", "advice.detachedHead=false", "checkout", "--detach", PIN], compare="status")
add("a01-pin", ["git", "rev-parse", "HEAD", "HEAD^{tree}"], contains=[PIN, TREE])
add("a01-fsck", ["git", "fsck", "--full", "--no-dangling"], compare="status")
add("a01-sha256sum", ["sha256sum", "--check", "--strict", "SHA256SUMS"])
add("a01-inventory", tool("inventory.py", C, "--git", "--out", "$RUN/results/inventory.tsv"),
    contains=["rows 273, distinct paths 273, digests recomputed 273, problems 0"])
add("a01-custody", tool("custody.py", "$FORK", PIN, REG), cwd="$RUN", compare="status",
    contains=["Upstream paths modified, deleted or renamed: 0"])
# T-A02 environment. The manifest check runs before any package is installed.
add("a02-venv", ["$SYS", "-m", "venv", "$RUN/venv"], cwd="$RUN", compare="status")
add("a03-manifest", MK + ["manifest"], contains=["Checked 273 SHA-256 entries."])
add("a02-install", ["$PY", "-m", "pip", "install", "--no-input", "--disable-pip-version-check", "--no-cache-dir",
                    "--only-binary", ":all:", "--report", "$RUN/tmp/pip-report.json", "-r", "requirements.txt"],
    timeout=1800, compare="status", network=True)
add("a02-pip-check", ["$PY", "-m", "pip", "check", "--disable-pip-version-check"])
add("a02-freeze", ["$PY", "-m", "pip", "freeze", "--disable-pip-version-check"], compare="report")
add("a02-environment", ["$PY", "-B", "$PKG/environment.py", "requirements.txt", "$RUN/tmp/pip-report.json",
                        "$RUN/results/environment.json"], compare="status", contains=['"problems": []'])
add("a02-make-dry-run", ["make", "-n", "PYTHON=$PY", "manifest", "review", "replay"],
    contains=["$PY -B scripts/manifest.py", "$PY -B scripts/review.py", "$PY -B scripts/index.py",
              "$PY -B verification/verify.py"], absent=["/nonexistent"])
add("a02-make-interpreter",
    ["make", "PYTHON=$PY", "--eval",
     'rlt-probe:; @$(PY) -c "import sys; print(sys.executable, sys.version_info[:2], __debug__)"', "rlt-probe"],
    contains=["$PY (3, 12) True"])
# T-A03 publication review
add("a03-review", MK + ["review"], timeout=1800,
    contains=["Checked 273 SHA-256 entries.", "Both PDFs and the citation targets passed.", "24 items, 380 facsimile pages."])
add("a03-review-links", ["$PY", "-B", "scripts/review.py"], timeout=1800)
add("a03-review-index", ["$PY", "-B", "scripts/index.py"], timeout=1800)
# T-A04 computational replay
add("a04-driver", MK + ["replay"], timeout=10800, contains=[FINAL])
for r in RECORDS:
    add(f"a04-rec-{r}", ["$PY", "-B", *(["code/layouts.py", "--check"] if r == "paired" else [f"code/{r}.py"])],
        cwd=C + "/verification", timeout=3600, transcript=r)
# T-A05 scope map linkage
add("a05-scope-map", tool("scope_check.py", "$PKG/scope_map.json", C), contains=["records 25,", "problems 0"])

# T-A06 negative controls. `note` says whose behaviour the expectation describes.
def copy(tag, kind):
    d = f"$RUN/controls/{tag}"
    add(f"a06-{tag}-prep", tool("prep_control.py", kind, C, d), cwd="$RUN")
    return d

def control(ident, argv, cwd, expect, note, **kw):
    kw.setdefault("compare", "status")
    add("a06-" + ident, argv, cwd=cwd, expect=expect, note=note, **kw)

audit = lambda d: tool("inventory.py", d)
d = copy("pristine", "pristine")
control("pristine-manifest", MK + ["manifest"], d, "zero", "positive control")
control("pristine-harness", audit(d), d, "zero", "positive control")
d = copy("mutate", "mutate")
control("mutate-manifest", MK + ["manifest"], d, "nonzero", "upstream detects",
        contains=["Check failed for verification/code/euler.py"])
control("mutate-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM DIGEST verification/code/euler.py", "problems 1"])
d = copy("delete", "delete")
control("delete-manifest", MK + ["manifest"], d, "nonzero", "upstream detects",
        contains=["Check failed for verification/checks/euler.txt"])
control("delete-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM MISSING verification/checks/euler.txt", "problems 1"])
d = copy("unlisted", "unlisted")
control("unlisted-manifest", MK + ["manifest"], d, "zero", "UPSTREAM GAP: an unlisted file is accepted",
        contains=["Checked 273 SHA-256 entries."])
control("unlisted-review", MK + ["review"], d, "zero", "UPSTREAM GAP: an unlisted file is accepted", timeout=1800)
control("unlisted-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM UNLISTED verification/code/unlisted_probe.py", "problems 1"])
d = copy("shadow", "shadow")
control("shadow-manifest", MK + ["manifest"], d, "zero", "UPSTREAM GAP: an unlisted sympy.py is accepted",
        contains=["Checked 273 SHA-256 entries."])
control("shadow-replay", MK + ["replay"], d, "zero", "UPSTREAM GAP: replay passes while the SymPy groups compute nothing",
        timeout=10800, contains=[FINAL])
control("shadow-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM UNLISTED verification/code/sympy.py", "problems 1"])
d = copy("transcript", "transcript")
control("transcript-replay", MK + ["replay"], d, "nonzero", "upstream detects", timeout=3600,
        contains=["Expected results differ for identities"])
control("transcript-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM DIGEST verification/checks/identities.txt"])
d = copy("tolerated", "tolerated")
control("tolerated-replay", MK + ["replay"], d, "zero",
        "UPSTREAM TOLERANCE: outer whitespace in a transcript and stderr output are not compared",
        timeout=10800, contains=[FINAL, "RLT stderr probe"])
control("tolerated-harness", audit(d), d, "nonzero", "harness detects",
        contains=["PROBLEM DIGEST verification/checks/axis_audit.txt", "PROBLEM DIGEST verification/code/axis_audit.py"])
d = copy("cmdfail", "cmdfail")
control("cmdfail-replay", MK + ["replay"], d, "nonzero", "upstream detects, although the printed text is correct",
        timeout=3600, contains=["returned non-zero exit status 3"], absent=["Expected results differ"])
d = copy("stub", "stub")
control("stub-replay", MK + ["replay"], d, "nonzero", "upstream detects a program that exits 0 without output",
        timeout=3600, contains=["Expected results differ for identities"])
O = {"PYTHONOPTIMIZE": "1"}
control("optimize-driver-flag", ["$PY", "-O", "-B", "verification/verify.py"], C, "nonzero", "upstream detects",
        contains=["Run the checks with Python assertions enabled."])
control("optimize-replay-env", MK + ["replay"], C, "nonzero", "upstream detects", env=O,
        contains=["Run the checks with Python assertions enabled."])
control("optimize-review-env", MK + ["review"], C, "nonzero", "upstream detects", env=O,
        contains=["Run the checks with Python assertions enabled."])
control("optimize-manifest-env", MK + ["manifest"], C, "zero", "expected: manifest.py raises and uses no assertion", env=O)
d = copy("brokenmath", "brokenmath")
control("brokenmath-normal", ["$PY", "-B", "code/axis_audit.py"], d + "/verification", "nonzero",
        "upstream detects a false identity", contains=["AssertionError"])
control("brokenmath-optimized", ["$PY", "-O", "-B", "code/axis_audit.py"], d + "/verification", "zero",
        "UPSTREAM GAP: a program run directly has no assertion guard, so a false identity prints the expected transcript",
        transcript="axis_audit")
control("inherited-python", ["make", "manifest"], C, "nonzero",
        "upstream honours an inherited PYTHON, so the explicit override is needed", contains=["/nonexistent/inherited-python"])
control("timeout", ["$SYS", "-I", "-c", "import time; time.sleep(60)"], "$RUN", "timeout", "harness detects", timeout=2)
for kind, expect, words in [
        ("pristine", "zero", ["EVIDENCE OK"]),
        ("missing-receipt", "nonzero", ["MISSING_RECEIPT a04-rec-euler"]),
        ("missing-log", "nonzero", ["MISSING_LOG a04-rec-euler"]),
        ("altered-log", "nonzero", ["LOG_DIGEST a04-rec-euler", "SEAL_DIGEST"]),
        ("altered-log-resealed", "nonzero", ["TRANSCRIPT a04-rec-euler", "DRIVER_CONCATENATION"]),
        ("false-exit", "nonzero", ["OUTCOME a04-rec-euler"]),
        ("false-success", "nonzero", ["TRANSCRIPT a04-rec-euler"]),
        ("wrong-command", "nonzero", ["COMMAND a04-rec-euler"]),
        ("unsealed-edit", "nonzero", ["SEAL_DIGEST environment.json"])]:
    e = f"$RUN/controls/evidence-{kind}"
    add(f"a06-evidence-{kind}-prep", tool("prep_evidence.py", kind, "$RUN/results", e, "$PKG"), cwd="$RUN", compare="status")
    control(f"evidence-{kind}", tool("verify_evidence.py", "--results", e, "--source", C, "--stage", "baseline"),
            "$RUN", expect, "positive control" if expect == "zero" else "harness detects", contains=words)

# T-A07 the pristine checkout is unchanged after everything above
add("a07-inventory", tool("inventory.py", C, "--git"), contains=["problems 0"])
add("a07-git-status", ["git", "status", "--porcelain", "--ignored", "--untracked-files=all"], stdout_empty=True)
add("a07-manifest", MK + ["manifest"], contains=["Checked 273 SHA-256 entries."])
add("a07-custody", tool("custody.py", "$FORK", PIN, REG), cwd="$RUN", compare="status",
    contains=["Upstream paths modified, deleted or renamed: 0"])

doc = dict(
    registration="RLT-TRANSVERSE-001A", pin=PIN, tree=TREE, registration_commit=REG, upstream=UP, records=RECORDS,
    limits=dict(address_space_bytes=4 << 30, file_size_bytes=1 << 29, core_bytes=0,
                cpu_seconds="equal to timeout_s of each invocation"),
    environment=dict(PATH="/usr/local/bin:/usr/bin:/bin", LANG="C.UTF-8", LC_ALL="C.UTF-8", TZ="UTC",
                     PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1",
                     OMP_NUM_THREADS="1", PYTHONNOUSERSITE="1", PYTHON="/nonexistent/inherited-python",
                     GIT_TERMINAL_PROMPT="0"),
    normalization=dict(
        exact="stdout bytes are equal after replacing each run's absolute $PY, $PKG, $FORK and $RUN paths by those names",
        status="only the declared outcome (exit class and required text) is compared",
        report="differences are listed for the reviewer and decide nothing",
        transcripts="for the 25 records: outer whitespace is stripped as in upstream verify.py, and raw byte equality is reported separately. No numerical value is ever normalized"),
    invocations=items)
ids = [i["id"] for i in items]
assert len(ids) == len(set(ids))
text = json.dumps(doc, indent=1) + "\n"
f = Path(__file__).resolve().parent / "required.json"
if "--write" in sys.argv:
    f.write_text(text, encoding="utf-8")
elif f.read_text(encoding="utf-8") != text:
    sys.exit("required.json is out of date")
print(len(items), "required invocations")
