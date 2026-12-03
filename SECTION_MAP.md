# Section map — revised draft → house-format paper

Every element of `Papers/two_intersection/revised/PaperA/main.tex` (381 lines, 11 pp) and where it
is in `PAPER.md` (19 pp). Nothing is dropped silently; the two items that are not carried are named
at the end with the reason.

| old | new | what moved |
|---|---|---|
| title + abstract (11 pp draft) | title block + `## Abstract` | abstract rewritten to the house shape (what is proved, hypotheses in words, what is machine-checked, one prior-art sentence); every claim and number kept, the sentence on the companion paper and the PG(3,9) note kept |
| §1 Introduction, prose before Thm 1.1 | §1.1 The theorem | unchanged in substance; the "to our knowledge" and "both numbers proper" qualifications carried; the companion-paper pointer kept |
| Theorem 1.1(a)–(d) | Theorem 1.1(a)–(d) in §1.1 | verbatim numbering of the four parts; all numbers (300, 325, eight, four, 1176, 1225, 25, stabiliser 6) unchanged |
| §1, paragraph after Thm 1.1 (route) | §1.1, third paragraph | same content; pointers to "Tables 3 and 4" became "Tables 2 and 3" |
| §1, last two paragraphs (searches, companion paper, supplement) | §1.1, fourth and fifth paragraphs | unchanged |
| (new) | §1.2 What is formalised | new: the Lean items, with declaration names |
| (new) | §1.3 What is not formalised | new: the classification is computation; Lemma 2.5 and the convolution identity are out of scope |
| §2 Preliminaries, 2.1 Parameters | §2.1 Parameters and the two sizes | same equations (2.1) and (2.2) of the draft, now displays; Table 1 = old Table 1, same rows |
| §2.2 The model | §2.2 The model: ellipses and half-ellipses | same construction; the ellipse identity is a display |
| §3 A cyclic reformulation | §2.3 The cyclic reformulation | same; Lemma 3.1 → Lemma 2.4, with the Lean statement of part (a) added after the proof |
| Lemma 3.2 (kernel) | Lemma 2.5 | same statement and proof |
| Proposition 3.3 (Fourier duality) | Proposition 2.6 | same statement and proof; the two arithmetic steps now point at `card_B` and `delta_identity` |
| Proposition 3.4 (symmetries) | Proposition 2.7 | same statement and proof |
| §4 The construction in AG(2,25) | §3.1 The construction in AG(2, 25) | same; Theorem 4.1 → Theorem 3.1; the nauty sentence and the stabiliser argument unchanged |
| Remark after Thm 4.1 (affine reflection, parity of the centre lines) | Remark 3.2 | same content |
| Appendix A (48 correlation values) | Tables 2 and 3 in §3.1 | same 48 rows, a/b/F, split into two 12-row tables for the page width; the hand-check claim unchanged |
| §5 Classification under a collineation of order 13 | §3.2 | same; Lemma 5.1 → Lemma 3.3, Proposition 5.2 → Proposition 3.4 |
| Table 3 (four classes, I ⊆ Z₄₈) | Table 4 in §3.2 | same rows, same I-sets, same stabilisers |
| §5 paragraph after Table 3 (normaliser 2496, 96/192, Sylow count 8/16) | §3.2, paragraph after Table 4 | unchanged (it is the referee-fix A21 text) |
| §6 Classification in AG(2,49) | §3.3 | same; Theorem 6.1 → Theorem 3.5; the "one exhaustive method" sentence and the join-step paragraph unchanged |
| Table 4 (K′₁, K′₂, I ⊆ Z₉₆) | Table 5 | same rows |
| §6 Method proof | §3.3, proof (method) | unchanged, including 3 227 750, 8 011 312, 160, 216, 384, 80, 188 |
| §6, paragraph after the proof (AG2_49_set.json, AGL split) | §3.3, same place | unchanged |
| §6, paragraph on q=25/49/121/169 σ-invariance | §3.3 | unchanged (111 s, 3000 s) |
| Remark 6.2 (q=9 empty) | Remark 3.6 | unchanged |
| §6.1 The case q=81 | §3.4, first three paragraphs | unchanged, including 3240, 3690, 2952, 82, 7799, 25 × 640, the two plane sections and 41 ∤ 6 |
| §6.2 Searches for q=121,169 | §3.4, fourth paragraph | unchanged (6000 s, 1000 s, d ∈ {8,16,24,30,40}) |
| §6.3 A heuristic + Table 5 | §3.4, fifth paragraph + Table 6 | same estimate and table; the binomials are now $\binom{}{}$ |
| §7 Remarks (three items) | §3.6 Three remarks | same three items (no SRG, projective closure, higher dimensions) |
| §8 Computation, verification and AI-use statement | §4.1 (runs table + script inventory), §4.2 (Lean), §4.3 (what is not supported), §7 (AI paragraph) | the script inventory is kept as a paragraph in §4.1; the AI sentence is replaced by the canonical house paragraph (as the series requires) |
| bibliography (12 entries) | `## References` (13 entries) | the 12 entries kept; Mathlib added as the software citation |
| — | §4.1 R1–R16 table | new: the reproduction record, from the 2026-12-02 runs |
| — | §5 Prior art | new in this form: the literature table of 2026-12-02 reorganised as a record with hit counts, an overlap table and coverage limits |
| — | §6 What is not claimed | new: the limits section the house format requires, built from the paper's own qualifications |

## Not carried

* **Nothing of the mathematics.** Every theorem, lemma, proposition, remark, table, number and
  qualification of the revised draft is in `PAPER.md`; the map above gives the location.
* The draft's title footnote and "Draft prepared for Josh" line were already removed in the
  revision (change-log items A2–A3) and stay removed.
* The word "supplementary document" became "the supplementary archive `support.zip`" with the
  folder inventory, because the house format names deposit files rather than pointing at "the
  supplement".

## Numbering changes the reader will notice

| object | old | new |
|---|---|---|
| cyclic reformulation lemma | 3.1 | 2.4 |
| kernel lemma | 3.2 | 2.5 |
| Fourier duality | 3.3 | 2.6 |
| symmetries | 3.4 | 2.7 |
| construction at q=25 | 4.1 | 3.1 |
| Sylow lemma | 5.1 | 3.3 |
| 1344 sets | 5.2 | 3.4 |
| q=49 classification | 6.1 | 3.5 |
| q=9 remark | 6.2 | 3.6 |
| correlation table | A.1 | Tables 2 and 3 |
| classes at q=25 | Table 3 | Table 4 |
| classes at q=49 | Table 4 | Table 5 |
| heuristic | Table 5 | Table 6 |
