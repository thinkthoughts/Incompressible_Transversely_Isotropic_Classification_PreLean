# RLT-TRANSVERSE-001A — Preregistration

**Registered:** 30 December 2026  
**State:** REGISTERED / NOT_RUN  
**Research lead:** Dan Hawkley · RLT-FRO  
**Upstream:** John A. Evans, *Universal placement/material layout pairs for incompressible transversely isotropic solids*  
**Pinned source:** `6e3f80b2442050d3077cdab017c21ac150a6e907` ([upstream](https://github.com/johndtuesday/Incompressible_Transversely_Isotropic_Classification_PreLean/tree/6e3f80b2442050d3077cdab017c21ac150a6e907))

## Purpose and boundaries

This is the bounded pre-Lean baseline, analogous to RLT-MONOCLINIC-001A. The pin is the 29 December pre-Lean release; its README explicitly says no Lean formalization is included. Evans has separately announced formalization of a rigid local classification; no Lean artifacts from that announcement are admitted here.

The source reports 215 manuscript pages, 273 manifest lines (source inventory counted at registration, not yet validated), 24 algebraic/geometry check groups and six paired-view checks. The replay driver compares 25 named transcripts (24 groups + the single paired-view transcript). No individual result has yet been executed or independently accepted by RLT. The primary question: can released computations and documentation checks be reproduced, with independently checked evidence and negative controls?

Do not edit the upstream source, refresh its manifest, or claim independent proof of the complete classification. Do not interrupt the ongoing RLT-MONOCLINIC-001E-B Ericksen bridge build. Preserve all records separately in `rlt/TRANSVERSE-001A/` on this branch. Run with unprivileged user, bounded resources and explicit Python 3.12 interpreter from a fresh isolated checkout of the upstream pin. Use upstream's exact five dependency versions; record package versions, Python, locale, make, platform, timestamps and any resource limits. Record actual outputs and exit codes, including failures, without substituting stored outputs.

## Required obligations

| ID | Obligation | Acceptance |
|---|---|---|
| T-A01 | Intake and custody | Exact pin verified; inventory 273 manifest rows, independently verify all digests, and check omissions/duplicates/path safety. Preserve original source. |
| T-A02 | Environment | Python 3.12 with assertions enabled; pin five packages as in requirements.txt. Confirm Make uses the same venv interpreter, not an inherited standalone PYTHON. Record metadata. |
| T-A03 | Publication review | Run make manifest and make review exactly (with explicit venv interpreter). Capture exit status and output; distinguish document checks from mathematics. |
| T-A04 | Computational replay | Run make replay, retain transcript, and execute/reconcile each of the 25 named records independently as below. Compare stdout using upstream's strip rule, report exact digest differences as well; do not normalize away mathematical values. |
| T-A05 | Scope/claim map | Inventory group, command, source, transcript and manuscript/review linkage. Map Theorems 11.7, 13.1, 14.2, 14.3, Section 28, Section 33, and Appendix K/Section 48 to computational evidence, formal claims, and remaining analytic questions. Explicitly identify what is only sampled or asserted. |
| T-A06 | Negative controls | In disposable copies, independently mutate a manifested file, delete a manifest-listed file, add an unlisted source file, corrupt an expected transcript, force a replay command failure, and attempt assertion-disabled replay. Also test missing receipt/evidence, altered log, and false success exit in the acceptance harness. Specify expected outcomes before execution; distinguish upstream checker gaps from harness behavior. Keep pristine source untouched. |
| T-A07 | Evidence seal | Record a receipt for every required invocation (command, working directory relative to run, exit, timeout, log SHA-256 and bytes). Require all required records, not a partial-success aggregate. Verify unchanged upstream files at end. Seal developer report, machine-readable results and reviewer instructions. |
| T-A08 | Independent acceptance | Separate clean VPS reviewer run, verify sealed candidate, replay all required obligations and compare evidence under declared normalization only. Record archive digest and custody; no acceptance until replay completes. |

Driver record names, in release order: `identities atlas_checks cartesian sheet branches geometry rows euler saddle twist shear compatibility round_audit three axis_audit orbits exceptional cone_checks links one disk_audit review_links comparisons continuation paired`. For paired run `verification/code/layouts.py --check`; other records run corresponding `verification/code/<name>.py`. Use working directory `verification` as the original driver. Retain each stdout, stderr and command status; inspect upstream driver semantics if stdout differs.

Numerical comparisons (`make numeric`), four offline viewer tests (`make viewers`), paper/supplement rebuilds, live website tests, and Lean kernel checking are **not required in 001A**. They are separate scopes, not implied by a PASS; register numerical tolerances and refinement methods before a numerical run. A manifest pass proves file integrity, not mathematical validity.

## Follow-up research (proposed, not authorized execution)

1. **Finite constitutive criteria.** Compare the Ericksen six-trial, transverse sixteen-energy (Theorem 11.7: 34 → 20 → 16, lists need not be nested), and monoclinic 44-law (Theorem 11.2) results. Record different constitutive variables, fixed chart/material field, domain, balance and pressure quantifiers; do not infer a hierarchy of theorem implications merely from test counts. The minimality of sixteen is an open question in the release.
2. **Rigid-layout / fluid correspondence.** For identity placement derive the projector-divergence balance for a unit field, including the local pressure gauge, then compare the exact variable transformation to steady compressible barotropic Euler with logarithmic equation of state and Mach √2. Test forward and reverse identities, signs, normalization, local/global integrability, and degenerate cases. Distinguish differential identities from analytic existence, uniqueness, and stability. Compare the disk-angle bound and pressure datum in Theorem 14.2, including the distinction between strict 45° and exceptional crossing behavior.
3. **Geometric design.** Reproduce selected no-bending/no-spreading/no-twist/no-shear constructions and symmetry-imposed families; distinguish exact torus-knot closure from dense torus trajectories and numerical illustrations. Separately register analytic regularity and continuation questions in Section 48 and Appendix K.
4. **Lean release intake.** When an identifiable Lean release appears, pin and inventory it separately, map the exact statement and trust boundary, and select a bounded fresh build. No inference of Lean acceptance from this pre-Lean audit.
5. **Shared SmoothIsotropic premise.** Section 12 takes the smooth isotropic classification as input. Track the independently registered RLT-MONOCLINIC-001E-B bridge; if accepted, study its actual correspondence with this third project, retaining any explicitly required interior regularity hypothesis.

## Communication

Original work and attribution remain with Evans. This is independent RLT research, not a claim of coauthorship, author endorsement, physical validation or completed peer review. Bring reproducible findings, precise questions and limits to the planned meeting. Registration does not authorize outreach or implementation. Stop after registration pending approval of the bounded run and resource scheduling.
