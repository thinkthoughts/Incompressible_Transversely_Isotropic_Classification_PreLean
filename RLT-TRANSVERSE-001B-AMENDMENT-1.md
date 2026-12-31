# RLT-TRANSVERSE-001B, Amendment 1. Preregistered before execution

**Registered:** 30 December 2026 · **State:** FROZEN / NOT_RUN when committed
**Amends:** [RLT-TRANSVERSE-001B.md](RLT-TRANSVERSE-001B.md) at commit `7b42a9a54f48652fd7606d8b105067556d58ffa4`, which stays unchanged
**Approval:** Dan Hawkley approved T-B01 to T-B10 subject to this amendment. T-B11 and any contact with the author remain separate decisions.

The commit that adds this file also adds the harness and `plan.json`, the full list of commands, edits and expected outcomes. Together they are the freeze T-B01 requires. No verification program of the pinned release, original or edited, had been run for 001B at that point. The harness was developed on a toy repository: 25 invented programs in the same layout. Its toy results are not evidence and are not kept.

Where this amendment and the registration differ, the amendment decides.

## A1. Hash seeds and isolated mode

**Conflict.** `-I` makes Python ignore every `PYTHON*` variable, including `PYTHONHASHSEED`. Under D3 as written, P3 would have run three times with random seeds and proved nothing about seeds 0 and 1.

**Resolution: two lanes.**

| Lane | Flags | Environment | Used for |
|---|---|---|---|
| Isolated | `-I -S -B -X utf8` | Written from scratch, no `PYTHON*` variable | Everything except P3 |
| Seed | `-P -s -S -B -X utf8` | The same plus exactly one variable, `PYTHONHASHSEED` | P3 |

`-P -s` restores two of the three effects of `-I`. The third, ignoring variables, is replaced by an environment written from scratch. The launcher refuses the seed lane if any other `PYTHON*` variable is present.

**Control F03** shows that the isolated lane really ignores the variable, that equal seeds give equal hashes in the seed lane, and that seeds 0 and 1 differ.

## A2. Real filesystem isolation

**Gap.** D2 kept the transcripts out of the run directory. A program could still have opened them by absolute path.

**Resolution.** Each program runs under Linux Landlock, a kernel facility that needs no privilege and cannot be lifted by the process or its children. It may read only the interpreter, the verified packages, their bytecode and font caches, the 26 staged programs, the launcher, and the host's shared libraries. It may write only to an empty private directory and `/dev/null`. Without Landlock the harness refuses to run.

**Controls.** F05 tries to reach the transcripts by absolute path, relative path, symbolic link, the package clone, 001A's sealed output, the parent's `/proc` entries, directory listing, Git objects and a second program. All must fail with a permission error. F04 runs the same probe without the sandbox, where every reading route must succeed, so that a broken probe cannot pass. N25 now has three parts: relative path, absolute path, and sandbox bypassed with the observer as the next layer.

**Limits.** File names and sizes can still be probed by `stat`. TCP is refused only from Landlock ABI 4 (Linux 6.7), and other protocols are not covered. The run reports the ABI.

## A3. Packages anchored to wheel digests

**Gap.** D5 compared installed files with the package's own `RECORD`. Whoever changes a file can rewrite `RECORD` as well.

**Resolution.** The anchor is the SHA-256 of each of the 15 wheels, the 001A versions, frozen in `lock.tsv` and `plan.json`. The environment is unpacked from the verified wheels by the harness itself, with no installer. Before every strict run, each installed file is compared with the bytes inside the verified wheel. Extra, missing and changed files each have a reason code. `RECORD` is treated as an ordinary file. This replaces `--require-hashes` in D5.

**Control N12b** changes a SymPy file and rewrites `RECORD` to match. Its liveness step shows that a check trusting `RECORD` passes. The strict replay must reject it.

## A4. Startup hooks audited before the interpreter starts

**Gap.** An audit written in Python runs after startup hooks have run.

**Resolution.**

1. The harness uses a private interpreter, unpacked from three Ubuntu packages with frozen digests, and never the host's Python.
2. Ubuntu's package contains one hook, `sitecustomize.py`, a link into the host's `/etc`. It is removed by name and the removal is logged.
3. `audit_interpreter.sh` uses shell tools only. It checks that the interpreter is an ELF file, searches for hooks (`sitecustomize`, `usercustomize`, `.pth`, `._pth`, `pyvenv.cfg`, bytecode), and compares the whole tree with one frozen digest. Only then does Python start for the first time.
4. Every strict start uses `-S`, so that `site`, which runs such hooks, is never loaded. Bytecode comes from a private cache compiled in the same run from verified sources.

**Controls:** N11, N14 and X01 to X06.

**Limit.** Hooks below Python, such as the host's `/etc/ld.so.preload`, and the host's C library are outside the private tree. They are recorded, with digests, before the first start.

**Why a private interpreter.** While preparing this stage, the host Python of the developer workspace was found to differ from Ubuntu's package. The workspace provider has modified `email/message.py` and the `_ssl` extension. 001A ran on that interpreter. No verification program imports either module. 001A stays sealed and unchanged, and P2 now also tests whether its 25 outputs are reproduced by an unmodified interpreter.

## A5. Rejection and isolation are different results

"Rejected" was used for two different events. The verdicts and control classes are now separate.

| Verdict | Meaning | Exit |
|---|---|---|
| ACCEPTED | Every check passed with every protection on | 0 |
| ACCEPTED_WITH_BYPASS | The same, with a protection switched off for a control. Never counts as acceptance of a release | 4 |
| REJECTED | A counterfeit or fault was detected. Reason codes are listed | 10 |
| REFUSED | The run was not allowed to begin | 11 |

| Class | A control of this class passes only if |
|---|---|
| REJECTION | The verdict is REJECTED with exactly the registered set of reasons |
| REFUSAL | The refusal comes before any program starts |
| ISOLATION | The counterfeit is present, the **true** program is accepted with byte-equal output, and the counterfeit's marker is absent. This says that the counterfeit had no effect. It does not say that it was detected |
| LIVENESS | The same counterfeit does take effect in an ordinary start. Without this, a harmless counterfeit could pass for a successful defence |
| SENSITIVITY | The false statement causes a nonzero exit for a mathematical reason. A syntax, name, import, type or attribute error does not count |
| LIMIT | The case is accepted, as registered, and reported as a limit |

Liveness steps, P5 and the U steps use ordinary starts on purpose, since they show what happens without the strict replay.

**Reclassified as ISOLATION:** N02, N03a, N05b, N07b, N10, N11b, N15, N17. The registration listed them under the heading "counterfeits are rejected". They are not detections, and the report must not count them as such. N05 therefore reads: rejected by source identity; with that and staging bypassed, isolated by the import allowlist; with that bypassed too, rejected by provenance. N03 is split in the same way.

## Other changes

| Item | Change |
|---|---|
| D4 | The assertion probe runs inside the same process as each program, immediately before it. This is stricter than a separate process with the same flags |
| N12, N13 | Two variants each: `RECORD` untouched or rewritten; wheel or installed package replaced |
| N19, N20 | Upstream's comparison is shown to accept the three whitespace variants |
| X01 to X06 | Added: changed `pyvenv.cfg`, changed wheel byte, user-level hook, hook inside the interpreter, changed standard library, changed bytecode cache |
| E1 to E4 | Added: the evidence verifier must accept an undamaged copy of the results and reject three damaged ones |
| Seed and path repeats (P3, P4) | Direct runs only. The observed second run belongs to P1 |
| Network | "Off after setup" is enforced for TCP by A2 where the kernel supports it, otherwise it is a limit |

## Upstream patch, unsent

`rlt/TRANSVERSE-001B/upstream.patch` changes 25 files:

- `scripts/manifest.py` rejects unlisted importable files under `scripts/` and `verification/`.
- `make replay` runs `make manifest` first.
- `verification/verify.py` compares exact text and rejects standard error. CRLF from Windows is still accepted.
- The 22 programs that rely on `assert` refuse `-O` themselves.

It is tested only in disposable copies: U1 to U5. Sending it needs separate approval. Known limits: a planted module under `scripts/` could affect the manifest check itself, and a refreshed manifest vouches for whatever it lists. These need an anchor outside the repository.

## Decisions taken as approved

001B proceeds independently of T-A08. All 15 packages are locked to the 001A versions. The patch is prepared and stays unsent.

## Rules

The rules of the registration apply. In addition: the plan has 125 steps, and every step needs exactly one receipt; a step that differs from its registered outcome stays in the record as run; any correction is made in Amendment 2, followed by a complete new run, with the first results kept.
