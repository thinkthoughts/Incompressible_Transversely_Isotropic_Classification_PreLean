"""Reconcile isolated mode with the hash-seed controls.

-I makes Python ignore PYTHONHASHSEED, so a seed set there has no effect. The seed
lane therefore uses -P -s -S and an environment holding exactly one PYTHON variable.
"""
import subprocess, sys
exe, launcher = sys.argv[1:3]
def h(mode, seed):
    env = {} if seed is None else {"PYTHONHASHSEED": str(seed)}
    r = subprocess.run([exe, *mode, "-S", "-B", "-c", "import sys; print(hash('rlt'), sys.flags.isolated, sys.flags.safe_path, sys.flags.no_user_site, sys.flags.optimize)"],
                       env=env, capture_output=True, text=True, check=True)
    return r.stdout.split()
iso = [h(["-I"], 0) for _ in range(3)]
zero = [h(["-P", "-s"], 0) for _ in range(3)]
one = [h(["-P", "-s"], 1) for _ in range(3)]
free = [h(["-I"], None) for _ in range(3)]
facts = {
    "isolated lane ignores PYTHONHASHSEED=0 (three different hashes)": len({r[0] for r in iso}) == 3,
    "isolated lane is random without a seed": len({r[0] for r in free}) == 3,
    "seed lane, seed 0: three equal hashes": len({r[0] for r in zero}) == 1,
    "seed lane, seed 1: three equal hashes": len({r[0] for r in one}) == 1,
    "seeds 0 and 1 differ": zero[0][0] != one[0][0],
    "isolated lane reports isolated=1": all(r[1] == "1" for r in iso + free),
    "seed lane keeps safe path, no user site, optimization 0": all(r[2:] == ["True", "1", "0"] for r in zero + one),
}
bad = subprocess.run([exe, "-P", "-s", "-S", "-B", launcher, "-", "x", "-1", "allow"], env={"PYTHONHASHSEED": "0", "PYTHONPATH": "/x"}, capture_output=True, text=True)
facts["seed lane refuses any other PYTHON variable"] = bad.returncode == 11 and "INTERPRETER_MODE" in bad.stderr
for k, v in facts.items():
    print("ok  " if v else "FAIL", k)
sys.exit(not all(facts.values()))
