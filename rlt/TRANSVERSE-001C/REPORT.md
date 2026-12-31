# RLT-TRANSVERSE-001C: mathematical report

**State: T-C01 to T-C10 complete. Human mathematical review (T-C11) is NOT_RUN.**
**Research lead:** Dan Hawkley, RLT-FRO. Prepared with Claude. **Frozen at** `d1b96402dac71c611347db9fb7ddbbcb8574d5bf`, before computation.
**Sources:** John A. Evans, transverse manuscript **T** at `6e3f80b` and monoclinic manuscript **M** at `f3ee6f1`.

Full arguments are in [PROOFS.md](PROOFS.md), sources in [LITERATURE.md](LITERATURE.md), and the Lean assessment in [LEAN.md](LEAN.md).

## Main results

1. **Forty-four laws reduce to 40 by linear algebra, and to 39 by a further argument.** One specific law, y₇, cannot be dropped.
2. **Monoclinic universality restricts to transverse universality** for either line, for the normal, and for any line in the plane whose coefficients depend only on the angle. The converse holds for a constant angle in the undeformed body and fails for a variable one.
3. **Every qualifying line tangent to concentric spheres completes to an orthotropic frame** in the undeformed body. These layouts are a known classical family, and they are the same on every sphere.
4. **Orthotropic universality equals transverse universality of the three lines**, in every placement. This rests on Evans's Table T6.

**No material contradiction with Evans's results was found.** M claims no minimality for its 44 laws, and T already notes redundancy within its own list of twenty.

PROVED below means a complete written argument that no human expert has yet checked. "Conditional" names the results of T or M that it uses.

## Investigation 1. The finite list

| Statement | Result |
|---|---|
| C1.1 to C1.3: 40 laws suffice | PROVED, conditional on Theorem M11.2 |
| C1.4: which four squares can go | 156 of 3876 choices. No five |
| C1.5: effective rank, modulo relations among readings, pressure and every law that always balances | **Exactly 40**, bounded from both sides in exact arithmetic by two independent routes |
| C1.6: y₇ | **Necessary.** An explicit pair in Family 5 balances the other 43 laws and fails y₇ |
| C1.6: y₂ | **Removable.** PROVED, conditional on the printed proof of M11.2 and on Theorem M28.1 |
| C1.6: the other 38 | OPEN. A pair showing necessity must have varying readings |

**The three notions, kept apart**

| Question | Answer |
|---|---|
| Is the list of 40 linearly independent? | Yes |
| Is it effectively independent? | Yes |
| Is it inclusion-minimal? | **No**, conditional as for y₂ |
| Is 40 the minimum cardinality? | **No**, on the same condition. The minimum is at most 39 |
| Is the list of 39 inclusion-minimal? Is 39 the minimum? | OPEN |

The rank 40 and the reduction to 39 are compatible. Rank counts linear consequences, while y₂ follows from the others by a nonlinear argument.

## Investigation 3. Spheres and orthotropic frames

| Statement | Result |
|---|---|
| C3.1 to C3.4: two out of three, completion, meridian frame | PROVED |
| C3.5: size of the family | PROVED, conditional on a standard existence theorem: two functions of one variable. **Classical:** these are the orthogonal equiareal patterns on the sphere, studied by Sadowsky and by Hlaváč and Marvan |
| C3.6: dependence on the radius | PROVED: none |
| C3.7: three transverse lines give an orthotropic frame, every placement | PROVED, conditional on Theorem T13.1 |

C3.7 was registered as open item X3.7. Yavari and Goriely state the same implication with 24 extra coupling conditions. By C3.7 those hold automatically, given Table T6.

| Stronger statement | Result |
|---|---|
| X3.1 A constant turn keeps a good spherical frame good | REFUTED: loxodromes, curl \|sin 2α\|/R² |
| X3.2 Completion works on any family of surfaces | REFUTED: cones, ellipsoids |
| X3.3a A spherical orthogonal frame is a monoclinic pair | Outside the class, since q = 0 |
| X3.3b Some **oblique** pair tangent to spheres is universal | REFUTED, for constant and variable angle, conditional on Theorem A.2 of M |
| X3.4 Completion survives a nonrigid change of radius | REFUTED for every tangent field |
| X3.5 Every qualifying line completes to an orthotropic frame | REFUTED by a dimension count (at most 98 against 107), conditional on Theorem T14.2. No explicit example |
| X3.6 The layout exists on a whole sphere | REFUTED |

## Investigation 2. Restriction

| Statement | Result |
|---|---|
| C2.1: restriction | PROVED. The proof treats unoriented lines through projectors, and equality of the energies for **every** C with det C = 1 |
| C2.2: converse with N₁, N₂ and the normal | PROVED for constant readings with a principal plane. This includes the undeformed body with constant angle |
| C2.3: Table M10 inside Table T6 | All rows agree |
| X2.1, X2.2: free coefficients; lines out of the plane | REFUTED, with explicit curls |
| X2.4: converse for variable angle, undeformed body | REFUTED: N₁ = E_Z, N₂ = cos β E_Z + sin β E_R with sin 2β = kR |
| X2.5: converse in deformed bodies | REFUTED for variable angle. For constant angle partly proved, otherwise OPEN |
| X2.3: converse without the normal | OPEN after a search through fourth order |

## Corrections proposed for the meeting brief

The brief stays as committed. These changes are recommended before it is used.

| Place | Change |
|---|---|
| Section 2, Observation | State the unit-length condition. Say that α, β may depend on the angle **only**. Add the pressure step: energies that agree for all C with det C = 1 differ in stress by a pressure |
| Section 2, Q3 | Add that the converse fails, with the example X2.4 |
| Section 3 | Credit T's own "Minimality" paragraph. Add y₇ (necessary) and y₂ (removable, conditional). Q4 then becomes: "Do you agree that y₂ can go?" |
| Section 4, table and Q5 | Say **undeformed body** in every statement. Replace "How large is it?" by the classical answer, and ask whether he knows the connection with equiareal patterns |
| Section 4, Q6 | Replace by C3.7 and its dependence on Table T6. Credit Yavari and Goriely |

C3.7 bears directly on the orthotropic classification that Evans names as his next problem. Whether and how to share it is Dan Hawkley's decision.

## Method and checks

- 84 exact checks, 12 of them controls that had to fail and did. A search script reports values only. Results are in [`results/`](results), and `run_checks.sh` repeats them in about a minute.
- **Second routes (T-C09).** Rank: polynomial relations against power series. y₇, loxodromes: moving frame against Cartesian coordinates. Spherical identity: symbolic integrability, two known solutions, and the literature's equation.
- **Limits of T-C09.** The adversarial reading was done by the author of the proofs. It is no substitute for T-C11.

## Deviations

| Item | Detail |
|---|---|
| X1.1 | The registered comparison concerned minimum cardinality only. Corrected in Amendment 1, as directed |
| `i3_extra.py` | Written after the freeze, for steps of C3.7 and for the link found in the literature. Not a registered check |
| C2.2 | Proved in a wider form than registered |
| K13 | Stopped at fourth order, where elimination exceeded the bound for one attempt |
| Hand work before the freeze | Nine predictions, listed in Amendment 1. All nine were confirmed |
| Literature | Several older works could not be read. They are listed as unread |

## Where a reviewer should push

1. **PROOFS 1.5.** Do Lemmas M11.3 to M11.6 really work without y₂? Is case (d) complete?
2. **PROOFS 3.5.** Is every line of Table T6 covered in Family 0 with a double stretch, smooth joins included?
3. **PROOFS 3.6, X3.5.** Is the bound on frame jets argued correctly at each order?
4. **PROOFS 3.4.** Is "two values of the line at each point, hence constant in R" airtight?
5. **PROOFS 2.1.** Is the class of M matched exactly, including the open domain of the law?

## Preservation

001A, 001B, both registrations, the meeting brief and all upstream files are unchanged. T-A08, T-B11 and T-C11 remain NOT_RUN. No Lean code was written and no one was contacted.
