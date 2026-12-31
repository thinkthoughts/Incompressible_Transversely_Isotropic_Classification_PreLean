"""Run one verification program inside the sandbox.

    python -I -S -B -X utf8 -X pycache_prefix=P launcher.py SITE PROGRAM OBSERVE_FD POLICY [ARGS]

SITE is the verified package directory, "-" for none. OBSERVE_FD is -1 or a file
descriptor for the observation record. POLICY is "allow" or, for controls only, "open".
Exit code 11 means refused before the program started.
"""
import sys

def refuse(why):
    sys.stderr.write("REFUSED " + why + "\n")
    sys.stderr.flush()
    raise SystemExit(11)

if sys.flags.optimize or not __debug__:
    refuse("ASSERT_DISABLED")
try:
    assert False
    refuse("ASSERT_DISABLED")
except AssertionError:
    pass
import os
_py = sorted(k for k in os.environ if k.startswith("PYTHON"))
if not sys.flags.no_site or not sys.flags.safe_path or not sys.flags.no_user_site \
        or not (sys.flags.isolated or _py == ["PYTHONHASHSEED"]):
    refuse("INTERPRETER_MODE")
site, program, fd, policy = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
if site != "-":
    sys.path.append(site)
import importlib.util
ALLOWED = {"placement": "code/placement.py"} if program == "code/layouts.py" else {}

class Local:
    """The only local imports: names in ALLOWED, each from its fixed file."""
    @staticmethod
    def find_spec(name, path=None, target=None):
        if path is None and name in ALLOWED:
            return importlib.util.spec_from_file_location(name, os.path.abspath(ALLOWED[name]))
        return None

if policy == "open":
    sys.path.insert(0, os.path.abspath("code"))
else:
    sys.meta_path.insert(0, Local)
with open(program, "rb") as f:
    code = compile(f.read(), program, "exec", dont_inherit=True, optimize=0)
execs, exts, opens = {}, {}, {}
if fd >= 0:
    def hook(event, args):
        if event == "exec":
            name = getattr(args[0], "co_filename", None)
            if name is not None:
                execs[name] = None
        elif event == "import":
            if args[1]:
                exts[args[1]] = None
        elif event == "open":
            if isinstance(args[0], (str, bytes)):
                opens[os.fsdecode(args[0])] = None
    sys.addaudithook(hook)
main = type(sys)("__main__")
main.__file__ = program
main.__builtins__ = __builtins__
sys.modules["__main__"] = main
sys.argv = [program, *sys.argv[5:]]
try:
    exec(code, main.__dict__)
finally:
    if fd >= 0:
        record = repr(dict(execs=list(execs), extensions=list(exts), opens=list(opens),
                           modules=sorted(m for m in sys.modules if isinstance(m, str))))
        data = record.encode("utf-8", "surrogateescape")
        while data:
            data = data[os.write(fd, data):]
