# RLT-TRANSVERSE-001C: three observations on monoclinic, transverse and orthotropic universality. Preregistration

**Registered:** 30 December 2026
**State:** REGISTERED / NOT_RUN. **The investigation awaits Dan Hawkley's approval.**
**Research lead:** Dan Hawkley · RLT-FRO. Drafted by Claude.
**Origin:** Sections 2 to 4 of the [Evans meeting brief](rlt/evans-meeting/BRIEF.md)

| Source | Pin |
|---|---|
| **T**: J. A. Evans, transversely isotropic manuscript | `6e3f80b2442050d3077cdab017c21ac150a6e907` |
| **M**: J. A. Evans, monoclinic manuscript, Stage 056 | `f3ee6f1cbee971b332490dfb650b1ba795d7d4a1` |

## Purpose

For each observation: fix the exact hypotheses, write a complete proof, test the boundary cases, find where stronger statements fail, and judge whether it suits Lean.

This is a mathematical investigation. It is separate from the replays of 001A and 001B, and its outcome has no bearing on their acceptance.

## Boundaries

- **001A and 001B stay sealed.** Evidence digests remain `2f62bbacc55fd450af2d2991493c2728d883063f0eef961eb369da45e97f5ba2` and `3a6ce3e2a8d1ba14c23b017fdb71caf351839a7a4ba05744d120cfe143375c97`. T-A08 and T-B11 remain NOT_RUN and are decided separately.
- **The meeting brief stays as committed.** Suggested corrections are collected in 001C.
- Work goes in `rlt/TRANSVERSE-001C/`. Upstream files stay unchanged.
- Outside this stage: Lean code, contact with the author, pull requests, and the general orthotropic classification.

## Status labels

Every statement in the report carries one label. A label moves only when the named evidence exists.

| Label | Meaning |
|---|---|
| **SOURCE** | Stated and argued in T or M. Taken from the author, and unreviewed by us unless said otherwise |
| **PROVED** | Complete written proof in 001C, each step from definitions, a SOURCE statement cited by number, or a named standard theorem |
| **CHECKED** | Exact symbolic computation confirms a finite identity. Supports a proof step and never replaces one |
| **SKETCH** | Argument outlined, details unverified |
| **CONJECTURE** | Believed, with the reason given |
| **OPEN** | Undecided |
| **REFUTED** | An explicit counterexample is written out and checked |

A proof that uses a SOURCE theorem is conditional on it, and the report must name it beside the result.

## Definitions fixed here

Everything is local and smooth (C^∞) on one small ball fixed before any law is chosen. For a tensor field S write L(S) = curl div S. A law *balances* when L of its elastic stress is zero, equivalently when a pressure exists on the ball.

| Term | Definition |
|---|---|
| Placement | Smooth, orientation-preserving, det F = 1. C = FᵀF, B = FFᵀ |
| Transverse pair | Placement and one unoriented smooth line N. Laws: smooth w(X, Y, s, j) near the attained readings, s = N·CN, j = N·C²N (T, "Material invariants" and "The constitutive class") |
| Monoclinic pair | Placement and two labelled unoriented lines with 0 < q² < 1, q = N₁·N₂. Laws: smooth W(y₁, y₂, y₄, …, y₉) near the attained readings (M, "Material invariants" and "The arguments of a law"). q may vary with position |
| Orthotropic pair | Placement and three mutually orthogonal unoriented lines. Laws: smooth functions of tr C, tr C⁻¹, and Nᵢ·CNᵢ, Nᵢ·C²Nᵢ. **This definition is ours**, since neither manuscript gives one. T-C08 compares it with the literature |
| Universal | Every law of the class balances, each with its own pressure |
| Sufficient list | A finite list of laws whose balance implies universality, for every pair of the class |
| Minimal list | Sufficient, and every proper sublist fails to be sufficient |

In the undeformed body C = I, so every strain reading is constant.

---

## Investigation 1. From 44 laws to 40

### Statements

| ID | Statement | Status now |
|---|---|---|
| C1.1 | For a fixed pair, the balanced laws form a real vector space. So balance on a list and on any list with the same linear span are equivalent | SKETCH: L is linear and the stress is linear in the law |
| C1.2 | The 44 laws of Theorem M11.2 have rank 40: 7 linear, 15 of the 19 squares, 18 cubes | CHECKED in `rlt/evans-meeting/checks.py` |
| C1.3 | With Z = y₁, H = y₄ − y₆, K = y₈, deleting the squares of H−K, Z−H, Z−K and Z+H+K leaves a sufficient list of 40 | SKETCH, from C1.1, C1.2 and Theorem M11.2 (SOURCE, with a Lean declaration `Mono.Join.fortyfour`) |

**Hypotheses:** exactly those of Theorem M11.2, including a reference angle that may vary. No new assumption enters.

### Questions to settle

| ID | Question | Status now |
|---|---|---|
| C1.4 | Which sets of four squares can be deleted? Enumerate all of them exactly | OPEN, finite |
| C1.5 | **Is 40 the effective number?** Two reductions beyond linear dependence are possible. A law in y₉ alone has zero stress. Also, C with det C = 1 and q have six degrees of freedom in total, so the eight readings satisfy relations, and a law that vanishes on all attainable readings has only pressure as stress. Compute the rank of the 44 modulo both | OPEN, finite. It may be below 40 |
| C1.6 | Is any single law of the 40 removable by a nonlinear argument? For each, seek a proof of removal or a pair on which only that law fails | OPEN, probably hard. Partial results are acceptable |

### Stronger statements to test

| ID | Stronger statement | Expected |
|---|---|---|
| X1.1 | "Linearly independent laws are all needed." | REFUTED in the transverse case. The 20 laws of T11.4 are independent, and a different list of 16 suffices by T11.7 (SOURCE). So a rank says nothing about the least number |
| X1.2 | "40 is minimal", or "40 is the least number" | Unsupported today. To be reported as OPEN unless C1.5 or C1.6 decides it |
| X1.3 | "Theorem M11.2 is redundant or in error" | False. M states that no minimality is claimed |

### Boundary cases

Constant q, where y₉ drops out. The undeformed body, where only the first derivatives of a law matter. Fully constant readings. The excluded limits q → 0 and q² → 1. For each: does a smaller list suffice there?

---

## Investigation 2. From monoclinic to transverse universality

### Statements

| ID | Statement | Status now |
|---|---|---|
| C2.1 | **Restriction.** Let (placement; N₁, N₂) be a universal monoclinic pair. Then (placement; L) is a universal transverse pair for L = N₁, L = N₂, L = the normal N to their plane, and L = α(q)N₁ + β(q)N₂ with α, β smooth and α² + 2αβq + β² = 1 | SKETCH |
| C2.2 | **Partial converse, undeformed body, constant q.** If N₁, N₂ and N each give a universal transverse pair, then (N₁, N₂) is a universal monoclinic pair | SKETCH, new to this registration |
| C2.3 | Every row of Table M10 appears in Table T6 under C2.1 | Read once by hand. To be redone as an explicit substitution |

**Steps the proof of C2.1 must write out**

1. *Reconstruction.* On 0 < q² < 1, with the sign of q fixed on the ball, N₁·CN₂ = y₈/q, and N₁·C²N₂ and both normal readings are smooth functions of the eight readings when det C = 1. The algebra is CHECKED.
2. *Domain.* The composed law must be smooth on an open set around the attained readings, as M's class requires.
3. *Off the constraint.* The reconstruction uses det C = 1. Two energies that agree there have stresses differing by a multiple of the identity, which pressure absorbs. This lemma was missing from the brief.
4. *Frozen coefficients.* α and β may depend on q, because q is unchanged when the strain varies at a fixed particle.

**Sketch of C2.2.** Let u, v be an orthonormal basis of the plane with N₁ = u. With constant q the three given dyads and the identity combine linearly into u⊗u, v⊗v and u⊗v + v⊗u, because q√(1−q²) ≠ 0. In the undeformed body the coefficients of every monoclinic law are then constant, so those three balances suffice.

### Stronger statements to test

| ID | Stronger statement | Candidate counterexample |
|---|---|---|
| X2.1 | "Coefficients α, β may vary freely with position." | Undeformed body, N₁ and N₂ uniform and horizontal, L = (cos x₁, sin x₁, 0). By hand, the curl is −2 sin 2x₁ along the vertical |
| X2.2 | "Any line at a fixed inclination to the pair works." | Undeformed body, N₁ = E_Z, N₂ = cos β E_Z + sin β E_Θ, whose plane has normal E_R. L = (E_Z + E_R)/√2 leaves the plane. By hand, the curl is E_Θ/(2R²) |
| X2.3 | "The converse holds without the normal", in the undeformed body with constant q | OPEN. Seek N₁, N₂ that both pass while N fails |
| X2.4 | "The converse holds for variable q" | OPEN |
| X2.5 | "The converse holds for deformed bodies" | OPEN. Laws such as y₄y₆ couple the two lines when readings vary, so failure is plausible |

X2.1 and X2.2 correct loose readings of the brief, which said "with α, β fixed or smooth functions of the angle" and left the unit-length condition unstated.

### Boundary cases

q → 0, where N₁·C²N₂ is lost from the readings. Reversal of one arrow, which flips q and must leave the statement unchanged. Repeated stretches. Points where CN is parallel to N. Rows P and R of Table M10, where q really varies.

---

## Investigation 3. Spherical layouts and orthotropic frames

### Statements

All of these concern the **undeformed body** on an open set away from the center O, with R the distance to O.

| ID | Statement | Status now |
|---|---|---|
| C3.1 | **Two out of three.** For any smooth orthonormal frame, L(N₁⊗N₁) + L(N₂⊗N₂) + L(N₃⊗N₃) = 0. If one line gives a universal transverse pair, the other two do so together or fail together | SKETCH: the three dyads add up to the identity |
| C3.2 | A frame gives a universal orthotropic pair exactly when all three lines give universal transverse pairs | SKETCH: readings are constant, so the stress is a constant combination of the three dyads and the identity |
| C3.3 | **Completion.** Let N be a smooth unit field tangent to the spheres about O, M = e_R × N. If N gives a universal transverse pair, then (N, M, e_R) gives a universal orthotropic pair | SKETCH, from C3.1, C3.2 and div(e_R⊗e_R) = grad(2 log R) |
| C3.4 | Meridians, circles of latitude and radii form such a triple away from the polar axis | CHECKED line by line |
| C3.5 | **Size of the family.** N qualifies exactly when the intrinsic divergence of N⊗N on each sphere, moved to the unit sphere, is a closed one-form independent of R. On one sphere this is a single second-order equation for the angle of N, hyperbolic with characteristics at 45° to N | SKETCH. If right, it suggests local solutions depending on two functions of one variable: CONJECTURE |
| C3.6 | Which solutions really change with R? | OPEN |

### Stronger statements to test

| ID | Stronger statement | Candidate counterexample or status |
|---|---|---|
| X3.1 | "Turning a good spherical frame by a constant angle keeps it good." | Loxodromes at angle α to the meridians. By hand, the curl has size \|sin 2α\|/R², zero only for the frame itself. In the plane the same turn is allowed (layout Q) |
| X3.2 | "A good line tangent to any family of surfaces completes within that family." | N = E_Θ on coaxial cones. The perpendicular tangent cos ψ E_R + sin ψ E_Z has curl of size \|sin ψ cos ψ\|/R² with R here the distance to the axis. The sphere is special because its own normal passes |
| X3.3 | "The spherical triple is also monoclinic." | REFUTED for oblique lines tangent to the spheres by Theorem A.2 of M (SOURCE), and by the coupling 2/R² for this triple (CHECKED) |
| X3.4 | "Completion survives a nonrigid change of radius." | Expected false. Table T6 allows only radial lines for nonrigid spherical placements (SOURCE), and an orthotropic pair restricts to each of its lines |
| X3.5 | "Every universal transverse line in the undeformed body completes to an orthotropic frame." | OPEN. This is an equation for one angle |
| X3.6 | "The layout exists on a whole sphere." | Expected false. A sphere carries no continuous tangent line field |
| X3.7 | "Three transverse pairs give an orthotropic pair in a deformed body." | OPEN. Laws coupling two lines may fail |

### Boundary cases

The polar axis and the center. Fields that depend on R. The large-radius limit, which should recover the planar equation. Loxodromes at 0°, 45° and 90°.

---

## Obligations

| ID | Obligation | Acceptance |
|---|---|---|
| T-C01 | Freeze | Before new computation, commit this scope with any approved changes, the list of exact checks and the expected outcome of each |
| T-C02 | Definitions | Each definition above matched to its source by section and line. Differences listed |
| T-C03 | Investigation 1 | C1.1 to C1.3 PROVED or withdrawn. C1.4 and C1.5 computed exactly. C1.6 reported law by law |
| T-C04 | Investigation 2 | C2.1 and C2.2 PROVED, corrected or withdrawn. C2.3 as a table of explicit substitutions |
| T-C05 | Investigation 3 | C3.1 to C3.4 PROVED, corrected or withdrawn. C3.5 decided or left with its exact gap. C3.6 as far as it goes |
| T-C06 | Stronger statements and boundaries | Every X item REFUTED with a checked example, PROVED, or OPEN with what was tried. Every boundary case answered |
| T-C07 | Lean suitability | The assessment described below, for each PROVED statement |
| T-C08 | Literature | The review described below |
| T-C09 | Adversarial check | A second derivation of each main result by a different route, and a reading that tries to break each proof |
| T-C10 | Report and seal | Report with labels, proofs, corrections proposed for the brief, reviewer questions, evidence digest. 001A, 001B and upstream unchanged |
| T-C11 | Human mathematical review | By a person named by Dan Hawkley. NOT_RUN until then |

## Methods and controls

- **Exact arithmetic** in the interpreter and package versions locked by 001B. Floating point may suggest an example and never supports a label.
- **Every counterexample** must state its domain, show that all hypotheses hold, and give the nonzero curl in closed form.
- **Negative controls:** each symbolic check is also run on a deliberately false variant and must fail. Examples: drop one of the 40 laws, change a sign in the reconstruction, replace the sphere by an ellipsoid.
- **Two coordinate systems** for every curl computation: Cartesian and moving frame.
- Proofs are written to be read by hand. The computer confirms identities inside them.

## Lean suitability

An assessment on paper, with no Lean code in this stage.

| Criterion | Question |
|---|---|
| Statement | Can it be written with declarations already in Evans's projects? Which ones? |
| Library | Which Mathlib facts are needed, and do they exist at his pinned version? |
| Dependencies | Which SOURCE theorems enter, and are they proved in Lean, assumed or absent? |
| Size | Small, medium or large, with the hardest step named |
| Value | Would it check something else, such as one table against the other? |

First impressions, to be tested: C1.1 to C1.3 and C3.1 look small. C2.1 looks medium, with the off-constraint lemma as the main step. The curl computations of C3.4 look medium. C3.5 looks large. The available declarations include `Mono.Join.fortyfour`, `Mono.Join.fixed_opening_curls` and `Mono.Early.Sphere.tangent_impossible`.

## Literature and novelty

**Until T-C08 is complete, 001C describes the statements as "our observations" and says nothing about priority.** Afterwards the strongest permitted wording is "not found in the sources listed", followed by the list.

The review records queries, dates, sources read and passages found. It starts with works the manuscripts cite:

- A. Yavari and A. Goriely, *Universal deformations in anisotropic nonlinear elastic solids* (2021), and *The universal program of nonlinear hyperelasticity* (2023)
- S. Motaghian and A. Yavari, on universal deformations and preferred directions (2026)
- J. L. Ericksen and R. S. Rivlin (1954), G. F. Smith and R. S. Rivlin (1958), A. J. M. Spencer (1984, 1986)
- G. P. Parry (1979), on finite lists of laws
- For the spherical equation: work on line fields with closed divergence, and on nets on the sphere

A result found in the literature is credited there and relabeled. That counts as a successful outcome.

## Known before registration

To keep the later record honest: the CHECKED items above ran on 30 December 2026, before this registration. The candidate counterexamples X2.1, X2.2, X3.1 and X3.2, and the sketches of C2.2 and C3.5, were worked out by hand while drafting it. No new computation was run for it.

## Rules

1. Freeze first (T-C01), then compute.
2. A registered statement that fails is reported as failed, beside any repaired version. Statements are never silently reworded.
3. Stop and report at once if a finding contradicts a theorem or table of T or M, or affects a sealed candidate. Such a finding stays private to this project until Dan Hawkley decides.
4. Results found before the meeting with John Evans are shared only by Dan Hawkley's decision.
5. Stop at the sealed report, before T-C11, Lean work or contact with the author.

## Decisions requested

| # | Question | Default if approved as written |
|---|---|---|
| 1 | Carry out all three investigations? | Yes, in the order 1, 3, 2. The first and third have the shortest proofs, so they would be ready first for the meeting |
| 2 | How far to pursue the open items C1.6, C3.6, X2.3 to X2.5, X3.5 and X3.7? | One bounded attempt each, then report what remains |
| 3 | Is a targeted literature review enough? | Yes. It supports the limited wording above. A claim of priority would need a specialist's search |
| 4 | Adopt the orthotropic definition above? | Yes, subject to T-C08 |

**Approval of this document authorizes T-C01 to T-C10 only.**
