# Review of the 001A scope map: what depends on what

30 December 2026. This reviews [SCOPE-MAP.md](../TRANSVERSE-001A/SCOPE-MAP.md), which stays sealed and unchanged. It was made by rereading the proofs and tracing their citations in the TeX source at pin `6e3f80b`. The author of the map (Claude) also made this review, so it still needs a human reader.

## Outcome

The entries for Theorems 11.7 and 14.2, Sections 28 and 33, and Appendix K stand. One entry was too broad, two needed detail, and one dependency was missing.

| # | 001A map | Correction |
|---|---|---|
| C1 | Theorem 13.1: "All of it starts from the imported isotropic classification" | **Too broad.** The import decides which *placements* can occur ([proof, §23](../../paper/sections/04_families.tex#L215)). For a placement already in Table 4, the list of layouts has its own proof. Theorem 16.1, for example, assumes only the family. |
| C2 | Theorem 11.7 is conditional on the import | Correct, and **Theorem 11.4 (twenty laws) is free of it**. The later remark that two of the twenty laws are redundant uses Lemma 11.8, so the resulting eighteen-law list is conditional too. |
| C3 | The import is described as Theorem 10.1 of the Ericksen manuscript | **One level deeper:** the Lean proof of that theorem takes Morrey's interior regularity theorem as an explicit hypothesis, `analyticConstraintInterior`. |
| C4 | Section 48: "items 141 to 148" for both theorems | More exactly: Theorem 48.1 cites items 141 and 142. Theorem 48.2 cites 142 for simple contact, and 143 with 141 for higher contact. Items 146 to 148 support the two-graph test and the obstruction. |

## Dependency map

```mermaid
flowchart TD
  M["Morrey interior regularity<br/>(hypothesis in Lean)"] --> E["Ericksen Theorem 10.1<br/>six placements"]
  E --> L["Lemma 11.8"] --> S16["Theorem 11.7<br/>sixteen laws"]
  E --> N["Theorem 13.1, necessity<br/>which placements"]
  F["Layouts for a given family<br/>Parts II and III, Apps A to C"] --> N
  N --> A["Theorem 14.3<br/>complete list"]
  T["Taylor: symmetric<br/>hyperbolic systems"] --> D["Theorem 14.2<br/>disk data"] --> A
  R["Proposition 14.1<br/>rigid reduction"] --> A
  R --> G["Parts IV to VII<br/>undeformed body"]
  D --> G
  S20["Theorem 11.4<br/>twenty laws"]
  E -. "SmoothIsotropic" .-> MC["MONOCLINIC 13.1 and 14.1<br/>necessity"]
```

| Result | Isotropic import | Other external input |
|---|---|---|
| Proposition 11.3 (34 laws), Theorem 11.4 (20 laws), Theorem 11.9 | free | none cited |
| Theorem 11.7 (16 laws) | **needed**, through Lemma 11.8 | none cited |
| Theorem 13.1, layouts for a given family | free | none cited |
| Theorem 13.1, choice of family | **needed** | none cited |
| Proposition 14.1, rigid reduction | free | none cited |
| Theorem 14.2, disk data | free | Taylor, §§5.1–5.2 |
| Theorem 14.3 | **needed**, in the nonrigid rows only | Taylor, in the rigid row |
| Section 28 | free | Fluid-mechanics references, for context |
| Theorem 33.1 | free | none cited |
| Section 48, Appendix K | free | Supporting items 133–135, 141–143, 146–148 |

**Reading.** The whole theory of the undeformed body, which is Parts IV to VII and most of the paper, is independent of the isotropic theorem. So is every layout result for a prescribed family.

"None cited" records what the text cites. It makes no judgment on whether an argument is complete.
