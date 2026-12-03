/-
# The cyclic reformulation: the correlation count

Paper A, Lemma 2.4(a) (`lem:cyclic`).  When a cyclic group of order `M` acts on the plane
and the `M` cells `D i` are the translates of a single cell `D 0`, the number of points of
a translate `ρ t · L` that lie in a union of cells is the correlation of the incidence
sequence of `L` with the indicator of the chosen index set:

  |ρ t · L ∩ ⋃_{i ∈ I} D i| = Σ_{i ∈ I} |L ∩ D (i − t)|.

The paper applies this with `ρ` the action of `g` (of order `M = 2(q − 1)`), `D i` the
half-ellipses `D i = g^i C`, and `L = L₀` a line not through the origin; `c j = |L₀ ∩ D j|`
is the paper's kernel.  Nothing in the proof uses more than the cyclic action and the
disjointness of the cells.
-/
import Mathlib

set_option linter.unusedSectionVars false

namespace TwoInt

open Finset

variable {M : ℕ} {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- The image of a finite set of points under the `t`-th power of the cyclic action. -/
def shift (ρ : ZMod M → Equiv.Perm Ω) (t : ZMod M) (s : Finset Ω) : Finset Ω :=
  s.image (ρ t)

/-- The image of an intersection is the intersection of the images, for a bijection. -/
theorem image_inter_perm (e : Equiv.Perm Ω) (s u : Finset Ω) :
    s.image e ∩ u.image e = (s ∩ u).image e := by
  rw [Finset.image_inter _ _ e.injective]

/-- **Fibre identity.**  The points of `ρ t · L` in the cell `D i` are the points of `L` in
the cell `D (i − t)`, transported by `ρ t`. -/
theorem fibre_eq (ρ : ZMod M → Equiv.Perm Ω) (hρ : ∀ a b, ρ (a + b) = ρ a * ρ b)
    (L : Finset Ω) (D : ZMod M → Finset Ω)
    (hD : ∀ i, D i = (D 0).image (ρ i)) (t i : ZMod M) :
    L.image (ρ t) ∩ D i = (L ∩ D (i - t)).image (ρ t) := by
  have hadd : t + (i - t) = i := by ring
  have hmul : ρ i = ρ t * ρ (i - t) := by
    rw [← hρ t (i - t), hadd]
  have himg : D i = (D (i - t)).image (ρ t) := by
    rw [hD i, hD (i - t), hmul, Finset.image_image, Equiv.Perm.coe_mul]
  rw [himg, image_inter_perm]

/-- **The correlation count** (Lemma 2.4(a)).  For pairwise disjoint cells `D i` that are
translates of `D 0`, the number of points of the translate `ρ t · L` lying in the union of
the cells indexed by `I` is `Σ_{i ∈ I} |L ∩ D (i − t)|`. -/
theorem corr_count (ρ : ZMod M → Equiv.Perm Ω) (hρ : ∀ a b, ρ (a + b) = ρ a * ρ b)
    (L : Finset Ω) (D : ZMod M → Finset Ω)
    (hD : ∀ i, D i = (D 0).image (ρ i))
    (hdisj : ∀ i j : ZMod M, i ≠ j → Disjoint (D i) (D j))
    (I : Finset (ZMod M)) (t : ZMod M) :
    (L.image (ρ t) ∩ I.biUnion D).card = ∑ i ∈ I, (L ∩ D (i - t)).card := by
  have hsplit : L.image (ρ t) ∩ I.biUnion D = I.biUnion (fun i => L.image (ρ t) ∩ D i) := by
    ext x
    simp only [mem_inter, mem_biUnion]
    constructor
    · rintro ⟨hx, i, hi, hxi⟩
      exact ⟨i, hi, hx, hxi⟩
    · rintro ⟨i, hi, hx, hxi⟩
      exact ⟨hx, i, hi, hxi⟩
  have hpd : (↑I : Set (ZMod M)).PairwiseDisjoint (fun i => L.image (ρ t) ∩ D i) := by
    intro i _ j _ hne
    exact (hdisj i j hne).mono inf_le_right inf_le_right
  rw [hsplit, Finset.card_biUnion hpd]
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [fibre_eq ρ hρ L D hD t i, Finset.card_image_of_injective _ (ρ t).injective]

/-- The same count in the paper's notation: with `c j = |L ∩ D j|` the number of points of
`ρ t · L` in the union is `Σ_{i ∈ I} c (i − t)`. -/
theorem corr_count_kernel (ρ : ZMod M → Equiv.Perm Ω)
    (hρ : ∀ a b, ρ (a + b) = ρ a * ρ b) (L : Finset Ω)
    (D : ZMod M → Finset Ω) (hD : ∀ i, D i = (D 0).image (ρ i))
    (hdisj : ∀ i j : ZMod M, i ≠ j → Disjoint (D i) (D j))
    (I : Finset (ZMod M)) (t : ZMod M) :
    (L.image (ρ t) ∩ I.biUnion D).card = ∑ i ∈ I, (L ∩ D (0 - (t - i))).card := by
  rw [corr_count ρ hρ L D hD hdisj I t]
  refine Finset.sum_congr rfl ?_
  intro i _
  rw [show i - t = 0 - (t - i) by ring]

end TwoInt
