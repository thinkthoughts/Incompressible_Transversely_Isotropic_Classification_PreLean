# RLT-TRANSVERSE-001B: strict replay. Preregistration

**Registered:** 30 December 2026
**State:** REGISTERED / NOT_RUN. **Implementation awaits Dan Hawkley's approval.**
**Research lead:** Dan Hawkley · RLT-FRO. Drafted by Claude.
**Upstream:** John A. Evans, *Universal placement/material layout pairs for incompressible transversely isotropic solids*, pin `6e3f80b2442050d3077cdab017c21ac150a6e907`
**Predecessor:** RLT-TRANSVERSE-001A, sealed developer candidate `59088bc3d34c78f6521fb33b01df0d83d924066a`

## Purpose

001A reproduced all 25 computational records. Its negative controls also showed that the released checking tools can report success when little or nothing was computed:

| 001A finding | Control receipts |
|---|---|
| An unlisted `verification/code/sympy.py` that echoes the stored transcripts passes `make manifest` and `make replay` | `a06-shadow-*` |
| A program run directly under `python -O` prints the expected text although a checked identity is false | `a06-brokenmath-*` |
| Outer whitespace in a transcript and all standard error are left uncompared | `a06-tolerated-*` |
| Make honours an inherited `PYTHON` | `a06-inherited-python` |

**Primary question:** can a strict replay accept every one of the 25 legitimate records and reject each registered kind of counterfeit, for the registered reason?

The pinned release passed 001A's independent inventory. This stage improves confidence in the checking method. It adds no evidence for the classification itself.

## Boundaries

- **001A stays sealed.** Nothing under `rlt/TRANSVERSE-001A/` changes. Its evidence digest remains `2f62bbacc55fd450af2d2991493c2728d883063f0eef961eb369da45e97f5ba2`.
- **T-A08 stays NOT_RUN** and is decided separately, on commit `59088bc` as `REVIEWER.md` there instructs. A result here has no bearing on it. The 001A custody check admits only 001A paths, so it is meant for that commit and will report this branch's files.
- **Upstream files stay unchanged.** The strict replay is an external wrapper in `rlt/TRANSVERSE-001B/`. A small patch for the author may be drafted as a file. Sending it, or opening a pull request, needs separate approval.
- Outside this stage: `make numeric`, viewers, document builds, live sites, Lean, and any change to the mathematics.

## Threat model

| In scope: must be rejected | Out of scope: stated as a limit |
|---|---|
| Added, changed, removed or replaced files in the source tree, including a refreshed manifest | A compromised operating system, kernel or hardware |
| Modules resolved from an unexpected place | An operator who alters the harness itself. The frozen commit and an independent run address this |
| A changed interpreter, package or environment variable | An error in SymPy, NumPy or Python that every run shares |
| Assertions disabled by any route | A correct program for a wrongly formulated claim |
| Output that differs in any byte, or unexpected standard error | |

**The central principle.** Matching output alone can never prove that a computation took place, because the expected output is public. Three independent grounds are therefore required together: the *identity* of every file that runs, the *provenance* of every module that loads, and the *sensitivity* of each program to a false statement.

## Design

| Part | Requirement |
|---|---|
| **D1. Anchored source** | The SHA-256 of `SHA256SUMS` must equal `4dafd36069d41d9ce0602545457f135898306535dfef1127c3312ab56dea701f`, fixed here. Files on disk, manifest rows and the Git tree at the pin must be the same set with the same content. Anything extra is an error, including directories, links and bytecode. |
| **D2. Staged execution** | Only the 26 required programs (25 records plus `placement.py`, the single local import) are copied to a new read-only directory. The stored transcripts stay outside it, out of the programs' reach. Digests are checked before the first program and again after the last. |
| **D3. Isolated interpreter** | Programs run with `-I`, UTF-8 mode, no bytecode writing and a minimal environment. Local imports are resolved by an explicit allowlist: `layouts` may import `placement`. |
| **D4. Assertions** | Before each program, a probe under the identical command prefix must raise on `assert False` and report optimization level 0. Any request for optimization ends in a refusal, with its own exit code, before a program starts. |
| **D5. Interpreter and packages** | Record the resolved interpreter path, version and SHA-256. Install from a lock file with exact versions and wheel digests for all 15 packages of the 001A environment, using `--require-hashes`. Compare every installed file with its package `RECORD`, and report files no package owns, including `.pth` files and `sitecustomize`. |
| **D6. Module provenance** | Each record is run a second time under an observer that lists every loaded module, its file and digest, and every file opened. Each module must come from the standard library, a verified package or the staged source. The two runs must print the same bytes. |
| **D7. Strict comparison** | Standard output must equal the transcript byte for byte. Standard error must be empty. The Matplotlib font cache is built during setup, so its one-time notice needs no exception. |
| **D8. Outcome** | Success requires every registered receipt. Each rejection has a distinct reason code, and a control counts only if the *registered* reason is given. |

## Obligations

| ID | Obligation | Acceptance |
|---|---|---|
| T-B01 | Freeze | Before any execution, commit the full plan: commands, limits, reason codes, each mutation as an exact edit, and every expected outcome. |
| T-B02 | Source identity | D1 and D2 hold for the pinned release. |
| T-B03 | Interpreter and environment | D3 and D5 hold, with complete metadata. |
| T-B04 | Assertion guard | D4 holds for the driver and each of the 25 commands. |
| T-B05 | Strict comparison | D7 holds for all 25 records. |
| T-B06 | Positive controls | P1 to P5 below all pass. |
| T-B07 | Negative controls | N01 to N26 below each give the registered outcome. |
| T-B08 | Sensitivity | S01 to S25 below, with every insensitive program reported by name. |
| T-B09 | Honest limits | L1 to L3 below are run and reported as limits. |
| T-B10 | Preservation and seal | Upstream files and the 001A directory are unchanged. Receipts, report and reviewer instructions are sealed. |
| T-B11 | Independent acceptance | Separate clean VPS, by the reviewer. NOT_RUN until then. |

## Positive controls: legitimate computation stays accepted

| ID | Control | Expected |
|---|---|---|
| P1 | All 25 records from the pinned source | 25 accepted, byte-equal, empty standard error |
| P2 | The same outputs against the digests sealed in 001A | 25 equal |
| P3 | Repeat with hash seeds 0 and 1 in addition to a random one | 25 accepted each time |
| P4 | Repeat from a new directory whose path contains a space | 25 accepted |
| P5 | The unmodified upstream `make replay` in the same environment | Passes, and equals the 25 outputs in order |

A failure in P1 to P5 counts against the strict replay. The remedy is to correct the replay, never to relax a comparison silently.

## Negative controls: counterfeits are rejected

Every control uses a disposable copy. "Bypassed" means that an earlier layer is switched off for that control only, to show that the next layer works by itself.

| ID | Counterfeit | Must be rejected by |
|---|---|---|
| N01 | Unlisted `sympy.py` that echoes transcripts (the 001A case) | Source identity, before any program starts |
| N02 | N01 with source identity bypassed | Staging: the file never reaches the run directory |
| N03 | N01 placed in the staged directory, digest check bypassed | Module provenance |
| N04 | Unlisted package directory `numpy/__init__.py` | Source identity |
| N05 | Unlisted `fractions.py`, shadowing the standard library | Source identity. With it bypassed and the file staged, provenance |
| N06 | Changed `placement.py` | Source identity |
| N07 | Bytecode planted in `__pycache__` | Source identity |
| N08 | Symbolic link in place of a listed program | Source identity |
| N09 | N01 plus a manifest refreshed to include it | Manifest anchor |
| N10 | Counterfeit module reached through `PYTHONPATH` | Isolation: ignored, and the true record is accepted |
| N11 | `sitecustomize.py` or a `.pth` file added to the environment | Environment integrity |
| N12 | One changed file inside installed SymPy | Environment integrity |
| N13 | One pinned package at another version | Environment integrity |
| N14 | Wrapper script in place of the interpreter | Interpreter provenance |
| N15 | Inherited `PYTHON`, `PYTHONHOME` and `PYTHONSTARTUP` | Isolation: ignored, and the true record is accepted |
| N16 | `-O` and `-OO` on the driver and all 25 commands | Refusal before a program starts |
| N17 | `PYTHONOPTIMIZE=1` and `2` in the caller's environment | Isolation: ignored, with the probe reporting level 0 |
| N18 | The false identity of 001A, `-O` requested | Refusal. Without `-O`, nonzero exit |
| N19 | Transcript with one character changed | Source identity. With it bypassed, comparison |
| N20 | Transcript with an extra final newline, a leading space, or CRLF endings | As N19, for each of the three |
| N21 | Empty output against an empty transcript | Comparison: an empty transcript is invalid |
| N22 | Correct output plus one line on standard error | Comparison |
| N23 | Correct output, then exit code 3 | Exit status |
| N24 | Correct output, then a hang | Time limit |
| N25 | Listed program replaced by one that opens its transcript, identity bypassed | Staging: the transcript is absent |
| N26 | Program that prints the expected text from a literal and loads no mathematics, identity bypassed | Module provenance: required modules are missing |

## Sensitivity: each program responds to a false statement

**S01 to S25.** For each record, change one checked identity or checked value so that it is false. All 25 edits are fixed in T-B01, before any of them runs. Each edit concerns the mathematics, never the final `print`.

**Expected:** a nonzero exit or changed output in all 25 cases. An edit that goes unnoticed is kept, and the record is reported as *insensitive at that point*. That would be a result about the program's coverage, and no replacement edit may hide it. In 001A this was shown for one record, `axis_audit`.

## Registered limits

These are expected to be **accepted** by the layer named. They are run so that the report can state the limit from evidence.

| ID | Case | Expected |
|---|---|---|
| L1 | Program that loads SymPy, does unrelated work and prints the expected literal, identity bypassed | Accepted by provenance and comparison. Source identity is the only protection |
| L2 | Forged evidence bundle, with public transcripts copied in as logs and consistent receipts | Accepted by the offline evidence verifier. Only an independent rerun can tell |
| L3 | Identical error introduced in both a program and its transcript, manifest and anchor | Accepted. Human review of the source is the protection |

L2 applies equally to 001A. It is the reason T-A08 requires a rerun in addition to checking the seal.

## Rules of execution

1. Freeze first (T-B01), push, then run. Record every deviation as an amendment, with the original kept.
2. Run as an unprivileged user, with the 001A resource limits, network off after setup, and sources read-only.
3. Report every unexpected outcome. A partial set of receipts is a failure.
4. Stop and report if a legitimate record fails strict comparison, if upstream `main` moves from the pin, or if a design part proves unworkable.
5. Stop after the developer candidate is pushed. Independent acceptance, contact with the author and any upstream change are separate decisions.

## Decisions requested

| # | Question | Default if approved as written |
|---|---|---|
| 1 | Begin before T-A08 finishes? | Yes. The two are independent, and each keeps its own branch and seal |
| 2 | External wrapper only, or also draft a patch for the author? | Wrapper, plus an unsent patch file |
| 3 | Lock the ten indirect dependencies to the 001A versions? | Yes |

**Approval of this document authorizes T-B01 to T-B10 only.**
