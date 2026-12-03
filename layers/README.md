# Layers 13–15 — index

Audit date 2026-12-03, on `AFM/PaperA/PAPER.md` and the Lean pin `f20e31ab2142`
(package `TwoInt`, Lean 4.33.1, Mathlib `0df444a360`). Nothing here was pushed, published, tagged or
deposited; no `.lean` file was edited.

| file | what it is |
|---|---|
| `LAYER13_BLIND_REFORMALIZATION.md` | layer-13 report: blind text, leak check, blind writer, pairing table, bidirectional comparison, findings |
| `LAYER14_RESTATEMENT_AUDIT.md` | layer-14 report: 19 declarations audited against the prose, verdicts, findings, the hypothesis table |
| `LAYER15_CLAIMS.md` | layer-15 report: 16 claims with exact quotes and evidence levels |
| `RECONCILIATION.md` | every edit applied to the paper, and what is left for Josh |
| `layer13/papera_blind.txt` | the blind text (43,031 chars, 640 lines, sha256 `d96de0a4…`) |
| `layer13/PaperABlind.lean` | 9 blind statements, `:= by sorry` (sha256 `3a4807d6…`); type-checks on jack with 9 `sorry` warnings and nothing else |
| `layer13/PaperABlind_typecheck.log` | that type-check |
| `layer13/BlindCompare.lean` | the bidirectional comparison (sha256 `40be1571…`); elaborates with exit 0, no `sorry`/`admit`/`native_decide`/`axiom` |
| `layer13/BlindCompare_typecheck.log` | that elaboration |
| `layer13/prompt_writer.txt`, `prompt_comparer.txt`, `prompt_fix_full.txt` | the exact prompts (the blind writer saw only the paper text appended to `prompt_writer.txt`) |
| `layer13/*_raw.md`, `*_dispatch.log` | the models' raw answers and the dispatch records |
| `layer14/prompt_auditor.txt`, `auditor_raw.md`, `auditor_dispatch.log` | the Layer-14 dispatch |

Models: blind writer **Claude Fable 5.2**; comparator **GPT-6.2 Astra**; Layer-14 auditor
**Claude Opus 5.5**. None of the three wrote the paper or the Lean development.

Gate status: blind text clean (0 leak hits) · blind statements exit 0 with 9 `sorry` · comparison
exit 0 with 0 forbidden tokens · definition bridge (`type_transport`) proved · **0 of 9 numbered
results statement-equivalent** (4 partial counterparts, 5 with none) — recorded, not glossed.
