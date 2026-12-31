# RLT-TRANSVERSE-001B: report on the strict replay

**State: developer candidate, T-B01 to T-B10 complete. Independent acceptance (T-B11) is NOT_RUN.** 001A's own acceptance (T-A08) is also NOT_RUN and is unaffected.
**Upstream:** John A. Evans, pin `6e3f80b2442050d3077cdab017c21ac150a6e907` · **Frozen at:** `552037c9c14fa13121310abeb30b46f735d3f994`, before any verification program ran
**Research lead:** Dan Hawkley, RLT-FRO. Prepared with Claude.

## Result

**Yes, within the stated limits.** The strict replay accepted all 25 legitimate records and gave the registered outcome for every counterfeit. All 125 steps of the frozen plan came out as registered on the first complete run.

This is a result about the checking method. It adds no evidence for the classification, and it is no review of Evans's announced Lean formalization.

| Class | Steps | What was shown |
|---|---|---|
| Positive | 13 of 13 | Genuine work stays accepted |
| Rejection | 46 of 46 | Fault detected, with exactly the registered reasons |
| Refusal | 5 of 5 | Refused before a program started |
| Isolation | 12 of 12 | The counterfeit had **no effect**. It was not detected |
| Liveness | 21 of 21 | The same counterfeits do work in an ordinary start |
| Sensitivity | 25 of 25 | A false statement stops the program |
| Limit | 3 of 3 | Accepted, as registered. See below |

## Positive controls

| Control | Result |
|---|---|
| P1 | 25 of 25 byte-equal, standard error empty, each run twice, every loaded file traced to a verified digest |
| P2 | 25 of 25 equal to the digests sealed in 001A |
| P3 | 25 of 25 with hash seed 0, and with hash seed 1 |
| P4 | 25 of 25 from a path containing spaces |
| P5 | Unmodified `make replay` passes and prints the same 25 outputs in order |

P2 settles a question about 001A. The host Python used there turned out to differ from Ubuntu's package, because the workspace provider had modified two files. Here an unmodified interpreter reproduced the same 25 outputs.

## The five points of the amendment

| Point | Evidence |
|---|---|
| Hash seeds and isolated mode | F03: the isolated lane ignores the seed variable. The seed lane obeys it |
| Filesystem isolation | F05: 16 attempts to read transcripts, write to code, start a program or connect by TCP were all refused by the kernel. F04: all 11 reading routes work without the sandbox |
| Wheel digests | N12b: with one SymPy file changed and `RECORD` rewritten, a check of `RECORD` passes and the strict replay rejects |
| Startup hooks | The shell audit finished before the first Python start (`results/preflight.txt`). N14 and X04 show it rejecting a wrapper and a hook with no Python started |
| Rejection and isolation | Reported separately throughout. The 12 isolation results are not counted as detections |

## Sensitivity

One checked statement in each of the 25 programs was made false. All 25 stopped with a mathematical error, usually showing the nonzero remainder: `geometry` left −1, for example, and `euler` left −k²(2m − η).

**This is one point per program.** It shows that each program computes and can fail. It does not show that every assertion is effective.

## What remains possible

| Limit | Why it matters |
|---|---|
| **L1.** A program that loads SymPy, does unrelated work and prints the expected text is accepted once source identity is bypassed | Only the anchored digest of the source stops it |
| **L2.** Evidence forged from the public transcripts, with no program run, passes the offline check of the 25 records | Only an independent rerun can tell. The same holds for 001A |
| **L3.** The same error in program, transcript, manifest and anchor is accepted | Only a person reading the mathematics can tell |

**Found while reading the results, not registered:**

- Provenance is weak for two records. `sheet` needs only Python's built-in `math`, and `cartesian` only `fractions` and `itertools`. For `sheet`, a program that merely prints the text could pass the provenance check. Source identity protects it, as in L1.
- The host's C library and a loader preload set by the workspace provider lie outside the private interpreter. Both are recorded with digests in `results/preflight.txt`.
- The sandbox hides file contents, while file names and sizes stay visible. TCP is refused here (Landlock ABI 7). Other protocols are not covered.

## Deviations

| Item | Detail |
|---|---|
| CPU limit | The registration asked for the 001A limits. Memory, file size and core dumps are the same. The CPU limit was replaced by a limit of 600 seconds of elapsed time per program, frozen in `plan.json`. The amendment should have named this and did not |
| Isolation list | The amendment lists eight reclassified controls. The plan also has two added ones, X03 and X04b |

There were no other changes after the freeze. A first launch failed at `git clone` because of an expired proxy address, before any harness code started.

## Upstream patch, unsent

[`upstream.patch`](upstream.patch) changes 25 files. In disposable copies, the patched release passes `make review` and `make replay` (U1). It rejects an unlisted `sympy.py` (U2), `-O` (U3), an extra newline (U4) and standard error (U5). It has not been sent, and no pull request or contact with the author was made.

## Preservation

The upstream files, `rlt/TRANSVERSE-001A/` and both registrations are unchanged. 001A's evidence digest is still `2f62bbacc55fd450af2d2991493c2728d883063f0eef961eb369da45e97f5ba2`.

## Where to look

| Path | Content |
|---|---|
| `results/receipts.jsonl` | One receipt per step: command, exit code, digests |
| `results/logs/`, `results/verdicts/` | Output, and reason codes of each strict run. The run directory is written as `$RUN` |
| `results/outputs/`, `results/provenance.json` | The 25 outputs, and every file each program loaded |
| `plan.json`, `mutants.json` | Frozen steps and edits |
| [REVIEWER.md](REVIEWER.md) | Instructions for independent acceptance |
