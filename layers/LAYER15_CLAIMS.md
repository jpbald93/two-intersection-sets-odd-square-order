# Layer 15 — claim-by-claim comparison with the source literature

Paper: *Two-intersection sets of odd square order: affine constructions, classifications, and a
cyclic reformulation* (`AFM/PaperA/PAPER.md`, draft v0.1, 2026-12-02/03).
Audit date: 2026-12-03. Auditor: Genspark (this agent), from the sources named in each row.

Starting point: `Papers/two_intersection/literature/LITERATURE_TABLE.md` (12 claims, search of
2026-12-02) and §5 of the paper. The table below is rebuilt against the **revised** paper's own claim
list: the old table still used the pre-revision numbering (§3.3 for the duality, Lemma 3.2 for the
kernel, "Appendix A" for Tables 2–3) and one row (its #9) refers to an appendix that no longer exists.

**Evidence levels.** Each row says what was re-read for *this* audit:

- `[re-read]` — the quoted sentence was re-read in the source today (2026-12-03) and is verbatim.
- `[record]` — the source was read on 2026-12-02 and recorded in `LITERATURE_TABLE.md`; it was **not**
  re-opened today. The quote is as recorded then, not re-verified now.
- `[not searched]` — the claim could not be checked in the search universe; said so explicitly.

## 1. Claim table

| # | Paper claim (locus) | Nearest prior work, with the exact words | Verdict | Evidence |
|---|---|---|---|---|
| L15-01 | A set of type (m,n) in AG(2,q), q odd, with **both intersection numbers proper**, forces q to be an odd square and {m,n} = {(q−√q)/2, (q+√q)/2}. The paper cites this and adds nothing to it (§1.1, §5 row 1). | Durante (2014), EJC 21(4) #P4.13, §2.2, p. 6: "Sets with two intersection numbers in AG(n,q) have been studied in [34] where it is proved that, if the two intersection numbers are both proper, then they can only occur for q an odd square, |X| = qⁿ ± q^{n/2} and intersection sizes (q−√q)/2, (q+√q)/2." [34] is Tallini Scafati (1981). | **MATCH** — the paper's attribution, the hypothesis "both proper" and the parameter values are exactly the recorded statement. The paper's extra remark that "a singleton has type (0,1) in every order" is consistent with Durante's definition of *proper* (p. 2). | `[re-read]` (Durante PDF, pp. 2 and 6) |
| L15-02 | "To our knowledge every example published so far has q a power of 3" (§Abstract, §1.1, §5). | Durante (2014), §2.2: "There are examples for such sets in AG(2,9). Indeed Penttila and Royle have found in [21] two different sets of type (3,6)₁ in AG(2,9) with |X| = 36 and automorphism groups of order 2 and 3 (plus the complement of such sets). In [24] Rodgers constructs a set of type (36,45) in AG(2,81) (plus the complement)." Feng–Momihara–Xiang (2015), Abstract: "in the case where q is an even power of 3, we construct the first infinite family of affine two-intersection sets in AG(2, q)". | **MATCH** — every example in the located literature is at q = 3, 9, 81 or 3^{2e}. Stated as "to our knowledge", which is what a search can support. A sweep on 2026-12-03 for 2025–2026 work with "AG(2,25)", "AG(2,49)" or "set of type (10,15)" returned nothing. | `[re-read]` (Durante p. 6; FMX abstract) + `[re-read]` 2026-12-03 sweep |
| L15-03 | AG(2,25) contains sets of type (10,15) of sizes 300 and 325 (§1.1(a), §3.1). | No published (10,15)-set in AG(2,25) was found. The nearest published affine two-intersection sets are at q = 9 (type (3,6), size 36) and q = 81 (type (36,45)). | **NOTHING FOUND** — novelty claim stands against the search universe; not a priority claim (the paper says "to our knowledge"). | `[record]` 2026-12-02 search; `[re-read]` 2026-12-03 sweep |
| L15-04 | Up to AΓL(2,25) exactly eight (10,15)-sets admitting a collineation of order 13, with stabiliser orders 26,13,13,13 (§1.1(b), §3.2). | No symmetry-restricted classification of affine two-intersection sets was found at any order. The classification literature on two-intersection sets concerns projective spaces (Calderbank–Kantor; Durante 2014; Ihringer) or the characteristic-3 affine family. | **NOTHING FOUND** — first classification of the coset-union family. Note the paper's own limit (§6): this classifies sets admitting an order-13 collineation, not all (10,15)-sets. | `[record]` |
| L15-05 | AG(2,49): exactly four (21,28)-sets admitting a collineation of order 25 (§1.1(c), §3.3). | Nothing published at q = 49 in any characteristic was found. | **NOTHING FOUND** | `[record]` |
| L15-06 | AG(2,81) contains at least 25 inequivalent (36,45)-sets with a collineation of order 41, none equivalent to a published example (§1.1(d), §3.4). | Existence of (36,45)-sets at q = 81: Rodgers (2013) and the FMX (2015) char-3 family. FMX §5: "we construct the first infinite family of affine two-intersection sets in AG(2, q), q odd" — the q = 81 members are the plane sections of FMX Theorem 5.3. The order-41 family and the count of 25 are not in those papers. | **PARTIAL** — existence is prior art and the paper says so; the 25-fold family and the inequivalence are new. The inequivalence is conditional on the catalogue of published q = 81 sets being exactly the two plane sections, as the paper states in §6. | `[re-read]` (FMX intro, p. 309) + `[record]` |
| L15-07 | The published q = 81 examples have stabiliser of order 6, so 41 ∤ 6 and none of the 25 is equivalent to them (§3.4). | No published source states the stabiliser order. The paper computes it with nauty (`ks81.py`), 85 s and 61 s, reproduced on a second machine (R15–R16, §4.1). | **PAPER'S OWN COMPUTATION** — not a literature claim; correctly labelled as computation. | `[record]` |
| L15-08 | The cyclic reformulation (kernel c, correlation F(t)) and the Fourier duality of Proposition 2.6: the specific identities |Î(k)|=|B̂(k)| off {0,M/2} and the Δ identity were not found in the literature; Gauss-sum magnitudes are classical (§5 row 4). | FMX (2015) §5 uses character sums on norm-one representatives for the same construction; the Gauss-sum magnitudes used in Lemma 2.5(b) are classical (Lidl–Niederreiter Ch. 5, which the paper cites). No source was found containing either identity as stated. | **MATCH (technique citation, not novelty)** — the paper itself calls it "a technique citation, not a novelty claim", which is the right calibration. | `[record]` |
| L15-09 | "We machine-check the reformulation, the duality's arithmetic and the finiteness definitions in Lean 4" (§Abstract); "first machine-checked statement of the cyclic reformulation" (§5). | Mathlib at the pin `0df444a360`: `grep -rl "two-intersection" Mathlib/` → 0 files; `grep -rli "blocking set"` → 0; no affine/projective plane theory (the only hit for "affine plane" is `Algebra/Polynomial/Bivariate.lean`, a polynomial lemma); Gauss sums only for Dirichlet characters and Legendre symbols (`NumberTheory/GaussSum.lean`, `DirichletCharacter/GaussSum.lean`, `LegendreSymbol/QuadraticChar/GaussSum.lean`). AFP / Coq / HOL / Mizar / atlas-lean: nothing on affine two-intersection sets (2026-12-02 record; atlas-lean `WantedExt` checked 2026-11-29 and 2026-12-02). | **OVERSTATED** — see Finding L15-F1. Mathlib does not contain the objects, so no prior formalisation was found; but the sentence claims more was formalised than was (Layer 14, F2), and "the reformulation" is not what `corr_count` states. | `[re-read]` (Mathlib greps run on jack today) + `[record]` (AFP/Coq/HOL/Mizar/atlas) |
| L15-10 | Penttila–Royle (1995) classified the sets of type (3,6) in the affine planes of order 9 by computer (§1.1). | Durante (2014), §2.2: they "have found ... two different sets of type (3,6)₁ in AG(2,9) with |X| = 36 and automorphism groups of order 2 and 3 (plus the complement of such sets)". | **PLAUSIBLE, NOT RE-VERIFIED** — Durante (a secondary source) reports the finding, not the word "classified". The primary paper (Des. Codes Cryptogr. 6 (1995) 229–245) was not re-read today. The paper's sentence is not contradicted; it should not be strengthened. | `[re-read]` (Durante) + `[not searched]` (primary) |
| L15-11 | "Feng, Momihara and Xiang note that only the orders 9 and 81 were known before their work [2015, §5]" (§1.1). | Not re-read today: the sentence is in FMX §5, beyond the part of the PDF fetched (the fetch returned pp. 307–318). | **NOT VERIFIED TODAY** — keep as recorded on 2026-12-02 or re-check before pinning. | `[record]`, `[not searched]` today |
| L15-12 | Rodgers calls affine examples of odd order "extremely scarce" [2013] (§1.1). | Rodgers, *Cameron–Liebler line classes (extended version)*, arXiv:2006.16352 (2020), search snippet: "Examples of sets of type (m,n) in affine planes of odd order, on the other hand, are extremely scarce. The only previously known examples exist ..." | **MATCH, WRONG VENUE** — the words are in the 2020 extended version (arXiv:2006.16352), not necessarily in the 2013 journal article. The citation should be `[2013, 2020]` or point at the arXiv version. | `[re-read]` (search snippet of the arXiv full text) |
| L15-13 | Sets of type ((q−√q)/2,(q+√q)/2) in AG(r,q) are trivial for r large [Ihringer 2024] (§3.6). | Ihringer, arXiv:2312.03975v3 (May 2024), §1: "Note that a similar result holds true for affine two-intersection sets using Theorem 1.4." | **MATCH** — the affine analogue is stated there; the paper's "for r large" is the content of Ihringer's theorem. | `[re-read]` (arXiv HTML v3) |
| L15-14 | The p-ary code of AG(2,p²) has dimension binom(p+1,2)² [Assmus–Key 1992] (§3.4); the paper says it confirmed the value for q = 9, 25. | Assmus–Key, *Designs and their Codes* (1992). Not re-read today. The paper's own computation (R3/R5) confirms the two values it uses. | **NOT VERIFIED TODAY** — citation recorded 2026-12-02; the arithmetic use is the paper's own. | `[record]`, `[not searched]` today |
| L15-15 | The 2025 Ghiandoni thesis mentions two-intersection sets in the blocking-set context and has no affine construction (§5). | Recorded in the 2026-12-02 search. | **NOT SEARCHED TODAY** | `[record]` |
| L15-16 | The concrete numbers in §3.1/§3.2 (390/260, 300, 2496/26 = 96, 2496/13 = 192, |AΓL(2,25)| = 468 000 000) are the paper's own. | Re-derived independently by the Layer-14 auditor: 29·13+13 = 390, 19·13+13 = 260, 1+10·26+3·13 = 300, 26·96 = 13·192 = 2496, 468 000 000 = 2⁸3²5⁶13. | **MATCH (arithmetic rechecked)** | `[re-read]` (Layer 14 §F8, recomputed) |

## 2. Findings

**L15-F1 — the formalisation claim is wider than the formalisation.** The Abstract says "we
machine-check the reformulation, the duality's arithmetic and the finiteness definitions", and §5
says "first machine-checked statement of the cyclic reformulation"; §6 says the development
"formalises the reformulation and the arithmetic of the duality". Layer 14 (F2) and Layer 13 (rows
2 and 4) establish that the Lean tree contains (i) the definitions of point–line system and type,
(ii) the complement and singleton facts, (iii) the correlation *count* for an abstract cyclic action
with disjoint cells, (iv) the final arithmetic step of |B| = q−s−1 and the polynomial factorisation
used in the Δ display, and (v) five closed arithmetic facts. It does not contain the regularity of
the GF(q²)* action, the orbit-representative statement, part (b) of Lemma 2.4, the equivalence "K is
of type (m,n) iff …", the convolution identity, the Δ identity itself, Proposition 2.7, or any
classification. The literature claim is not contradicted — nothing else formalises even this much —
but the sentences must be narrowed to what the tree proves. Suggested wording is in the
reconciliation note (R2).

**L15-F2 — the "extremely scarce" quotation is from the 2020 extended version.** Not a mathematical
error; a citation-precision one. `[2013]` should become `[2013, 2020]` or cite arXiv:2006.16352.

**L15-F3 — the prior-art table's "no symmetry-restricted classification … found" is correctly
hedged, but three claims rest on the 2026-12-02 search alone.** Rows L15-03/04/05 (nothing found at
q = 25, 49) are the paper's central novelty claims and were searched on 2026-12-02 across arXiv,
zbMATH, OpenAlex, the journal sites, hexagonmath.org and Google Scholar; today's sweep (2026-12-03)
added nothing. The table marks them `[record]` rather than `[re-read]`: the queries were not re-run
in full today, only a targeted sweep. That is the honest status; a full re-run is cheap and should
be done on the final text if the paper is pinned later than this audit.

**L15-F4 — one old-table row is now dead.** `LITERATURE_TABLE.md` row 9 refers to "Appendix A" and
the old numbering; the revised paper has Tables 2–3 in §3.1 and no appendix. Row 10 of the old table
("all published examples live in a power of 3") is L15-02 above. The revised paper's §5 records the
right search; the *deposit* copy of the old table should be replaced by this one when the deposit is
next built.

**L15-F5 — the formal-library paragraph is exactly right.** The Mathlib greps reproduce §5's claims
at the pin: no two-intersection set, no blocking set, no affine-plane theory, Gauss sums only for
Dirichlet characters and Legendre symbols. This row was re-read today and is the strongest factual
row in §5.

## 3. Search universe (what was and was not searched today)

Re-run today (2026-12-03): the Mathlib greps of L15-09/F5; a web sweep for 2025–2026 affine
two-intersection constructions mentioning AG(2,25), AG(2,49) or "set of type (10,15)" (8 results, none
relevant); Durante (2014) full text; FMX (2015) pp. 307–318; Ihringer arXiv:2312.03975v3; the Rodgers
2020 arXiv full-text snippet.

Not re-run today, relied on from the 2026-12-02 record: the arXiv API counts, zbMATH Open, OpenAlex,
the four journal sites, hexagonmath.org, Google Scholar, the Rodgers thesis at Digital Auraria, the
Ghiandoni 2025 thesis, Assmus–Key, Penttila–Royle (1995), Tallini Scafati (1981) in the original,
DDMR (2016) in the original, the AFP / Coq / HOL / Mizar searches, and the atlas-lean `WantedExt`
check.

A negative literature claim cannot be certified by search at all; the paper states it as "to our
knowledge", which is the correct form.
