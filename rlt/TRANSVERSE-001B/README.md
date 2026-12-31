# RLT-TRANSVERSE-001B

A strict replay of the 25 verification records in John A. Evans's transverse isotropy release, with controls showing what it catches and what it misses.

**State:** developer candidate. Independent acceptance is NOT_RUN.

- [Report](REPORT.md)
- [Instructions for the independent reviewer](REVIEWER.md)
- [Registration](../../RLT-TRANSVERSE-001B.md) and [Amendment 1](../../RLT-TRANSVERSE-001B-AMENDMENT-1.md)

| File | Role |
|---|---|
| `preflight.sh`, `audit_interpreter.sh` | Download, verify, audit, then first start of Python |
| `strict_replay.py`, `launcher.py`, `sandbox.py` | The strict replay |
| `plan.py`, `plan.json`, `controls.py`, `mutants.json` | Frozen plan and the counterfeits it needs |
| `run_001b.py`, `judge.py`, `verify_evidence.py` | Harness and evidence check |
| `upstream.patch` | Proposal for the author, unsent |
