/-
# Arithmetic of the paper's counts

The finite facts that Paper A states as numbers, checked as polynomial identities over `ℤ`
and as closed arithmetic.  Nothing here is a geometric statement: the geometric inputs are
the counts `29`, `19`, `13` and the sizes `26`, `13` of the cells, which are computed in the
deposited programs.
-/
import Mathlib.Tactic

namespace TwoInt

/-- §2.6, first sentence of the proof of Proposition 2.6: from `|I| = q − 2` and
`q|I| = M m + s|B|` with `M = 2(q − 1)` and `2m + s = q = s²`, the number of `n`-line
orbits is `|B| = q − s − 1`. -/
theorem card_B (q s m B I : ℤ) (hs : 1 ≤ s) (hq : q = s * s)
    (hmn : 2 * m + s = q) (hI : I = q - 2)
    (hsum : q * I = 2 * (q - 1) * m + s * B) : B = q - s - 1 := by
  have key : s * B = s * (q - s - 1) := by nlinarith
  have hs0 : s ≠ 0 := by linarith
  exact mul_left_cancel₀ hs0 key

/-- §2.6, the last display of the proof of Proposition 2.6: the difference of the two
difference counts simplifies to `(s − 1)(s + 1)(2s − 3) = s² − 1`-weighted form. -/
theorem delta_identity (s : ℤ) :
    (s * s - 2) ^ 2 - (s * s - s - 1) ^ 2 = (s - 1) * (s + 1) * (2 * s - 3) := by
  ring

/-- Theorem 3.1 at `q = 25`: `29` line orbits with `F = 10` and `19` with `F = 15`, each of
`13` lines, together with the `13 + 13` lines through the origin, give `390` and `260`
lines; every line is counted once. -/
theorem q25_line_counts :
    29 * 13 + 13 = 390 ∧ 19 * 13 + 13 = 260 ∧ 390 + 260 = 650 := by
  norm_num

/-- Theorem 3.1: the size of `K₁` is `1 + 10·26 + 3·13 = 300`. -/
theorem q25_size : 1 + 10 * 26 + 3 * 13 = 300 := by norm_num

/-- §3.2: the normaliser orbit sizes `2496/26 = 96` and `2496/13 = 192`. -/
theorem normaliser_orbits : 2496 / 26 = 96 ∧ 2496 / 13 = 192 := by norm_num

/-- §2.6: `|B| = q − s − 1` at `q = 25`, `s = 5`, so `19` orbits of `n`-lines. -/
theorem q25_B : (25 : ℤ) - 5 - 1 = 19 := by norm_num

end TwoInt
