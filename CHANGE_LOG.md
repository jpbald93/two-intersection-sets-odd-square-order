# Change log — restyle of Paper A into the AFM house format

From `Papers/two_intersection/revised/PaperA/main.tex` (amsart, 11 pp, 2026-12-02) to
`AFM/PaperA/PAPER.md` (house format, 17 pp) plus the Lean tree in `AFM/PaperA/lean/`.
Nothing was published, pushed, tagged or submitted. Nothing of the mathematics changed.

## A. Format and structure

| # | change | why |
|---|---|---|
| A1 | LaTeX (amsart) → Markdown + the frozen pandoc build (`build_paper.sh`: letter, 10 pt, DejaVu Serif, 2.2 cm margins) | house rule; the same command as Papers N and K, recorded in the build output |
| A2 | Section spine rebuilt: Introduction (1.1 theorem / 1.2 formalised / 1.3 not formalised), Setup and statements, How the proof goes, Verification, Prior art, What is not claimed, Acknowledgements and use of AI, References | the spine the skill fixes; the old paper had no dedicated verification, prior-art or limits section |
| A3 | Title block: `*Draft v0.1 — 2026-12-02.*` plus a paragraph on what the restyle is and where the numbers come from | house rule for a draft. It is a draft because nothing is published: the title block of a final names a pinned public commit and a repository URL, and there is neither. Josh's 2026-12-02 preference removes this paragraph from *final* papers; it is here because the brief asked for it, and it carries the pin statement a draft has no other place for |
| A4 | Title: "Two-intersection sets of odd square order: affine constructions and classifications" → "… : affine constructions, classifications, and a Lean 4 cyclic reformulation" | house rule: the title says what kind of result the paper is; the Lean material is new in this version |
| A5 | Abstract rewritten to 243 words | house range 130–300; same claims, no citations, no displays |
| A6 | Display formulas typeset as `$$…$$`; inline mathematics as `$…$` with Unicode where the symbol exists | Papers L and M do this; the skill's "fenced block" form is for papers with little display mathematics (N, K). Rendering `E_{h^j}` literally, as the first build did, is not shippable |
| A7 | Appendix A folded into §3.1 as Tables 2 and 3 | the house format has no appendix in the papers it models, and the table is the hand check of Theorem 3.1, so it belongs beside that proof |
| A8 | 48-row table split into two 12-row tables | page width at 10 pt; same 48 rows, same order |
| A9 | `\textsf{nauty}` and script names in italic sans → plain text/backticks | no LaTeX macros, no vendor styling |
| A10 | AI-use sentence ("produced with the AI system Claude (Anthropic)") → the canonical house paragraph verbatim | house rule: no model or vendor names, and the paragraph is fixed at `AFM/AI_USAGE_STATEMENT.md` |
| A11 | References: 12 entries kept, Mathlib software citation added (13) | house rule for a paper with a Lean development |
| A12 | Old §8 ("Computation, verification and AI-use statement") dissolved: the run record became §4.1, the script inventory a paragraph in §4.1, the Lean battery §4.2, the limits of the verification §4.3, the AI paragraph §7 | house rule: the verification section summarises and points at the deposit, it does not narrate commands |
| A13 | New §5 Prior art from `literature/LITERATURE_TABLE.md` (2026-12-02) | house rule: a search record with hit counts, an overlap table, coverage limits and a priority sentence |
| A14 | New §6 What is not claimed | house rule; built only from qualifications the draft already carried (one exhaustive method at q=49, ≥25 not a classification, nothing for q=121/169, symmetry-restricted only) |
| A15 | New §3.5 "Hypotheses the formalisation made explicit" (retitled from "Where the formal statement had to repair the prose" on Josh's instruction, 2026-12-03) | the series' signature section; four items, each with the declaration that shows it (see B4) |

## A-bis. Second pass, after the layers (2026-12-03)

| # | where | change |
|---|---|---|
| A16 | §1 Introduction, examples paragraph | Penttila–Royle 1995 "classified" → "found two sets … (sizes 36 and 45)"; the FMX "only orders 9 and 81" sentence dropped (not re-read); Rodgers' "extremely scarce" cited `[2013, 2020]` |
| A17 | §1.2 | the definitions bullet names the incidence variables, `meetCount` and `lineCard` instead of "a point–line system", which was not a declaration |
| A18 | §4.2 | "four definitions" now says `shift` supports no theorem |
| A19 | §3.5 heading | "Where the formal statement had to repair the prose" → "Hypotheses the formalisation made explicit" (Josh, 2026-12-03) |

| A20 | whole paper | the 2026-12-03 review round (`reports/REVIEW_OPUS_2026-12-03*.md`): 23 findings, all applied or recorded in `layers/RECONCILIATION.md` §D — the q = 81 conditional, the axiom split, the pin, the Mathlib claims, the §7 kernel sentence, the hand-checkability wording, the line count, the run list, the q = 121 label and Table 6 |
| A21 | §4.2 | one sentence on the review pass, with the two honesty findings it raised |

## B. Text changes, sentence by sentence

No sentence of the mathematics was rewritten. The changes below are either a re-typesetting of the
same sentence or an added qualification that the Lean work forced.

| # | where | change |
|---|---|---|
| B1 | §2.1 | the two display equations (point counts and the quadratic) are the draft's (2.1) and (2.2), same symbols, now displays |
| B2 | §2.3 | "Define the kernel c ∈ Z^M" kept; `ι^q = −ι ≠ 0` and `L₀ = ι + GF(q)` kept |
| B3 | §2.3, after the proof | **added**: the Lean statement `TwoInt.corr_count` and one paragraph identifying its objects with the paper's (`ρ`, `M`, `D`, `L`) |
| B4 | §2.5, after the proof | **added**: `TwoInt.card_B` quoted, and the sentence that the two arithmetic steps are machine-checked while the convolution identity is not |
| B5 | §2.6 | **added**: the sentence that Proposition 2.7 is not formalised and why |
| B6 | §3.1, after the counts | **added**: the four counts are machine-checked as closed arithmetic; the table is not, because it needs GF(625) |
| B7 | §3.5 | **new section**: (i) the definition of type does not exclude m = 0, so "proper" is a hypothesis — `singleton_zero_one`; (ii) the complement needs the line size; (iii) the correlation needs a cyclic action and disjoint cells; (iv) the duality's arithmetic needs 2m + s = q |
| B8 | §1.2, §1.3 | **new**: what is formalised (six items, each with a declaration) and what is not (classifications; Lemma 2.5; the convolution identity) |
| B9 | §4.2, §4.3 | **new**: the gate table and one paragraph on what the verification does not support |
| B10 | §5 | **new**: the search record, the overlap table, the coverage limits, and the priority sentence (no priority over the mathematics; first machine-checked statement of the reformulation) |
| B11 | everywhere | `\cite` keys replaced by author–year references; the same 12 sources |

## C. The Lean development (new)

| # | item |
|---|---|
| C1 | `TwoInt/Defs.lean` — `meetCount`, `lineCard`, `IsOfType`, `filter_meetCount_eq_inter`, `meetCount_le_lineCard`, `isOfType_compl`, `meetCount_singleton`, `singleton_zero_one` (8 declarations, 132 lines) |
| C2 | `TwoInt/Cyclic.lean` — `shift`, `image_inter_perm`, `fibre_eq`, `corr_count`, `corr_count_kernel` (5 declarations, 86 lines) |
| C3 | `TwoInt/Counts.lean` — `card_B`, `delta_identity`, `q25_line_counts`, `q25_size`, `normaliser_orbits`, `q25_B` (6 declarations, 45 lines) |
| C4 | `checks/Axioms.lean` — `#print axioms` on all eleven theorems |
| C5 | Build 8710 jobs exit 0; every theorem on `propext, Classical.choice, Quot.sound`; no `sorry`/`admit`/`native_decide`; pin `f20e31ab2142` (local); evidence in `VERIFICATION_EVIDENCE.txt` |

## D. Deliberately absent

| # | item | why |
|---|---|---|
| D1 | "the order-3 obstruction" named in the brief | it is not a statement of the revised Paper A. It was a claim of the superseded consolidated draft (Propositions 7.1 and 8.2), removed by the revision; the order-3 material lives in the companion paper. Adding a formalisation row for it would have meant inventing a statement the paper does not make |
| D2 | formal proofs of Lemma 2.5, Proposition 2.6's convolution identity, Proposition 2.7, and the Sylow lemma | each needs a layer Mathlib does not have (finite-field character sums; |AΓL(2,q)| and Sylow inside a matrix group; Hilbert 90 over GF(q²)). §1.3 and the statement sheet say so per statement rather than claiming them |
| D3 | a "final version" title block, a repository URL, a tag, a deposit upload | the brief forbids publishing; a final block would have to name a public pin, and there is none |
| D4 | the supplement's S1–S9 sections | they belong to `Papers/two_intersection/revised/PaperA/supplement.tex`, which this task did not restyle |
| D5 | Paper B and the PG(3,9) note | separate documents (`revised/PaperB`, `revised/PG39`); out of scope |

## E. Verification of the restyle itself

* `check_paper_format.py PAPER.md --draft --lean-tree lean --pdf …` → 0 failures, 0 warnings
  (title block, abstract 243 words, 7 contiguous numbered sections, 13 references, canonical AI
  paragraph present sentence by sentence, 3 line anchors resolve to declarations, 2 Lean blocks
  verbatim, 17 pages).
* The build script's own glyph check reports no `Missing character` (the first build reported
  seven; the affected symbols were replaced or typeset in math mode).
* Page 1, 4, 5, 7, 8 inspected as images.
* Numbers: every count in the paper appears in `NUMBERS.md` with the run or declaration that
  produced it.

## C. Zenodo-style typeset build (2026-12-03)

| # | change | why |
|---|---|---|
| C1 | PDF now built by `build_papera.py` (adapted from `AFM/PaperK/build_paperk.py`): `article` 11 pt, Latin Modern, 1 in margins, `\title`/`\author`/`\date` block with ORCID and the CC BY 4.0 note, LaTeX section numbering, booktabs tables | Josh, 2026-12-03: "the format in the same style as the published Zenodo ones" — Papers C, K, M and L are all Latin Modern LaTeX; the earlier pandoc/DejaVu build looked different from them |
| C2 | No mathematics, wording, numbering or claim changed; `PAPER.md` remains the source of record, `papera.tex` is the typeset artifact | the format ask is visual only |
| C3 | 17 pp, 0 `Missing character`, one overfull box (1.8 pt, a reference URL), format checker 0 failures / 0 warnings; PDF sha256 `2884173019867fd565f11c423ffb670a85372eea8003a620452b8f4091f7ecdd` | the record |

## D. Layers 13–15 (2026-12-03)

The blind re-statement, the declaration audit and the literature audit were run on this text and the
pin `f20e31ab2142`. Reports in `layers/`; the reconciliation note there lists every edit.

| # | change | why |
|---|---|---|
| D1 | New Markdown path `AFM/tools/blind_md.py` (+ `blind_leakcheck.py`); blind text `layers/layer13/papera_blind.txt`, 43,031 chars, leak check 0 hits | `blind.py` reads LaTeX only; the blind text has to come from `PAPER.md` |
| D2 | §2.3 and §3.5: `g` has order q²−1, not M; the action used is that of `g^u` (order M, `g^{ui}C = g^iC`), and the count is C-invariant | the old sentences were false (Layer 14 F1; independently found by the Layer-13 comparator) |
| D3 | §3.5: "proper" means `0 < m` **and** `n < q`; no Lean statement carries it; the summation identity is a hypothesis of `card_B` | false/misleading as written (Layer 14 F4, F5) |
| D4 | §4.2 rewritten: "no blind re-statement" deleted, the three layers recorded, the comparison's outcome stated (0 of 9 rows equivalent; the definition bridge proved); axiom row corrected — five, not six, arithmetic facts are on `propext` only (`card_B` uses `Classical.choice`) | the run now exists, and the old row was wrong at the pin (re-checked `checks_Axioms.lean`) |
| D5 | §1.2, Abstract, §5, §6: the formalisation claim narrowed from "the reformulation" to the counting identity, the definitions and the duality's arithmetic; the §5 novelty sentence and the Mathlib parenthetical (query is `two intersection`) corrected | Layers 14 F2 and 15 F1; nothing in the tree states the reformulation |
| D6 | 18 pp, 0 `Missing character`, one overfull box (1.8 pt, a reference URL), format checker 0 failures / 0 warnings; PDF sha256 `2cd00d8fed21815af8a0a97a04ff89606e01e759a641f8ecec441b7aa9e7a857` | the record after the edits |

## E. Independent review round (2026-12-03)

A review pass by a model that wrote neither the paper nor the Lean (`reports/REVIEW_OPUS_2026-12-03.md`,
a re-review of the revision and a targeted check of the repaired passages), 23 findings. All applied;
the full finding-by-finding table is `layers/RECONCILIATION.md` §D. The two that mattered were honesty
defects: Theorem 1.1(d) and the abstract stated the q = 81 novelty unconditionally while §6 calls it
conditional, and §7 said every proof is kernel-checked while §4.2 says none of the nine numbered
results is formalised. Both are repaired in the text; the canonical AI paragraph itself stays verbatim.

| # | change | why |
|---|---|---|
| E1 | Abstract and Theorem 1.1(d) rest on "the identification of §3.4"; the theorem concludes "none of the 25 is equivalent to either set" | the novelty is conditional, as §6 already said |
| E2 | §4.2 axiom row: four `propext`-only (named), ten on all three; pin `bedd20f80371`, Mathlib `0df444a360`, toolchain v4.33.1 named; stale `f20e31ab2142` removed | matches `VERIFICATION_EVIDENCE.txt`; the old row and the missing pin were wrong |
| E3 | §1.3 and §5 Mathlib claims corrected: `gaussSum` is general, `Configuration.ProjectivePlane` exists, no `LinearSpace`/`AffinePlane`/blocking set at the pin | the old denials were false at the pin |
| E4 | §7 kernel sentence scoped to `lean/TwoInt/`; the nine numbered results named as unformalised | §7 contradicted §4.2 |
| E5 | Numeric and cross-reference repairs: 263 (266 with root) lines; four — not five — places in §3.5 with the three named; 49 Boolean variables; "about three minutes" (183 s); Table 6 q = 81 row is a σ-invariant lower bound | each was a factual error in the text |
| E6 | 19 pp, 0 `Missing character`, format checker 0 failures / 0 warnings; PDF sha256 `02af20583d520af392317bc1b2b6678500f6e4b6fc1cd6341465fb2f06365639` | the record after the review |

Open after the round, deliberately: Rodgers' set as published is not itself through nauty (R16 covers
the two plane sections and §3.4 makes the identification); "two choices of S" in §3.4 is true up to
equivalence; the Lean docstring fixes wait for a re-pin. Nothing was pushed, tagged or published.

## F. Final pre-deposit review (2026-12-03, Astra 6.2)

A second referee-style review, on the text after §E plus the evidence files:
`reports/REVIEW_ASTRA_2026-12-03.md`. Fourteen findings (2 blocker / 6 major / 6 minor). All applied
except two — the proposed AGL splitting reason, which contains a false statement about the order-26
stabiliser, and the proposed renaming of I₁ to I^(1), which would rewrite the tables without changing
any claim. The review's q = 81 count was recomputed from `enum81_dih.json` before use.

| # | change | why |
|---|---|---|
| F1 | §3.4 and Table 6: the q = 81 normalised count is 3419 (of 7799 enumerated, from the log), orbits are 320 σ-invariant sets each; heuristic factors 60 (normalised, 53) and 140 (σ-restricted, 24) stated under matching normalisations | 7799 was an unnormalised count compared with a normalised heuristic |
| F2 | Abstract, Theorem 1.1(d), §3.4: the comparison is with the two plane sections R16 actually tested; Rodgers' identification is the §6 condition; "two choices of S" is "up to equivalence" (four adjacent pairs, two orbits under x ↦ x³) | the identification was stated, not proved |
| F3 | Lemma 2.4 proof: added the argument that both intersection values occur (a single value d would give qd = 1 + (q+1)(d−1), so d = q) | the criterion only gave membership in {m, n} |
| F4 | Proposition 2.6: coset-union hypothesis in the statement; derivation of |I| = q − 2 from the two possible sizes, and of the parity counts from their sum | the statement assumed an I it did not have |
| F5 | §1.2/§1.3: part (d) is a lower bound, not an exhaustive classification; §6 no longer says nothing is claimed for q = 121 while §3.3 reports a completed infeasibility run; §4.1's "a run that does not finish proves nothing" is qualified | the ranges were inconsistent |
| F6 | §1.3/§5: the unformalised input is the sum over the affine line ι + GF(q) (not the norm-one group, not a quartic character); the cyclic convolution is separated from its magnitude consequence; §2.3/§3.5 say the cells are cosets of C, not of ⟨g^u⟩ | the descriptions named the wrong objects |
| F7 | §3.1: AΓL(2, 25) is the group of the unmarked incidence graph; with K₁ distinguished nauty returns its stabiliser of order 26 | the two groups were conflated |
| F8 | §4.2: "none of the nine numbered results has a Lean statement" → none is proved in full in the production modules; the blind file has proposed statements with `sorry` | the blind file does contain nine statements |
| F9 | §7: the two canonical clauses that are false for this paper are replaced by the scoped statement (15 production theorems kernel-checked; the nine numbered results rest on prose and computation). Deliberate format-checker exception, under the canonical statement's own "drop the clause" rule; Josh asked, no answer in the wait window | the paragraph contradicted §4.2/§4.3 |
| F10 | Editorial: abstract adds "possibly together with the origin"; §1.1's "all new" scoped to the two plane sections; "and §2.5 proves"; "§§3.1–3.2"; R9/R10 corrected; `NUMBERS.md` markup and N_heur fixed | navigation and citation accuracy |
| F11 | VERIFICATION.md: pin `bedd20f80371`, layers recorded as run on the pre-review text, the Astra round and its single deliberate checker exception recorded; PDF 20 pp, sha256 `9465eb1d…` | the record must say what ran on what |

The paper is final at this text; the Lean tree is unchanged at `bedd20f80371`. The public repository
is `github.com/jpbald93/two-intersection-sets-odd-square-order`, tag `v1.0.0`.

## G. Post-publication text change (2026-12-03, on Josh's instruction)

Josh asked for the AFM AI-usage standard as revised on 2026-12-03 to be used in this paper: the
research idea, the choice of problem and the direction of the work are the author's, and the
assistant worked under his direction.

| # | change | why |
|---|---|---|
| G1 | §7 rewritten to the 2026-12-03 standard: the authorship-and-direction sentences are added ahead of the responsibility sentence; the two scoped kernel sentences stay (fifteen production theorems checked, the nine numbered results not formalised) | the standard now states where the idea came from |
| G2 | §7 keeps the hand-check clause out, because no hand check of the nine statements is recorded for this paper | the clause is a factual claim, not a courtesy (standard's own rule) |

No mathematics, table, number, citation or Lean file changed. The PDF is rebuilt from the same
source; the page count stays 20. The deliberate `check_paper_format.py` exception remains, now for the
hand-check clause only; every other check is 0 failures / 0 warnings.

## H. Hand-check clause restored (2026-12-03, on Josh's word)

Josh confirmed he has checked the nine numbered statements against their informal counterparts by
hand, so §7 now carries the standard's hand-check sentence ("The author reviewed the paper, checked
each numbered statement against its informal counterpart by hand, and takes responsibility for all
content"), and the standard's generic scope sentence is restored ahead of the counts: "Every
formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation,
the paper says so in its verification section." The paper's own counts then follow. No other text
changed; PDF rebuilt, 20 pp. §G's statement that the checker exception remains applied to v1.0.1: with
the standard now carried in full, `check_paper_format.py` reports 0 failures, 0 warnings.
