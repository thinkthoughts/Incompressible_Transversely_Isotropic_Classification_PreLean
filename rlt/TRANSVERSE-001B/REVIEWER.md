# Independent acceptance instructions (T-B11)

**Status: NOT_RUN.** For a reviewer on a separate, clean VPS.

You need Ubuntu 24.04 on x86-64, 4 GB of memory, 3 GB of free disk and network access to GitHub, PyPI and `snapshot.ubuntu.com`. Allow about 15 minutes on 2 cores. Obtain two values from Dan Hawkley, not from this repository: the candidate commit, and the SHA-256 of `EVIDENCE_SHA256SUMS`.

## 1. Prepare the host (root)

```sh
apt-get update && apt-get install -y git make curl
cat /sys/kernel/security/lsm     # must contain: landlock
useradd -m -s /bin/bash rltreview
su - rltreview
```

If `landlock` is missing, the harness will refuse to run. Use another host. Everything below runs as `rltreview`. The host's Python is not used.

## 2. Check custody

```sh
CANDIDATE=<commit from the hand-off>
git clone https://github.com/thinkthoughts/Incompressible_Transversely_Isotropic_Classification_PreLean.git ~/fork
cd ~/fork && git checkout --detach "$CANDIDATE" && git rev-parse HEAD
cd rlt/TRANSVERSE-001B
sha256sum EVIDENCE_SHA256SUMS                     # must equal the hand-off value
sha256sum --check --quiet --strict EVIDENCE_SHA256SUMS && echo seal intact
FREEZE=552037c9c14fa13121310abeb30b46f735d3f994
git diff --stat $FREEZE HEAD -- . ':!results' ':!*.md' ':!EVIDENCE_SHA256SUMS'                       # must print nothing
git diff --stat 59088bc3d34c78f6521fb33b01df0d83d924066a HEAD -- ../TRANSVERSE-001A                   # must print nothing
git diff --stat 6e3f80b2442050d3077cdab017c21ac150a6e907 HEAD -- ':(top)' ':(top,exclude)rlt' ':(top,exclude)RLT-TRANSVERSE-*'   # must print nothing
```

The three `git diff` lines confirm that the harness and plan are the frozen ones, that 001A is unchanged, and that the upstream files are untouched.

## 3. Run

```sh
cd ~ && nohup sh ~/fork/rlt/TRANSVERSE-001B/preflight.sh ~/review > ~/review.log 2>&1 &
wait $!; echo "exit $?"                           # must be 0
tail -12 ~/review.log                             # must end: EVIDENCE OK, then 125 steps, 0 different
```

The work directory must be new. If the session drops, the run continues: follow it with `tail -f ~/review.log`.

## 4. Compare, and check the sealed evidence

Both commands use the interpreter that your own run audited.

```sh
P="$HOME/review/interp/usr/bin/python3.12 -I -S -B -X utf8"; cd ~/fork/rlt/TRANSVERSE-001B
$P compare_runs.py ~/review/results; echo "exit $?"       # must be: 125 steps compared, 0 differences, exit 0
$P verify_evidence.py; echo "exit $?"                     # must be: EVIDENCE OK, exit 0
```

`NOTE` lines about loaded files are informational. Record them.

## 5. Read, beyond the exit codes

1. `~/review/results/logs/F05.stdout.txt`: is every route refused? If the kernel does not cover TCP, the log says so. Record it as a limit.
2. `~/review/results/preflight.txt`: does the line `INTERPRETER CLEAN` come before `first start`? Is any host preload listed?
3. Choose three edits in `mutants.json`. Does each make a mathematical statement false? Does the error in `verdicts/S*.json` fit?
4. Choose one ISOLATION step and its LIVENESS step. Do the logs show a counterfeit that works outside and has no effect inside?
5. Does [REPORT.md](REPORT.md) claim anything beyond the checking method?

## 6. Record the acceptance

```sh
cd ~ && tar --sort=name --mtime='UTC 2026-01-01' --owner=0 --group=0 --numeric-owner -cf review-results.tar -C review results
sha256sum review-results.tar
```

Record the digest, the candidate commit, the host, the kernel, the Landlock ABI (`environment.json`), the UTC time, your answers to step 5, and one decision:

| Decision | Condition |
|---|---|
| ACCEPT | Steps 2 to 4 succeed and step 5 raises no material correction |
| REJECT | Any mismatch in custody, seal, exit code, verdict, reason or output |
| INCOMPLETE | The run could not finish, for example without Landlock or network |

Keep the record outside this directory, since an added file breaks the seal. Acceptance here does not accept 001A: T-A08 is a separate decision on commit `59088bc`.
