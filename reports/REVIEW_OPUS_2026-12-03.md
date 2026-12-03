# Referee report

**Paper:** *Two-intersection sets of odd square order: affine constructions, classifications, and a Lean 4 cyclic reformulation* (Draft v0.1, 2026-12-02)

## 1. Verdict

**Major revision.** I found no error in the mathematics, and every table entry I recomputed is correct. However, the abstract and Theorem 1.1(d) state unconditionally a comparison that §6 itself calls conditional. In addition, several sentences describing the Lean evidence, the pin and the contents of Mathlib are false or unsupported, and a paper whose selling point is an honest separation of proof from computation cannot ship with them.

## 2. Findings

### MAJOR

**1. MAJOR · SUPPORT/CONSISTENCY · Abstract, §1.1 Thm 1.1(d), §1.1 last paragraph, §3.4 vs §6**

- **Quoted:**
  - Abstract: "the published examples at q = 81 have stabiliser of order 6, so none of the 25 is equivalent to a published example."
  - Thm 1.1(d): "The published examples at q = 81 (Rodgers' set and the characteristic-3 family) have stabiliser of order 6 in AΓL(2, 81), so none of the 25 is equivalent to a published example."
  - §6: "the comparison with the published examples is conditional on the catalogue of published q = 81 sets being exactly the two plane sections described in §3.4."
- **Problem:** The theorem and abstract assert unconditionally what §6 says is conditional. The condition is not trivial. §3.4 asserts without argument or citation that Rodgers' set *is* one of the plane-section sets ("In the plane-section form of [FMX, Thm 5.3] these are the sets …"). Only the two plane sections were run through nauty (R16). Rodgers' set as published was never itself tested.
- **Also:** "there are two choices of S" is only true up to equivalence. There are four adjacent pairs of quartic classes, which fall into two orbits under x ↦ x³.
- **Repair (either option):**
  - (i) Restate Thm 1.1(d) and the abstract as "none of the 25 is equivalent to either of the two plane-section sets of [FMX, Thm 5.3]". Add the identification of Rodgers' set as a cited or verified claim, or as the stated condition.
  - (ii) Run Rodgers' set as published through nauty and add the run to §4.1.
  - In either case, write "two choices of S up to equivalence".

**2. MAJOR · CONSISTENCY · §4.2, gate table, row "axioms of each of the 15 theorems"**

- **Quoted:** "the five closed arithmetic facts need only `propext`, `delta_identity` needs `propext` and `Quot.sound`, and the remaining nine use all three".
- **What the evidence shows:** VERIFICATION_EVIDENCE.txt has exactly **four** `propext`-only theorems (`q25_line_counts`, `q25_size`, `normaliser_orbits`, `q25_B`). It has one theorem on `propext`+`Quot.sound` (`delta_identity`). It has **ten** on all three: the 5 in Defs, the 4 in Cyclic, and `card_B`.
- **Internal contradiction:** The next paragraph of §4.2 says "the four closed arithmetic facts". RECONCILIATION A4 carries the same wrong 5/1/9 split.
- **Repair:** Change to "the four closed arithmetic facts … the remaining ten".

**3. MAJOR · CONSISTENCY · Preface, §4.2, §5, References; pin**

- **Quoted:**
  - Preface: "building at the pin recorded in §4.2".
  - §4.2: "built with Lean 4 and Mathlib at the pin used elsewhere in this series".
- **Problem:** §4.2 records no pin. The materials give three different hashes:
  - Mathlib `0df444a360` (§5, References);
  - `pin: bedd20f80371` (evidence file);
  - Lean tree "pin `f20e31ab2142`" (RECONCILIATION).
- **Consequence:** A reader cannot tell which commit the 8710-job build and the axiom output refer to, or whether the audited tree is the built tree.
- **Repair:** In §4.2, state:
  - the repository commit of `lean/`;
  - the Mathlib commit;
  - the `lean-toolchain`.
  
  Then reconcile or explain each of the three hashes.

**4. MAJOR · SUPPORT · §1.3 and §5, statements about Mathlib**

- **Quoted:**
  - §1.3: "Mathlib at the pin has Gauss sums for Dirichlet characters and Legendre symbols but no multiplicative character of GF(q²) and no finite-field character-sum layer."
  - §5: "no definition of … a finite projective or affine plane".
- **Gauss sums:** As far as I know, Mathlib's `NumberTheory.GaussSum` defines `gaussSum χ ψ` for an arbitrary `MulChar R R'` on a finite commutative ring, with `gaussSum_mul_gaussSum_eq_card`. `MulChar` applies to any finite field, including `GaloisField p 4`. Orthogonality and character-sum lemmas (`MulChar.sum_eq_zero_of_ne_one`, AddChar orthogonality, Jacobi sums) are also present.
- **Projective planes:** `Mathlib.Combinatorics.Configuration` defines `Configuration.ProjectivePlane` with `order` and point/line counts.
- **Why it matters:** Both claims are load-bearing. One is the stated reason Lemma 2.5 is not formalised; the other is a prior-art claim.
- **Repair:** Re-grep at the actual pin and rewrite. The honest reason may be "the norm/trace bookkeeping for GF(q²)/GF(q) and the specific sum were not developed", not that the library lacks characters.

**5. MAJOR · SUPPORT · §7**

- **Quoted:** "checked each numbered statement against its informal counterpart by hand. Every proof is checked by the Lean kernel".
- **Problem:** §4.2 states that none of the nine numbered results has a Lean counterpart. Lemma 2.5, Proposition 2.7, Lemma 3.3 and all classifications are not Lean-checked.
- **Repair:** "Every proof in `lean/TwoInt/` is checked by the Lean kernel; the author checked each Lean statement against the prose it formalises."

### MINOR

**6. MINOR · SUPPORT · §1.1, §3.1, hand-checkability and machine-checkability of Tables 2–3**

- **Quoted:**
  - §1.1: "the proof reduces to 48 short sums … they can be checked by hand."
  - §3.1: "The table itself is not [machine-checked]: it needs the arithmetic of GF(625), which §2.4 records as out of scope."
- **Problem:** Only the correlations are hand-checkable. The kernel S₁, S₂ comes from discrete logs in GF(625), which the paper does not supply. Conversely, given S₁, S₂ and I₁, the table is pure ℤ₄₈ arithmetic and is trivially formalisable (`decide`). The out-of-scope remark is in §1.3, not §2.4.
- **Repair:**
  - Say the sums are hand-checkable *given the kernel*.
  - Either list the 25 coset indices of ι+t or label the kernel computational.
  - Fix the cross-reference.
  - Optionally add the ℤ₄₈ check to Lean.

**7. MINOR · CONSISTENCY · §4.2 and preface, line count**

- **Quoted:** "three modules … plus the root module `TwoInt.lean`, 263 lines".
- **Problem:** `wc` gives 263 for `TwoInt/*.lean` only (45+86+132). With the 3-line root the total is 266, as the tree header states.
- **Repair:** "three modules, 263 lines (266 with the root module)".

**8. MINOR · CONSISTENCY · §3.5 opening**

- **Quoted:** "Five places … and in three of them the omission is harmless".
- **Problem:** Only four items follow, and the "three" are not identified.
- **Repair:** Say "Four places" and name the items meant.

**9. MINOR · CONSISTENCY · §2.5**

- **Quoted:** "The second is the difference identity (`TwoInt.delta_identity`)".
- **Problem:** §1.2, §3.5 and §4.2 correctly call it the polynomial factorisation and say the Δ_I − Δ_B identity is *not* formalised. RECONCILIATION A3 claims this was fixed.
- **Repair:** "The second is the polynomial factorisation (`TwoInt.delta_identity`)".

**10. MINOR · CONSISTENCY · §1.1, §3.3 vs §4.1 R9**

- **Quoted:** "take about a minute" / "The whole computation takes about a minute."
- **Problem:** R9 records 183 s and 180 s wall per normalisation.
- **Repair:** Say "about three minutes", or state what "a minute" measured.

**11. MINOR · CONSISTENCY · §2.5 vs R4**

- **Quoted:** "and on the example for q = 49".
- **Problem:** R4 reports "both at q = 49".
- **Repair:** "on both representatives for q = 49".

**12. MINOR · CONSISTENCY · §4.3**

- **Quoted:** "a verified enumeration of the 48 Boolean variables under 50 linear conditions at q = 25".
- **Problem:** §3.2's model has 49 variables. The conditions |ℓ∩K| ∈ {10,15} are not linear (only the mod-5 relaxation is).
- **Repair:** "49 Boolean variables under 50 orbit conditions".

**13. MINOR · SUPPORT · §4.1, completeness of the reproduction record**

- **Quoted:** "Every computation in this paper was re-run …" and "Two runs did not complete".
- **Not in the table:**
  - the q = 81 σ-invariant enumeration (7799 sets, 25 orbits of size 640), on which Thm 1.1(d) rests;
  - the q = 121 σ-infeasibility (111 s), used with Prop 2.7 in §3.3;
  - Remark 3.6 (q = 9);
  - the AG(3,9) search and the partial-difference-set check of §3.6;
  - the Assmus–Key dimension check;
  - the d-projections of §3.4.
- **Uncompleted runs omitted:** the q = 121 6000 s and 1000 s runs, the q = 81 one-hour plain run, and the stopped q = 81 enumeration.
- **Labelling:** R9–R12 lists five timings for four run IDs.
- **Repair:** Add rows, or weaken "every computation" to "the computations listed".

**14. MINOR · SUPPORT · §4.2, third bullet**

- **Quoted:** "Five of them (2.5, 2.7, 3.3, 3.4, 3.5) have no counterpart at all, as §1.3 says".
- **Problem:** §1.3 mentions Lemma 2.5 and the classifications, not Proposition 2.7 or Lemma 3.3.
- **Repair:** Write "as §1.3, §2.6 and §3.2 say", or drop the clause.

**15. MINOR · SUPPORT · §2.6, last paragraph**

- **Quoted:** "Proposition 2.7 is not formalised: it needs the order of AΓL(2, q), Sylow theory inside a specific matrix group, and Hilbert 90 … What is formalised is the arithmetic of the orbit counts it feeds".
- **Problem:** The proof of 2.7 works inside ΓL(1, q²) and uses only Hilbert 90 and gcd arithmetic. The AΓL order and Sylow arguments belong to Lemma 3.3 and §3.2. The orbit counts 96/192 come from the §3.2 normaliser, not from 2.7.
- **Repair:** Move the sentence to §3.2, and give 2.7's actual missing ingredients.

**16. MINOR · PROSE/CONSISTENCY · §6**

- **Quoted:** "The 'eight classes' and 'sixteen classes' of §3.2 are the same four (respectively two) sets counted under AΓL(2, q) and under … AGL(2, q); they are not additional sets."
- **Problem:** §3.2 concerns q = 25 only. The eight classes are four sets plus complements. The sixteen AGL-classes *are* sixteen inequivalent classes under AGL.
- **Repair:** "At q = 25 the eight AΓL-classes (four sets and their complements) split into sixteen AGL-classes; at q = 49 the four split into eight."

**17. MINOR · CONSISTENCY · §1.1**

- **Quoted:** "classify the coset-union sets at the three orders where a complete restricted classification is available."
- **Problem:** Only q = 25 and q = 49 (and q = 9, empty, Remark 3.6) are classified. q = 81 is a lower bound (§6).
- **Repair:** Name the orders.

**18. MINOR · SUPPORT · §1.1, Penttila–Royle**

- **Quoted:** "found two sets of type (3, 6) … (sizes 36 and 45)".
- **Problem:** RECONCILIATION B3 records Durante's account: two sets of size 36 (automorphism groups of orders 2 and 3) plus their complements. The primary source was not re-read. As written, the sentence suggests one set of each size.
- **Repair:** "two inequivalent sets of size 36, and their complements", after checking the 1995 paper.

**19. MINOR · MATHS · §1.1, Tallini Scafati sentence**

- **Quoted:** "a set of type (m, n) in AG(r, q) with both intersection numbers proper requires q to be an odd square".
- **Problem:** The hypothesis "q odd" (present in the abstract) is missing, so the sentence asserts something about even q.
- **Repair:** "with q odd … requires q to be a square".

**20. MINOR · CONSISTENCY · Lean docstrings at the pin vs prose**

- **Problems in the docstrings:**
  - `Cyclic.lean` header: "ρ the action of `g` (of order `M = 2(q − 1)`)". This is exactly the false claim RECONCILIATION A1 removed from §2.3/§3.5, and it is not in B5's list.
  - `Counts.lean` docstrings cite "§2.6" for Proposition 2.6.
  - The `delta_identity` docstring is garbled ("`(s − 1)(s + 1)(2s − 3) = s² − 1`-weighted form").
- **Context:** The paper presents the tree as audited.
- **Repair:** Add one sentence in §4.2 listing known docstring defects at this pin, to be fixed at re-pin.

**21. MINOR · SUPPORT · §3.3, last paragraph**

- **Quoted:** "CP-SAT shows that no C-invariant set of type (55,66) is σ-invariant … every C-invariant example in AG(2,121) would therefore have stabiliser exactly C".
- **Problem:** This is a computational infeasibility result with no certificate or reproduction row, but it is stated as a deduction.
- **Repair:** Label it computational, and add it to §4.1.

**22. MINOR · SUPPORT · §1.2, `normaliser_orbits`**

- **Quoted:** "the normaliser orbit sizes 2496/26 = 96 and 2496/13 = 192".
- **Problem:** The Lean statement uses ℕ floor division, so it does not certify divisibility (2497/26 = 96 also holds).
- **Repair:** State it as `26 * 96 = 2496 ∧ 13 * 192 = 2496`, or note the limitation.

**23. MINOR · CONSISTENCY · Table 6, q = 81 row**