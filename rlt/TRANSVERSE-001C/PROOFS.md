# RLT-TRANSVERSE-001C: proofs

Notation follows the [registration](../../RLT-TRANSVERSE-001C.md) and [Amendment 1](../../RLT-TRANSVERSE-001C-AMENDMENT-1.md). **T** and **M** are Evans's transverse and monoclinic manuscripts at their pins. L(S) = curl div S. Everything is local and smooth. S(a,b) = a⊗b + b⊗a. References K1 to K13 are the [checks](results). "Conditional on" names results of T or M that are used and that we have not reviewed ourselves.

## 0. Three tools

**0.1 Linearity.** The stress is linear in the law and L is linear. So the laws that balance on a fixed pair form a real vector space.

**0.2 Pressure lemma.** *Let Ψ(C, x) be smooth near the graph x ↦ (C(x), x), with C(x) = FᵀF and det F = 1, and suppose Ψ = 0 whenever det C = 1. Then 2FΨ_C Fᵀ = λI with λ smooth, so its divergence is a gradient.*
Proof. The gradient of det C is nonzero, so Ψ = (det C − 1) μ(C, x) with μ smooth (Hadamard). On the graph Ψ_C = μ C⁻¹, and F C⁻¹ Fᵀ = I. Take λ = 2μ. ∎ (K11)

**0.3 Scalar multiples.** For smooth φ, div(φS) = φ div S + S∇φ, and div(φI) = ∇φ.

---

## 1. The finite list

### 1.1 C1.1 to C1.4. PROVED (C1.3 conditional on Theorem M11.2)
By 0.1, two lists with the same span impose the same condition. The 44 laws have rank 40 (K1), and the four named squares are combinations of the others:
(H−K)² = 2H² + 2K² − (H+K)², the same with (Z,H) and (Z,K), and
(Z+H+K)² = (Z+H)² + (Z+K)² + (H+K)² − Z² − H² − K².
So 40 laws suffice whenever 44 do. Exactly **156** of the 3876 sets of four squares can be deleted by linear algebra, and no set of five. ∎

### 1.2 Pressure-trivial laws. PROVED
*A law W has stress proportional to I for every pair exactly when W restricted to the attainable set 𝒜 is a function of y₉.*
Fix N₁, N₂ and put w(C) = W(readings). For δC = Fᵀ(D + Dᵀ)F with tr D = 0, the change of w is the contraction of the stress with D. If the stress is a multiple of I, w is constant along the connected set {C > 0, det C = 1}, so w(C) = w(I) = W(3,3,1,1,1,1,q²,q²), a function of q². The converse is 0.2 applied to W − φ(y₉), since y₉ is independent of C. ∎

### 1.3 C1.5: the effective rank is exactly 40. PROVED
*Upper bound:* the linear rank, 40.
*Route A (modulo relations and pressure).* Suppose a combination W of the 44 is pressure-trivial. By 1.2, W = φ(y₉) on 𝒜, and evaluation at C = I shows that φ is a polynomial of degree at most 3. So W − φ(y₉) has degree at most 3 and vanishes on 𝒜. By K2 the 165 monomials of degree at most 3 are independent on 𝒜, so W = φ(y₉) identically. By K3 this forces W = 0.
*Route B (modulo every law that always balances).* On 20 explicit volume-preserving polynomial placements with rational line fields, the matrix of L-values of the 44 stresses at a point has rank 40 (K4). So no nonzero combination of the 40 laws balances for every pair. ∎

**What this leaves open.** Effective independence concerns *linear* consequences only. The next two results show that it fails to imply inclusion-minimality.

### 1.4 Law y₇ is necessary. PROVED
Take Family 5 with K ≠ 0: r = AR, θ = MΘ + K log(R/R₊), z = EZ, A²ME = 1. Let N₁ = E_Θ and N₂ = cos β E_Θ + sin β E_Z with sin 2β ≠ 0. All readings are constant, so a law d^m/m! has stress equal to a constant times T_d. In the frame (e_r, e_θ, e_z), B couples only r and θ. The constant dyads e_r⊗e_r, e_θ⊗e_θ, e_z⊗e_z, S(e_r,e_θ) and S(e_θ,e_z) all have L = 0, while L(S(e_r,e_z)) = e_θ/r². Only T₇ = 2S(a₂, Ba₂) contains the last one. Exactly (K6, in two coordinate systems),

**L(T₇) = (AK sin 2β / r²) e_θ ≠ 0, and the other 43 laws balance.**

So y₇ is necessary within the 44, within the 40, and within the 39 below. ∎

### 1.5 Law y₂ is removable. PROVED, conditional on the printed proof of M11.2 and on Theorem M28.1
*The 39 laws obtained by deleting y₂ and the four squares are sufficient.*

By 1.1 it is enough to delete y₂ alone from the 44. Law y₂ occurs in no other entry of the list.

(a) *What the printed proof uses.* Lemmas M11.3 to M11.6 use only the forms H, K, U, Z_t, L with their linear laws y₁, y₄, y₅, y₆, y₈. So they hold without y₂. In particular all readings, I₂ included, are locally constant on the open nonprincipal set.

(b) *Regular points.* There every T_j, including T₂, equals λ_j I + Σ b_jd T_d over d = H, K, U, with coefficients depending on one layer coordinate and with f_d normal to the layers. Then L(T_j) = Σ (∇b_jd × f_d + b_jd L(T_d)) = 0. So y₂ balances there and the printed argument for an arbitrary law applies.

(c) *Open sets of constant readings where Bn ∥ n.* The same expansion holds with constant coefficients.

(d) *Open sets of constant readings where Bn is oblique to n.* Let z be the part of Bn in the plane P. In the Gram frame every stress is constant. The mixed columns of T₁, T₅, T₇ are proportional to z, (z·a₁)a₁, (z·a₂)a₂. If two of them are independent, then I, T₁, T₄, …, T₈ span all symmetric matrices (K7), T₂ is a constant combination of them, and L(T₂) = 0.
The minors in K7 show that the only other case is a₁ ⊥ a₂ with z along one of them. Call that direction v and the other u. From y₄, y₆, y₈ we get L = 0 for u⊗u, v⊗v and S(u,v), and then from y₁ also L(S(v,n)) = 0. By Theorem M28.1 the frame is locally P, Q or R.
 - *Row P.* L(S(v,n)) = f′²u − f″v up to sign, so f′ = 0. The frame is constant and L(T₂) = 0.
 - *Row Q.* L(S(v,n)) = 0 forces v = ±e_θ, with n = ±e_z.
 - *Row R.* L(S(v,n)) = 0 and |v| = 1 force v = ±e_θ, u = ±e_z, with n = ±e_r.
 
 In rows Q and R, B⁻¹ has constant entries c in the coframe (dr, r dθ, dz). It is the pullback of the flat reference metric, so its curvature vanishes. One curvature component is c_θz²(c_rr c_zz − c_rz²)/(4r² det c) up to sign, and the bracket is positive. Hence c_θz = 0.
 In row Q, c_θz = ±(B⁻¹)_vn = ∓B_uu z_v ≠ 0. In row R, c_θz = ±(B⁻¹)_uv, and (B⁻¹)_uv = a multiple of q ≠ 0, because a₁·B⁻¹a₂ = q. Both are contradictions.

(e) The sets in (b), (c), (d) have dense union, and L(T_W) is continuous. ∎

### 1.6 The other laws. Partial
*On an open set of constant readings, balance of the listed squares implies balance of y₁, y₄, y₅, y₆ and y₈.*
Z₀² gives I₁L(T₁) = 0, and I₁ ≥ 3. Then (Z₀+H)² and H² give (I₁+h)L(T_H) = 0 and hL(T_H) = 0, so L(T_H) = 0. The same with K gives L(T₈) = 0. Z₁² gives (I₁+I₄+I₆)L(T_U) = 0, and L² gives (I₁+I₅)L(T₅) = 0. All these factors are positive. ∎
**Consequence.** Any pair showing that one of the remaining 38 laws is necessary must have nonconstant readings. Whether such pairs exist is OPEN.

### 1.7 Boundary cases
Undeformed body with constant q: the 44 laws impose just the three balances of N₁⊗N₁, N₂⊗N₂, S(N₁,N₂). Undeformed body with variable q: rank 9 as functions of q², and each single law of the 40 is a combination of the others there. At q² = 1/3 constant, the rank modulo constants is 37. At q = 0 or q² = 1 the proof of M11.2 loses the invertibility of T_H, T_K combinations, and the class itself ends.

---

## 2. Restriction

### 2.1 C2.1. PROVED
*Let (χ; N₁, N₂) be a universal monoclinic pair on the ball. Let L be a smooth line with projector*
L⊗L = A₁N₁⊗N₁ + A₂N₂⊗N₂ + κ S(N₁,N₂) q, *where A₁, A₂, κ are smooth functions of q² near its attained values, or let L be the normal line to span(N₁,N₂). Then (χ; L) is a universal transverse pair.*

*Unoriented lines.* On the ball the lines have smooth unit representatives, unique up to a constant sign each. Reversing one changes the sign of q and of S(N₁,N₂). So q S(N₁,N₂), all eight readings, A₁, A₂ and κ are unchanged (K11). If L = αN₁ + βN₂ with α, β smooth functions of q, then A₁ = α², A₂ = β², κ = αβ/q. Since q keeps one sign on the ball, these are smooth functions of q². The coefficient αβ alone would change sign (control in K11).

*Reconstruction.* For every symmetric C with det C = 1 and every 0 < q² < 1, writing y for the readings of (C, N₁, N₂) and d = 1 − y₉:
 - p₁₁ = (y₄² − 2y₄y₈ + y₈²/y₉)/d, p₂₂ = (y₆² − 2y₆y₈ + y₈²/y₉)/d, π = (y₄y₈ + y₆y₈ − y₈² − y₉y₄y₆)/d,
 - ν = y₁ − (y₄ + y₆ − 2y₈)/d = N·CN,
 - ω = ½(y₁² − 2y₂ − (p₁₁ + p₂₂ − 2π)/d − ν²), and N·C²N = ν² + ω,
 - Ψ = π + ½(y₅ − p₁₁ + y₇ − p₂₂ − dω) = q N₁·C²N₂.

These are identities in C (K11), where y₂ = tr C⁻¹ = tr adj C uses det C = 1. The denominators are powers of y₉ and 1 − y₉ only. Hence s = L·CL and j = L·C²L are
s = A₁y₄ + A₂y₆ + 2κy₈, j = A₁y₅ + A₂y₇ + 2κΨ, or s = ν, j = ν² + ω for the normal.

*The law.* Let w be a transverse law on an open set O. Put G(y) = (y₁, y₂, s(y), j(y)) and W = w∘G on the open set G⁻¹(O) ∩ {0 < y₉ < 1}, which contains the attained readings. W is a law of M's class, and

W(readings of (C, N₁, N₂)) = w(readings of (C, L)) **for all C with det C = 1** where the right side is defined.

*The stress.* Let Ψ̃(C, x) be the difference of the two sides with the lines at x. It vanishes for all C with det C = 1, so by 0.2 the two stresses differ by λI. Therefore L of the transverse stress equals L(T_W) = 0. ∎

*Why the whole constraint matters.* In the undeformed body the law (y₄ − 1)y₆ vanishes at every particle, while its stress is N₁⊗N₁ up to a factor and need not balance. Equality along the placement alone proves nothing (control in K11). The coefficients may depend on q because C varies at fixed q. They may depend on nothing else that varies: see X2.1.

### 2.2 C2.2. PROVED, in a slightly wider form
*Suppose all readings of (χ; N₁, N₂) are constant and Bn ∥ n on the ball. If N₁, N₂ and the normal N each give a universal transverse pair, then (N₁, N₂) is a universal monoclinic pair. The undeformed body with constant q is a special case.*
With constant readings the Gram data r₁, l, r₂ and all entries of B in the Gram frame are constant. Bn ∥ n makes the carried normal line parallel to n. The laws s for the three lines give L = 0 for u⊗u, for a₂⊗a₂ = l²u⊗u + r₂²v⊗v + l r₂S(u,v), and for n⊗n. Since u⊗u + v⊗v + n⊗n = I, also L(v⊗v) = 0. If l ≠ 0, then L(S(u,v)) = 0 as well, and every T_W is a constant combination of I and these three. If l = 0, use instead the law j of N₂ if B_uv ≠ 0, which gives S(v, Bv) and hence S(u,v). One of the two always holds: l = 0 and B_uv = 0 would give q = a₁·B⁻¹a₂ = 0. ∎

### 2.3 C2.3. Read again as explicit substitutions
| Row of Table M10 | L in the plane | Normal N | Rows of Table T6 |
|---|---|---|---|
| F0 uniform | constant direction | constant | Uniform |
| F0, P, m principal | angle α-combination of β₁(h), β₂(h): a function of h | m | P; Uniform |
| F0 double, R | cos η(ρ)E_Θ + sin η(ρ)E_Z about the offset axis | radial, horizontal | Mixed (circles in plan) where sin η cos η ≠ 0, otherwise Planar or Uniform; Planar |
| F0 double, Q | constant angle to the radius, horizontal | E_Z | Planar; Uniform |
| F1, P | angle depends on X₁ | E₁ | P; Normal |
| F2, F3, R | angle depends on R | E_R | R; Normal |
| F4 | no pair | none | nothing to check |
| F5, Q | constant angle | E_Z | Q; Axial, every K |
| F5, K = 0, R | angle depends on R | E_R | R; Q with ζ = 0 |
| Rigid P, Q, R | dyads of these frames pass by the frame equations | passes, by the identity | solves T14.1 |

In P and R, q is a function of the layer coordinate, so α(q), β(q) again give an angle depending on it alone. In Q both angles and q are constant. **All rows agree.** This is consistency of the two tables, and confirms neither.

### 2.4 Stronger statements
**X2.1 REFUTED.** Undeformed body, N₁, N₂ uniform and horizontal, L = (cos x, sin x, 0): L(L⊗L) = −2 sin 2x e_z.
**X2.2 REFUTED.** Undeformed body, N₁ = E_Z, N₂ = cos β E_Z + sin β E_Θ, a universal pair (row R). L = (E_Z + E_R)/√2 has L(L⊗L) = E_Θ/(2R²).
**X2.4 REFUTED.** Undeformed body, 0 < kR < 1, N₁ = E_Z, N₂ = cos β E_Z + sin β E_R with sin 2β = kR, so q = cos β varies. The normal is ±E_Θ.
 - E_Z⊗E_Z has zero divergence, and div(E_Θ⊗E_Θ) = −E_R/R.
 - div(N₂⊗N₂) = g(R)E_R + (1/R)(R sin β cos β)′E_Z = g(R)E_R + kE_Z, a gradient.
 - So all three lines give universal transverse pairs. All seven linear monoclinic laws balance too.
 - Law y₈y₉ has stress q³S(N₁,N₂), whose axial force is k cos²β + ½kR(cos²β)′, up to the radial part. It varies with R, so the curl is nonzero. At k = 3/5, R = 1 it is 1971/6400.
 
 21 of the 44 laws fail (K12). The constant angle in C2.2 is therefore essential.
**X2.5 REFUTED for variable q.** Family 5, K = 0, with equal radial and axial stretch A and M = A⁻³ ≠ ±1. Put the same drawing in the current body. Each of the three lines is an eigenvector of the constant B with constant readings, so the computation is the one in X2.4. For **constant q** the converse holds when the readings are constant and Bn ∥ n (2.2). It also holds in nonrigid Families 1 to 4, conditional on Tables T6 and M10: two oblique lines from the allowed list are both tangent to the layers, which is a row of M10, or there are none. The remaining cases are OPEN.
**X2.3 OPEN.** With N₁ uniform and constant angle, formal power series through fourth order leave solutions with N failing neither constructed nor excluded (K13).

### 2.5 Boundary cases
q → 0: Ψ contains y₈²/y₉, and at q = 0 both y₈ and y₉ vanish identically, so the coupling N₁·CN₂ is lost. Reversal of an arrow: treated in 2.1. Repeated stretches and points with CN ∥ N need no separate treatment in 2.1, because the reconstruction is an identity in C.

---

## 3. Spheres and orthotropic frames

Undeformed body unless stated. A line N gives a universal transverse pair exactly when L(N⊗N) = 0 (Proposition T14.1, immediate from constant readings).

### 3.1 C3.1 and C3.2. PROVED
For an orthonormal frame, N₁⊗N₁ + N₂⊗N₂ + N₃⊗N₃ = I, so the three L-values add up to 0. In the undeformed body the readings of an orthotropic law are constant and its stress is c₀I + Σcᵢ Nᵢ⊗Nᵢ with constants cᵢ. Law Nᵢ·CNᵢ isolates each dyad. So the frame is universal exactly when all three lines are. ∎

### 3.2 C3.3 and C3.4. PROVED
div(e_R⊗e_R) = grad(2 log R). By 3.1, if N tangent to the spheres passes, so does M = e_R × N, and the frame is universal. Meridians and circles of latitude have potentials log sin Φ and −log sin Φ on the unit sphere. ∎

### 3.3 C3.5. PROVED, conditional on the standard existence theorem cited in T14.2
Let w be the turning rate of N along the sphere: w(e_Φ) = ψ_Φ, w(e_Θ) = (ψ_Θ + cos Φ)/sin Φ for N = cos ψ e_Φ + sin ψ e_Θ on the unit sphere. Then (K8)

div(N⊗N) = −e_R/R + (1/R)[w(N)M + w(M)N].

So the one-form is −dR/R + α, where α, read on the unit sphere, has components α(N) = w(M), α(M) = w(N). Its exterior derivative is d_S α + dR ∧ ∂_Rα. Hence **N qualifies exactly when α is closed on the sphere and independent of R.**
With dp = α this is p_N = w(M), p_M = w(N). Adding and subtracting, (N+M) acts on p − ψ and (N−M) on p + ψ with prescribed lower-order right sides. This is a diagonal first-order system with characteristic directions at 45° to N. For smooth ψ, p given on a short curve that is transverse to both directions, there is a unique smooth local solution. So the solutions on a sphere depend on **two functions of one variable**, p counting modulo constants. ∎

**Equivalent classical form.** In orthogonal coordinates with metric E dx² + G dy² and N along x, α = (log √G)_x dx − (log √E)_y dy. So dα = 0 exactly when EG = 1 after rescaling x and y separately. This is an *orthogonal equiareal pattern*, known from plasticity, and on the unit sphere z = E satisfies z_yy + (1/z)_xx + 2 = 0. See [LITERATURE.md](LITERATURE.md).

### 3.4 C3.6. PROVED: spherical layouts do not change with the radius
Given p, the equations determine dψ. Equality of mixed derivatives is exactly (K8)

**2|∇p|² + (Hess p)(N,N) − (Hess p)(M,M) = −1** on the unit sphere.

If the tracefree part of Hess p vanished at a point, the left side would be at least 0. So it is nonzero everywhere, and the identity reads cos 2(ψ − ψ₀) = −(1 + 2|∇p|²)/h with h > 0 and ψ₀ determined by p. It has at most two solutions for the *line* N at each point. By 3.3, p can be taken independent of R. For a fixed direction from O, ψ is continuous in R with values in a discrete set, so it is constant. ∎
In the plane the right side is 0, p constant is allowed, and the direction may turn from plane to plane. This is the freedom in layout P.

### 3.5 C3.7 (from X3.7). PROVED, conditional on Theorem T13.1 (Table T6)
*For every placement, an orthonormal frame gives a universal orthotropic pair if and only if each of its three lines gives a universal transverse pair.*

"Only if" needs no condition: a transverse law of Nᵢ is an orthotropic law. "If" is 3.1 for rigid placements. For nonrigid placements:

*Two sufficient situations.* (i) All readings are constant on an open set. Every law's stress is then a constant combination of B, B⁻¹ and the line stresses, and all of these balance. (ii) Near a point the frame and B have components depending on one layer coordinate only, in parallel planes or coaxial cylinders, and the layer normal is an eigenvector of B and one of the three lines. Every law's stress then preserves the layer normal and depends on that coordinate alone, so its force is normal and a function of it, hence a gradient (checks/i3_extra.py). It is enough that (i) or (ii) hold on a dense open set, since L(T_W) = 0 is a closed condition.

*Families 1 to 3.* Each line is the layer normal or tangent to the layers with angle depending on the layer. Three orthogonal lines are the normal and two tangents: (ii).
*Family 4.* Only the radius is allowed: no frame, nothing to prove.
*Family 5, K ≠ 0.* Lines are Q or axial. Readings are constant: (i).
*Family 5, K = 0.* Lines are Q, axial, R or meridian. Readings vary only along an R line N₁ = cos η(R)E_Θ + sin η(R)E_Z. A Q line orthogonal to it where η varies must be E_R. A meridian line orthogonal to it must have zero axial part, so it is E_R. So the frame contains E_R or consists of R lines and E_R: (ii).
*Family 0, three distinct stretches.* Lines are uniform or P. If the readings vary, some line N₁(x₁) is nonuniform and perpendicular to a principal axis e₁. A uniform N₂ orthogonal to all its values is e₁. A nonuniform N₂(x₂) about another axis e₂ satisfies sin η₁(x₁) sin η₂(x₂) = 0 with angles measured from e₂ and e₁, so one of them is constant, a contradiction. So the frame is e₁ and two tangents: (ii).
*Family 0, double stretch,* simple axis E_Z. Write Nᵢ = wᵢ + fᵢE_Z with wᵢ horizontal. The readings depend on fᵢ² only.
 - If every fᵢ is constant: (i). If some fₖ = 0 on an open set and f₁ varies, then Nₖ is horizontal and orthogonal to w₁, so it is the common normal of the parallels or circles of N₁: (ii).
 - Otherwise all fᵢ ≠ 0 and some f varies. No line is vertical. Orthogonality gives cos²∠(wᵢ,wⱼ) = gᵢgⱼ with gᵢ = fᵢ²/(1 − fᵢ²). By Table T6 each wᵢ follows parallels, with fᵢ a function of the distance across them, or circles, with fᵢ a function of the radius.
 - If wᵢ ∥ wⱼ, their plane contains E_Z and the third line is horizontal, excluded here. So two families of parallels have different directions. Then gᵢ(x)gⱼ(x′) is constant in independent coordinates, so both are constant.
 - Two circle families with one center have wᵢ ∥ wⱼ, excluded. With centers at distance D > 0, (A + B − D²)² = 4AB gᵢ(A)gⱼ(B) with A, B the squared radii. Taking logarithms, ∂_A∂_B log|A + B − D²| = −(A + B − D²)⁻² ≠ 0, a contradiction.
 - So at most one line follows circles, two follow nonparallel parallels with constant f, and Σfᵢ² = 1 makes the third constant. This contradicts variation. ∎

### 3.6 Stronger statements
**X3.1 REFUTED.** For loxodromes N = cos α e_Φ + sin α e_Θ, |L(N⊗N)| = |sin 2α|/R². More generally, no constant turn of any qualifying spherical frame qualifies unless it is a multiple of 90°: otherwise S(N,M) would pass too, against Theorem A.2 of M (conditional on it).
**X3.2 REFUTED.** On coaxial cones, E_Θ passes and the perpendicular tangent cos ψ E_R + sin ψ E_Z has L = (sin ψ cos ψ/R²)E_Θ, R being the distance to the axis. The same failure occurs on ellipsoids (control). What singles out spheres in 3.2 is that their own normal passes.
**X3.3a PROVED** by definition: the lines of an orthogonal frame have q = 0 and lie outside M's class.
**X3.3b PROVED, conditional on Theorem A.2.** *No oblique pair tangent to the spheres is universal in the undeformed body, whether q is constant or variable.* Let u = N₁, v, n = ±e_R be its Gram frame and s_q = √(1−q²). Then S(u,v) = [qS(N₁,N₂) − 2q²N₁⊗N₁]/(q s_q), and v⊗v = [N₂⊗N₂ − q²u⊗u − q s_q S(u,v)]/s_q². The sign of q is fixed, so the coefficients are smooth functions of y₉. Hence u⊗u, v⊗v and S(u,v) are, up to factors, stresses of the monoclinic laws φ₁(y₉)y₄ + φ₂(y₉)y₆ + φ₃(y₉)y₈. Universality would make all three pass, which Theorem A.2 excludes. ∎
**X3.4 REFUTED, for every tangent field and without Table T6.** For r³ = ±R³ + C₀, C₀ ≠ 0, the carried line has stress GN⊗N in current coordinates, G = r²/R², G′ ≠ 0. For tangent N, L(GN⊗N) = G L(N⊗N) + (G′/r) e_r × α. Laws s and s²/2 give this for G and for G². Together they force α = 0, so w = 0. But dw is, up to sign, the curvature 1 of the sphere times area. ∎ The literature reaches the same conclusion under a symmetry assumption.
**X3.5 REFUTED, by a count, conditional on Theorem T14.2.** *Some universal transverse line in the undeformed body has no universal orthotropic completion near a point.* By T14.2, lines correspond to data N₀, p₀ on a disk, p₀ modulo constants. So the seventh-order Taylor polynomials of such lines form a set of dimension 3·C(9,2) − 1 = 107. For frames with all three lines passing, the derivatives of order k, given the lower ones, lie in an affine space whose dimension is the kernel of the principal part. By rotation invariance this kernel has the same dimension for every frame: 3, 9, 12, 14, 15, 15, 15, 15 for k = 0, …, 7 (K10). So the frames contribute dimension at most 98 < 107. These sets are semialgebraic and projection cannot raise dimension. ∎ The proof gives no explicit example. It shows that completion is exceptional, and all the explicit layouts we tried do complete.
**X3.6 REFUTED.** A continuous tangent line field on S² would lift to a continuous unit field, S² being simply connected, against the hairy ball theorem.

### 3.7 Boundary cases
*Axis:* the meridian–latitude frame is undefined there, and 1/ρ appears in its force. *Center:* C3.4 frames have no limit at O. *Large radius:* the identity of 3.4 on a sphere of radius R₀ has right side −1/R₀², which tends to the planar 0. *Loxodromes:* the curl vanishes at 0° and 90° and is largest at 45°.
