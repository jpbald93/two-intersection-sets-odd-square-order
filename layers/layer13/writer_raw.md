```lean
/-
  Blind formalisation of:
  "Two-intersection sets of odd square order: affine constructions,
   classifications, and a cyclic reformulation".

  I read ONLY the text of the paper supplied with the task; no other source,
  repository, memory or earlier work was consulted.

  The file has not been compiled; it was written without access to a Lean toolchain.

  MODELLING (explanatory).
  * AG(2,q) is modelled, as in §2.2 of the paper, by a field `E` (playing GF(q^2))
    that is an algebra over a field `F` (playing GF(q)).  The concrete finite fields
    are replaced by abstract fields carrying exactly the properties used:
    `Nat.card F = q`, `Nat.card E = q^2`, and (where the paper fixes a generator)
    an element `g` that is a root of the stated polynomial and is primitive.
  * Lines are the sets `a + F d`, `d ≠ 0`.
  * AΓL(2,q) is modelled as the set of permutations `z ↦ A z + b` of `E` with
    `A` an additive bijection that is semilinear over `F` w.r.t. a field
    automorphism of `F`.
  * The subgroup `C` of order `r` of `E^*` is `{c | c^r = 1}`; `D_i = g^i C`.
  * Index sets `I ⊆ Z_M` are `Set (ZMod M)`; `g^i` for `i : ZMod M` uses `ZMod.val i`.
-/
import Mathlib

set_option linter.unusedVariables false

noncomputable section

section Plane

/-- The line `a + F d` of the plane `E` over `F`. -/
def BlindLine (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E] (a d : E) : Set E :=
  {z | ∃ t : F, z = a + t • d}

/-- `L` is a line of AG(2,q) (modelled on `E` over `F`). -/
def BlindIsLine (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E] (L : Set E) : Prop :=
  ∃ a d : E, d ≠ 0 ∧ L = BlindLine F a d

/-- `K` is a set of type `(m, n)`: every line meets `K` in `m` or `n` points,
`m < n`, and both values occur. -/
def BlindIsOfType (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (K : Set E) (m n : ℕ) : Prop :=
  m < n ∧
  (∀ L : Set E, BlindIsLine F L → (L ∩ K).ncard = m ∨ (L ∩ K).ncard = n) ∧
  (∃ L : Set E, BlindIsLine F L ∧ (L ∩ K).ncard = m) ∧
  (∃ L : Set E, BlindIsLine F L ∧ (L ∩ K).ncard = n)

/-- Membership in AΓL(2,q): `f z = A z + b` with `A` an `F`-semilinear additive bijection. -/
def BlindIsAGammaL (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (f : Equiv.Perm E) : Prop :=
  ∃ (τ : F ≃+* F) (A : E ≃+ E) (b : E),
    (∀ (t : F) (z : E), A (t • z) = τ t • A z) ∧ ∀ z : E, f z = A z + b

/-- The stabiliser of `K` in AΓL(2,q), as a set of permutations. -/
def BlindStab (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (K : Set E) : Set (Equiv.Perm E) :=
  {f | BlindIsAGammaL F f ∧ Set.image (fun z => f z) K = K}

/-- Equivalence of point sets under AΓL(2,q). -/
def BlindEquiv (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (K K' : Set E) : Prop :=
  ∃ f : Equiv.Perm E, BlindIsAGammaL F f ∧ Set.image (fun z => f z) K = K'

/-- `K` admits a collineation (element of AΓL stabilising `K`) of order `r`. -/
def BlindAdmitsOrder (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (K : Set E) (r : ℕ) : Prop :=
  ∃ f : Equiv.Perm E, f ∈ BlindStab F K ∧ orderOf f = r

/-- `reps` is a complete irredundant list of representatives, up to AΓL(2,q),
of the sets satisfying `P`. -/
def BlindIsClassification (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (P : Set E → Prop) (reps : List (Set E)) : Prop :=
  (∀ R ∈ reps, P R) ∧
  reps.Pairwise (fun A B => ¬ BlindEquiv F A B) ∧
  ∀ K : Set E, P K → ∃ R ∈ reps, BlindEquiv F K R

end Plane

section Cosets

/-- The coset `D_i = g^i C`, where `C = {c | c^r = 1}`. -/
def BlindD {E : Type*} [Field E] (g : E) (r i : ℕ) : Set E :=
  {z | ∃ c : E, c ^ r = 1 ∧ z = g ^ i * c}

/-- `K = {0} ∪ ⋃_{i ∈ I} D_i`. -/
def BlindK {E : Type*} [Field E] (g : E) (r : ℕ) {M : ℕ} (I : Set (ZMod M)) : Set E :=
  ({0} : Set E) ∪ ⋃ i ∈ I, BlindD g r (ZMod.val i)

/-- `K` is invariant under multiplication by `C = {c | c^r = 1}` (a union of `C`-orbits). -/
def BlindIsCInvariant {E : Type*} [Field E] (r : ℕ) (K : Set E) : Prop :=
  ∀ c : E, c ^ r = 1 → Set.image (fun z => c * z) K = K

/-- The group `C` acting by multiplication, as a set of permutations of `E`. -/
def BlindMulC {E : Type*} [Field E] (r : ℕ) : Set (Equiv.Perm E) :=
  {f | ∃ c : E, c ^ r = 1 ∧ ∀ z : E, f z = c * z}

/-- The permutations of `E` equal to `z ↦ z^n` (at most one). -/
def BlindFrob {E : Type*} [Field E] (n : ℕ) : Set (Equiv.Perm E) :=
  {f | ∀ z : E, f z = z ^ n}

/-- The family of `C`-invariant sets of type `(m,n)`. -/
def BlindCFamily (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (r m n : ℕ) : Set (Set E) :=
  {K | BlindIsOfType F K m n ∧ BlindIsCInvariant r K}

/-- Elements of `I` of the parity of `e`. -/
def BlindParityPart {M : ℕ} (I : Set (ZMod M)) (e : ℕ) : Set (ZMod M) :=
  {i | i ∈ I ∧ ZMod.val i % 2 = e % 2}

end Cosets

section Cyclic

/-- The kernel `c_j = |L_0 ∩ D_j|`, `L_0 = ι + GF(q)`. -/
def BlindKernel (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (g ι : E) (r M : ℕ) (j : ZMod M) : ℕ :=
  (BlindLine F ι (1 : E) ∩ BlindD g r (ZMod.val j)).ncard

/-- `F(t) = ∑_{i ∈ I} c_{i-t}`. -/
def BlindF (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (g ι : E) (r : ℕ) {M : ℕ} (I : Set (ZMod M)) (t : ZMod M) : ℕ :=
  ∑ᶠ i ∈ I, BlindKernel F g ι r M (i - t)

/-- `ζ^a` with `ζ = e^{2πi/M}`, for `a ∈ Z_M`. -/
def BlindZeta (M : ℕ) (a : ZMod M) : ℂ :=
  Complex.exp (2 * (Real.pi : ℂ) * Complex.I * ((ZMod.val a : ℕ) : ℂ) / (M : ℂ))

/-- `ĉ(k) = ∑_j c_j ζ^{jk}`. -/
def BlindKernelHat (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (g ι : E) (r M : ℕ) (k : ZMod M) : ℂ :=
  ∑ᶠ j : ZMod M, ((BlindKernel F g ι r M j : ℕ) : ℂ) * BlindZeta M (j * k)

/-- `X̂(k) = ∑_{x ∈ X} ζ^{kx}`. -/
def BlindSetHat {M : ℕ} (X : Set (ZMod M)) (k : ZMod M) : ℂ :=
  ∑ᶠ x ∈ X, BlindZeta M (k * x)

/-- `Δ_X(u) = |X ∩ (X + u)|`. -/
def BlindDelta {M : ℕ} (X : Set (ZMod M)) (u : ZMod M) : ℕ :=
  (X ∩ {x | x - u ∈ X}).ncard

/-- `B = {t : F(t) = n}`. -/
def BlindB (F : Type*) {E : Type*} [Field F] [Field E] [Algebra F E]
    (g ι : E) (r : ℕ) {M : ℕ} (I : Set (ZMod M)) (n : ℕ) : Set (ZMod M) :=
  {t | BlindF F g ι r I t = n}

end Cyclic

section Tables

/-- Table 4, index set of `K₁`. -/
def BlindI1 : Set (ZMod 48) :=
  {0, 5, 7, 8, 10, 11, 13, 14, 15, 19, 21, 24, 29, 30, 31, 32, 34, 35, 37, 39, 43, 45, 46}

/-- Table 4, index set of `K₂`. -/
def BlindI2 : Set (ZMod 48) :=
  {0, 5, 6, 8, 11, 13, 14, 16, 20, 22, 23, 24, 26, 27, 28, 29, 36, 37, 42, 43, 44, 46, 47}

/-- Table 4, index set of `K₃`. -/
def BlindI3 : Set (ZMod 48) :=
  {4, 5, 9, 10, 11, 13, 14, 15, 17, 19, 20, 21, 23, 26, 27, 28, 31, 35, 37, 38, 39, 42, 44}

/-- Table 4, index set of `K₄`. -/
def BlindI4 : Set (ZMod 48) :=
  {0, 7, 8, 9, 10, 11, 13, 14, 15, 19, 24, 25, 29, 30, 31, 32, 34, 35, 39, 41, 43, 45, 46}

/-- Table 5, index set of `K′₁`. -/
def BlindJ1 : Set (ZMod 96) :=
  {0, 2, 4, 6, 7, 8, 10, 11, 13, 15, 16, 17, 20, 21, 23, 27, 29, 31, 33, 35, 36, 37, 38, 39,
   43, 44, 51, 53, 55, 58, 59, 62, 64, 65, 66, 67, 70, 71, 72, 73, 76, 81, 90, 91, 93, 94, 95}

/-- Table 5, index set of `K′₂`. -/
def BlindJ2 : Set (ZMod 96) :=
  {0, 2, 3, 7, 8, 9, 10, 12, 14, 17, 18, 19, 22, 23, 25, 27, 28, 29, 32, 33, 35, 36, 37, 40,
   43, 45, 49, 54, 55, 59, 63, 64, 67, 68, 70, 71, 74, 76, 77, 78, 79, 82, 83, 87, 89, 93, 95}

end Tables

section Published81

/-- `S` is a union of two adjacent quartic classes of `F^*`: `h^i (F^*)^4 ∪ h^{i+1} (F^*)^4`
for a primitive element `h`. -/
def BlindIsAdjacentQuarticUnion {F : Type*} [Field F] (S : Set F) : Prop :=
  ∃ (h : F) (i : ℕ), orderOf h = Nat.card F - 1 ∧
    S = {x | ∃ y : F, y ≠ 0 ∧ (x = h ^ i * y ^ 4 ∨ x = h ^ (i + 1) * y ^ 4)}

/-- The plane section `{v ∈ L : Tr(v) = 1, N(v) ∈ S}` pulled back to `E` along the
affine coordinatisation `z ↦ v₀ + ψ z` of the plane `Tr = 1`. -/
def BlindPlaneSection (F : Type*) {E L : Type*} [Field F] [Field E] [Field L]
    [Algebra F E] [Algebra F L] (ψ : E →ₗ[F] L) (v₀ : L) (S : Set F) : Set E :=
  {z | Algebra.norm F (v₀ + ψ z) ∈ S}

end Published81

section Results

-- Theorem 1.1. (a) AG(2, 25) contains sets of type (10, 15) of both admissible sizes, 300 and 325.
-- Modelling: each part quantifies over abstract fields `F`, `E` (in `Type`) with the stated
-- cardinalities.  In (b) the sets K₁..K₄ of Table 4 are built from `g`, a primitive root of
-- x^4+x^3+2x^2+2 as in §3.1.  "Dihedral of order 26" is stated as: the stabiliser is the carrier
-- of a subgroup isomorphic to `DihedralGroup 13`.
-- In (d) the published examples are the plane sections of §3.4, transported to `E` via an
-- arbitrary affine coordinatisation of the plane `Tr = 1` in GF(81^3).
-- AMBIGUOUS: "there are two choices of S" -- we state the claim for every union of two adjacent
-- quartic classes (w.r.t. any primitive element), rather than for two specific choices.
-- AMBIGUOUS: in (c) the two sets of size 1176 are stated existentially (alternative: the specific
-- sets K′₁, K′₂ of Table 5, which is what Theorem 3.5 / blind_9 states).
theorem blind_1 :
    -- (a)
    (∀ (F E : Type) [Field F] [Field E] [Algebra F E],
      Nat.card F = 25 → Nat.card E = 625 →
      (∃ K : Set E, BlindIsOfType F K 10 15 ∧ K.ncard = 300) ∧
      (∃ K : Set E, BlindIsOfType F K 10 15 ∧ K.ncard = 325)) ∧
    -- (b)
    (∀ (F E : Type) [Field F] [Field E] [Algebra F E],
      Nat.card F = 25 → Nat.card E = 625 →
      ∀ g : E, g ^ 4 + g ^ 3 + 2 * g ^ 2 + 2 = 0 → orderOf g = 624 →
      BlindIsClassification F
        (fun K : Set E => BlindIsOfType F K 10 15 ∧ BlindAdmitsOrder F K 13)
        [BlindK g 13 BlindI1, BlindK g 13 BlindI2, BlindK g 13 BlindI3, BlindK g 13 BlindI4,
         (BlindK g 13 BlindI1)ᶜ, (BlindK g 13 BlindI2)ᶜ, (BlindK g 13 BlindI3)ᶜ,
         (BlindK g 13 BlindI4)ᶜ] ∧
      (∀ R ∈ ([BlindK g 13 BlindI1, BlindK g 13 BlindI2, BlindK g 13 BlindI3,
          BlindK g 13 BlindI4] : List (Set E)), Set.ncard R = 300) ∧
      (∃ H : Subgroup (Equiv.Perm E),
          (H : Set (Equiv.Perm E)) = BlindStab F (BlindK g 13 BlindI1) ∧
          Nonempty (↥H ≃* DihedralGroup 13)) ∧
      Set.ncard (BlindStab F (BlindK g 13 BlindI2)) = 13 ∧
      Set.ncard (BlindStab F (BlindK g 13 BlindI3)) = 13 ∧
      Set.ncard (BlindStab F (BlindK g 13 BlindI4)) = 13) ∧
    -- (c)
    (∀ (F E : Type) [Field F] [Field E] [Algebra F E],
      Nat.card F = 49 → Nat.card E = 2401 →
      ∃ A B : Set E,
        Set.ncard A = 1176 ∧ Set.ncard B = 1176 ∧
        Set.ncard Aᶜ = 1225 ∧ Set.ncard Bᶜ = 1225 ∧
        BlindIsClassification F
          (fun K : Set E => BlindIsOfType F K 21 28 ∧ BlindAdmitsOrder F K 25)
          [A, B, Aᶜ, Bᶜ] ∧
        ∀ R ∈ ([A, B, Aᶜ, Bᶜ] : List (Set E)), Set.ncard (BlindStab F R) = 25) ∧
    -- (d)
    (∀ (F E : Type) [Field F] [Field E] [Algebra F E],
      Nat.card F = 81 → Nat.card E = 6561 →
      ∃ fam : Fin 25 → Set E,
        (∀ i : Fin 25, BlindIsOfType F (fam i) 36 45 ∧ BlindAdmitsOrder F (fam i) 41) ∧
        (∀ i j : Fin 25, i ≠ j → ¬ BlindEquiv F (fam i) (fam j)) ∧
        ∀ (L : Type) [Field L] [Algebra F L], Nat.card L = 81 ^ 3 →
          ∀ S : Set F, BlindIsAdjacentQuarticUnion S →
          ∀ (v₀ : L) (ψ : E →ₗ[F] L), Algebra.trace F L v₀ = 1 → Function.Injective ψ →
            LinearMap.range ψ = LinearMap.ker (Algebra.trace F L) →
            Set.ncard (BlindStab F (BlindPlaneSection F ψ v₀ S)) = 6 ∧
            ∀ i : Fin 25, ¬ BlindEquiv F (fam i) (BlindPlaneSection F ψ v₀ S)) := by sorry

-- Lemma 2.4 (cyclic reformulation). (a) GF(q^2)^* acts regularly on the q^2-1 lines not through 0.
-- Setting of §2.3: q = s^2 an odd square, M = 2(q-1), m = (q-s)/2, n = (q+s)/2, g primitive,
-- ι^q = -ι ≠ 0, L_0 = ι + GF(q), K = {0} ∪ ⋃_{i∈I} D_i.
-- AMBIGUOUS: "the C-orbits of these lines are represented by the lines g^t L_0" is read as:
-- every line not through 0 lies in the C-orbit of g^t L_0 for exactly one t ∈ Z_M.
theorem blind_2 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (q s M : ℕ) (hq : q = s ^ 2) (hodd : Odd q) (hM : M = 2 * (q - 1))
    (hF : Nat.card F = q) (hE : Nat.card E = q ^ 2)
    (g : E) (hg : orderOf g = q ^ 2 - 1)
    (ι : E) (hι : ι ^ q = -ι) (hι0 : ι ≠ 0)
    (I : Set (ZMod M)) :
    -- (a) regular action
    (∀ L L' : Set E, BlindIsLine F L → BlindIsLine F L' → (0 : E) ∉ L → (0 : E) ∉ L' →
        ∃! lam : E, lam ≠ 0 ∧ Set.image (fun z => lam * z) L = L') ∧
    -- (a) orbit representatives
    (∀ L : Set E, BlindIsLine F L → (0 : E) ∉ L →
        ∃! t : ZMod M, ∃ c : E, c ^ ((q + 1) / 2) = 1 ∧
          L = Set.image (fun z => g ^ ZMod.val t * c * z) (BlindLine F ι (1 : E))) ∧
    -- (a) intersection formula
    (∀ t : ZMod M,
        (Set.image (fun z => g ^ ZMod.val t * z) (BlindLine F ι (1 : E)) ∩
          BlindK g ((q + 1) / 2) I).ncard = BlindF F g ι ((q + 1) / 2) I t) ∧
    -- (b)
    (∀ (k : ℕ) (i : ZMod M),
        (BlindLine F (0 : E) (g ^ k) ∩ BlindD g ((q + 1) / 2) (ZMod.val i)).ncard =
          if ZMod.val i % 2 = k % 2 then 1 else 0) ∧
    (∀ k : ℕ,
        (BlindLine F (0 : E) (g ^ k) ∩ BlindK g ((q + 1) / 2) I).ncard =
          1 + Set.ncard (BlindParityPart I k)) ∧
    -- consequence
    (BlindIsOfType F (BlindK g ((q + 1) / 2) I) ((q - s) / 2) ((q + s) / 2) ↔
      ((Set.ncard (BlindParityPart I 0) + 1 = (q - s) / 2 ∨
          Set.ncard (BlindParityPart I 0) + 1 = (q + s) / 2) ∧
        (Set.ncard (BlindParityPart I 1) + 1 = (q - s) / 2 ∨
          Set.ncard (BlindParityPart I 1) + 1 = (q + s) / 2) ∧
        ∀ t : ZMod M, BlindF F g ι ((q + 1) / 2) I t = (q - s) / 2 ∨
          BlindF F g ι ((q + 1) / 2) I t = (q + s) / 2)) := by sorry

-- Lemma 2.5. (a) Every c_j lies in {0,1,2}.
-- Setting of §2.3 as in Lemma 2.4; M/2 = q-1 as an element of Z_M.
theorem blind_3 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (q s M : ℕ) (hq : q = s ^ 2) (hodd : Odd q) (hM : M = 2 * (q - 1))
    (hF : Nat.card F = q) (hE : Nat.card E = q ^ 2)
    (g : E) (hg : orderOf g = q ^ 2 - 1)
    (ι : E) (hι : ι ^ q = -ι) (hι0 : ι ≠ 0) :
    -- (a)
    (∀ j : ZMod M, BlindKernel F g ι ((q + 1) / 2) M j ≤ 2) ∧
    Set.ncard {j : ZMod M | BlindKernel F g ι ((q + 1) / 2) M j = 1} = (q + 1) / 2 ∧
    Set.ncard {j : ZMod M | BlindKernel F g ι ((q + 1) / 2) M j = 2} = (q - 1) / 4 ∧
    -- (b)
    BlindKernelHat F g ι ((q + 1) / 2) M 0 = (q : ℂ) ∧
    ‖BlindKernelHat F g ι ((q + 1) / 2) M (((q - 1 : ℕ) : ZMod M))‖ = 1 ∧
    (∀ k : ZMod M, k ≠ 0 → k ≠ (((q - 1 : ℕ) : ZMod M)) →
      ‖BlindKernelHat F g ι ((q + 1) / 2) M k‖ = (s : ℝ)) := by sorry

-- Proposition 2.6 (Fourier duality). Let K be of type (m,n) with 0 ∈ K, and let
-- B = {t ∈ Z_M : F(t) = n} index the orbits of n-lines not through 0.
-- Setting of §2.3: K = {0} ∪ ⋃_{i∈I} D_i, m = (q-s)/2, n = (q+s)/2.
-- The "Equivalently, ..." clause is stated as a further conjunct.
theorem blind_4 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (q s M : ℕ) (hq : q = s ^ 2) (hodd : Odd q) (hM : M = 2 * (q - 1))
    (hF : Nat.card F = q) (hE : Nat.card E = q ^ 2)
    (g : E) (hg : orderOf g = q ^ 2 - 1)
    (ι : E) (hι : ι ^ q = -ι) (hι0 : ι ≠ 0)
    (I : Set (ZMod M))
    (hK : BlindIsOfType F (BlindK g ((q + 1) / 2) I) ((q - s) / 2) ((q + s) / 2)) :
    Set.ncard (BlindB F g ι ((q + 1) / 2) I ((q + s) / 2)) = q - s - 1 ∧
    (∀ k : ZMod M, k ≠ 0 → k ≠ (((q - 1 : ℕ) : ZMod M)) →
      ‖BlindSetHat I k‖ = ‖BlindSetHat (BlindB F g ι ((q + 1) / 2) I ((q + s) / 2)) k‖) ∧
    (∀ u : ZMod M,
      ((BlindDelta I u : ℕ) : ℤ) -
          ((BlindDelta (BlindB F g ι ((q + 1) / 2) I ((q + s) / 2)) u : ℕ) : ℤ) =
        if ZMod.val u % 2 = 0 then (s : ℤ) - 1 else (s : ℤ) - 2) := by sorry

-- Proposition 2.7. Let q = p^2 and let K be a C-invariant set of type (m,n), with stabiliser S
-- in ΓL(1, q²).
-- ΓL(1,q²) is the group of maps z ↦ a·τ(z), a ≠ 0, τ a field automorphism of GF(q²).
-- AMBIGUOUS: "(m,n)" is read as the proper type ((q-p)/2, (q+p)/2) of §2.3 (alternative: an
-- arbitrary type (m,n)); p is read as an odd prime (alternative: q any odd square with s = p).
-- "S ≠ C" is read as: some element z ↦ a·τ(z) of S is not multiplication by an element of C.
theorem blind_5 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (p q : ℕ) (hp : Nat.Prime p) (hpodd : Odd p) (hq : q = p ^ 2)
    (hF : Nat.card F = q) (hE : Nat.card E = q ^ 2)
    (K : Set E) (hC : BlindIsCInvariant ((q + 1) / 2) K)
    (hK : BlindIsOfType F K ((q - p) / 2) ((q + p) / 2)) :
    (∀ a : E, a ≠ 0 →
      (Set.image (fun z => a * z) K = K ↔ a ^ ((q + 1) / 2) = 1)) ∧
    ((∃ (a : E) (τ : E ≃+* E), a ≠ 0 ∧ Set.image (fun z => a * τ z) K = K ∧
        ¬ (a ^ ((q + 1) / 2) = 1 ∧ ∀ z : E, τ z = z)) →
      ∃ lam : E, lam ≠ 0 ∧
        Set.image (fun z => z ^ q) (Set.image (fun z => lam * z) K) =
          Set.image (fun z => lam * z) K) := by sorry

-- Theorem 3.1. K_1 is a set of type (10,15) in AG(2,25): 390 lines meet it in 10 points and
-- 260 lines in 15 points.
-- g is a root of the primitive polynomial x^4+x^3+2x^2+2 over GF(5) (hence primitive).
-- "Dihedral group of order 26 generated by C and z ↦ z^25": the stabiliser equals the subgroup
-- of Sym(E) generated by these maps, and that subgroup is isomorphic to `DihedralGroup 13`.
theorem blind_6 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (hF : Nat.card F = 25) (hE : Nat.card E = 625)
    (g : E) (hg : g ^ 4 + g ^ 3 + 2 * g ^ 2 + 2 = 0) (hg' : orderOf g = 624) :
    BlindIsOfType F (BlindK g 13 BlindI1) 10 15 ∧
    Set.ncard {L : Set E | BlindIsLine F L ∧ (L ∩ BlindK g 13 BlindI1).ncard = 10} = 390 ∧
    Set.ncard {L : Set E | BlindIsLine F L ∧ (L ∩ BlindK g 13 BlindI1).ncard = 15} = 260 ∧
    BlindIsOfType F (BlindK g 13 BlindI1)ᶜ 10 15 ∧
    Set.ncard (BlindK g 13 BlindI1)ᶜ = 325 ∧
    BlindStab F (BlindK g 13 BlindI1) =
      ((Subgroup.closure ((BlindMulC 13 : Set (Equiv.Perm E)) ∪
          (BlindFrob 25 : Set (Equiv.Perm E))) : Subgroup (Equiv.Perm E)) :
        Set (Equiv.Perm E)) ∧
    Nonempty (↥(Subgroup.closure ((BlindMulC 13 : Set (Equiv.Perm E)) ∪
          (BlindFrob 25 : Set (Equiv.Perm E)))) ≃* DihedralGroup 13) := by sorry

-- Lemma 3.3. Every subgroup of order 13 of AΓL(2,25) is conjugate to C.
theorem blind_7 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (hF : Nat.card F = 25) (hE : Nat.card E = 625)
    (H : Subgroup (Equiv.Perm E)) (hH : ∀ f ∈ H, BlindIsAGammaL F f)
    (hcard : Nat.card H = 13) :
    ∃ φ : Equiv.Perm E, BlindIsAGammaL F φ ∧
      ∀ f : Equiv.Perm E, f ∈ H ↔ φ⁻¹ * f * φ ∈ (BlindMulC 13 : Set (Equiv.Perm E)) := by sorry

-- Proposition 3.4. There are exactly 1344 sets of type (10,15) in AG(2,25) that are unions of
-- C-orbits: 672 of size 300, all containing 0, and their 672 complements.
-- "Union of C-orbits" is stated as invariance under multiplication by C (order 13).
theorem blind_8 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (hF : Nat.card F = 25) (hE : Nat.card E = 625) :
    Set.ncard (BlindCFamily F 13 10 15 : Set (Set E)) = 1344 ∧
    Set.ncard {K : Set E | K ∈ (BlindCFamily F 13 10 15 : Set (Set E)) ∧ K.ncard = 300} = 672 ∧
    (∀ K : Set E, K ∈ (BlindCFamily F 13 10 15 : Set (Set E)) → K.ncard = 300 → (0 : E) ∈ K) ∧
    (∀ K : Set E, K ∈ (BlindCFamily F 13 10 15 : Set (Set E)) → K.ncard ≠ 300 →
      Kᶜ ∈ (BlindCFamily F 13 10 15 : Set (Set E)) ∧ Set.ncard Kᶜ = 300) := by sorry

-- Theorem 3.5. Up to AΓL(2,49) there are exactly four sets of type (21,28) in AG(2,49)
-- admitting a collineation of order 25: the sets K'_1, K'_2 of Table 5, each of size 1176,
-- and their complements.
-- g is a root of the primitive polynomial x^4+x^3+x^2+3 over GF(7) (hence primitive).
theorem blind_9 {F E : Type*} [Field F] [Field E] [Algebra F E]
    (hF : Nat.card F = 49) (hE : Nat.card E = 2401)
    (g : E) (hg : g ^ 4 + g ^ 3 + g ^ 2 + 3 = 0) (hg' : orderOf g = 2400) :
    BlindIsClassification F
      (fun K : Set E => BlindIsOfType F K 21 28 ∧ BlindAdmitsOrder F K 25)
      [BlindK g 25 BlindJ1, BlindK g 25 BlindJ2,
       (BlindK g 25 BlindJ1)ᶜ, (BlindK g 25 BlindJ2)ᶜ] ∧
    Set.ncard (BlindK g 25 BlindJ1) = 1176 ∧
    Set.ncard (BlindK g 25 BlindJ2) = 1176 ∧
    (∀ R ∈ ([BlindK g 25 BlindJ1, BlindK g 25 BlindJ2,
        (BlindK g 25 BlindJ1)ᶜ, (BlindK g 25 BlindJ2)ᶜ] : List (Set E)),
      BlindStab F R = (BlindMulC 25 : Set (Equiv.Perm E))) ∧
    Set.ncard (BlindCFamily F 25 21 28 : Set (Set E)) = 1536 ∧
    Set.ncard {K : Set E | K ∈ (BlindCFamily F 25 21 28 : Set (Set E)) ∧ K.ncard = 1176} = 768 ∧
    (∀ K : Set E, K ∈ (BlindCFamily F 25 21 28 : Set (Set E)) → K.ncard = 1176 → (0 : E) ∈ K) ∧
    (∀ K : Set E, K ∈ (BlindCFamily F 25 21 28 : Set (Set E)) → K.ncard ≠ 1176 →
      Kᶜ ∈ (BlindCFamily F 25 21 28 : Set (Set E)) ∧ Set.ncard Kᶜ = 1176) := by sorry

end Results

end
```