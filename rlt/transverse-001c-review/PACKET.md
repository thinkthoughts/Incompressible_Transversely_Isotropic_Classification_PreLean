# Mathematical review packet

**Status of everything below:** written argument, unreviewed by any human expert. T-C11 is NOT_RUN.

**T**: transverse manuscript, pin `6e3f80b`. **M**: monoclinic manuscript, pin `f3ee6f1`. L(S) = curl div S. S(a,b) = a⊗b + b⊗a. A law *balances* if L of its stress is zero on the fixed ball. "Universal" means that every law of the class balances. Everything is local and smooth.

| Result | Kind of argument | Depends on |
|---|---|---|
| [A. 39 laws suffice](#a-thirty-nine-laws) | Direct proof | Printed proofs of M11.3 to M11.6 and M11.2; Theorem M28.1 |
| [B. Three lines make a frame](#b-orthotropic-universality-from-three-lines) | Direct proof, by cases | Proposition T14.1 (undeformed); Theorem T13.1 with Table T5 (deformed) |
| [C. Spherical equiareal patterns](#c-spherical-layouts-and-equiareal-patterns) | Direct proof, link to known work | Proposition T14.1 |
| [D. Lines without completion](#d-lines-without-completion-a-conditional-nonconstructive-count) | **Conditional, nonconstructive dimension count** | Theorem T14.2 |

---

## A. Thirty-nine laws

**Theorem A.** *In Theorem M11.2, delete the law y₂ and the squares of H−K, Z₀−H, Z₀−K and Z₀+H+K from Table M6. For every smooth incompressible placement and every two smooth labelled lines with 0 < q² < 1, universal equilibrium on the ball is equivalent to balance for the remaining 39 laws.*

**The four squares.** Balance is linear in the law. (H−K)² = 2H² + 2K² − (H+K)², likewise for the pairs (Z₀,H) and (Z₀,K), and (Z₀+H+K)² = (Z₀+H)² + (Z₀+K)² + (H+K)² − Z₀² − H² − K². So it remains to recover y₂ from the other 43 laws. No other entry of the list contains y₂.

**(a) What the printed lemmas use.** The centered cubics need, for each form d, the laws d, d²/2 and d³/6. The forms in Lemmas M11.3 to M11.6 are H, K, U, Z_t and L, built from y₁, y₄, y₅, y₆, y₈ and y₉. So these lemmas hold without y₂. By Lemma M11.5 all readings, I₂ and I₇ included, are locally constant on the open set where Bn is oblique to n.

**(b) Near a point where some reading has nonzero gradient.** As in the printed proof, T_j = λ_j I + Σ b_jd T_d for all j, j = 2 included, with d in {H, K, U}, coefficients depending on the layer coordinate s, and f_d = div T_d normal to the layers. Hence L(T₂) = Σ (∇b₂d × f_d + b₂d L(T_d)) = 0.

**(c) On an open set of constant readings where Bn ∥ n.** The same expansion holds with constant coefficients, so L(T₂) = 0.

### Case (d)
**An open set of constant readings where Bn is oblique to n.** Let z ≠ 0 be the part of Bn in the plane P. In the Gram frame all components of B, a₁, a₂ are constant.

*Step 1.* T₄, T₆, T₈ span the symmetric tensors of P. Adding I gives n⊗n. The mixed columns of T₁, T₅, T₇ are proportional to z, (z·a₁)a₁, (z·a₂)a₂. If two of these are independent, T₂ is a constant combination of I, T₁, T₄, …, T₈, and L(T₂) = 0.

*Step 2.* Otherwise a₁ ⊥ a₂, with z along one of them. Write v for the unit vector along z and u for the other. The laws y₄, y₆, y₈ give L = 0 for u⊗u, v⊗v, S(u,v). Then y₁ gives **L(S(v,n)) = 0**.

*Step 3.* By Theorem M28.1 the frame is locally P, Q or R.
- **P.** With f the angle, L(S(v,n)) = ±(f′²u − f″v). So f′ = 0, the frame is constant, and L(T₂) = 0.
- **Q.** n = ±e_z, and L(S(v,n)) = 0 forces v = ±e_θ.
- **R.** n = ±e_r. The force of S(v,n) has components v_θ′ + 2v_θ/r and v_z′ + v_z/r. Closedness with |v| = 1 forces v = ±e_θ, so u = ±e_z.

*Step 4: Q and R are impossible.* B⁻¹ is the pullback of the flat reference metric. In the coframe (dr, r dθ, dz) its entries c are constant, and one of its curvature components is c_θz²(c_rr c_zz − c_rz²)/(4r² det c). So c_θz = 0. But:
- in Q, c_θz = ±(B⁻¹)_vn = ∓B_uu z_v ≠ 0;
- in R, c_θz = ±(B⁻¹)_uv, which is a nonzero multiple of q because a₁·B⁻¹a₂ = N₁·N₂ = q.

**(e)** The sets in (b), (c), (d) have dense union. For the law y₂, and then for every law by the printed argument, L vanishes on a dense set, hence on the ball. ∎

**Law y₇ is necessary.** Family 5: r = AR, θ = MΘ + K log(R/R₊), z = EZ, A²ME = 1, K ≠ 0. N₁ = E_Θ, N₂ = cos β E_Θ + sin β E_Z, sin 2β ≠ 0. All readings are constant. Every stress except T₇ is a constant combination of the dyads of (e_r, e_θ, e_z) other than S(e_r,e_z), and those all have L = 0. T₇ contains S(e_r,e_z), and **L(T₇) = (AK sin 2β/r²) e_θ**.

**Linear rank against minimality.** The 40 laws left after the squares have effective rank 40: no nonzero combination of them balances for every pair. That is compatible with Theorem A, whose argument for y₂ is nonlinear. Whether 39 is minimal is open.

**Please press here.**
- A1. In (a): does any printed step use y₂ silently, for instance through "the seven linear laws"?
- A2. In step 2: are the exceptional cases complete?
- A3. In step 3: is Theorem M28.1 applied within its hypotheses?

---

## B. Orthotropic universality from three lines

**Class.** Three smooth orthogonal unoriented lines. Laws are smooth functions of tr C, tr C⁻¹ and Nᵢ·CNᵢ, Nᵢ·C²Nᵢ. The readings of N₃ are functions of the others when det C = 1, so this is the class used by Yavari and Goriely.

**Theorem B.** *For every smooth incompressible placement, (N₁, N₂, N₃) is universal for all orthotropic laws if and only if each Nᵢ is universal for all transverse laws.*

*Only if:* a transverse law of Nᵢ is an orthotropic law. This direction is unconditional.

*If, undeformed body:* the readings are constant, so every stress is a constant combination of I and the Nᵢ⊗Nᵢ. Each of these has L = 0. This needs no table.

*If, deformed body* (conditional on Theorem T13.1). Each line lies in a row of Table T5. On a dense open set one of two situations holds, and either suffices, because L = 0 is a closed condition.

- **(i) Constant readings.** Every stress is a constant combination of B, B⁻¹ and the line stresses, and all of these balance.
- **(ii) One layer coordinate.** The components of B and of the frame depend only on the distance across parallel planes, or on the radius of coaxial cylinders, and the layer normal is both an eigenvector of B and one of the lines. Every stress then preserves the normal, so its force is normal and a function of the layer coordinate: a gradient.

| Placement | Lines allowed by Table T5 | Orthonormal triples | Situation |
|---|---|---|---|
| F1, F2, F3 | Normal, or tangent with an angle depending on the layer | Normal and two tangents | (ii) |
| F4 | Radius only | none | nothing to prove |
| F5, K ≠ 0 | Q, axial | constant readings | (i) |
| F5, K = 0 | Q, axial, R, meridian | see below | (i) or (ii) |
| F0, three stretches | uniform, P | see below | (i) or (ii) |
| F0, two equal stretches | uniform, P, mixed, planar | see below | (i) or (ii) |

**F5, K = 0.** Readings vary only along an R line N₁ = cos η(R)E_Θ + sin η(R)E_Z. Where η varies, a Q line orthogonal to N₁ is E_R, a meridian line orthogonal to it has no axial part and is E_R, and the axial line is not orthogonal to it. So E_R is in the triple: (ii).

**F0, three stretches.** If the readings vary, some N₁(x₁) is nonuniform and perpendicular to a principal axis e₁. A uniform line orthogonal to all its values is e₁. Suppose N₂(x₂) is nonuniform about another axis e₂. Then N₁·N₂ = sin η₁(x₁) sin η₂(x₂) = 0, with the angles measured from e₂ and e₁, so one angle is constant: a contradiction. So e₁ is in the triple: (ii).

**F0, two equal stretches,** simple axis E_Z. Write Nᵢ = wᵢ + fᵢE_Z with wᵢ horizontal. The readings depend on the fᵢ² only.
1. All fᵢ constant: (i).
2. Some fₖ = 0 and f₁ varying: Nₖ is horizontal and perpendicular to w₁, so it is the common normal of the parallels or circles that w₁ follows: (ii).
3. All fᵢ ≠ 0 and some f varying. This is impossible:
   - Orthogonality gives cos²∠(wᵢ,wⱼ) = gᵢgⱼ, gᵢ = fᵢ²/(1 − fᵢ²).
   - wᵢ ∥ wⱼ would make the third line horizontal, so no two are parallel.
   - Two families of parallels: gᵢ(x)gⱼ(x′) is constant in independent coordinates, so both f are constant.
   - Two families of circles with centers at distance D > 0: (A + B − D²)² = 4AB gᵢ(A)gⱼ(B), with A, B the squared radii. The mixed derivative of log|A + B − D²| is −(A + B − D²)⁻², which is nonzero, while that of the right side is zero.
   - So at most one line follows circles. The other two follow parallels with constant f, and Σfᵢ² = 1 fixes the third. ∎

**Please press here.**
- B1. Is every line of Table T5 covered in Family 0 with two equal stretches, smooth joins included?
- B2. The necessity half of Theorem T13.1 rests on the isotropic classification. For a placement already known to be in Families 0 to 5, only the layout lists are used. Is that separation right?
- B3. Does this agree with your orthotropic work?

---

## C. Spherical layouts and equiareal patterns

**Undeformed body only.** N is a smooth unit field tangent to the spheres about O, M = e_R × N, on a region away from O. By Proposition T14.1, N works exactly when L(N⊗N) = 0.

**Proposition C1.** *N works if and only if M works, and then (N, M, e_R) is an orthotropic frame.* The three dyads add up to I, and div(e_R⊗e_R) = grad(2 log R).

**Proposition C2.** *Let w be the turning rate of N along the unit sphere. Then* div(N⊗N) = −e_R/R + (1/R)[w(N)M + w(M)N]. *So N works exactly when the one-form α with α(N) = w(M), α(M) = w(N) is closed on the sphere and independent of R.*

**Proposition C3 (link to known work).** *On one sphere, α is closed exactly when the net of N-lines and M-lines is an orthogonal equiareal pattern.*
Proof. Choose local coordinates along the net, with metric E dx² + G dy² and N along x. Then w(N) = −(√E)_y/√(EG), w(M) = (√G)_x/√(EG), and
α = (log √G)_x dx − (log √E)_y dy, so dα = −(log √(EG))_xy dx∧dy.
This vanishes exactly when EG = u(x)v(y), that is EG = 1 after rescaling x and y separately. That is the definition: metric z dx² + dy²/z. ∎
Curvature 1 is then **z_yy + (1/z)_xx + 2 = 0**.

**What is known, and by whom.**

| Fact | Source |
|---|---|
| Equiareal patterns as principal stress lines under the Tresca condition | M. Sadowsky (1941, 1943), with precursors back to Boussinesq, as reported by the next entry |
| On the unit sphere: the constant astigmatism equation, and slip lines from the sine-Gordon equation | [A. Hlaváč, M. Marvan, arXiv 1206.0321](https://arxiv.org/abs/1206.0321) |
| The planar case: Hencky's equations | Cited in T, through Hill's book |

We read the Hlaváč and Marvan paper through a search tool, and Sadowsky's papers only through theirs.

**Proposition C4.** *N is independent of R.* With dp = α, equality of mixed derivatives is
2|∇p|² + (Hess p)(N,N) − (Hess p)(M,M) = −1 on the unit sphere.
The left side would be at least 0 where the tracefree Hessian vanishes, so it never vanishes. Given p, the identity then allows at most two lines at each point. Since p can be chosen independent of R, continuity in R makes N constant along each radius. ∎

**Example.** Meridians, with p = log sin Φ and z = 1/(1 − x²), x = cos Φ.

**Limits.** In a nonrigid change of radius every tangent line fails. An oblique pair tangent to the spheres always fails, by Theorem M A.2. A whole sphere carries no continuous tangent line field, so all of this is local.

**Please press here.** C1. Is Proposition C3 the connection you would draw? C2. Is the step "at most two lines, hence constant" complete?

---

## D. Lines without completion: a conditional, nonconstructive count

**This is a dimension argument. It exhibits no counterexample.** It is item X3.5 of the sealed report, where the word "REFUTED" should be read in this sense.

**Statement D** (conditional on Theorem T14.2). *In the undeformed body there exists a line N, universal for transverse laws, such that near some point no orthonormal frame containing N is universal for orthotropic laws.*

*Argument.* Count Taylor polynomials of order 7 at a point.
- **Lines.** By Theorem T14.2 the data are two functions for the direction and one potential, modulo a constant, on a disk. They can be chosen freely and give 3·36 − 1 = **107** parameters.
- **Frames with all three lines passing.** At each order k the new derivatives, given the lower ones, lie in an affine space whose dimension is that of the kernel of the principal part. By rotation invariance it is the same for every frame: 3, 9, 12, 14, 15, 15, 15, 15 for k = 0 to 7. The total is **at most 98**.
- A map between semialgebraic sets cannot raise dimension, and 98 < 107.

| What it gives | What it leaves open |
|---|---|
| Existence of a line without completion, if T14.2 holds | Any explicit example |
| Completion is exceptional in the sense of Taylor polynomials | Which natural layouts complete. **Every explicit layout we tried does** |

Theorem T14.2 itself cites Taylor's existence theorem for symmetric hyperbolic systems. The kernel dimensions are computed exactly (K10 in the sealed evidence).

**Please press here.** D1. Is the bound at each order argued correctly? D2. Do you know an explicit example?
