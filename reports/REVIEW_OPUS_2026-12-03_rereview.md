# Re-review

**Paper:** *Two-intersection sets of odd square order…* (revised Draft v0.1)

My earlier report reached me cut off partway through finding 23. Finding 23 is therefore judged only on what is visible in the revision.

## A. Status of earlier findings

**1. MAJOR: q = 81 comparison stated unconditionally — PARTLY FIXED.**
- The abstract now signposts the condition: "none of the 25 is equivalent to them (§6 records the one identification this rests on)".
- Theorem 1.1(d) is still unconditional: "so none of the 25 is equivalent to a published example".
- Theorem 1.1(d) now also embeds the uncited identification in the statement itself: "in the plane-section form of [FMX, Thm 5.3] they are two sets".
- Rodgers' set as published is still not tested (R16 covers "both published plane sections" only).
- §3.4 still says "there are two choices of S", without "up to equivalence".
- The abstract also still asserts the conclusion outright and only points to §6.
- The claim is still stronger than the evidence. Theorem 1.1(d) needs either "none of the 25 is equivalent to either plane-section set of [FMX, Thm 5.3]" or an explicit "assuming …" clause.

**2. MAJOR: axiom split — FIXED.**
- §4.2 now reads "the four closed arithmetic facts (`q25_line_counts`, `q25_size`, `normaliser_orbits`, `q25_B`) need only `propext`, `delta_identity` needs `propext` and `Quot.sound`, and the remaining ten use all three".
- This matches the evidence file line for line.

**3. MAJOR: pin — FIXED (with caveat).**
- §4.2 now states "Lean 4.33.1 (toolchain `leanprover/lean4:v4.33.1`) and Mathlib `0df444a360`, from the tree pinned at `bedd20f80371`".
- `bedd20f80371` matches the evidence header.
- The toolchain and Mathlib commit are not in the evidence file, so a reader takes them on trust.
- The third hash (`f20e31ab2142`, RECONCILIATION) is not explained. It no longer appears in the paper, so the paper itself is consistent.

**4. MAJOR: claims about Mathlib — PARTLY FIXED.**
- §5 is fixed: "`Configuration.ProjectivePlane` exists, with no affine counterpart".
- §1.3 now concedes "Gauss sums for an arbitrary multiplicative character on a finite commutative ring".
- But §1.3 replaces the old claim with "but not the quartic character of GF(q²) over GF(q), and it evaluates none of the sums Lemma 2.5 needs". This has two problems:
  - Lemma 2.5(b) uses no quartic character. It uses characters ψ of GF(q²) with ψ(g) = ζ^k, of order dividing M, plus Gauss sums of GF(q).
  - Mathlib's `gaussSum_mul_gaussSum_eq_card` gives exactly the magnitude |G| = √q that the proof needs.
- The honest reason is still the one I suggested: the norm/trace bookkeeping and this particular sum were not developed.

**5. MAJOR: §7 "Every proof is checked by the Lean kernel" — PARTLY FIXED.**
- The false sentence is kept: "checked each numbered statement against its informal counterpart by hand. Every proof is checked by the Lean kernel".
- A correction is appended: "the nine numbered results are not formalised (§1.3, §4.2)".
- The paragraph now contradicts itself. Numbered statements have no formal counterpart to check against, and most proofs are not kernel-checked. Delete or replace the two original clauses.

**6. MINOR: hand-checkability of Tables 2–3 — PARTLY FIXED.**
- Fixed:
  - §1.1 now says "given the kernel of §2.4 they can be checked by hand".
  - The cross-reference in §3.1 now points to §1.3.
- Not fixed:
  - §3.1 still says "The table itself is not machine-checked: it needs the arithmetic of GF(625)". This is false: given S₁, S₂ and I₁ the table is ℤ₄₈ arithmetic.
  - The kernel is still neither derived (no list of the 25 coset indices) nor labelled computational.
- The q = 25 kernel is given in §3.1, not §2.4.

**7. MINOR: line count — FIXED (wording nit).**
- §4.2 now reads "plus the root module `TwoInt.lean`, 263 lines (266 with the root module)".
- The phrasing "plus the root module … 263 lines" contradicts its own parenthesis. Drop "plus the root module".

**8. MINOR: §3.5 "Five places" — PARTLY FIXED.**
- "Four places" is fixed.
- "in three of them the omission is harmless" still does not say which three.

**9. MINOR: §2.5 description of `delta_identity` — FIXED.**
- It now reads "The second is the polynomial factorisation (`TwoInt.delta_identity`)".

**10. MINOR: "about a minute" — FIXED.**
- §1.1 and §3.3 now read "about three minutes per normalisation", consistent with R9.

**11. MINOR: q = 49 duality check — FIXED.**
- It now reads "on both representatives for q = 49".

**12. MINOR: §4.3 variable count and "linear" — FIXED.**
- It now reads "the 49 Boolean variables under the 50 orbit conditions".

**13. MINOR: completeness of the reproduction record — PARTLY FIXED.**
- Fixed:
  - The section now opens "The computations listed below were re-run".
  - A sentence names the unlisted computations and points to the reproduction report.
- Not fixed:
  - "Two runs did not complete" now lists three runs: the q = 49 cross-check, the q = 169 3000 s run and the q = 169 6000 s run.
  - The incomplete runs at q = 121 (6000 s and 1000 s), the q = 81 one-hour plain run and the stopped q = 81 enumeration are still missing. §3.3–§3.4 all report them.
  - R9–R12 still lists five timings for four run IDs.

**14. MINOR: §4.2 cross-reference — PARTLY FIXED.**
- It now reads "as §1.3, §2.6 and §3.2 say".
- §3.2 says nothing about formalisation. Lemma 3.3's non-formalisation is stated only by implication in §2.6.

**15. MINOR: §2.6 ingredients of Proposition 2.7 — FIXED.**
- It now reads "it needs Hilbert 90 over GF(q²) and the arithmetic of the norm-one group … The order of AΓL(2,q) and the Sylow arguments belong to Lemma 3.3 and §3.2". See new problem N2.

**16. MINOR: §6 "eight/sixteen classes" — FIXED.**
- It now reads "at q = 25 the eight AΓL-classes are four sets and their complements, and each splits into two AGL-classes, so there are sixteen; at q = 49 the four split into eight".
- This is consistent with all stabilisers being linear: σ is GF(25)-linear.

**17. MINOR: "three orders" — FIXED.**
- It now reads "at q = 25 and q = 49, the two orders where a complete restricted classification is available".
- One could add q = 9 (Remark 3.6), but the sentence is no longer wrong.

**18. MINOR: Penttila–Royle — FIXED (as worded).**
- It now reads "two inequivalent sets of type (3, 6) of size 36 … and their complements of size 45".
- The paper does not say whether the 1995 paper was re-read.
- "in the affine planes of order 9" (plural) should match whatever that source actually covers.

**19. MINOR: Tallini Scafati hypothesis — FIXED.**
- It now reads "in AG(r, q), q odd, … requires q to be a square".

**20. MINOR: docstring defects — FIXED.**
- §4.2 now reads "Three docstrings in the tree at this pin are known to be wrong … `Cyclic.lean`'s header still says `g` has order M, `Counts.lean` cites §2.6 …, and the `delta_identity` docstring is garbled".

**21. MINOR: §3.3 q = 121 infeasibility stated as deduction — FIXED.**
- It now reads "the model is infeasible after 111 seconds (a computational result; no certificate is deposited for this run)".
- §4.1 now points to its run record.

**22. MINOR: `normaliser_orbits` uses floor division — PARTLY FIXED.**
- §2.6 now adds "which is integer division and so does not by itself certify the divisibility".
- §1.2 still lists "the normaliser orbit sizes 2496/26 = 96 and 2496/13 = 192" among formalised items without the caveat.

**23. MINOR: Table 6, q = 81 row — PARTLY FIXED (judged on the visible text).**
- The row ("≥ 7799 σ-invariant (not exhaustive)") and its caption ("compared with N_heur only for scale") are consistent with each other.
- The text below the table still says "Where the truth is known, the estimate is too low by … more than 140 for q = 81". At q = 81 the truth is not known.
- The 7799 sets are σ-invariant and not shown to be normalised (0 ∈ K, D₀ ⊆ K). The ratio 7799/53 therefore compares unlike quantities.
- Rephrase as "at least 140 for q = 81 (lower bound; σ-invariant sets only)".

## B. New problems introduced by the revision

**N1. MINOR · MATHS/SUPPORT · §1.3**
- "not the quartic character of GF(q²) over GF(q)" describes an ingredient Lemma 2.5 does not use (see finding 4).
- The sentence is new and it is the stated reason for non-formalisation.

**N2. MINOR · SUPPORT · §2.6**
- The new sentence reads "Hilbert 90 … which is a development of the same character layer as §1.3".
- Hilbert 90 is not a character-sum result.
- To my knowledge Mathlib contains Hilbert 90 for finite Galois extensions (group cohomology, `Hilbert90`). For finite fields it is elementary in any case, via the surjectivity of the norm.
- The stated obstacle is probably wrong. Re-grep and restate.

**N3. MINOR · CONSISTENCY · Theorem 1.1(d)**
- The added parenthetical "in the plane-section form … they are two sets" moves the uncited identification of Rodgers' set into a theorem statement.
- This is stronger than v0.1 (folded into finding 1, but introduced by this revision).

**N4. MINOR · CONSISTENCY · §4.1**
- "Two runs did not complete" now lists three runs (finding 13).

**N5. NIT · §4.2**
- "plus the root module `TwoInt.lean`, 263 lines (266 with the root module)" (finding 7).

**N6. NIT · §1.1**
- "given the kernel of §2.4": the explicit q = 25 kernel is in §3.1.

## C. Verdict

Not yet acceptable as a preprint, but close. Two sentence-level honesty defects remain, and they go to the paper's own selling point:
- Theorem 1.1(d) and the abstract still state the q = 81 novelty unconditionally.
- §7 still says "Every proof is checked by the Lean kernel".

Once these are rewritten (and preferably the §1.3/§2.6 reasons for non-formalisation are corrected), the paper is acceptable as a preprint at its stated scope. The remaining items can wait for the next revision.