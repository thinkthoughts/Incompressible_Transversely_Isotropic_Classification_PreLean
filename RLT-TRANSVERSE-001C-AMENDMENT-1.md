# RLT-TRANSVERSE-001C, Amendment 1. Freeze (T-C01)

**Date:** 31 December 2026 · **Amends:** [RLT-TRANSVERSE-001C.md](RLT-TRANSVERSE-001C.md) at `8cb8161cd5a467597d8bead34e081faee68fbf64`, which stays unchanged
**Approval:** Dan Hawkley approved T-C01 to T-C10 in the order 1, 3, 2, with bounded attempts at the open questions, a targeted literature review, and provisional use of the orthotropic definition. T-C11, Lean code and author contact stay outside.

Where this amendment and the registration differ, the amendment decides.

**Publication rule.** If a finding materially contradicts a result of T or M, work stops and nothing about it is committed or pushed until Dan Hawkley decides.

## A1. Three different notions of "no redundancy"

Fix a class of pairs. A finite list S of laws is *sufficient* if balance on S implies universality for every pair of the class.

| Notion | Definition |
|---|---|
| **Linearly independent** | No nontrivial linear combination of S is zero as a function of the arguments |
| **Effectively independent** | No nontrivial linear combination of S balances for every pair of the class |
| **Inclusion-minimal** | S is sufficient and every proper sublist of S is insufficient |
| **Minimum cardinality** | S is sufficient and no sufficient list, of any laws, is shorter |

**What follows from what,** for a sufficient list:

- Minimum cardinality ⇒ inclusion-minimal ⇒ effectively independent ⇒ linearly independent.
- Each reverse implication needs its own proof and may be false.
- A shorter *alternative* list shows only that S lacks minimum cardinality. It leaves the inclusion-minimality of S undecided.
- One law w of S is *necessary within S* if some pair balances S without w and fails w. S is inclusion-minimal exactly when each of its laws is necessary within S.

**Correction of X1.1.** The registration used the list of 16 against the list of 20. That comparison concerns minimum cardinality only. For inclusion, the right source is the paragraph "Minimality" after Theorem T11.7, where Evans shows that two laws can be deleted from the independent list of twenty itself. He leaves the minimality of sixteen open. X1.1 and X1.2 are replaced by:

| ID | Statement to settle |
|---|---|
| X1.1a | "Linearly independent implies inclusion-minimal" |
| X1.1b | "Linearly independent implies minimum cardinality" |
| X1.2a | "The list of 40 is inclusion-minimal" |
| X1.2b | "40 is the minimum cardinality" |

## A2. C1.5 as a statement with exact bounds

**Attainable set.** 𝒜 ⊂ ℝ⁸ is the set of all readings of (C, N₁, N₂) with C symmetric positive definite, **det C = 1**, and 0 < q² < 1.

**Trivial laws.** Law W is *pressure-trivial* if its elastic stress is a multiple of the identity for every pair at every point. Lemma to prove: this holds exactly when W restricted to 𝒜 is a function of y₉ alone.

**Effective rank** of a list: the dimension of its span modulo the laws that balance for every pair. To be bounded from both sides, in exact rational arithmetic:

- *Upper bound:* the linear rank, 40.
- *Lower bound, route A:* find all polynomials of degree at most 3 that vanish on 𝒜, then the intersection of the span with polynomials in y₉ modulo those.
- *Lower bound, route B, independent of A:* evaluate curl div of the stress of each of the 44 laws on explicit volume-preserving polynomial placements with rational line fields. The rank of the resulting matrix is a lower bound for the effective rank.

An effective rank of 40 would show that no reduction comes from linear algebra, relations or pressure. **It would leave inclusion-minimality and minimum cardinality open.** The report must say so beside the number.

## A3. C2.1 restated

**Lines and representatives.** The lines are unoriented. On the ball choose smooth unit representatives N₁, N₂. They exist, are unique up to one constant sign each, and q = N₁·N₂ has constant sign. The line L is described by its projector, which needs no orientation:

L⊗L = A₁ N₁⊗N₁ + A₂ N₂⊗N₂ + κ q (N₁⊗N₂ + N₂⊗N₁),

with A₁, A₂, κ smooth functions of q², A₁ ≥ 0, A₂ ≥ 0, A₁A₂ = κ²q², and A₁ + A₂ + 2κq² = 1. For L = αN₁ + βN₂ these are A₁ = α², A₂ = β², κ = αβ/q. The proof must show that every expression used is unchanged when either representative is reversed.

**Equality on the whole constraint.** For a transverse law w, the proof constructs a monoclinic law W and must establish

W(readings of (C, N₁, N₂)) = w(readings of (C, L)) for **every** symmetric positive definite C with det C = 1 for which the right side is defined, and for every q with 0 < q² < 1.

Equality only at the strains C(x) that occur in the chosen placement is insufficient, because the stress is a derivative in C across those strains. M itself gives an example, the law (y₄ − 1)y₆ in the undeformed body, which vanishes at every particle and has nonzero stress. The report must include this example as a control.

**Pressure lemma.** If a smooth function Ψ(C, x) vanishes whenever det C = 1, then 2FΨ_C Fᵀ is a smooth multiple of the identity along any placement with det F = 1.

## A4. X3.3 restated

The registration mixed two kinds of object.

| Object | Definition | Can be a monoclinic pair? |
|---|---|---|
| Orthonormal frame (u, v, n) | Three perpendicular unit fields | The pair (u, v) has q = 0 and is **outside** the class of M |
| Oblique pair (N₁, N₂) | 0 < q² < 1 | Yes. Its Gram frame (u, v, n), with u = N₁, is an auxiliary orthonormal frame |

Theorem A.2 of M is about orthonormal frames. X3.3 becomes:

| ID | Statement |
|---|---|
| X3.3a | The orthogonal lines of a spherical orthotropic frame are not an admissible monoclinic pair, by definition and with no test of balance |
| X3.3b | No oblique pair tangent to the spheres about O, with q constant or variable, is universal in the undeformed body. The proof must pass from the pair to its Gram frame and then apply Theorem A.2 |

## Work done by hand before this freeze

While preparing the amendment on 31 December, the proofs of T and M were read again and the following were worked out on paper. No program was run. They are predictions here, and each needs a written proof and its checks.

| Item | Prediction |
|---|---|
| C1.6 | Law y₇ is necessary within the 44: Family 5 with K ≠ 0, N₁ = E_Θ, N₂ = cos β E_Θ + sin β E_Z fails only y₇ |
| C1.6 | Law y₂ is removable, so 39 laws suffice, conditional on the printed proof of M11.2 and on the frame theorem M28.1 |
| C3.5 | With dp = α, the sums p ± φ satisfy a diagonal first-order system, giving local existence from two functions of one variable |
| C3.6 | 2\|∇p\|² + (Hess p)(N,N) − (Hess p)(M,M) = −1 on the unit sphere. Hence every qualifying field is independent of R |
| X2.4 | REFUTED by N₁ = E_Z, N₂ = cos β E_Z + sin β E_R with sin 2β = cR: all three lines pass and law y₈y₉ fails |
| X2.5 | REFUTED for variable q by the same drawing in Family 5 with K = 0 and equal radial and axial stretch |
| X3.4 | REFUTED directly for every tangent field, without Table T6 |
| X3.5 | REFUTED by counting jets, if the frame equations leave fewer free derivatives than the single-line equation |
| X3.7 | TRUE, conditional on Table T6: three transverse pairs give an orthotropic pair in every placement |

## Frozen checks

Exact arithmetic with SymPy 1.14.0 on the interpreter locked by 001B. Each script ends with controls that must fail.

| Check | Content | Expected |
|---|---|---|
| K1 | Rank of the 44; all sets of four deletable squares; largest deletable set | 40; count to be reported; 4 |
| K2 | Rank of the 165 monomials of degree ≤ 3 on 𝒜 | 165, so no relation of degree ≤ 3 |
| K3 | Span of the 44 meets polynomials in y₉ | only in 0 |
| K4 | Route B rank | 40 |
| K5 | Rank with q constant; rank in the undeformed body with q constant | to be reported; 3 |
| K6 | The y₇ witness, all 44 laws | only y₇ fails |
| K7 | Ingredients of the y₂ removal: curls of the mixed dyads in rows P, Q, R; stress span at a point | as derived in the report |
| K8 | Frame identity; spherical one-form; system for p ± φ; scalar identity; curvature sign, in two coordinate systems | true |
| K9 | X3.1, X3.2, X3.4 curls | nonzero, closed forms |
| K10 | Dimensions of free derivatives, single line against orthonormal frame, by order | slope for the frame smaller |
| K11 | Reconstruction of N₁·C²N₂, of the normal readings, and of L, on all C with det C = 1; invariance under reversal | true |
| K12 | X2.1, X2.2, X2.4, X2.5 examples | as predicted |
| K13 | X2.3 search with N₁ uniform, constant q: compatibility by order | undecided |
| Controls | One law dropped from the 40; known false relation; sphere replaced by an ellipsoid; sign changed in the reconstruction; q used in place of q²; energy equal only along the placement | each must fail |

## Bounds on the open questions

One attempt each, as approved: C1.6 beyond y₂ and y₇, X2.3, and X2.5 for constant q. What remains is reported as OPEN with the furthest point reached.
