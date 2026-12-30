# RLT-TRANSVERSE-001A developer report

**Run:** 30 December 2026, 20:31 to 20:36 UTC. **Pin:** `6e3f80b2442050d3077cdab017c21ac150a6e907`, tree `663ba4b83d6e77646d9b33b038303ada42529cd1`. On the day of the run this was also the head of Evans's `main`.

## Result

All 103 required invocations had their preregistered outcome. All 25 computational records reproduced, and each output is byte-identical to the released transcript, so the strip rule was never needed. **Independent acceptance (T-A08) has not been run.**

| ID | Obligation | Invocations as registered |
| --- | --- | --- |
| T-A01 | Intake and custody | 7 of 7 |
| T-A02 | Environment | 7 of 7 |
| T-A03 | Publication review | 4 of 4 |
| T-A04 | Computational replay | 26 of 26 |
| T-A05 | Scope and claim map | 1 of 1 |
| T-A06 | Negative controls | 54 of 54 |
| T-A07 | Final integrity | 4 of 4 |
| T-A08 | Independent acceptance | NOT_RUN |

This supports one conclusion: the released programs and document checks reproduce outside the author's environment. The classification, Theorem 14.3, stays a proposed result under review. [SCOPE-MAP.md](SCOPE-MAP.md) records what the programs cover for each selected theorem.

## Findings

**1. The replay has a trust gap that the manifest leaves open.** `scripts/manifest.py` checks the files it lists and accepts any others. Python looks in `verification/code/` before the installed packages. In a disposable copy we added one unlisted file, `verification/code/sympy.py`, that echoes the stored transcripts. `make manifest` and `make replay` both passed, while the 22 programs that import SymPy computed nothing. The pinned release is clean: an independent audit found exactly 273 listed files and none unlisted. A check for unlisted files would close the gap.

**2. Programs run directly are open to a silent pass.** The driver and `review.py` refuse to run with assertions disabled. The individual programs, which the register also invites readers to run, have no such guard, and 22 of the 25 contain `assert` statements. We changed one sign in `axis_audit.py` so that an identity is false. It failed normally. Under `python -O` it exited 0 and printed the expected transcript.

**3. Two smaller tolerances.** The driver ignores leading and trailing whitespace in transcripts, and it leaves standard error uncompared. Neither affected this release. The only such output was one Matplotlib font-cache notice on first use.

**4. An inherited `PYTHON` variable redirects Make.** The Makefile honours it. Every Make invocation here named the virtual environment explicitly, with a deliberately invalid inherited value to prove that the override held.

Findings 1 and 2 concern the checking tools. Both are suggestions for the author, and neither indicates a problem in this release or in the mathematics.

## Custody and environment

- The source under test was cloned from Evans's repository. All 273 manifest rows were recomputed independently, by `sha256sum` and by `inventory.py`, and compared with the Git blobs of the pinned commit. There were no duplicates, omissions, unsafe paths, links or case collisions. Commit tree: 274 files, the manifest itself being the only one it leaves out.
- The RLT branch adds files only. Zero upstream paths were changed.
- After all runs the pristine checkout was unchanged, with no untracked or ignored files.
- CPython 3.12.3 with assertions enabled, GNU Make 4.3, Ubuntu 24.04, x86-64, 2 cores, 8 GB, locale `C.UTF-8`, random hash seed, unprivileged user.
- Limits per invocation: 4 GiB address space, 512 MiB file size, and a time limit on wall clock and CPU. Peak resident memory was 209 MB.
- The five pinned packages have the exact required versions. Ten further packages are dependencies that upstream leaves unpinned. Their versions and wheel digests are in `results/environment.json`.

## Publication review (documents only)

`make review` passed: 1124 local links, PDF navigation, and 27 citations to the supporting calculations against 24 items and 380 facsimile pages. These checks concern files, links and page numbers. They carry no mathematical evidence.

## Computational replay

`make replay` passed. Each record was then run on its own, and the driver output equals those 25 outputs in release order. A third execution, inside one of the controls, gave the same text. Total CPU time for the 25 separate runs was 74 s. SHA-256 values are shortened here and complete in `results/summary.json`.

| Record | Exit | Equal after strip | Byte-equal | CPU s | Peak MB | stdout SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `identities` | 0 | yes | yes | 5.4 | 62 | `134dceba594a7faf` |
| `atlas_checks` | 0 | yes | yes | 2.1 | 59 | `a3344d35982083a3` |
| `cartesian` | 0 | yes | yes | 0.2 | 12 | `8bffd8a04d215f5a` |
| `sheet` | 0 | yes | yes | 0.6 | 12 | `a21e21f205ca3cae` |
| `branches` | 0 | yes | yes | 4.3 | 62 | `56232fa31d1268bd` |
| `geometry` | 0 | yes | yes | 3.0 | 61 | `3fc780b1811eb90a` |
| `rows` | 0 | yes | yes | 2.6 | 60 | `77cb14f3f571d517` |
| `euler` | 0 | yes | yes | 3.2 | 60 | `2a4a1d744c211982` |
| `saddle` | 0 | yes | yes | 9.0 | 68 | `5615512ac5d8fa95` |
| `twist` | 0 | yes | yes | 2.5 | 60 | `bba3b28a37d9f8f4` |
| `shear` | 0 | yes | yes | 2.9 | 60 | `f1b20f58bf09602c` |
| `compatibility` | 0 | yes | yes | 3.0 | 64 | `f28aac3d09ad467f` |
| `round_audit` | 0 | yes | yes | 4.2 | 63 | `474832443d966fbd` |
| `three` | 0 | yes | yes | 2.8 | 60 | `8d0706dc720fc712` |
| `axis_audit` | 0 | yes | yes | 1.9 | 59 | `8bfd91699349b897` |
| `orbits` | 0 | yes | yes | 1.9 | 59 | `ff032ba05593f8a1` |
| `exceptional` | 0 | yes | yes | 3.0 | 61 | `566dbbd7472495d8` |
| `cone_checks` | 0 | yes | yes | 4.0 | 64 | `1006a707e2c6777a` |
| `links` | 0 | yes | yes | 2.2 | 59 | `91f58fbfce1f4a00` |
| `one` | 0 | yes | yes | 2.5 | 61 | `2d1698b112313a24` |
| `disk_audit` | 0 | yes | yes | 3.5 | 61 | `8594625e6d3005ee` |
| `review_links` | 0 | yes | yes | 2.7 | 60 | `a8ac22fb56da31a4` |
| `comparisons` | 0 | yes | yes | 2.3 | 60 | `1132c5e39e13e5c5` |
| `continuation` | 0 | yes | yes | 3.0 | 61 | `52824f51981a03b7` |
| `paired` | 0 | yes | yes | 1.4 | 71 | `2cd8ee8af472e929` |

## Negative controls

The 54 invocations of T-A06 are 19 preparations and 35 observations. Expected outcomes were committed in `b9d2a3e` before execution. Every damaged copy was disposable.

| Control | Upstream tools | This harness |
| --- | --- | --- |
| Unmodified copy | pass | pass |
| Altered listed file | rejected | rejected |
| Deleted listed file | rejected | rejected |
| Added unlisted source file | **accepted** by `manifest` and `review` | rejected |
| Added unlisted `sympy.py` | **accepted** by `manifest` and `replay` | rejected |
| Corrupted expected transcript | rejected by `replay` | rejected |
| Outer whitespace in a transcript, text on standard error | accepted by `replay` | rejected |
| Correct output with exit code 3 | rejected | receipts record it |
| Exit code 0 with no output | rejected | rejected |
| Assertions disabled, driver and `review` | refused | receipts record it |
| Assertions disabled, false identity, program run directly | **exit 0 and expected text** | every registered run has assertions on |
| Hanging command | outside upstream's scope | stopped and recorded |

The evidence verifier was tested in the same way. It accepted the intact evidence and rejected all eight damaged copies: a missing receipt, a missing log, an altered log, an altered log with receipt and seal forged to match, a failing exit labelled as success, an empty log labelled as success, a receipt for another command, and an edit after sealing.

## Failures recorded

No required check of the release failed, no invocation ended unexpectedly, and nothing was rerun. The 24 nonzero exits and one timeout are the expected results of negative controls. Their full output is in `results/logs/`.

## Limits

- **Same code, same library.** The replay uses the author's programs and SymPy 1.14.0. An error of formulation, or in SymPy, would be reproduced faithfully.
- **Finite checks.** Some records evaluate chosen points, parameters or Taylor orders. `sheet` certifies one nonzero minor modulo 1009.
- **Conditional input.** Theorem 11.7 and Theorem 14.3 both use the smooth isotropic classification from Evans's earlier manuscript.
- **Developer evidence.** One machine and one developer. The seal shows that files are unchanged since sealing. It does not authenticate who produced them.
- **Not run:** `make numeric`, `make viewers`, paper, supplement and figure builds, the live atlases, and Lean.
