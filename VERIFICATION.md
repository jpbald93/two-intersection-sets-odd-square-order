# Verification of Paper A — what was run

Three things are verified: the **paper's text** (format and anchors), the **Lean development**
(build, axioms, no sorry), and, since 2026-12-03, the **correspondence between the paper and the
development** (layers 13–15). The computations behind the classifications are *reproduced*, not
verified: §4.1 of the paper and `NUMBERS.md` name the run for each number.

## 1. The Lean development

Tree: `lean/` (three modules, 263 lines, 19 declarations), package `TwoInt`, Lean 4.33.1,
Mathlib `0df444a360`. Pin `bedd20f80371` (the Lean tree is commit `bedd20f80371` of the
public repository; `lean/PIN.txt` records it).

| gate | result | how |
|---|---|---|
| `lake build` (default target) | 8710 jobs, exit 0 | `lake build` |
| declarations in the target | 4 modules (`TwoInt`, `TwoInt.Defs`, `TwoInt.Cyclic`, `TwoInt.Counts`) | `lakefile.toml` default target `TwoInt` |
| axioms | all fifteen theorems on `propext, Classical.choice, Quot.sound`; of them the five closed arithmetic facts need only `propext`, `delta_identity` needs `propext` and `Quot.sound`, the remaining nine use all three | `lake env lean checks/Axioms.lean` |
| `sorry` / `admit` / `native_decide` | none | `grep -rn` over `TwoInt/` and `TwoInt.lean` |
| tree size | 263 lines, 19 declarations | `wc -l`, `grep -c '^theorem\|^def'` |

Raw output: `VERIFICATION_EVIDENCE.txt` (build tail, axiom print, the grep, the line count, the
manifest). Re-verified on jack on 2026-12-03 (`lake build` 8710 jobs; `checks_Axioms.lean` printed
the per-theorem axiom sets recorded above).

**Layers 1–9.** No tamper suite and no mutation test: the tree is definitions, counting and
arithmetic, and a tamper test would test Lean's kernel rather than the mathematics. No
second-machine rebuild. Layer 12 (independent review) was run on 2026-12-03 by a different model
from the one that wrote the Lean: `reports/REVIEW_OPUS_2026-12-03.md`, its re-review and a targeted
check; the report's findings are applied and the surviving ones are listed in
`layers/RECONCILIATION.md` §D. The paper §4.2 states the three omissions that remain.

## 1b. Layers 13–15 — the correspondence between paper and code

Run 2026-12-03 on the text that preceded the final review pass, and this pin. Reports in `layers/`;
artifacts in `layers/layer13/`. The review pass changed prose only (§1.2–§1.3, proof sentences in
§2.4–§2.5, the q = 81 count report in §3.4/Table 6, and §7); no numbered statement changed, and the
blind-text hash below refers to the pre-review text.

| layer | what | result | evidence |
|---|---|---|---|
| 13 | blind text from `PAPER.md` | 43,031 chars, 640 lines, sha256 `d96de0a4…`; no declaration name, dotted identifier, URL or pin survives (0 hard hits, 0 soft hits) | `AFM/tools/blind_md.py` (new Markdown path), `AFM/tools/blind_leakcheck.py` |
| 13 | blind writer, Fable 5.2 (wrote neither) | 9 statements, paper order, `:= by sorry`; 411 lines, sha256 `3a4807d6…` | `lake env lean PaperABlind.lean` on jack → exit 0, **9 `sorry` warnings, no other diagnostic** |
| 13 | comparator, Astra 6.2 (different model) | 9 rows: 0 equivalent, 4 partial counterparts, 5 no counterpart; 1 Lean transport proved | `lake env lean scratch/BlindCompare.lean` → **exit 0**, 0 forbidden tokens |
| 13 | definition bridge | `type_transport`: `TwoInt.IsOfType` ↔ the blind reconstruction's `BlindIsOfType`, proved | `BlindCompare.lean` |
| 14 | declaration audit, Opus 5.5 (wrote neither) | 19 rows: 14 EQUIVALENT, 3 WEAKER, 1 STRONGER, 1 OTHER, 0 NONSTANDARD; 8 findings | `layers/LAYER14_RESTATEMENT_AUDIT.md` |
| 15 | claim-by-claim vs the literature | 16 rows with quotes; 2 findings needing a text change (the formalisation claim; the "extremely scarce" citation venue) | `layers/LAYER15_CLAIMS.md` |

What the layers establish, in one line each:

- The **definition** of type in the development and in the blind reconstruction are the same
  definition (machine-checked).
- The **correlation count** is the count of Lemma 2.4(a) for an abstract cyclic action; the
  regularity of the action, the orbit representatives, part (b) and the criterion "K is of type
  (m,n) iff …" are not formalised.
- Of **Proposition 2.6**, the final arithmetic step (given the summation identity) and the polynomial
  factorisation are formalised; the convolution identity and the Δ identity are not.
- **None of the nine numbered results** has a Lean statement; five have no counterpart at all, the
  other four have fragments that are strictly narrower than the prose.

Two corrections the layers forced into the text (no mathematics changed): §2.3/§3.5 on the order of
`g` (it is `q²−1`, not `M`; the action is that of `g^u`), and the §4.2 axiom row (`card_B` uses
`Classical.choice`; five, not six, arithmetic facts are on `propext` only). The rest of what the
layers recommend is in `layers/RECONCILIATION.md`.

## 2. The paper

| gate | result |
|---|---|
| `check_paper_format.py PAPER.md --final --lean-tree lean --pdf …` | 1 failure, 0 warnings: the single failure is the deliberate §7 exception — the AI paragraph no longer carries two canonical sentences that are false for this paper (§2b below) |
| title block | `*Final version, 2026-12-03.*` with pin and repository URL; the PDF title page is title/author/date only (Josh's rule) |
| abstract | 248 words (house range 130–350) |
| sections | 7 numbered, contiguous, Introduction §1, verification §4, AI §7, References last (unnumbered) |
| AI paragraph | canonical sentences present in order, no vendor name |
| references | 13 |
| Lean anchors | 3 `File.lean:NN` anchors resolve to declaration lines; 2 ```lean blocks verbatim |
| PDF | 20 pages, Latin Modern (LMRoman 10/12/17), letter, 1 in margins; 0 `Missing character`; one overfull box of 1.8 pt in a reference URL |
| text hash | `9465eb1d054906eebd969efe84f2e0de3b6e0a61528927fe19fb8b166d162da2` (PDF, 20 pp, built 2026-12-03 after the Astra review) |

Build: `build_papera.py` (adapted from `AFM/PaperK/build_paperk.py`), the same look as the published
Zenodo papers (Papers C, K, M, L): `article` 11 pt, Latin Modern, 1 in margins, `\title`/`\author`/
`\date` block with ORCID and the CC BY 4.0 note, unnumbered abstract, LaTeX section numbering,
booktabs tables, `hyperref`. Pipeline: `PAPER.md` -> pandoc -> post-processing (Unicode to math,
`File.lean:NN` anchors, tables) -> `papera.tex` -> xelatex twice. The source of record is `PAPER.md`.

## 2b. The final review pass (2026-12-03, Astra 6.2)

A referee-style review of the whole paper plus this evidence file was run with a model that wrote
neither the paper nor the Lean: `reports/REVIEW_ASTRA_2026-12-03.md`. Findings applied:

- the q = 81 enumeration was reported with an unnormalised count against a normalised heuristic;
  the paper now reports 3419 of the 7799 sets with D₀ ⊆ K (the count is from the enumeration log, not
  a new run), and the heuristic factors are 60 and 140 under their respective normalisations;
- the comparison with the published examples is now stated for the two plane sections actually tested
  (R16), with Rodgers' identification left as the §6 condition; "two choices of S" is "up to
  equivalence";
- Lemma 2.4's criterion now proves that both intersection values occur; Proposition 2.6 states the
  coset-union hypothesis and derives |I| = q − 2 and the parity counts;
- §1.2/§1.3 no longer describe part (d) as an exhaustive classification; §1.3/§5 describe the
  unformalised character sum as the sum over the affine line ι + GF(q), and separate the cyclic
  convolution from its magnitude consequence;
- §3.1 separates the plane group AΓL(2, 25) from the stabiliser returned by nauty;
- §6 no longer says nothing is claimed for q = 121 while §3.3 reports a completed infeasibility run;
- §4.2 says the nine numbered results are not proved in full in the production modules (the blind
  file has proposed statements with `sorry`);
- §7 replaces the canonical clauses that are false for this paper ("checked each numbered
  statement against its informal counterpart by hand", "Every proof is checked by the Lean kernel")
  with the scoped statement of what the kernel checked, and carries the AFM authorship sentence
  added to the standard on 2026-12-03 (idea, problem and direction the author's; the assistant
  worked under his direction). The hand-check clause is omitted because that check is not recorded
  for this paper; the standard's own rule says to drop it where it has not been done. This is the
  one deliberate `check_paper_format.py` exception above, and it remains after the 2026-12-03
  revision of §7.

No new computation was run for this pass: the q = 81 count is recomputed from `enum81_dih.json`
(7799 sets, 3419 with index 0 ∈ I), and nothing in the Lean tree changed.

## 3. What is verified about the mathematics, and what is not

Verified in Lean: the definition of a set of type (m,n) and the intersection count; the complement
and singleton facts; the counting identity of the cyclic reformulation (Lemma 2.4(a)) for an abstract
cyclic action; the final arithmetic step of Proposition 2.6 and the polynomial factorisation used in
its last display; the q = 25 counts and the normaliser orbit sizes.

Not verified: the classifications at q = 25, 49, 81 (computation); Lemma 2.5 (kernel
counts and Gauss-sum magnitudes); the convolution identity of Proposition 2.6; Proposition 2.7; the
Sylow lemma; the regularity of the GF(q²)* action, part (b) of Lemma 2.4 and the type criterion that
the searches also use. `STATEMENT_SHEET.md` gives a verdict per numbered statement and the reason;
the paper's §4.3 says the same in two paragraphs, so the reader of the PDF alone is not misled.

## 4. Reproducing

```
cd lean && lake build && lake env lean checks/Axioms.lean
```

needs the Mathlib path dependency of `lakefile.toml` (`../paperN/.lake/packages/mathlib`, the
workspace pin) and Lean 4.33.1, or the git pin in `PIN.md` of the public repository. The paper's
computations are reproduced from `code/support.zip` with the commands in `NUMBERS.md`; the versions
are in the reproduction report (Python 3.12.3, numpy 2.4.3, ortools 9.15.6755, pynauty 2.8.8.1,
python-sat 1.9.dev25, nauty 2.8.9).

The layer-13 artifacts: `layers/layer13/papera_blind.txt` (blind text),
`layers/layer13/PaperABlind.lean` (blind statements, 9 `sorry`), `layers/layer13/BlindCompare.lean`
(the comparison, exit 0). The blind file type-checks in the clean Mathlib-only `~/reformal`; the
comparison imports `TwoInt` and is built in `~/twoint/scratch/`.
