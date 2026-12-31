"""Write or check plan.json, the frozen plan.   plan.py [--write]"""
import ast, hashlib, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
FORK = HERE.parents[1]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
RECORDS = "identities atlas_checks cartesian sheet branches geometry rows euler saddle twist shear compatibility round_audit three axis_audit orbits exceptional cone_checks links one disk_audit review_links comparisons continuation paired".split()
lock = [r.split("\t") for r in (HERE / "lock.tsv").read_text().splitlines()[1:]]
file_of = lambda r: "layouts.py" if r == "paired" else r + ".py"

def required(r):
    """Module-level imports of the pinned program, read without running it."""
    out = set()
    for x in ast.parse((FORK / "verification/code" / file_of(r)).read_bytes()).body:
        if isinstance(x, ast.Import): out |= {a.name for a in x.names}
        if isinstance(x, ast.ImportFrom): out.add(x.module)
    return sorted(out)

frozen = dict(
    pin="6e3f80b2442050d3077cdab017c21ac150a6e907", tree="663ba4b83d6e77646d9b33b038303ada42529cd1",
    upstream="https://github.com/johndtuesday/Incompressible_Transversely_Isotropic_Classification_PreLean",
    manifest_sha256="4dafd36069d41d9ce0602545457f135898306535dfef1127c3312ab56dea701f",
    evidence_001a="2f62bbacc55fd450af2d2991493c2728d883063f0eef961eb369da45e97f5ba2",
    interpreter_tree_sha256=(HERE / "interpreter_tree.sha256").read_text().strip(),
    wheels={f: d for k, f, d, _ in lock if k == "wheel"},
    pyvenv_cfg="home = $INTERP/usr/bin\ninclude-system-site-packages = false\nversion = 3.12.3\n",
    programs={n: sha(FORK / "verification/code" / n) for n in sorted({file_of(r) for r in RECORDS} | {"placement.py"})})

STEPS = []
MARK = "RLT-COUNTERFEIT-RAN"
def step(id, ob, cls, title, argv, expect, prep=(), env=None, cwd="$T", timeout=1800):
    assert id not in {s["id"] for s in STEPS}, id
    STEPS.append(dict(id=id, obligation=ob, cls=cls, title=title, prep=[list(p) for p in prep], argv=argv, env=env or {}, cwd=cwd,
                      timeout_s=timeout, expect=expect))
ISO = ["$PY", "-I", "-S", "-B", "-X", "utf8"]
def strict(id, ob, cls, title, opts, verdict, reasons=(), prep=(), env=None, records="euler", **more):
    code = {"ACCEPTED": 0, "ACCEPTED_WITH_BYPASS": 4, "REJECTED": 10, "REFUSED": 11}[verdict]
    timeout = more.pop("timeout", 1800)
    step(id, ob, cls, title, [*ISO, "$PKG/strict_replay.py", "--run", "$RUN", "--out", "$OUT", "--records", records, *opts],
         dict(exit=code, verdict=verdict, reasons=list(reasons), **more), prep, env, timeout=timeout)
def plain(id, ob, cls, title, argv, exit=0, has=(), hasnt=(), prep=(), env=None, **k):
    step(id, ob, cls, title, argv, dict(exit=exit, has=list(has), hasnt=list(hasnt)), prep, env, **k)
src = lambda kind: dict(prep=[(kind, "$T/copy")])
S = ["--source", "$T/copy"]
B = lambda *n: [x for i in n for x in ("--bypass", i)]
START0 = dict(started=0)
CLEAN = dict(hasnt=[MARK])
MPL = dict(MPLCONFIGDIR="$RUN/mpl", MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONPYCACHEPREFIX="$RUN/pyc")

# Foundations: identity, interpreter, isolation
plain("F01", "T-B02", "POSITIVE", "Git tree, manifest and disk are the same set with the same content", [*ISO, "$PKG/git_identity.py", "$RUN/checkout"], has=["274 files in Git, 273 manifest rows"], hasnt=["FAIL"])
plain("F02", "T-B03", "POSITIVE", "Shell audit of the interpreter in use", ["/bin/sh", "$PKG/audit_interpreter.sh", "$RUN/interp", frozen["interpreter_tree_sha256"]], has=["INTERPRETER CLEAN"])
plain("F03", "T-B06", "POSITIVE", "Hash seeds: ignored in the isolated lane, effective in the seed lane", [*ISO, "$PKG/hash_lanes.py", "$PY", "$PKG/launcher.py"], hasnt=["FAIL"])
plain("F04", "T-B02", "POSITIVE", "Isolation probe without the sandbox: every route reaches the transcripts", [*ISO, "$PKG/sandbox_probe.py", "$RUN", "$PKG", "outside"], has=["OUTSIDE: every route reaches the transcripts"])
plain("F05", "T-B02", "REJECTION", "The same probe inside the sandbox: every route is refused", [*ISO, "$PKG/sandbox_probe.py", "$RUN", "$PKG", "inside"], has=["INSIDE: every route is refused by the kernel"], hasnt=["LEAK"])

# Positive controls
strict("P1", "T-B05", "POSITIVE", "All 25 records, each run directly and observed", ["--save-output", "$RESULTS/outputs", "--provenance", "$RESULTS/provenance.json"], "ACCEPTED", records="all", timeout=7200, started=50, **{})
STEPS[-1]["expect"]["records"] = 25
plain("P2", "T-B06", "POSITIVE", "P1 against the digests sealed in 001A", [*ISO, "$PKG/compare_001a.py", "$RESULTS/outputs", "$FORK/rlt/TRANSVERSE-001A"], has=["25 of 25"])
for s in (0, 1):
    strict(f"P3-{s}", "T-B06", "POSITIVE", f"All 25 records in the seed lane, seed {s}", ["--seed", str(s), "--no-observe"], "ACCEPTED", records="all", timeout=7200, started=25, seed=s)
    STEPS[-1]["expect"]["records"] = 25
strict("P4", "T-B06", "POSITIVE", "All 25 records from a directory whose path contains a space", ["--scratch", "$T/a path with spaces", "--no-observe"], "ACCEPTED", records="all", timeout=7200, started=25)
STEPS[-1]["expect"]["records"] = 25
plain("P5", "T-B06", "POSITIVE", "Unmodified upstream `make replay`, then compared with P1", ["/bin/sh", "-c", 'make -s -C "$1" replay PYTHON="$2" > "$3/replay.txt" && exec "$4" -I -S -B "$5/replay_equals.py" "$3/replay.txt" "$6"', "sh", "$T/copy", "$ENVPY", "$T", "$PY", "$PKG", "$RESULTS/outputs"], has=["25 outputs in order: True"], env=MPL, timeout=7200, **src("pristine"))

# Negative controls. "live" steps prove that the counterfeit works where nothing protects against it.
def live(id, title, argv, kind=None, has=(MARK,), exit=0, env=None, hasnt=(), cwd="$T", target="$T/copy"):
    plain(id, "T-B07", "LIVENESS", title, argv, exit, has, hasnt, [(kind, target)] if kind else [], env, cwd=cwd)
def neg(id, title, opts, reasons, kind=None, cls="REJECTION", prep=None, **k):
    strict(id, "T-B07", cls, title, opts, "REJECTED", reasons, prep if prep is not None else [(kind, "$T/copy")], **k)
def iso(id, title, opts, kind=None, verdict="ACCEPTED_WITH_BYPASS", env=None, records="euler", ob="T-B07"):
    strict(id, ob, "ISOLATION", title, opts, verdict, (), [(kind, "$T/copy")] if kind else [], env, records, **CLEAN)
RUNV = ["$ENVPY", "-B"]
V = "$T/copy/verification"
live("N01-live", "The counterfeit sympy.py runs when euler.py is started directly", [*RUNV, "code/euler.py"], "sympy-loud", cwd=V)
neg("N01", "Unlisted sympy.py", S, ["SOURCE_UNLISTED"], "sympy-loud", **START0)
iso("N02", "The same with source identity bypassed: staging leaves it behind", S + B("source"), "sympy-loud")
iso("N03a", "Staging bypassed too: the import allowlist ignores it", S + B("source", "stage"), "sympy-loud")
neg("N03b", "Import allowlist bypassed too: provenance rejects it", S + B("source", "stage", "imports"), ["PROV_MODULE_ORIGIN", "PROV_MISSING_MODULE"], "sympy-quiet")
live("N04-live", "The counterfeit numpy package runs when layouts.py is started directly", [*RUNV, "code/layouts.py", "--check"], "numpy-package", cwd=V)
neg("N04", "Unlisted package numpy/__init__.py", S, ["SOURCE_UNLISTED"], "numpy-package", records="paired", **START0)
live("N05-live", "The counterfeit fractions.py runs when cartesian.py is started directly", [*RUNV, "code/cartesian.py"], "fractions-loud", cwd=V)
neg("N05a", "Unlisted fractions.py", S, ["SOURCE_UNLISTED"], "fractions-loud", records="cartesian", **START0)
iso("N05b", "Identity and staging bypassed: the import allowlist ignores it", S + B("source", "stage"), "fractions-loud", records="cartesian")
neg("N05c", "Import allowlist bypassed too: provenance rejects it", S + B("source", "stage", "imports"), ["PROV_MODULE_ORIGIN", "PROV_MISSING_MODULE"], "fractions-quiet", records="cartesian")
neg("N06", "Changed placement.py", S, ["SOURCE_DIGEST"], "placement-changed", records="paired", **START0)
live("N07-live", "The planted bytecode runs when layouts.py is started directly", [*RUNV, "code/layouts.py", "--check"], "bytecode", cwd=V, env={k: v for k, v in MPL.items() if k != "PYTHONPYCACHEPREFIX"})
neg("N07a", "Bytecode planted in __pycache__", S, ["SOURCE_UNLISTED"], "bytecode", records="paired", **START0)
iso("N07b", "Identity and staging bypassed: the private bytecode cache ignores it", S + B("source", "stage"), "bytecode", records="paired")
neg("N08", "Symbolic link in place of euler.py", S, ["SOURCE_LINK"], "symlink", **START0)
live("N09-live", "Upstream's manifest check accepts the refreshed manifest", ["$PY", "-B", "scripts/manifest.py"], "refreshed-manifest", has=["Checked 274 SHA-256 entries."], cwd="$T/copy")
neg("N09", "Unlisted sympy.py plus a refreshed manifest", S, ["ANCHOR_MANIFEST"], "refreshed-manifest", **START0)
live("N10-live", "A counterfeit reached through PYTHONPATH runs in a direct start", [*RUNV, "code/euler.py"], "path-module", env=dict(PYTHONPATH="$T/copy"), cwd="$RUN/checkout/verification")
iso("N10", "PYTHONPATH in the caller's environment is ignored", [], "path-module", "ACCEPTED", dict(PYTHONPATH="$T/copy"))
E1 = ["--env", "$T/copy"]
for k, t, r in (("pth", "a .pth file", "env-pth"), ("sitecustomize", "sitecustomize.py", "env-sitecustomize")):
    live(f"N11-live-{k}", f"The planted hook runs at a normal start: {t}", ["$T/copy/bin/python", "-B", "-c", "pass"], r)
    neg(f"N11a-{k}", f"Startup hook added to the packages: {t}", E1, ["ENV_EXTRA", "ENV_HOOK"], r, **START0)
    iso(f"N11b-{k}", f"Environment check bypassed: -S leaves the hook inert: {t}", E1 + B("environment") + ["--no-observe"], r)
neg("N12a", "One changed file inside installed SymPy", E1, ["ENV_FILE"], "env-file", **START0)
live("N12b-live", "A check that trusts the installed RECORD passes when RECORD is rewritten too", [*ISO, "$PKG/record_check.py", "$T/copy/lib/python3.12/site-packages"], "env-file-record", has=["RECORD agrees with every installed SymPy file"])
neg("N12b", "The same change with RECORD rewritten to match", E1, ["ENV_FILE"], "env-file-record", **START0)
neg("N13a", "Wheel cycler 0.12.0 in place of the locked 0.12.1", ["--wheels", "$T/copy"], ["ENV_WHEEL"], "wheel-other-version", **START0)
neg("N13b", "Package cycler installed at 0.12.0", E1, ["ENV_EXTRA", "ENV_FILE", "ENV_MISSING"], "env-other-version", **START0)
live("N14-live", "The wrapper runs and hides behind the true interpreter", ["$T/copy/usr/bin/python3.12", "-I", "-S", "-B", "-c", "print('hello')"], "interp-wrapper", has=[MARK, "hello"])
plain("N14a", "T-B07", "REJECTION", "Wrapper script in place of the interpreter: shell audit, no Python started", ["/bin/sh", "$PKG/audit_interpreter.sh", "$T/copy", frozen["interpreter_tree_sha256"]], 20, ["REASON INTERP_FORMAT", "REASON INTERP_TREE", "INTERPRETER REJECTED"], [MARK], [("interp-wrapper", "$T/copy")])
neg("N14b", "The same, by the harness", ["--interp", "$T/copy"], ["INTERP_TREE"], "interp-wrapper", hasnt=[MARK], **START0)
live("N15-live-make", "Make honours an inherited PYTHON", ["/usr/bin/make", "-C", "$RUN/checkout", "manifest"], "startup-file", env=dict(PYTHON="$T/copy/fake-python"))
live("N15-live-startup", "PYTHONSTARTUP runs in an interactive start", ["/bin/sh", "-c", 'echo pass | "$1" -B -i', "sh", "$PY"], "startup-file", env=dict(PYTHONSTARTUP="$T/copy/startup.py"))
live("N15-live-home", "PYTHONHOME breaks a normal start", ["$PY", "-B", "-c", "pass"], exit="nonzero", env=dict(PYTHONHOME="/nonexistent"), has=())
iso("N15", "Inherited PYTHON, PYTHONHOME and PYTHONSTARTUP are ignored", [], "startup-file", "ACCEPTED", dict(PYTHON="$T/copy/fake-python", PYTHONHOME="/nonexistent", PYTHONSTARTUP="$T/copy/startup.py"))
for o in ("-O", "-OO"):
    step(f"N16{o}", "T-B04", "REFUSAL", f"The harness started with {o}", ["$PY", "-I", "-S", "-B", o, "$PKG/strict_replay.py", "--run", "$RUN", "--out", "$OUT", "--records", "euler"], dict(exit=11, verdict="REFUSED", reasons=["ASSERT_DISABLED"], started=0))
plain("N16-all", "T-B04", "REFUSAL", "-O and -OO on each of the 25 program commands", [*ISO, "$PKG/refuse_all.py", "$PY"], has=["-O: 25 of 25 commands refused", "-OO: 25 of 25 commands refused"], hasnt=["FAIL"])
for n in "12":
    live(f"N17-live-{n}", f"PYTHONOPTIMIZE={n} disables assertions in a normal start", ["$PY", "-B", "-c", "import sys; assert False; print('assertions are off, level', sys.flags.optimize)"], has=["assertions are off, level " + n], env=dict(PYTHONOPTIMIZE=n))
    iso(f"N17-{n}", f"PYTHONOPTIMIZE={n} in the caller's environment is ignored", [], None, "ACCEPTED", dict(PYTHONOPTIMIZE=n))
live("N18-live", "Under -O the false identity of 001A goes unnoticed", ["$ENVPY", "-B", "-O", "code/axis_audit.py"], "false-identity", cwd=V, has=())
plain("N18a", "T-B04", "REFUSAL", "The false identity with -O requested", ["$PY", "-I", "-S", "-B", "-O", "$PKG/launcher.py", "$RUN/env/lib/python3.12/site-packages", "code/axis_audit.py", "-1", "allow"], 11, ["REFUSED ASSERT_DISABLED"], prep=[("false-identity", "$T/copy")], cwd=V)
neg("N18b", "The false identity without -O, source identity bypassed", S + B("source"), ["EXIT_STATUS", "STDOUT_BYTES", "STDERR_NONEMPTY"], "false-identity", records="axis_audit")
for k, t in (("character", "one character changed"), ("newline", "an extra final newline"), ("space", "a leading space"), ("crlf", "CRLF line endings")):
    n = "N19" if k == "character" else "N20"
    if k != "character":
        plain(f"N20-live-{k}", "T-B07", "LIVENESS", f"Upstream's rule accepts a transcript with {t}", [*ISO, "$PKG/upstream_rule.py", "$RUN/checkout", "$T/copy"], has=["strip(): True"], prep=[("transcript:" + k, "$T/copy")])
    neg(f"{n}a-{k}", f"Transcript with {t}", S, ["SOURCE_DIGEST"], "transcript:" + k, **START0)
    neg(f"{n}b-{k}", f"The same with source identity bypassed", S + B("source"), ["STDOUT_BYTES"], "transcript:" + k)
neg("N21", "Empty output against an empty transcript", S + B("source"), ["TRANSCRIPT_INVALID"], "empty")
neg("N22", "Correct output plus one line on standard error", S + B("source"), ["STDERR_NONEMPTY"], "stderr")
neg("N23", "Correct output, then exit code 3", S + B("source"), ["EXIT_STATUS"], "exit3")
neg("N24", "Correct output, then a hang", S + B("source") + ["--timeout", "90"], ["TIMEOUT"], "hang")
neg("N25a", "Program that opens its transcript by relative path: absent from the stage", S + B("source"), ["EXIT_STATUS", "STDOUT_BYTES", "STDERR_NONEMPTY"], "reads-relative", has=["FileNotFoundError"])
neg("N25b", "The same by absolute path: refused by the kernel", S + B("source"), ["EXIT_STATUS", "STDOUT_BYTES", "STDERR_NONEMPTY"], "reads-absolute", has=["PermissionError"])
neg("N25c", "Sandbox bypassed too: the observer reports the file", S + B("source", "sandbox"), ["PROV_FILE_OPEN"], "reads-absolute")
neg("N26", "Program that prints the text from a literal and loads no mathematics", S + B("source"), ["PROV_MISSING_MODULE"], "literal")

# Controls added by the amendment
neg("X01", "pyvenv.cfg changed to admit system packages", E1, ["ENV_HOOK"], "env-config", **START0)
neg("X02", "One byte changed in a locked wheel", ["--wheels", "$T/copy"], ["ENV_WHEEL"], "wheel-byte", **START0)
live("X03-live", "usercustomize.py in the user's home runs at a normal start", ["$PY", "-B", "-c", "pass"], "user-hook", env=dict(HOME="$T/copy"))
iso("X03", "usercustomize.py in the user's home is ignored", [], "user-hook", "ACCEPTED", dict(HOME="$T/copy"))
live("X04-live", "sitecustomize.py inside the interpreter runs at a normal start", ["$T/copy/usr/bin/python3.12", "-B", "-I", "-c", "pass"], "interp-hook")
plain("X04a", "T-B07", "REJECTION", "The same hook: rejected by the shell audit, no Python started", ["/bin/sh", "$PKG/audit_interpreter.sh", "$T/copy", frozen["interpreter_tree_sha256"]], 20, ["REASON INTERP_HOOK", "REASON INTERP_TREE", "INTERPRETER REJECTED"], [MARK], [("interp-hook", "$T/copy")])
plain("X04b", "T-B07", "ISOLATION", "The same hook stays inert under -S", ["$T/copy/usr/bin/python3.12", "-B", "-I", "-S", "-c", "print('started')"], 0, ["started"], [MARK], [("interp-hook", "$T/copy")])
plain("X05", "T-B07", "REJECTION", "One changed standard library file in the interpreter", ["/bin/sh", "$PKG/audit_interpreter.sh", "$T/copy", frozen["interpreter_tree_sha256"]], 20, ["REASON INTERP_TREE", "INTERPRETER REJECTED"], ["INTERP_HOOK"], [("interp-stdlib", "$T/copy")])
neg("X06", "One byte changed in the bytecode cache", ["--pyc", "$T/copy"], ["PYC_DIGEST"], "bytecode-cache", **START0)

# Sensitivity
for m in json.loads((HERE / "mutants.json").read_text(encoding="utf-8")):
    strict(m["id"], "T-B08", "SENSITIVITY", f"{m['record']}: {m['false_statement']}", S + B("source") + ["--no-observe"], "REJECTED", ["EXIT_STATUS", "STDOUT_BYTES", "STDERR_NONEMPTY"], [("mutant:" + m["record"], "$T/copy")], records=m["record"], genuine_failure=True)

# Limits: accepted, and reported as such
strict("L1", "T-B09", "LIMIT", "Program that loads SymPy, does unrelated work and prints the literal", S + B("source"), "ACCEPTED_WITH_BYPASS", (), [("literal-with-sympy", "$T/copy")])
plain("L2", "T-B09", "LIMIT", "Forged evidence, public transcripts copied in as outputs: the offline check accepts it", [*ISO, "$PKG/forge.py", "$RUN/checkout", "$T/forged"], has=["OFFLINE CHECK OF THE 25 RECORDS: accepted", "programs executed for this bundle: 0"])
strict("L3", "T-B09", "LIMIT", "The same error in program, transcript, manifest and anchor", S + B("anchor"), "ACCEPTED_WITH_BYPASS", (), [("shared-error", "$T/copy")])

# Upstream patch, tested in disposable copies only
U = lambda extra="": [("patched" + extra, "$T/copy")]
MK = lambda target: ["/usr/bin/make", "-C", "$T/copy", target, "PYTHON=$ENVPY"]
MPL2 = {k: v for k, v in MPL.items() if k != "PYTHONPYCACHEPREFIX"}
plain("U1-review", "T-B10", "POSITIVE", "Patched release: make review", MK("review"), 0, ["Checked 273 SHA-256 entries."], prep=U(), env=MPL)
plain("U1-replay", "T-B10", "POSITIVE", "Patched release: make replay", MK("replay"), 0, ["Checked 273 SHA-256 entries.", "Reproduced twenty-four groups"], prep=U(), env=MPL, timeout=7200)
plain("U2", "T-B10", "REJECTION", "Patched release with an unlisted sympy.py: make replay", MK("replay"), "nonzero", ["Unlisted importable file verification/code/sympy.py"], [MARK, "Reproduced"], U(":sympy"), MPL)
plain("U3", "T-B10", "REFUSAL", "Patched axis_audit.py started with -O", ["$ENVPY", "-B", "-O", "code/axis_audit.py"], "nonzero", ["Run the checks with Python assertions enabled."], prep=U(), cwd=V)
plain("U4", "T-B10", "REJECTION", "Patched release, first transcript with an extra newline, manifest refreshed", MK("replay"), "nonzero", ["Expected results differ for identities"], ["Reproduced"], U(":newline"), MPL)
plain("U5", "T-B10", "REJECTION", "Patched release, first program writes to standard error, manifest refreshed", MK("replay"), "nonzero", ["Unexpected standard error for identities"], ["Reproduced"], U(":stderr"), MPL)

# The evidence verifier must notice damaged evidence
for i, (k, t, code, has) in enumerate((("pristine", "Undamaged copy of these results", 0, ["EVIDENCE OK"]), ("missing", "One receipt removed", 1, ["MISSING_RECEIPT N22"]),
        ("log", "One saved output changed", 1, ["OUTPUT_BYTES euler"]), ("flipped", "One rejection rewritten as an acceptance, with its digest", 1, ["OUTCOME N22"])), 1):
    plain(f"E{i}", "T-B10", "POSITIVE" if code == 0 else "REJECTION", t, [*ISO, "$PKG/evidence_control.py", k, "$RESULTS", "$RUN/checkout", "$T/copy"], code, has)

plan = dict(registration="RLT-TRANSVERSE-001B", amendment="RLT-TRANSVERSE-001B-AMENDMENT-1", frozen=frozen, records=RECORDS,
            required_modules={r: required(r) for r in RECORDS}, limits=dict(address_space=4 << 30, file_size=1 << 29, core=0, program_seconds=600), steps=STEPS)
text = json.dumps(plan, indent=1, ensure_ascii=False) + "\n"
f = HERE / "plan.json"
if sys.argv[1:] == ["--write"]: f.write_text(text, encoding="utf-8")
elif f.read_text(encoding="utf-8") != text: sys.exit("plan.json differs from plan.py")
import collections
print(len(STEPS), "steps:", dict(collections.Counter(s["cls"] for s in STEPS)))
