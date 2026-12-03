# Layer 13 — blind re-statement and bidirectional comparison

Paper: *Two-intersection sets of odd square order: affine constructions, classifications, and a
cyclic reformulation* — `AFM/PaperA/PAPER.md`, draft v0.1 (2026-12-02, §3.5 retitled 2026-12-03).
Audited object: the paper text, and the Lean tree `AFM/PaperA/lean/` (package `TwoInt`, Lean 4.33.1,
Mathlib `0df444a360`, local pin `f20e31ab2142`).
Audit date: 2026-12-03.

Model lineage (the point of the layer is that nobody in it wrote the thing they judge):

| role | model | wrote / reviewed what |
|---|---|---|
| paper prose | Genspark (this agent) | wrote the paper from the earlier drafts |
| Lean development | local Qwen3:32b on jack (task #3) | wrote all three modules |
| blind writer | **Claude Fable 5.2** (`claude-fable-5-2`, medium effort) | wrote neither; saw only the blind text |
| comparator | **GPT-6.2 Astra** (`gpt-6.2-astra`, high effort) | different model from the writer; saw both sides and the pairing |
| Layer-14 auditor | Claude Opus 5.5 | separate layer, `LAYER14_RESTATEMENT_AUDIT.md` |

## Stage 1 — blind text

`AFM/tools/blind.py` reads LaTeX and cannot read the Markdown house format, so a Markdown path was
written: **`AFM/tools/blind_md.py`** (same contract, section- and paragraph-aware). It drops, by
title, §1.2 "What is formalised", §1.3 "What is not formalised", §3.5 "Hypotheses the formalisation
made explicit", §4 "Verification" and §7 "Acknowledgements and use of AI" (a dropped `##` section
takes its `###` subsections with it); drops the two ```` ```lean ```` blocks, the italic draft
paragraph under the title, the seven paragraphs that describe the formalisation, the §5 table row
about the paper's own Lean statements and the `Mathlib` reference; and drops any surviving sentence
that still names the formalisation (`Lean`, `Mathlib`, `formalised`, `machine-checked`, `pin`,
`repository`, `code block`). Inline `File.lean:NN` anchors, dotted identifiers and the pin hashes are
redacted. The title's "and a Lean 4 cyclic reformulation" became "and a cyclic reformulation".

- **File of record:** `layers/layer13/papera_blind.txt`, **43,031 chars, 640 lines**,
  sha256 `d96de0a4ecfbf19d3dc8b42989e56fe3c66036b22fc53a8f307cad18ba1106f8`.
- **Drop log:** 5 sections, 2 code blocks, 7 paragraphs, 1 table row, 7 sentences. The seven dropped
  sentences are exactly the formalisation sentences (the abstract's "We machine-check…", the §2.1
  "one of the formalised items" clause, the §2.5 "second arithmetic step" and "convolution identity"
  sentences, the §5 "For the formalisation…" sentence, the §6 "The Lean development formalises…"
  sentence and the Mathlib reference).
- **Leak check** (`AFM/tools/blind_leakcheck.py`, new): all 20 entry names the checker extracts from
  the tree (19 declarations plus the `TwoInt` namespace) searched as whole tokens — **0 hard hits, 0 soft hits**; `\bLean\b`, `\bMathlib\b`, `\bTwoInt\b`,
  `\bFinset\b`, `\bZMod\b`, `sorry`, `lake`, `.lean`, `mathlib4`, dotted `Capitalised.name`
  identifiers, the two pin hashes, `github.com` and every URL — **0 hits**. `LEAK CHECK: PASS`.
- The mathematics is kept: all of §1.1, §2.1–§2.7, §3.1–§3.4, §3.6, §5 (mathematics), §6, Tables 1–6,
  every numbered statement and every proof.

## Stage 2 — blind writer

Prompt: one file, one Lean statement per numbered theorem/proposition/lemma/corollary **in paper
order**, `blind_1 … blind_9`, `:= by sorry`, the paper's label and first sentence in a comment, every
defined notion a `Blind…` def, `-- AMBIGUOUS:` where the prose is genuinely ambiguous, only the blind
text supplied, self-report of reading nothing else.

- **File:** `layers/layer13/PaperABlind.lean`, 411 lines, sha256
  `3a4807d67bc93ff77de09f0971e393250e6f92c48f29025a0d3a5f50f8d808d9`.
- **Count:** `grep -cE '^(theorem|lemma) blind_'` = **9** — Theorem 1.1, Lemma 2.4, Lemma 2.5,
  Proposition 2.6, Proposition 2.7, Theorem 3.1, Lemma 3.3, Proposition 3.4, Theorem 3.5.
- **Elaboration:** on jack, in the clean `~/reformal` environment, `lake env lean PaperABlind.lean`
  → **exit 0, exactly 9 `sorry` warnings, no other diagnostic** (`layers/layer13/PaperABlind_typecheck.log`).
  This is the Stage-2 gate.
- **What the writer did.** It modelled the paper concretely, not abstractly: AG(2,q) as a field `E`
  over `F` with `Nat.card F = q`, `Nat.card E = q²`; lines `a + F·d`; AΓL(2,q) as `z ↦ A z + b` with a
  semilinear `A`; `C = {c | c^r = 1}`, `D_i = g^i C`; and it rebuilt K₁–K₄ and K′₁,K′₂ from the index
  lists of Tables 4 and 5, `BlindIsClassification` being "complete irredundant list up to
  AΓL(2,q)". This is a much stronger reconstruction than the real development states — that is the
  main finding.
- **Ambiguities it flagged:** the two choices of S at q = 81; (c) read existentially rather than as
  the named sets; "the C-orbits are represented by the g^t L₀" read as existence-and-uniqueness of t;
  (m,n) in Proposition 2.7 read as the proper type; and the "p is a prime" reading of q = p².

## Stage 3 — pairing table (built by the controller, from the paper's numbered results)

| row | paper result | blind decl | real declaration(s) |
|---|---|---|---|
| 1 | Theorem 1.1(a)–(d) | `blind_1` | only `q25_size`, `q25_line_counts` (the arithmetic of (a)); **nothing** for (b), (c), (d) |
| 2 | Lemma 2.4(a),(b) | `blind_2` | `corr_count`, `corr_count_kernel`, `fibre_eq`, `image_inter_perm` |
| 3 | Lemma 2.5(a),(b) | `blind_3` | **none** (§1.3 says the field-theoretic input is out of scope) |
| 4 | Proposition 2.6 | `blind_4` | `card_B`, `delta_identity` (the two arithmetic steps only) |
| 5 | Proposition 2.7 | `blind_5` | **none** |
| 6 | Theorem 3.1 | `blind_6` | `q25_line_counts`, `q25_size`, `isOfType_compl` |
| 7 | Lemma 3.3 | `blind_7` | **none** |
| 8 | Proposition 3.4 | `blind_8` | **none** |
| 9 | Theorem 3.5 | `blind_9` | **none** |

The five "none" rows are not a pairing failure: the paper itself says in §1.3 that these results are
not formalised. The pairing records that the comparison has nothing to compare against.

## Stage 4 — comparison

Comparator: Astra 6.2, given the blind file, the real declarations' source and the pairing, under the
skill's rules (statement level; only the premise, unfolding, repackaging, specialisation and general
Mathlib lemmas; stop and record a DIFFERENCE if genuine mathematics is needed; no real theorem in a
proof body). Work file `layers/layer13/BlindCompare.lean` (480 lines, sha256
`40be157182a2f34198b55ef1f832a1558b143ab52b16bb83af4af909372b513b`).

| row | R→B | B→R | verdict | reason (comparator's) |
|---|---|---|---|---|
| 1 | DIFFERENCE | DIFFERENCE | **NO REAL COUNTERPART** for (b),(c),(d); (a) DIFFERENT | REAL: no arithmetic equality supplies a point set or its intersection type; the classification claims have no Lean statement at all. |
| 2 | DIFFERENCE | DIFFERENCE | DIFFERENT | REAL: the real side is more general in its data (arbitrary permutations, finsets, cyclic actions); the blind side is stronger on geometry (regularity, orbit representatives, lines through 0, the type criterion). Even the correlation conjunct is not direct specialisation: the real assumes a `ZMod M` action **on points**, while `g` has order q²−1, not M. |
| 3 | — | — | **NO REAL COUNTERPART** | kernel multiplicities and character sums (2.5) are not formalised. |
| 4 | DIFFERENCE | DIFFERENCE | DIFFERENT | REAL: `card_B` takes `|I| = q−2` and the sum equation as inputs, not as consequences of the type hypothesis; `delta_identity` has neither a frequency nor a shift and gives no pointwise counts; the unrestricted polynomial identity is not a conjunct of the duality. |
| 5 | — | — | **NO REAL COUNTERPART** | the stabiliser and Frobenius normal form (2.7) are not formalised. |
| 6 | DIFFERENCE | DIFFERENCE | DIFFERENT | REAL: numerals are not line counts of K₁ by definition; the complement implication needs the line-size hypothesis and the original type, which no factor supplies. **The conditional part does transport**: `real6_compl_component` below. |
| 7 | — | — | **NO REAL COUNTERPART** | conjugacy of order-13 subgroups (3.3) is not formalised. |
| 8 | — | — | **NO REAL COUNTERPART** | enumeration of the C-invariant family at q = 25 (3.4) is not formalised. |
| 9 | — | — | **NO REAL COUNTERPART** | classification, stabilisers and enumeration at q = 49 (3.5) are not formalised. |

### The Lean-checked part

`BlindCompare.lean` elaborates with **exit 0 and an empty diagnostic log** in `~/twoint` on jack
(`lake env lean scratch/BlindCompare.lean`), `grep -E 'sorry|admit|native_decide|axiom'` → **0 hits**.
It contains all nine blind statements as `def blindK_stmt : Prop` and proves:

- `meet_transport`, `lineCard_transport`: `TwoInt.meetCount`/`lineCard` on the line-index encoding equal
  the set-cardinality forms `(L ∩ K).ncard` and `L.ncard`;
- **`type_transport`**: `TwoInt.IsOfType (planeMem F) K m n ↔ BlindIsOfType F (K : Set E) m n` for a
  finite point set — i.e. **the two developments' central definition is the same definition**;
- `type_transport_set`, `line_frequency_transport`: the same for arbitrary point sets and for the
  count of lines of each intersection size;
- **`real6_compl_component`**: from the real `isOfType_compl` (as premise) plus "every line has 25
  points" and the blind's `BlindIsOfType K 10 15`, the blind's complement claim follows. This is the
  one row fragment that closes in Lean, and it closes because it is a genuine specialisation.

Nothing else closes, and the comparator did not pretend otherwise.

## Findings

**F13-1 — the paper's numbered theorems have no Lean statements; the tree is a fragment layer.**
Nine numbered results, five with no real counterpart at all and four with fragments only. Layer 13
therefore cannot test "does `main` mean what Theorem X says" — there is no `main`. What it can test,
and does, is that the *definitions* agree (`type_transport`) and that the fragments are strict
specialisations of the prose (`corr_count` vs Lemma 2.4(a); `card_B`/`delta_identity` vs
Proposition 2.6; the four arithmetic facts vs Theorem 3.1). The paper's §1.2 and §4.2 are honest
about the scope at the level of "what is formalised"; §4.2's "no blind re-statement" sentence is the
only one that has to change now the run exists.

**F13-2 — the blind writer and the Layer-14 auditor independently found the same defect: `g` does
not have order M.** The blind statement of Lemma 2.4 takes `orderOf g = q²−1` (as §2.2 defines it)
and quantifies over `t : ZMod M`; Astra's row-2 note says the real `corr_count` assumes a `ZMod M`
action on points and that this is not the action of `g`; Opus's F1 says the same and supplies the
repair (use the element `g^u` of order `M` in the coset `g^C`). Two models that never saw each other
agree, so this is a real defect in §2.3/§3.5, not a modelling artefact. It does not change any
theorem: the count transfers because K is C-invariant.

**F13-3 — the fragment statements are narrower than the prose, in ways the paper does not say.**
`corr_count` omits the point 0 of K, the regularity of the GF(q²)* action, the orbit representatives
and part (b); `card_B` assumes the summation identity it is cited for; `delta_identity` is the
polynomial factorisation, not the Δ identity. These are the same findings as Layer 14 F2, F5, F6 —
Layer 13 reaches them from the prose side, Layer 14 from the code side.

**F13-4 — the blind statements are geometrically far stronger, not weaker.** Fable rebuilt K₁–K₄ and
K′₁,K′₂ from index lists, AΓL(2,q) as a concrete permutation group, and "classification" as a complete
irredundant list up to equivalence. So no row can be closed by weakening: the gap is one of
*scope of the development*, not of statement strength.

**F13-5 — ambiguity artefacts are few and do not change any verdict.** Four `AMBIGUOUS` comments
(two choices of S; existential vs named sets in (c); uniqueness of the orbit representative; the
`p` prime reading of q = p²). None of them is the reason a row fails; every failure names a
mathematical or scope difference.

**F13-6 — the comparator's one proved transport is the layer's most useful result.**
`type_transport` shows the two central definitions coincide, so the definition-level interpretation
gap is closed for `IsOfType`. That is exactly what a reader of §1.2 would want to know, and it is now
machine-checked rather than asserted.

## Bottom line

- 9 blind statements, 9 pairings, 9 verdicts, each with a named reason; the blind file and the
  comparison file both elaborate (exit 0, 9 `sorry` warnings and 0 forbidden tokens respectively).
- **0 of 9 rows** are statement-equivalent. 4 rows have partial real counterparts; 5 have none.
- The definition bridge is proved: `IsOfType` in the development and in the blind reconstruction are
  the same predicate up to encoding.
- The layer is a **gate that passes on its own terms** (blind text clean, blind file type-checks,
  comparison elaborates) and a **finding that the paper's formalisation claim must be narrowed**:
  what is machine-checked is the counting identity of Lemma 2.4(a) for an abstract cyclic action,
  the two arithmetic steps of Proposition 2.6 and five closed arithmetic facts — not "the
  reformulation".
