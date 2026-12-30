# RLT-TRANSVERSE-001A: independent pre-Lean baseline

**State: DEVELOPER CANDIDATE. T-A01 to T-A07 complete. T-A08 independent acceptance NOT_RUN.**

Bounded replay of John A. Evans, *Universal placement/material layout pairs for incompressible transversely isotropic solids*, at upstream commit `6e3f80b2442050d3077cdab017c21ac150a6e907`. Registered in [RLT-TRANSVERSE-001A.md](../../RLT-TRANSVERSE-001A.md). Outcomes are in [REPORT.md](REPORT.md). Instructions for the acceptance run are in [REVIEWER.md](REVIEWER.md).

**What a pass means.** The released programs ran to completion elsewhere and printed the recorded text. The classification theorem stays a proposed result with mathematical review pending, as upstream states. This baseline covers the 29 December pre-Lean release. The Lean formalization that Evans has since announced is outside it.

| File | Role |
| --- | --- |
| [required.json](required.json) | Frozen plan: 103 invocations with exact commands, limits, expected outcomes and the declared normalization. `plan.py` generates it |
| `run_baseline.py` | Harness. Runs the whole plan as an unprivileged user and writes a receipt for every invocation |
| `verify_evidence.py` | Recomputes every conclusion from logs, receipts, plan, seal and pinned source |
| `inventory.py`, `custody.py`, `environment.py`, `scope_check.py` | Checks for T-A01, T-A02 and T-A05 |
| `prep_control.py`, `prep_evidence.py` | Prepare the disposable damaged copies for T-A06 |
| `compare_runs.py` | Compares a reviewer's run with this one, for T-A08 |
| [SCOPE-MAP.md](SCOPE-MAP.md), [scope_map.json](scope_map.json) | What each computation covers and what each selected theorem still rests on |
| `results/` | `receipts.json`, `summary.json`, `environment.json`, `inventory.tsv`, `run.json` and the raw logs |
| `EVIDENCE_SHA256SUMS`, `seal.py` | Seal over every file in this directory |

## Order of events

1. `ea1afca` registered the obligations.
2. `b9d2a3e` froze the plan, the scope map and the expected outcome of every control, before any of them ran.
3. The run used a fresh clone of `b9d2a3e` and a fresh clone of Evans's own repository at the pin. The plan and all programs here are unchanged since that commit.
4. The commit containing this text adds the results, the reports and the seal.

## Attribution

The manuscript, programs and transcripts are the work of John A. Evans, under the licenses in [LICENSE.md](../../LICENSE.md). This directory is independent RLT research led by Dan Hawkley. The harness, scope map and reports were drafted by Claude. It implies no endorsement by the author.
