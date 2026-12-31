"""T-B04: every one of the 25 commands refuses -O and -OO before its program starts."""
import json, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
plan = json.loads((here / "plan.json").read_text())
exe, marker = sys.argv[1], 0
for flag in ("-O", "-OO"):
    done = 0
    for n in plan["records"]:
        program = "code/layouts.py" if n == "paired" else f"code/{n}.py"
        r = subprocess.run([exe, "-I", "-S", "-B", flag, str(here / "launcher.py"), "-", program, "-1", "allow"], cwd="/", capture_output=True, text=True)
        # cwd "/" holds no program: reaching the program would give FileNotFoundError instead.
        ok = r.returncode == 11 and r.stderr == "REFUSED ASSERT_DISABLED\n" and r.stdout == ""
        done += ok
        if not ok: print("FAIL", flag, n, r.returncode, r.stderr[-200:])
    print(f"{flag}: {done} of 25 commands refused before the program was opened")
    marker += done
sys.exit(marker != 50)
