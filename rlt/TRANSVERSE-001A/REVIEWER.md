# Independent acceptance instructions (T-A08)

**Status: NOT_RUN.** These instructions are for a reviewer on a separate, clean VPS. The baseline is accepted only when every step below succeeds there.

You need Ubuntu 24.04 on x86-64, 2 GB of memory and 2 GB of free disk. Allow about 10 minutes for the run on 2 cores. The developer hand-off gives you two values to check: the candidate commit and the SHA-256 of `EVIDENCE_SHA256SUMS`. Obtain them from Dan Hawkley, not from this repository.

## 1. Prepare the host (root)

```sh
apt-get update && apt-get install -y git make python3.12 python3.12-venv
useradd -m -s /bin/bash rltreview
su - rltreview
```

Everything after this runs as `rltreview`. The harness refuses to run as root.

## 2. Check custody of the candidate

```sh
CANDIDATE=<commit from the hand-off>
git clone https://github.com/thinkthoughts/Incompressible_Transversely_Isotropic_Classification_PreLean.git ~/fork
cd ~/fork && git checkout --detach "$CANDIDATE" && git rev-parse HEAD
cd rlt/TRANSVERSE-001A
sha256sum EVIDENCE_SHA256SUMS          # must equal the hand-off value
sha256sum --check --quiet --strict EVIDENCE_SHA256SUMS && echo seal intact
git diff --stat b9d2a3e760a36dc99ad79221a82f534e2eda5579 HEAD -- '*.py' required.json scope_map.json   # must print nothing
python3.12 -I -B plan.py               # prints: 103 required invocations
python3.12 -I -B verify_evidence.py    # must end with: EVIDENCE OK
```

The `git diff` line confirms that the plan and programs are those frozen before the developer run.

## 3. Replay every obligation

`--work` must be a new directory. The run fetches the pinned source from Evans's repository and the packages from PyPI.

```sh
nohup python3.12 -B run_baseline.py --work ~/review1 > ~/review1.log 2>&1 &
wait $!; echo "harness exit $?"        # must be 0
tail -12 ~/review1.log
```

If the SSH session drops, the run continues. Follow it with `tail -f ~/review1.log`. It is complete when the last line reads `103 receipts, 0 unexpected, verifier exit 0`.

## 4. Compare with the developer evidence

```sh
python3.12 -I -B compare_runs.py ~/review1/results; echo "comparison exit $?"   # must be 0
```

The normalization is fixed in `required.json`:

- Absolute paths of the two runs are replaced by `$RUN`, `$PKG`, `$FORK` and `$PY` before output is compared.
- The outputs of the 25 records are compared byte for byte, with no substitution.
- Installation, environment and error-text output varies by host, so only its declared outcome is compared.
- `NOTE a02-freeze` lines list dependency versions that differ. Upstream pins five packages, so these are informational. Record them.

## 5. Read, beyond the exit codes

Automation cannot settle these. Please look at them yourself.

1. Do the expected outcomes in `required.json` for the entries marked `UPSTREAM GAP` match what you see in `~/review1/results/logs/`?
2. Choose three records. Compare their descriptions in [SCOPE-MAP.md](SCOPE-MAP.md) with the programs.
3. Do the claim rows of the map state the theorems fairly, and keep computed, sampled and asserted parts apart?
4. Does [REPORT.md](REPORT.md) claim anything beyond reproduction?

## 6. Record the acceptance

```sh
cd ~ && tar --sort=name --mtime='UTC 2026-01-01' --owner=0 --group=0 --numeric-owner -cf review1-results.tar -C review1 results
sha256sum review1-results.tar
git -C ~/fork archive --format=tar "$CANDIDATE" | sha256sum
```

Record both digests, the candidate commit, the host, the UTC time, who held the archive, your answers to step 5, and one decision:

| Decision | Condition |
| --- | --- |
| ACCEPT | Steps 2 to 4 all succeed and step 5 raises no material correction |
| REJECT | Any mismatch in custody, seal, exit code, record output or required receipt |
| INCOMPLETE | The run could not finish, for example through lack of network. Keep the logs and start again in a new `--work` directory |

Keep the acceptance record separate from this sealed directory, since adding a file here breaks the seal.
Acceptance covers reproduction of the released checks. It is neither a proof of the classification nor a review of Evans's announced Lean formalization.
