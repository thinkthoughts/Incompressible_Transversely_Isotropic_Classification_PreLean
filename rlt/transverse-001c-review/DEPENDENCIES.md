# Dependencies and evidence

## What each result uses

Line links for T go to the pinned files in this repository. M is [`f3ee6f1`](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/tree/f3ee6f1cbee971b332490dfb650b1ba795d7d4a1).

| Result | Item of Evans | Where | How it is used |
|---|---|---|---|
| **A** | Theorem M11.2, **printed proof** | [M, 02a_fortyfour.tex](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/f3ee6f1cbee971b332490dfb650b1ba795d7d4a1/paper/sections/02a_fortyfour.tex#L12) | The proof is reused with one law fewer, so the bare statement is insufficient |
| A | Lemmas M11.3, M11.4, M11.5, M11.6 | same file, lines 41, 56, 87, 123 | Must hold without y₂ |
| A | Theorem M28.1, Euclidean frame theorem | [M, 05_frame.tex](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/f3ee6f1cbee971b332490dfb650b1ba795d7d4a1/paper/sections/05_frame.tex#L291) | Case (d), step 3, as stated |
| A, y₇ necessary | Family 5 map only | Table T4 | An explicit computation. **No theorem of M or T is used** |
| **B**, undeformed | Proposition T14.1 | [T, 02b, line 190](../../paper/sections/02b_classification.tex#L190) | As stated |
| **B**, deformed | Theorem T13.1 with **Table T5** and its conditions in the text | [T, 02b, line 60](../../paper/sections/02b_classification.tex#L60), [atlas_rows.tex](../../paper/sections/atlas_rows.tex) | Necessity half: every universal line is in the table |
| B, choice of family | Isotropic classification, Ericksen manuscript Theorem 10.1 | cited in T, Section 12 | Only to know that the placement is one of Families 0 to 5 |
| **C** | Proposition T14.1 | as above | As stated |
| C, oblique pairs | Theorem M A.2 | [M, A.tex, line 36](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/f3ee6f1cbee971b332490dfb650b1ba795d7d4a1/paper/appendices/A.tex#L36) | As stated |
| **D** | Theorem T14.2 | [T, 02b, line 222](../../paper/sections/02b_classification.tex#L222) | Free choice of data, and existence |
| D | Taylor, symmetric hyperbolic systems | cited in T14.2 | Through T14.2 |

Table T6 is Table T5 together with the rigid row. The sealed report cites T6. For Result B only the nonrigid rows, Table T5, matter.

```mermaid
flowchart LR
  E["Ericksen Thm 10.1<br/>six placements"] --> T13["T13.1 with Table T5"]
  T13 --> B["B. Three lines,<br/>deformed body"]
  T141["T14.1"] --> B0["B. Three lines,<br/>undeformed body"]
  T141 --> C["C. Spheres and<br/>equiareal patterns"]
  Ty["Taylor"] --> T142["T14.2"] --> D["D. Dimension count"]
  L["M11.3 to M11.6,<br/>printed proofs"] --> A["A. 39 laws"]
  M28["M28.1"] --> A
```

### What Lean currently covers

Read in the Stage 056 source, without running it.

| Item | Declaration | Bearing on Result A |
|---|---|---|
| M11.2 | `Mono.Join.fortyfour` | Proved there for the full list |
| M11.4, M11.5, M11.6 | `five_readings`, `nonprincipal_patch`, `normalforces` | **Each takes balance of all 44 laws as a hypothesis.** So Lean does not yet confirm them without y₂ |
| Reason | The helper `linear_closed` in `ShortCubic.lean` closes all seven linear laws at once | From reading the source, the forms used later have y₂ coefficient zero. Restating the lemmas for the shorter list would settle this |
| M28.1 | `Mono.Join.Classification.frame_theorem` | Stated for any smooth frame, with no extra hypothesis |

T has no published Lean code at its pin. Results B, C and D have no Lean support.

## Evidence ledger

**Registered** means listed in Amendment 1 at the freeze `d1b96402dac71c611347db9fb7ddbbcb8574d5bf`, before any program of 001C ran. **Post-freeze** means written or found afterwards. It is exploratory, whatever its outcome. In every case the proof is the argument, and the checks support identities inside it.

| Item | Registered | Post-freeze, exploratory |
|---|---|---|
| **A**, four squares | K1: ranks and all deletable sets | |
| **A**, effective rank 40 | K2, K3, K4: two routes | Rank in the undeformed body with variable angle; absence of irreplaceable laws there |
| **A**, y₇ necessary | K6, in two coordinate systems. Predicted before the freeze | The same with labels exchanged |
| **A**, y₂ removable | K7: spans, minors, curls in rows P, Q, R, curvature. Predicted before the freeze | Which linear laws follow on constant readings (hand argument) |
| **B**, statement | Registered as **open** item X3.7. Predicted true before the freeze | |
| **B**, checks | **None registered** | `i3_extra.py` in the sealed folder: layer stresses, the logarithm identity. [`orthotropic_frames.py`](exploratory/orthotropic_frames.py) here, after the seal: six explicit frames pass all 83 laws of degree at most 3, two controls fail |
| **C**, C1, C2, C4 | K8, K9. C4 predicted before the freeze | |
| **C**, C3 and the literature link | The review was a registered task (T-C08) | The link itself was found by the review. Its checks are in `i3_extra.py` |
| **D** | K10: kernel dimensions. Predicted, on condition of the count | |
| Partial converse for the restriction | Registered for the undeformed body | The wider form for constant readings (hand argument) |

**Count.** Of the 84 checks in the sealed report, 74 are in the scripts planned at the freeze and 10 are in `i3_extra.py`, two of those being controls. The 8 frames here are additional and belong to no count.

**What no check covers:** completeness of the case analysis in A(d) and in B. That is the reviewer's main task.

## Clarifications to the sealed report

The sealed files stay as they are. The following is more exact.

| Sealed text | Read as |
|---|---|
| "84 exact checks" | 74 planned and 10 post-freeze |
| X3.5 "REFUTED by a dimension count" | Conditional on T14.2 and nonconstructive. No explicit counterexample is known to us |
| C3.7 "conditional on Table T6" | On the nonrigid rows, Table T5, through the necessity half of T13.1. Unconditional for "only if", and free of the table in the undeformed body |
| C3.7 and its checks | Its computational support is entirely post-freeze |
| LEAN.md on the 39 laws | The Lean lemmas assume all 44 laws. They need restating, not just reuse |

## Preserved

| Candidate | Commit | Evidence digest |
|---|---|---|
| 001A | `59088bc3d34c78f6521fb33b01df0d83d924066a` | `2f62bbacc55fd450af2d2991493c2728d883063f0eef961eb369da45e97f5ba2` |
| 001B | `a8e4bcee79cd42b517f5a6347094ea17539c5b77` | `3a6ce3e2a8d1ba14c23b017fdb71caf351839a7a4ba05744d120cfe143375c97` |
| 001C | `a2a931a86f90b0bee6f4c3f9a67ec6867f4891b3` | `5a2b067e054906596b29027a92f86bc3f7db04aff7ed0400d5ff2cded98504a6` |

T-A08, T-B11 and T-C11 are NOT_RUN.
