/-
# Two-intersection sets in a point–line system

Definitions and the elementary counting facts of Paper A, §2.  A *line system* is a
type of points, a type of lines and an incidence relation; nothing else about the
geometry is used in this module.  A set `K` of points is *of type (m, n)* when every
line meets it in exactly `m` or exactly `n` points and both values occur.
-/
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Tactic

namespace TwoInt

open Finset

variable {P L : Type*}

/-- The number of points of `K` on the line `L`. -/
def meetCount [Fintype P] [DecidableEq P] (mem : P → L → Prop) [DecidableRel mem]
    (K : Finset P) (L : L) : ℕ :=
  (univ.filter (fun p => mem p L ∧ p ∈ K)).card

/-- The number of points on the line `L`. -/
def lineCard [Fintype P] [DecidableEq P] (mem : P → L → Prop) [DecidableRel mem]
    (L : L) : ℕ :=
  (univ.filter (fun p => mem p L)).card

/-- `K` is a set of type `(m, n)`: every line meets it in `m` or in `n` points, and both
values occur.  The hypothesis `m < n` is carried so that the two values are the two
*distinct* intersection numbers. -/
def IsOfType [Fintype P] [DecidableEq P] (mem : P → L → Prop) [DecidableRel mem]
    (K : Finset P) (m n : ℕ) : Prop :=
  m < n ∧ (∀ L : L, meetCount mem K L = m ∨ meetCount mem K L = n) ∧
    (∃ L : L, meetCount mem K L = m) ∧ (∃ L : L, meetCount mem K L = n)

theorem filter_meetCount_eq_inter [Fintype P] [DecidableEq P] (mem : P → L → Prop)
    [DecidableRel mem] (K : Finset P) (L : L) :
    (univ.filter (fun p => mem p L ∧ p ∈ K)) = (univ.filter (fun p => mem p L)) ∩ K := by
  ext p
  simp only [mem_filter, mem_inter, mem_univ, true_and]

theorem meetCount_le_lineCard [Fintype P] [DecidableEq P] (mem : P → L → Prop)
    [DecidableRel mem] (K : Finset P) (L : L) :
    meetCount mem K L ≤ lineCard mem L := by
  unfold meetCount lineCard
  apply card_le_card
  intro p hp
  simp only [mem_filter, mem_univ, true_and] at hp ⊢
  exact hp.1

/-- **Complement.**  If every line has `q` points, the complement of a set of type `(m, n)`
is a set of type `(q − n, q − m)`.  This is the sentence of §2 that carries the two sizes
`k` and `q² − k` of a solution. -/
theorem isOfType_compl [Fintype P] [DecidableEq P] (mem : P → L → Prop) [DecidableRel mem]
    {K : Finset P} {m n q : ℕ} (hline : ∀ L : L, lineCard mem L = q)
    (h : IsOfType mem K m n) : IsOfType mem (univ \ K) (q - n) (q - m) := by
  obtain ⟨hmn, hval, hm, hn⟩ := h
  have hcount : ∀ L : L, meetCount mem (univ \ K) L = q - meetCount mem K L := by
    intro L
    have hsub : (univ.filter (fun p => mem p L ∧ p ∈ univ \ K))
        = (univ.filter (fun p => mem p L)) \ K := by
      ext p
      simp only [mem_filter, mem_sdiff, mem_univ, true_and]
    have hK : K ∩ (univ.filter (fun p => mem p L))
        = univ.filter (fun p => mem p L ∧ p ∈ K) := by
      rw [Finset.inter_comm, ← filter_meetCount_eq_inter mem K L]
    unfold meetCount
    rw [hsub, card_sdiff, hK]
    have hl : (univ.filter (fun p => mem p L)).card = q := by
      have h : lineCard mem L = q := hline L
      exact h
    rw [hl]
  have hq : ∀ L : L, meetCount mem K L ≤ q := by
    intro L
    rw [← hline L]
    exact meetCount_le_lineCard mem K L
  refine ⟨?_, ?_, ?_, ?_⟩
  · obtain ⟨L, hL⟩ := hn
    have hle : n ≤ q := by rw [← hL]; exact hq L
    omega
  · intro L
    rcases hval L with h | h
    · exact Or.inr (by rw [hcount L, h])
    · exact Or.inl (by rw [hcount L, h])
  · obtain ⟨L, hL⟩ := hn
    exact ⟨L, by rw [hcount L, hL]⟩
  · obtain ⟨L, hL⟩ := hm
    exact ⟨L, by rw [hcount L, hL]⟩

/-- The intersection number of a singleton: `1` on the lines through it, `0` elsewhere. -/
theorem meetCount_singleton [Fintype P] [DecidableEq P] (mem : P → L → Prop)
    [DecidableRel mem] (p : P) (L : L) :
    meetCount mem ({p} : Finset P) L = if mem p L then 1 else 0 := by
  unfold meetCount
  by_cases hp : mem p L
  · rw [if_pos hp]
    have h : (univ.filter (fun x => mem x L ∧ x ∈ ({p} : Finset P))) = {p} := by
      ext x
      simp only [mem_filter, mem_univ, true_and, mem_singleton]
      constructor
      · exact fun h => h.2
      · intro h
        exact ⟨by rw [h]; exact hp, h⟩
    rw [h, card_singleton]
  · rw [if_neg hp]
    have h : (univ.filter (fun x => mem x L ∧ x ∈ ({p} : Finset P))) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro x _ hx
      simp only [mem_singleton] at hx
      exact hp (hx.2 ▸ hx.1)
    rw [h, card_empty]

/-- A singleton has type `(0, 1)`; this is the paper's remark in §1 that the hypothesis
that both intersection numbers be proper is essential. -/
theorem singleton_zero_one [Fintype P] [DecidableEq P] (mem : P → L → Prop)
    [DecidableRel mem] (p : P) (hon : ∃ L : L, mem p L) (hoff : ∃ L : L, ¬ mem p L) :
    IsOfType mem ({p} : Finset P) 0 1 := by
  have h1 : ∀ L : L, meetCount mem ({p} : Finset P) L = 0 ∨
      meetCount mem ({p} : Finset P) L = 1 := by
    intro L
    rw [meetCount_singleton]
    by_cases hp : mem p L
    · exact Or.inr (by simp [hp])
    · exact Or.inl (by simp [hp])
  refine ⟨by norm_num, h1, ?_, ?_⟩
  · obtain ⟨L, hL⟩ := hoff
    exact ⟨L, by rw [meetCount_singleton]; simp [hL]⟩
  · obtain ⟨L, hL⟩ := hon
    exact ⟨L, by rw [meetCount_singleton]; simp [hL]⟩

end TwoInt
