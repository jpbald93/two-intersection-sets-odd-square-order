You listed five passages but sent seven, so all seven are answered below.

**1. Abstract.** Not quite. "The published examples have stabiliser of order 6" is stated as fact, but it is true only on the §3.4 identification, so the conditional is attached to the wrong clause. Repair: *"The published examples, as identified in §3.4, have stabiliser of order 6, so none of the 25 is equivalent to a published example."*

**2. Theorem 1.1(d).** The second half is correct and correctly conditional. The first half repeats the abstract's problem: it says the published examples "have stabiliser of order 6 in AΓL(2, 81)" before the identification is invoked. Repair:

- Replace the first two sentences after the order-41 clause with: *"On the identification of §3.4, the published examples at q = 81 (Rodgers' set and the characteristic-3 family) are the two sets in the plane-section form of [FMX 2015, Thm 5.3], each with stabiliser of order 6 in AΓL(2, 81)."*
- Then end with: *"Since 41 ∤ 6, none of the 25 is equivalent to either set."*

**3. §1.3.** This is now essentially correct. Two small points:

- The definition of `gaussSum` is over a finite commutative ring, but `gaussSum_mul_gaussSum_eq_card` assumes a finite field.
- That identity gives g(χ,ψ)·g(χ⁻¹,ψ⁻¹) = q, not |G| = √q directly. The magnitude also needs g(χ⁻¹,ψ⁻¹) = \overline{g(χ,ψ)} for ℂ-valued characters.

Repair: *"…on a finite commutative ring, and for a finite field the identity `gaussSum_mul_gaussSum_eq_card`, which together with g(χ⁻¹,ψ⁻¹) = \overline{g(χ,ψ)} for complex-valued characters gives |G| = √q…"*

**4. §2.6.** The reasons are now correct, and moving AΓL and Sylow to Lemma 3.3 and §3.2 fixes the earlier error. The parenthetical admits that `normaliser_orbits` uses integer division and so certifies nothing about divisibility. That is honest, but it makes the "formalised" claim nearly empty. Repair: restate the lemma multiplicatively (|G| = k · m, checked by `decide`/`norm_num`) so divisibility is certified, then drop the parenthetical.

**5. §7.** The added sentence correctly restricts the kernel claim. However, the fixed sentence "checked each numbered statement against its informal counterpart" still implies the numbered results have formal counterparts, which contradicts §4.2. Since only the later sentences may change, replace the last sentence with:

*"In this paper 'every proof' means the Lean proofs in `lean/TwoInt/`. The statements checked against their informal counterparts are those of §4.2. The nine numbered results have no formal counterpart; their proofs are the prose proofs of §§2–3 (§1.3, §4.2)."*

**6. §3.1.** The arithmetic is correct (390, 260, 300, 650) and the scope is honest. The last clause understates what can be verified: given the kernel, the whole table is hand-checkable arithmetic in ℤ₄₈, not just the sums. Repair: *"…so, given the kernel, a reader can check the whole table by hand; the machine checks only the four sums."*

**7. Table 6 and text.** This is consistent and defensible:

- **Ratios:** 322/80 ≈ 4, 376/16 ≈ 23, and 7799/53 ≈ 147, so "at least 140" holds.
- **Exponents:** +24, +103, +200, −428 and −2082 all check.
- **Code dimension:** the formula used is the correct one.
- **Lower bound at q = 81:** this is valid because σ-invariant sets are C-invariant.

One small inconsistency: the caption says the q = 81 figure is compared "only for scale", while the text draws a factor-of-≥140 lower bound from it. Repair: change the caption to *"…so the figure is a lower bound, and the ratio to $N_{\mathrm{heur}}$ is a lower bound only."*