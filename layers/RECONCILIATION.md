# Reconciliation — what the layers changed in the paper, and what is still open

Paper: *Two-intersection sets of odd square order: affine constructions, classifications, and a
cyclic reformulation* — `AFM/PaperA/PAPER.md`, draft v0.1. Lean tree `AFM/PaperA/lean/`, pin
`f20e31ab2142`. Audit date 2026-12-03; PDF rebuilt after the edits and the review (19 pp, sha256 `02af2058…`).
Nothing was pushed, tagged, published or deposited, and no Lean file was touched.

The layer reports are `LAYER13_BLIND_REFORMALIZATION.md`, `LAYER14_RESTATEMENT_AUDIT.md` and
`LAYER15_CLAIMS.md`. This note records every edit that was applied and every finding left for Josh.

## A. Applied — false or misleading sentences about the formalisation

These are the only paper edits made. None touches the mathematics; each corrects a statement about
what the Lean tree contains or does. The §4.2 rewrite was the task's mandate ("state what was
actually run"); the others are sentences the layers proved false, and leaving them while claiming an
audit would have been worse than fixing them.

### A1. §2.3 and §3.5 — the order of `g` (Layer 14 F1, Layer 13 F13-2)

Was: "The paper's `g` has order $M$, so `ρ` is the action of `g`"; §3.5 repeated that "the paper's
`g` has order $M = 2(q-1)$ and the $D_i$ are its cosets, so the action of `g$ factors through
`Z_M`".

Both sentences are false: `g` is primitive in GF(q²), so it has order q²−1; the paper's own
`C = ⟨g^M⟩` has order (q+1)/2 and `g^M ≠ 1`. Now §2.3 says the action is that of `g^u`, with
`u ≡ 1 (mod M)`, `u ≡ 0 (mod (q+1)/2)`, which has order M and satisfies `g^{ui}C = g^iC`; K's
C-invariance makes the count the same for `g^{ut}` and `g^t`. §3.5 was rewritten to say which of
`hρ`, `hD`, `hdisj` the fibre identity and the sum need, and why all three hold for that action.
Independently found by the Layer-13 comparator and the Layer-14 auditor.

### A2. §3.5 — "proper" (Layer 14 F4)

Was: "So 'proper' is a genuine hypothesis, not a consequence of being of type: the formal
development made it explicit rather than folding it into the definition."

Two things were wrong. No Lean statement carries properness at all (so nothing was "made
explicit"), and "both proper" means `0 < m` **and** `n < q`, not just `0 < m` — the complement of a
singleton has type (q−1, q). The section now says both, and names the singleton complement as the
witness.

### A3. §3.5 — the summation identity (Layer 14 F5)

Added: `card_B` also takes `q|I| = 2(q−1)m + s|B|` as a hypothesis, so what is checked is the final
step, not the summation. And `delta_identity` is the polynomial factorisation, not "the difference
identity" — fixed in §1.2 as well.

### A4. §4.2 — the run record (the task's mandate)

Rewritten. The build/axiom table now reads: all fifteen theorems on the three standard axioms; the
five closed arithmetic facts on `propext` only; `delta_identity` on `propext` and `Quot.sound`; the
other nine on all three. The old row said "the six arithmetic lemmas use `propext` (and
`Quot.sound`) only", which is wrong for `card_B` (it uses `Classical.choice`) — confirmed by
re-running `checks_Axioms.lean` on the pin on 2026-12-03.

The paragraph "There is no blind re-statement: the statements were written from the paper's own text,
so a blind comparison would not be blind" is **deleted** — the run now exists. In its place, a
paragraph on the three layers and three bullets stating what the comparison gives, including that
none of the nine numbered results has a Lean statement. §4.3's "It verifies the correlation formula
that turns the problem into a correlation — the step on which … both rest" was narrowed to the
counting identity, with the unformalised regularity/part (b)/criterion named.

### A5. §1.2, Abstract, §5, §6 — the formalisation claim narrowed (Layer 15 F1 / Layer 14 F2)

- Abstract: "We machine-check the reformulation, the duality's arithmetic and the finiteness
  definitions" → "the definitions, the counting identity behind the reformulation, and the
  arithmetic of the duality". ("Finiteness definitions" named nothing in the tree.)
- §1.2: "the correlation formula … Lemma 2.4(a), in the abstract form in which the paper uses it" →
  "the counting identity … Lemma 2.4(a)" with an explicit note that the regularity, the orbit
  representatives and part (b) are not formalised; `delta_identity` described as the polynomial
  factorisation; `card_B` as the final step given the summation identity.
- §5: "first machine-checked statement of the cyclic reformulation" → "to our knowledge the first
  machine-checked part of the cyclic reformulation", and the priority sentence now also disclaims
  priority for the reformulation technique (which the characteristic-3 papers use).
- §6: "formalises the reformulation and the arithmetic of the duality" → "the counting identity of
  the reformulation and the arithmetic".
- §5, Mathlib parenthetical: the query that returns two unrelated files is `two intersection` (with
  a space), not `two-intersection`; the hyphens were a mis-transcription. Re-grepped at the pin:
  `two-intersection` 0 files, `two intersection` 2 unrelated files (`Data/Set/Constructions.lean`,
  `Geometry/Euclidean/Sphere/Power.lean`), `blocking set` 0.

## B. Open — for Josh, not applied

**B1. The deposit's literature table is the old one.** `Papers/two_intersection/literature/LITERATURE_TABLE.md`
uses the pre-revision numbering (§3.3 for the duality, Lemma 3.2 for the kernel) and has a row about
an "Appendix A" that no longer exists. `layers/LAYER15_CLAIMS.md` is the table for the revised text
and should replace it in `support.zip` when the deposit is rebuilt.

**B2. "Rodgers calls affine examples of odd order 'extremely scarce' [2013]".** The words are in the
2020 extended version (arXiv:2006.16352). **APPLIED 2026-12-03:** cited `[2013, 2020]`.

**B3. "Penttila and Royle [1995] classified the sets of type (3,6) in the affine planes of order 9 by
computer."** Durante (2014) reports that they *found* two such sets (size 36, automorphism groups of
order 2 and 3, plus complements); the primary paper was not re-read. **APPLIED 2026-12-03:** softened to
"found two sets … (sizes 36 and 45)", which is what Durante (2014) and Rodgers (2020) both report.

**B4. "Feng, Momihara and Xiang note that only the orders 9 and 81 were known before their work
[2015, §5]"** — not re-read on 2026-12-03 (the fetched part of the PDF stopped at p. 318). Verify
before pinning, or drop the sentence; nothing else depends on it. **APPLIED 2026-12-03:** dropped; the
sentence now reads "To our knowledge every published example lives in a plane of order a power of 3,
and Rodgers calls affine examples of odd order 'extremely scarce' [2013, 2020]."

**B5. Cosmetics in the Lean tree, for the next pin only (do not edit at this pin).** The `Counts.lean`
docstrings cite "§2.6" for Proposition 2.6 (it is §2.5). Editing any `.lean` file would change the pin
and invalidate the layer-13 comparison, so this waits for a deliberate re-pin. **The prose half was
APPLIED 2026-12-03:** §1.2 now names the incidence variables, `meetCount` and `lineCard` instead of
"a point–line system", and §4.2 says `shift` supports no theorem.

**B6. The §4.1 claim that both q = 49 and q = 25 rest on independently re-implemented steps is
unchanged** — Layer 15 found nothing against it and no layer tested the code paths. It remains what
it was: a reproduction record, not a proof.

## C. The gate, as it now stands

| item | state |
|---|---|
| blind text, leak check | pass (0 hard hits, 0 soft hits) |
| blind statements type-check | pass (exit 0, 9 `sorry` warnings, no other diagnostic) |
| bidirectional comparison elaborates | pass (exit 0, 0 `sorry`/`admit`/`native_decide`/`axiom`) |
| definition bridge proved | pass (`type_transport`) |
| statement-level equivalence of the numbered results | **0 of 9** — 4 partial, 5 no counterpart |
| Layer 14 audit | done, 19 rows, 8 findings, 3 applied to the text |
| Layer 15 literature table | done, 16 rows, 2 text changes applied |

Layer 13's gate is met on its own terms: the blind re-statement and the comparison are on record for
this exact text and pin, and the comparison file elaborates. What it records is a **scope** result,
not a mismatch: the paper's numbered theorems are not formalised, and §4.2 now says so.

## D. The review round (2026-12-03, after the layers)

An independent review pass was run with a model that wrote neither the paper nor the Lean, on the
whole paper plus the tree, the build evidence and this reconciliation: `reports/REVIEW_OPUS_2026-12-03.md`,
then a re-review of the revision (`…_rereview.md`) and a targeted check of the repaired passages
(`…_targeted.md`). Its findings are applied in `PAPER.md`; nothing was pushed or published.

Applied, in the order the review raised them:

| finding | repair in the text |
|---|---|
| q = 81 novelty stated unconditionally in the abstract and Theorem 1.1(d) | both now rest on "the identification of §3.4" explicitly, and the theorem concludes "none of the 25 is equivalent to either set" |
| §4.2 axiom split said five `propext`-only and nine on all three | four and ten, with the four declarations named — matches `VERIFICATION_EVIDENCE.txt` line for line |
| no pin in §4.2, three hashes in the materials | §4.2 now names the tree pin `bedd20f80371`, Mathlib `0df444a360` and the toolchain; the stale `f20e31ab2142` no longer appears |
| §1.3 and §5 denied that Mathlib has general Gauss sums, a projective plane, a linear space | §1.3 now says `gaussSum` exists for an arbitrary multiplicative character and gives the magnitude identity; §5 says `Configuration.ProjectivePlane` exists with no affine counterpart. A search at the pin confirms no `LinearSpace`, no `AffinePlane`, no blocking set |
| §7 "Every proof is checked by the Lean kernel" contradicted §4.2 | the canonical AI paragraph is fixed boilerplate and had to stay verbatim (house rule); the sentences after it now say that in this paper "every proof" means the Lean proofs in `lean/TwoInt/`, and that the nine numbered results have no formal counterpart |
| Tables 2–3 hand-checkability; wrong cross-reference | "given the kernel of §2.4 (listed for q = 25 in §3.1)"; §3.1 now says the table is ℤ₄₈ arithmetic given the kernel, with only the four sums machine-checked, and cites §1.3 |
| 263 vs 266 lines | "263 lines (266 with the root module `TwoInt.lean`)" |
| §3.5 "Five places" with four items, "three" unidentified | "Four places", and the three named (line size, cyclic action, arithmetic) |
| §2.5 called `delta_identity` "the difference identity" | "the polynomial factorisation" |
| "about a minute" for the q = 49 search | "about three minutes per normalisation" (R9: 183 s, 180 s) |
| §4.3 "48 Boolean variables under 50 linear conditions" | "49 Boolean variables under the 50 orbit conditions" |
| §4.1 "Every computation … was re-run" | "The computations listed below were re-run", with the unlisted ones named, and all five interrupted runs listed (q = 49 cross-check, q = 169 3000 s and 6000 s, q = 121 6000 s and 1000 s, q = 81 one hour, q = 81 enumeration stopped at 50 min) |
| §4.2 "as §1.3, §2.6 and §3.2 say" | §3.2 says nothing about formalisation; now "as §1.3 and §2.6 say" |
| §2.6 said Proposition 2.7 needs the order of AΓL and Sylow theory | now the norm-one group, Hilbert 90 in the form the proof uses, the action of σ, and the conjugation bookkeeping |
| §6 "eight/sixteen classes are the same four (respectively two) sets" | "at q = 25 the eight AΓL-classes are four sets and their complements, and each splits into two AGL-classes, so there are sixteen; at q = 49 the four split into eight" |
| §1.1 "three orders where a complete restricted classification is available" | "q = 25 and q = 49, the two orders" |
| Penttila–Royle "classified" / "sizes 36 and 45" | "found two inequivalent sets of type (3,6) of size 36 … and their complements of size 45" (Durante 2014, Rodgers 2020) |
| Tallini Scafati sentence missing "q odd" | "in AG(r, q), q odd … requires q to be a square" |
| Lean docstring defects at the pin | one sentence in §4.2 naming the three, left for a re-pin so the audited tree stays byte-identical |
| §3.3 q = 121 infeasibility stated as deduction | marked computational, "no certificate is deposited for this run" |
| `normaliser_orbits` is integer division | §1.2 states the quotients with the caveat; §2.6 says the same |
| Table 6 q = 81 row mixed C-invariant and σ-invariant quantities | the row now says "≥ 7799 σ-invariant (not exhaustive)", the caption says the ratio is a lower bound only, and the text says "at least 140" |

Left open after the round (all recorded by the reviewers as non-blocking for a preprint):

1. Rodgers' set as published is still not itself run through nauty: R16 covers the two plane sections,
   and the identification is §3.4's. Running the published set is the clean repair.
2. "there are two choices of S" in §3.4 is true up to equivalence, i.e. there are four adjacent pairs
   in two orbits under x ↦ x³. Not corrected: it is a reading of [FMX, Thm 5.3] that was not re-opened.
3. `normaliser_orbits` would certify divisibility if it were stated multiplicatively (26·96 = 2496);
   that is a Lean edit and waits for a re-pin.
4. §3.5's remaining three items are harmless in the paper's setting but the reader must supply them;
   the review accepted the section as written after the count and naming fixes.
