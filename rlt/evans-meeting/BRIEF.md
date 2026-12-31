# Technical brief for the meeting with John Evans

**TRANSVERSE and MONOCLINIC: shared foundations and next questions**
30 December 2026 · Dan Hawkley, RLT-FRO · Prepared with Claude

Section numbers with **T** refer to the transverse manuscript (pin `6e3f80b`), with **M** to the monoclinic one (pin `f3ee6f1`).

## In one minute

1. **One theorem carries both papers.** The smooth isotropic classification selects the placement in both. Its connection in Lean is well advanced, and finishing it would serve both.
2. **The two classifications can check each other.** Every universal monoclinic pair should yield universal transverse layouts. By our reading, every row of the monoclinic table passes.
3. **The 44 monoclinic tests reduce to 40** by linear algebra alone.
4. **Concentric spheres separate the three symmetry classes.** One line works, three orthogonal lines work, two coupled oblique lines fail. This may be a useful first example for the orthotropic problem.

Items 2 to 4 are our own observations. Their algebra is confirmed exactly in [checks.py](checks.py), with output in [checks.txt](checks.txt). We looked for them in the two manuscripts and did not find them stated. You may well know them already.

## Where the verification stands

| | TRANSVERSE | MONOCLINIC |
|---|---|---|
| Release | 29 December, before Lean | Stage 056, with Lean |
| RLT replay | All 25 records byte-identical. Developer candidate [`59088bc`](https://github.com/thinkthoughts/Incompressible_Transversely_Isotropic_Classification_PreLean/tree/59088bc3d34c78f6521fb33b01df0d83d924066a/rlt/TRANSVERSE-001A) | All 24 calculation groups, plus a fresh Lean build of Theorem M11.2 |
| Independent acceptance | **Pending** | [Bounded acceptance passed](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/278b8c1c3897ca1a2f4079d41da89719bcb39432/rlt/acceptance/MONOCLINIC-001E-A-VPS-RECORD.md), 30 December |
| Resting on the author's archived run | not applicable | Theorems M13.1, M14.1, M28.1, M32.1 |

These replays show that the released checks reproduce. Human review of both classifications is still ahead.

## 1. The shared isotropic input

| Paper | Where it enters | What is free of it |
|---|---|---|
| T | Theorem T11.7 (through Lemma T11.8), and the choice of placement in T13.1 and T14.3 | The twenty-law theorem T11.4, layouts for a given placement, and everything about the undeformed body |
| M | `SmoothIsotropic`, in the necessity parts of M13.1 and M14.1 | The 44-law theorem, prescribed families, the Euclidean frame theorem M28.1 |

**The seam.** Both papers test *smooth* laws. The Lean theorem in the Ericksen project tests all *C³* laws. The six polynomial laws close the gap, and they are the same six in both places: the first row of Table T2 and `sixTrialEnergy` in Lean.

**Progress.** In [001E-B](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/tree/509c039db3d6fa11e193e812ee2250d6966dc1c0/rlt/monoclinic-001e-b), Lean accepted the equivalence of the smooth and C³ versions inside the Ericksen project. This is a developer result from the operator's terminal record. Still open are the live connection to the Stage 056 declaration, a recorded run that supplies the dimension bound, the negative controls and independent acceptance. Morrey's interior regularity theorem stays an explicit hypothesis.

**Questions**
- **Q1.** Would you like this bridge in your repositories, and in which one should the shared statement live?
- **Q2.** Lemma T11.8 needs only the case where the first invariant is constant. Is there a direct proof that the second is then constant too? Your Lean proof of the smooth fixed-invariant case is free of Morrey's theorem, so this could free Theorem T11.7 of it as well.

## 2. A consistency test between the two tables

**Observation.** Let a placement with lines N₁, N₂ be universal for monoclinic laws. Then the same placement is universal for transversely isotropic laws with any one of these lines:
- N₁ or N₂;
- any line αN₁ + βN₂ in their plane, with α, β fixed or smooth functions of the angle between them;
- the normal to their plane.

**Why.** Take a transverse law w(X, Y, s, j) for the chosen line. Its readings s and j are smooth functions of the eight monoclinic readings, so w is itself a monoclinic law and balances by assumption. For N₁ this is immediate. For the other lines it uses N₁·C²N₂, which can be recovered from the eight readings because the lines are oblique (0 < q² < 1). ∎

**The comparison.** Each row of Table M10 must therefore appear in Table T6 three ways.

| Monoclinic row | A line in the plane | The normal |
|---|---|---|
| Affine, uniform | Uniform | Uniform |
| Affine, P | P | Uniform |
| Affine, R (double stretch) | Mixed, or planar when horizontal | Planar, radial |
| Affine, Q (double stretch) | Planar | Uniform |
| Family 1, P | P | Normal |
| Families 2 and 3, R | R | Normal |
| Family 4: no pair | nothing to check | nothing to check |
| Family 5, Q | Q | Axial, for all K |
| Family 5, R (K = 0) | R | Q at angle zero |
| Rigid, P, Q, R | Solves equation T14.1, by Theorem M28.1 | Straight fibers. Solves it as well |

All rows agree on our reading. The most telling case is Family 5: the normal to the Q planes must survive every K, and Table T6 lists the axial line for exactly that range.

**Q3.** Is this restriction worth stating as a short lemma? In Lean it would make one table a machine check on the other.

## 3. Forty-four laws, or forty

Write Z = y₁, H = y₄ − y₆ and K = y₈. Force balance is linear in the law, so the squares of these forms obey the parallelogram identity:

(H+K)² + (H−K)² = 2H² + 2K², and likewise for the pairs Z, H and Z, K.

The square of Z+H+K is also a combination of the squares of Z, H, K, Z+H, Z+K and H+K. All these squares are in Table M6. Hence the squares of **H−K, Z−H, Z−K and Z+H+K** can be left out, and Theorem M11.2 holds with **40 laws**. The remaining 40 are linearly independent, and all 18 cubes stay. The paper makes no claim of minimality, so nothing there needs correcting.

| | Laws | Linearly independent |
|---|---|---|
| Transverse, T11.7 | 16 | 16 |
| Monoclinic, M11.2 | 44 | 40 |

The lists themselves are far from nested. With N = N₁, only four of the sixteen transverse laws, the linear ones, lie in the span of the 44. The implication from one theorem to the other goes through universality, as in Section 2.

**Q4.** Independence is a weaker property than minimality. Do you expect a real reduction below 16 or 40, and would the answer matter for design?

## 4. Dropping constraints: spheres as a first example

Your monoclinic remarks ask what happens when one or two of the three differential constraints are dropped, leading to the orthotropic and transverse problems. Your transverse remarks name the orthotropic case as the challenge ahead.

Theorem A.2 of M shows that no frame tangent to concentric spheres passes all three tests. On those spheres, take the unit fields along the meridians, the circles of latitude and the radii. With R the distance to the center and ρ the distance to the polar axis:

| Test in the undeformed body | Result | Potential |
|---|---|---|
| Meridians alone | passes | log(ρ/R²) |
| Circles of latitude alone | passes | −log ρ |
| Radii alone | passes | 2 log R |
| Coupling of meridians and circles | **fails at every point** | the curl has size 2/R² |

- Each line alone is a **transverse** layout.
- The three together are an **orthotropic** layout, away from the polar axis.
- The coupling test is what excludes them for **monoclinic** solids.

There is a general reason. For a unit field N tangent to the spheres, let M be the perpendicular tangent field. Then N⊗N + M⊗M + e_r⊗e_r is the identity, and the radial term always passes. So N passes exactly when M does, and **every transverse layout tangent to concentric spheres completes to an orthotropic one**.

**Questions**
- **Q5.** Do your orthotropic results already contain this spherical family? How large is it?
- **Q6.** The same argument applies whenever one of three orthogonal fields is known to pass. Is "one field plus one more test" a useful way to organize the orthotropic classification?
- **Q7.** You hoped that the single-field theory might give a simpler proof of Theorem M28.1. Did it? Our [note on Theorem A.2](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification_PreLean/tree/559059627898563df275395f361c882ab58d20a9/rlt/monoclinic-003b) treats the spherical step by moving frames.

## 5. The announced Lean work on the rigid case

- **Q8.** Which statement is formalized: Proposition T14.1, Theorem T14.2 or something else? Is there a commit we can pin?
- **Q9.** Existence in Theorem T14.2 uses Taylor's theorem for symmetric hyperbolic systems. Is that a hypothesis in Lean, as Morrey's theorem is in the Ericksen project?
- **Q10.** Which printed argument would you most like a human expert to read first? Our candidates are the analytic estimates behind Theorem T48.2 (Appendix K of T), and the boundary analysis in Appendices H to K of M.

## 6. Small points on the release tools

- **Transverse.** `make manifest` accepts files it does not list. An unlisted `sympy.py` that only echoes the stored results then passes `make replay`. The release itself is clean. Checking for unlisted files closes the gap. Separately, single programs run under `python -O` skip their assertions. A stricter replay is [registered](../../RLT-TRANSVERSE-001B.md) on our side.
- **Monoclinic.** Its `manifest.py` also checks listed files only, by reading. The [001E-A report](https://github.com/thinkthoughts/Incompressible_Monoclinic_Classification/blob/28e7fd4f524c5db15ff266bed321ad9a6712523d/rlt/monoclinic-001e-a/REPORT.md) lists three small corrections to counts and messages.

**Q11.** Would you prefer these as a conversation, an issue or a small pull request? We have sent nothing upstream.

## Suggested order for an hour

| Minutes | Topic |
|---|---|
| 10 | What we reproduced, and what that does and does not show |
| 15 | The shared isotropic input, Q1 and Q2 |
| 15 | Spheres and the orthotropic problem, Q5 to Q7 |
| 10 | Table comparison and the forty laws, Q3 and Q4 |
| 10 | Lean plans, reading priorities and next steps, Q8 to Q11 |

## Limits of this brief

- The table comparison in Section 2 was made by reading, row by row. The restriction argument and the sphere example are short and deserve a check by hand.
- No literature search was made for Sections 2 to 4, and no priority is claimed.
- This is independent work, prepared with AI assistance. It implies no endorsement by the author or by the University of Colorado.

Background: [review of the dependency map](SCOPE-MAP-REVIEW.md) · [001A report](../TRANSVERSE-001A/REPORT.md)
