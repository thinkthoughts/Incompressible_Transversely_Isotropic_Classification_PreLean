# RLT-TRANSVERSE-001C: suitability for Lean (T-C07)

An assessment on paper. No Lean code was written or run. "Available" refers to names listed in M's public map (`paper-lean-map.tsv`, `lean/README.md`, Lean 4.19.0). Their statements were read there in prose, and the exact Lean types must be checked before any work. T has no published Lean code at its pin.

| Statement | Available | New work | Rests on | Size | Value |
|---|---|---|---|---|---|
| C1.1, C1.3: 40 laws suffice | `Mono.Join.fortyfour` | Linearity of balance; four polynomial identities (`ring`) | M11.2, in Lean | **Small** | A sharper list at almost no cost |
| 1.4: y₇ is necessary | Family 5 maps, cylindrical forces | One explicit pair, 44 evaluations that collapse to 6 stresses | Nothing external | **Small to medium** | Shows that a law in the list is needed |
| 1.5: 39 laws suffice | Lemmas M11.3 to M11.6, `frame_theorem` | Restate those lemmas without y₂; flatness of a constant cylindrical metric | M11.2's proof, M28.1, both reported in Lean | **Medium** | Removes the condition on our side by using checked theorems |
| 1.3: effective rank 40 | Finite test M11.1 | Large exact matrix; evaluation points | Nothing external | Medium | Low. Better left as a computation |
| C2.1: restriction | The channel table of stresses | Transverse class and definitions; pressure lemma 0.2 (Hadamard form); one rational identity in C | Nothing external | **Medium** | **High.** Turns Table M10 into a machine check of Table T6 |
| C2.2: partial converse | `Mono.Join.fixed_opening_curls` | Linear algebra | That criterion, in Lean | **Small** in the undeformed case | Good companion to C2.1 |
| X2.4: counterexample | Cylindrical calculus | One explicit field with a square root | Nothing external | Small to medium | Guards against a tempting false converse |
| C3.1 to C3.3: completion | Divergence of dyads | Orthotropic class; sum of three projectors | Nothing external | **Small** | Clean first lemma for an orthotropic project |
| C3.4 | none seen | Spherical frame derivatives | Nothing external | Medium | Useful example |
| X3.3b | `Mono.Early.Sphere.tangent_impossible` | Passage from pair to Gram frame | M A.2, in Lean | **Small** | Excludes spheres for oblique pairs directly |
| C3.6: independence of R | none seen | Turning rate, integrability identity, discreteness argument | Nothing external | Medium to large | Interesting, after the basics |
| C3.5: existence | none seen | Local theory of 2×2 hyperbolic systems | Theorem not found in Mathlib to our knowledge | **Large** | State as an explicit hypothesis, as Evans does elsewhere |
| C3.7: three lines suffice | none seen | The whole table T6 | T13.1, unformalized at the pin | Large now | Medium once T13.1 exists in Lean |
| X3.5: dimension count | none seen | Semialgebraic dimension of jet spaces | T14.2 | Large | Unsuitable at present |

**Suggested order, if approved later:** C1.3, then C3.1 to C3.3, then C2.1 with the pressure lemma, then y₇.
**Main risk:** C2.1 needs both law classes over one definition of placement. Agreeing on that definition with the author comes first.
