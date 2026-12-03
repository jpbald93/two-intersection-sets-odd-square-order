# Layer 14 — independent restatement audit of the declarations the paper depends on

Paper: *Two-intersection sets of odd square order …* (`AFM/PaperA/PAPER.md`, draft v0.1).
Object: `AFM/PaperA/lean/` — package `TwoInt`, three modules, 263 lines, **19 declarations** (4 `def`,
15 `theorem`) plus the root module. Lean 4.33.1, Mathlib `0df444a360`, local pin `f20e31ab2142`.
Audit date: 2026-12-03.

Auditor: **Claude Opus 5.5**, which wrote neither the Lean declarations (local Qwen3:32b, task #3) nor
the paper (Genspark), and saw only the paper text and the Lean source. Verdicts below are the
auditor's; the three **[controller]** marks are corrections I made against the re-run evidence, with
the evidence shown.

Verdicts: `E` = EQUIVALENT, `W` = WEAKER, `S` = STRONGER, `O` = OTHER, `NS` = NONSTANDARD.

## Table

| # | declaration | paper claim (locus) | Lean statement in one line | verdict | witness / reason |
|---|---|---|---|---|---|
| 1 | `meetCount` (def) | "the intersection number of a line with a set" (§1.2) | `|{p : mem p L ∧ p ∈ K}|` over a `Fintype` of points | E | It is \|ℓ ∩ K\|, over an arbitrary incidence relation — a harmless generalisation. |
| 2 | `lineCard` (def) | implicit: "every line has q points" (§2.1) | `|{p : mem p L}|` | E | It is \|ℓ\|. §1.2's list of definitions omits it. |
| 3 | `IsOfType` (def) | "every line meets K in m or in n points, with m < n, and both values occur" (§1.1) | `m < n ∧ (∀ℓ, meet = m ∨ meet = n) ∧ (∃ℓ, meet = m) ∧ (∃ℓ, meet = n)` | E | Matches §1.1 exactly; the anchor `Defs.lean:32` is correct. It does not encode "proper" (§3.5 says so; see F4). |
| 4 | `shift` (def) | one of the "four definitions" (§4.2) | `shift ρ t s = s.image (ρ t)` | E | It is ρ(t)·S. **Dead code**: no theorem uses it, `corr_count` writes `L.image (ρ t)`. |
| 5 | `filter_meetCount_eq_inter` | auxiliary | `filter (mem p L ∧ p ∈ K) = filter (mem p L) ∩ K` | E | Rewriting lemma; true. |
| 6 | `meetCount_le_lineCard` | auxiliary | `meetCount K ℓ ≤ lineCard ℓ` | E | \|ℓ∩K\| ≤ \|ℓ\|; true. |
| 7 | `isOfType_compl` | "if every line has q points and K has type (m,n), then the complement has type (q−n,q−m)" (§2.1, §1.2) | `(∀ℓ, lineCard ℓ = q) → IsOfType K m n → IsOfType (univ \ K) (q−n) (q−m)` | E | ℕ-truncated subtraction is harmless (n ≤ q follows from an n-line). At q = 25 the type is self-complementary, as §2.1 says. |
| 8 | `meetCount_singleton` | auxiliary (behind §1.1 "a singleton has type (0,1)") | `meetCount {p} ℓ = if mem p ℓ then 1 else 0` | E | True. |
| 9 | `singleton_zero_one` | "a singleton has type (0,1) in every order" (§1.1, §1.2) | `(∃ℓ, p ∈ ℓ) → (∃ℓ, p ∉ ℓ) → IsOfType {p} 0 1` | **S** | Holds in any incidence structure; the two hypotheses are necessary (a point on no line gives only value 0). Both hold in every affine or projective plane of order ≥ 2. The prose does not state them (F4). |
| 10 | `image_inter_perm` | auxiliary | `e '' s ∩ e '' u = e '' (s ∩ u)` | E | True. |
| 11 | `fibre_eq` | "$g^tL_0 ∩ D_i = g^t(L_0 ∩ D_{i−t})$" (§2.3 proof of 2.4(a)) | under `hρ`, `hD`: `ρt·L ∩ D i = ρt·(L ∩ D(i−t))` | E | Faithful. It does **not** use `hdisj` — §3.5 says the proof "fails without" both (F3). |
| 12 | `corr_count` | Lemma 2.4(a): regularity, orbit representatives, and \|g^tL₀∩K\| = Σ c_{i−t} (§2.3, §1.2) | `hρ`, `hD`, `hdisj` ⊢ `|ρt·L ∩ ⋃_{i∈I}D i| = Σ_{i∈I} |L ∩ D(i−t)|` | **W** | (i) regularity and the orbit-representative clause are absent; (ii) the union omits the point 0 of K; (iii) 2.4(b) and the "Consequently … iff" are absent; (iv) the instantiation the paper names does not satisfy `hρ` (F1). The statement is true; the anchor `Cyclic.lean:51` is correct. |
| 13 | `corr_count_kernel` | "the same count in the paper's notation" (docstring; §4.2) | as 12 with `i − t` written `0 − (t − i)` | **W** | As 12; pure reindexing, no kernel `c` is introduced. |
| 14 | `card_B` | "the step from \|I\| = q−2 to \|B\| = q−s−1" (§1.2, §2.5) | `1≤s, q=s², 2m+s=q, I=q−2, qI=2(q−1)m+sB ⊢ B=q−s−1` over ℤ | **W** | Checked: sB = q(q−2)−(q−1)(q−s) = s(s²−s−1). Every hypothesis is needed, but "Summing over t gives q\|I\| = Mm+s\|B\|" is **assumed** (`hsum`), not proved (F5). |
| 15 | `delta_identity` | "the difference identity" (§1.2, §2.5): Δ_I−Δ_B = s−1 / s−2 | `(s²−2)² − (s²−s−1)² = (s−1)(s+1)(2s−3)` for all s ∈ ℤ | **O** | Only the auxiliary factorisation inside the last display; not the Δ identity and not the division step. True: difference of squares gives (s−1)(2s²−s−3). |
| 16 | `q25_line_counts` | "29·13+13 = 390, 19·13+13 = 260, 390+260 = 650" (§1.2, §3.1) | the three closed identities | E | Checked: 377+13 = 390, 247+13 = 260, 650 = q²+q. The docstring's "every line is counted once" is not proved. |
| 17 | `q25_size` | "1 + 10·26 + 3·13 = 300" (§1.2, §3.1) | `1 + 10*26 + 3*13 = 300` | E | 1+260+39 = 300. |
| 18 | `normaliser_orbits` | "2496/26 = 96 and 2496/13 = 192" (§1.2, §3.2) | the two closed identities over ℕ | E | 26·96 = 13·192 = 2496 = 624·4; 96 + 3·192 = 672. ℕ division is exact here. |
| 19 | `q25_B` | \|B\| = 19 at q = 25 (§4.2 "four closed arithmetic facts") | `(25:ℤ)−5−1 = 19` | E | Agrees with the 19 entries F = 15 in Tables 2–3. |
| — | `TwoInt.lean` (root) | "plus the root module" (§4.2) | three `import`s, no declarations | n/a | Not a declaration; listed only to close the count. |

**Counts: E 14 · W 3 · S 1 · O 1 · NS 0** (19 declarations).

## Findings

**F1. The advertised instantiation of `corr_count` fails its own hypothesis `hρ`. [controller: verified]**
§2.3 says "The paper's `g` has order M, so `ρ` is the action of `g`"; §3.5 repeats it. This is false:
`g` is primitive in GF(q²), so `orderOf g = q²−1`; the paper itself writes `C = ⟨g^M⟩` and
`C = ⟨g^48⟩` at q = 25. Hence `i ↦ (z ↦ g^i z)` is not a homomorphism from `ℤ_M` (at q = 25 it fails at
a = b = 24, since g⁴⁸ ≠ 1), and the `D_i` are cosets of `C`, not of `g`.

*Why the theorem still applies.* Because (q+1)/2 is odd, `gcd(M,(q+1)/2) = 1`; by CRT take `u ≡ 1
(mod M)`, `u ≡ 0 (mod (q+1)/2)` (u = 481 at q = 25). Then `g^u` has order M, `ρ(i) = (z ↦ g^{ui}z)` is a
`ℤ_M`-action with `ρ(i)D₀ = D_i`, and `g^{ut}L₀ = g^t·c·L₀` for `c ∈ C`, so C-invariance of K gives
`|g^{ut}L₀ ∩ K| = |g^tL₀ ∩ K|`.

*Repair (applied to §2.3 and §3.5).* Say: "ρ is the action of `g^u`, the element of order M in the
coset `gC`; since K is C-invariant, `|g^{ut}L₀ ∩ K| = |g^tL₀ ∩ K|`." No theorem changes.

**F2. "The reformulation" is not machine-checked; one counting identity is.** The Abstract
("We machine-check the reformulation"), §5 ("first machine-checked statement of the cyclic
reformulation") and §4.3 ("the step on which … the searches rest") all claim more than the tree
contains: regularity, the orbit representatives, part (b) and the "iff" of Lemma 2.4 are absent, and
`q25_line_counts`' docstring asserts "every line is counted once", which no theorem proves.

**F3. §3.5's account of the correlation's hypotheses is wrong in two ways.** `fibre_eq` needs `hρ`
and `hD` and **no** disjointness; `hdisj` is used only in `corr_count`, for `card_biUnion`. And §3.5
omits `hD` altogether, which is a genuine hypothesis (with `D₀ = Ω` all cells coincide and the right
side is `|I|·|L|`). Repair: "the fibre identity needs `hρ` and `hD`; the sum needs `hdisj`."

**F4. "Proper" is not made explicit anywhere in Lean, and it is more than 0 < m. [controller:
verified]** No Lean theorem carries `0 < m`. §3.5's "the formal development made it explicit rather
than folding it into the definition" is therefore false as written. Also "both proper" means
`0 < m` **and** `n < q`: by `singleton_zero_one` and `isOfType_compl`, the complement of a singleton
has type `(q−1, q)`, which has `m > 0` and is not a proper two-intersection set.

**F5. `card_B` assumes the substantive half of the step it is cited for.** `hsum`
(`q|I| = Mm + s|B|`) is the paper's "Summing over t"; `hI` (`|I| = q−2`) is also assumed, though it
follows from `0 ∈ K`, the size equation and integrality. Only the final cancellation is checked.
Arithmetic check at q = 25: 25·23 = 575 = 48·10 + 5·19; from Tables 2–3, Σa = 299 = 23·13,
Σb = 138 = 23·6, ΣF = 575.

**F6. `delta_identity` is not "the difference identity".** It is the polynomial factorisation inside
the last display. The paper should call it that in §1.2 and §2.5.

**F7. Bookkeeping.** `shift` is listed among the four definitions but supports no theorem; §1.2's
list names "a point–line system", which is not a declaration (it is the variables `P`, `L`, `mem`),
and omits `lineCard` and `shift`; the `Counts.lean` docstrings cite "§2.6" for Proposition 2.6, which
is §2.5; and the §4.2 axiom row's second half is wrong (see the controller section).

**F8. Arithmetic outside Lean: no errors found.** Re-derived: 390/260/650; 1+260+39 = 300; the ten
paired ellipse indices and the three unpaired 14, 30, 46; 2496 = 624·4 and 96 + 3·192 = 672;
|AΓL(2,25)| = 468 000 000 = 2⁸3²5⁶13; |AΓL(2,49)| = 2¹⁰3²5²7⁶; |AΓL(2,81)| = 2¹¹3¹²5²41;
a+2b = F in every row of Tables 2–3 with 19 entries equal to 15.

## Hypotheses the prose does not state

| Lean hypothesis | in | true in the paper's setting? | in the prose? | in §3.5? |
|---|---|---|---|---|
| `hline : ∀ℓ, lineCard ℓ = q` | `isOfType_compl` | Yes (lines of AG(2,q)). | §2.1. | yes |
| `hon`, `hoff` | `singleton_zero_one` | Yes in any plane of order ≥ 2. | not stated ("in every order"). | **no** |
| `hρ` | `fibre_eq`, `corr_count` | Yes for `g^u`; **false** for the action of `g` the prose names (F1). | stated, false justification. | yes, wrong justification |
| `hD` | `fibre_eq`, `corr_count` | Yes with `g^u`, since `g^{ui}C = g^iC`. | only via the definition of D_i. | **no** |
| `hdisj` | `corr_count` | Yes: the D_i are the M distinct cosets of C. | hidden in the definition. | yes, misattributed (F3) |
| 0 ∉ ρt·L, 0 ∉ D_i | applying `corr_count` to K | Yes. | implicit. | **no** |
| `1 ≤ s` | `card_B` | Yes (s = √q ≥ 3). | implicit. | **no** |
| `q = s²`, `2m+s = q` | `card_B` | Yes, standing notation of §2.3. | hidden in notation. | yes |
| `|I| = q−2` | `card_B` | Yes, but only via 0 ∈ K, the size equation and integrality. | used, never derived. | **no** |
| `hsum` | `card_B` | Yes; it is the summation of F. | a proof step. | **no** — the most substantive omission |
| properness `0<m` **and** `n<q` | none | needed for Tallini Scafati; used by no Lean theorem. | "proper". | partly, and wrongly (F4) |

## Controller corrections and re-run evidence

**[controller] 1 — the axiom row of §4.2 is wrong, and the auditor's suspicion is confirmed.**
Opus flagged that "the six arithmetic lemmas use `propext` (and `Quot.sound`) only" cannot be
confirmed from source and is doubtful for `card_B`. I re-ran `lake env lean checks_Axioms.lean` on
jack (2026-12-03) on the pin tree. The output:

```
filter_meetCount_eq_inter, meetCount_le_lineCard, meetCount_singleton, isOfType_compl,
singleton_zero_one, image_inter_perm, fibre_eq, corr_count, corr_count_kernel, card_B
    → [propext, Classical.choice, Quot.sound]
delta_identity              → [propext, Quot.sound]
q25_line_counts, q25_size, normaliser_orbits, q25_B → [propext]
```

So **`card_B` uses `Classical.choice`**, and the correct statement is "the five closed arithmetic
facts use `propext` (and `Quot.sound` for `delta_identity`) only; `card_B` is on the three standard
axioms". All fifteen theorems are on the three standard axioms, as the row's first half says. The
row was corrected in §4.2.

**[controller] 2 — 19 declarations, not 20.** The brief said "20 declarations"; the tree has 19
(`grep -cE '^(theorem|def)'` over the three modules), matching §1.2/§4.2 of the paper. The 20th row
above is the root module, which declares nothing.

**[controller] 3 — F1 is independently confirmed by the Layer-13 comparator.** Astra 6.2, working
from the prose side, recorded the same defect ("real assumes a `ZMod M` action on POINTS … g has
order q²−1, not M"). Two models with disjoint information found it; it is not an artefact.

## What this layer changes in the paper

F1, F3 and F4 are false or misleading sentences about the formalisation and are corrected in the
text (§2.3, §3.5), with the §4.2 axiom row. F2 and F6 need the wording narrowed; the exact
replacements are in `RECONCILIATION.md` (R2, R4). F5 and F7 are wording/anchoring issues in §1.2
(also in the reconciliation note). No mathematics is touched.
