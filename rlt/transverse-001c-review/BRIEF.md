# Meeting brief, revised

**TRANSVERSE and MONOCLINIC: three questions for John Evans**
31 December 2026 · Dan Hawkley, RLT-FRO · Prepared with Claude
Replaces Sections 2 to 4 of the [brief of 30 December](../evans-meeting/BRIEF.md), which stays as committed. Its Sections 1, 5 and 6 still apply.

**T** is the transverse manuscript (pin `6e3f80b`), **M** the monoclinic one (pin `f3ee6f1`).

## In one minute

Working from your two manuscripts, we arrived at three statements we would like you to test. All three have written arguments that no human expert has checked. Each leans on your theorems, and we found no conflict with them.

1. **Law y₂ appears to follow from the others.** With four squares that are linear combinations, that would leave 39 laws in Theorem M11.2. Law y₇ is necessary.
2. **An orthonormal frame appears to be orthotropically universal exactly when each of its three lines is transversely universal.** For deformed bodies this uses your Table T5.
3. **Your transverse layouts on concentric spheres are a classical object:** orthogonal equiareal patterns, known from plasticity.

## 1. Thirty-nine laws

- **Forty by linear algebra.** The squares of H−K, Z₀−H, Z₀−K and Z₀+H+K are combinations of other squares in Table M6. The remaining 40 are linearly independent.
- **Thirty-nine by your own argument.** Lemmas M11.3 to M11.6 use only forms without y₂. Law y₂ matters only on open sets where all readings are constant and Bn is oblique to n. There a short argument with Theorem M28.1 recovers it.
- **Law y₇ stays.** In Family 5 with K ≠ 0, take N₁ = E_Θ and N₂ = cos β E_Θ + sin β E_Z. The other 43 laws balance and y₇ fails.
- M claims no minimality, so nothing there needs correction. T already notes that two of its twenty laws can go.

**Q1.** Is the y₂ argument right? The step to press is [case (d)](PACKET.md#case-d).
**Q2.** Does a second law go? For the other 38, a deciding example must have varying readings.

## 2. Three lines make a frame

**Claim.** For every placement, a frame (N₁, N₂, N₃) works for all orthotropic laws if and only if each line works for all transverse laws.

- In the **undeformed body** this is immediate, because the three dyads add up to the identity.
- In **deformed bodies** we go through Table T5 family by family. The one case needing care is Family 0 with two equal stretches.
- A. Yavari and A. Goriely (2021) state the same implication *with* 24 extra coupling conditions. The claim is that your table makes those automatic.

If it holds, the deformed part of the orthotropic problem reduces to finding orthonormal triples in Table T5. The undeformed part stays hard: three separate equations must hold at once.

**Q3.** Is this already in your orthotropic work, or does something in it say otherwise?
**Q4.** Is Table T5 meant to carry that weight, smooth joins included?

## 3. Spheres: a classical family

All statements here concern the **undeformed body**.

- If N is tangent to concentric spheres and works, so does its perpendicular M = e_R × N, and with e_R they form an orthotropic frame.
- N works exactly when the net of N-lines and M-lines on the sphere is an **orthogonal equiareal pattern**. M. Sadowsky named these patterns in plasticity. A. Hlaváč and M. Marvan connect them on the sphere with the constant astigmatism equation z_yy + (1/z)_xx + 2 = 0 and, through slip lines at 45°, with the sine-Gordon equation.
- Meridians and circles of latitude are the solution z = 1/(1 − x²).
- The layout is the same on every sphere, unlike your planes in layout P, where the direction may turn from one to the next.

**Q5.** Did you have this connection in mind? T cites Hill's slip-line theory for the planar case.

## 4. Two smaller points

- **Restriction.** A universal monoclinic pair gives universal transverse pairs for N₁, N₂, the normal, and any line αN₁ + βN₂ of unit length whose coefficients depend only on the angle. The converse holds in the undeformed body at constant angle and fails when the angle varies. All rows of Table M10 agree with Table T6.
- **How special are frames?** Most working lines in the undeformed body should have no orthotropic completion. We have a **counting argument only**: it uses Theorem T14.2 and produces no example.

**Q6.** Do you know an explicit line that works and has no completion?

## What we ask for

A judgment on Q1 and Q3 would help most. The arguments are in [PACKET.md](PACKET.md).

This is independent work prepared with AI assistance. It makes no claim of novelty and implies no endorsement by you or the University of Colorado.
