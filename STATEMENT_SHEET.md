# Statement sheet — Paper A, one row per numbered statement

The verdict is about **Lean formalisation of the statement**, not about whether the statement is
true. "yes" = the statement, as it appears in the paper, is a theorem of the Lean tree in
`lean/`; "partly" = a named part of it is formalised and the rest is not; "no" = not formalised,
with the reason. Every "partly" or "no" that matters for the paper's claims is stated in §1.3,
§4.2 or §4.3 of the paper.

The tree: `TwoInt/Defs.lean` (definitions and the complement/singleton facts),
`TwoInt/Cyclic.lean` (the correlation count), `TwoInt/Counts.lean` (the arithmetic).
Pin in `lean/PIN.txt`; build and axiom evidence in `VERIFICATION_EVIDENCE.txt`. Layers 13–15
(2026-12-03) audited this sheet against the prose and the development: see `layers/README.md`. They
confirm every "partly"/"no" row and add one correction — no Lean statement carries "proper", and
properness means `0 < m` **and** `n < q` (§3.5).

| # | Statement (paper numbering) | Formalisable | Reason | Lean statement |
|---|---|---|---|---|
| D1 | Definition: a set of type (m,n) in a point–line system (both values occur, m < n) | **yes** | purely combinatorial; no field needed | `TwoInt.IsOfType` (`TwoInt/Defs.lean:32`) |
| D2 | Definition: the intersection number of a line with a set | **yes** | finite count | `TwoInt.meetCount`, `TwoInt.lineCard` |
| F1 | §2.1 (unnumbered): the complement of a set of type (m,n) is of type (q−n,q−m) | **yes** | needs only "every line has q points" | `TwoInt.isOfType_compl` |
| F2 | §1: a singleton has type (0,1) in every order | **yes** | shows "proper" is a hypothesis, not a consequence | `TwoInt.singleton_zero_one` |
| 1.1(a) | AG(2,25) contains sets of type (10,15) of sizes 300 and 325 | **partly** | the witness is a computation over GF(625); the type predicate and the arithmetic of 300 are formalised, the witness and the line counts are not | arithmetic: `TwoInt.q25_size`, `TwoInt.q25_line_counts`; witness: not formalised |
| 1.1(b) | exactly eight classes under AΓL(2,25), with stabiliser orders 26,13,13,13 | **no** | exhaustive enumeration of 1344 sets + nauty canonical forms; the classification is computation | — |
| 1.1(c) | exactly four classes under AΓL(2,49) | **no** | same, one exhaustive method | — |
| 1.1(d) | at least 25 inequivalent sets at q=81, none published-equivalent | **no** | CP-SAT enumeration + nauty; a search result, not a proof | — |
| 2.4(a) | GF(q²)* acts regularly on the lines not through 0, and |g^t L₀ ∩ K| = Σ_{i∈I} c_{i−t} | **partly** | the counting identity is formalised for an abstract cyclic action; the regularity of the GF(q²)* action and the concrete identification of the cells with the D_i are not | `TwoInt.corr_count`, `TwoInt.corr_count_kernel`, `TwoInt.fibre_eq` |
| 2.4(b) | the line through 0 meets D_i in one point iff i ≡ k mod 2, so the count is 1+|I_k| | **no** | needs the multiplicative structure of GF(q²) and the description of the lines through 0 | — |
| 2.4 (consequence) | K is of type (m,n) iff {|I₀|+1,|I₁|+1} ⊆ {m,n} and F(t) ∈ {m,n} for all t | **partly** | definitional once the two line families are enumerated; the enumeration is 2.4(a)+(b), so it inherits their status | reduces to `TwoInt.IsOfType` + 2.4(a),(b) |
| 2.5(a) | c_j ∈ {0,1,2}; (q+1)/2 ones, (q−1)/4 twos | **partly** | c_j ≤ 2 is a quadratic-root bound and is formalisable (Mathlib has `Polynomial.card_roots`); the exact counts need the quadratic-character count of GF(q), which is not in Mathlib in this form | not formalised (would need `Polynomial.card_roots` + a Legendre-symbol count) |
| 2.5(b) | ĉ(0)=q, |ĉ(M/2)|=1, |ĉ(k)|=s otherwise | **no** | multiplicative characters of GF(q²), Gauss sums over GF(q²)/GF(q); Mathlib has Gauss sums only for Dirichlet characters and Legendre symbols | — |
| 2.6 | Fourier duality: |B| = q−s−1 and |Î(k)|=|B̂(k)| off {0,M/2}; Δ identity | **partly** | the two arithmetic steps are formalised; the convolution identity F̂ = Î·ĉ(−·) and the input |ĉ(k)|=s are not | `TwoInt.card_B` (`TwoInt/Counts.lean:16`), `TwoInt.delta_identity` |
| 2.7 | S ∩ GF(q²)* = C; if S ≠ C then λK is σ-invariant | **no** | needs |AΓL(2,q)|, Sylow theory inside a matrix group, Hilbert 90 over GF(q²) | — |
| 3.1 | K₁ is of type (10,15); 390/260; complement; stabiliser D₁₃ | **partly** | the four counts are formalised as arithmetic; the kernel table and the nauty stabiliser are not | `TwoInt.q25_line_counts`, `TwoInt.q25_size` |
| 3.2 | σ is an affine reflection; the parity split of the lines through the centre | **no** | needs the coordinate model of AG(2,25) | — |
| 3.3 | every subgroup of order 13 of AΓL(2,25) is conjugate to C | **partly** | Sylow's theorem is in Mathlib; the missing step is |AΓL(2,25)| = 2⁸·3²·5⁶·13, a computation over GL(2,25) | not formalised |
| 3.4 | exactly 1344 C-invariant sets, 672 of size 300 and their complements | **no** | exhaustive enumeration (two methods, agreement recorded) | — |
| 3.5 | exactly four classes at q=49, 1536 C-invariant sets | **no** | exhaustive meet-in-the-middle enumeration | — |
| 3.6 | no set of type (3,6) in AG(2,9) is invariant under the order-5 subgroup | **no** | exhaustive search | — |
| §3.4 | q=81: ≥25 inequivalent sets; published sets have stabiliser 6 | **no** | CP-SAT + nauty | — |
| §3.4 | heuristic estimate N_heur(q) | **no** | a numerical estimate; the paper says it is no proof | — |
| §3.6 | no strongly regular graph; projective closure; higher dimensions | **no** | computation and literature | — |
| §3.2 | normaliser orbit sizes 96 = 2496/26, 192 = 2496/13 | **yes** (arithmetic) | closed integer arithmetic | `TwoInt.normaliser_orbits` |

## Statements the brief named that are not in the revised paper

* **"the order-3 obstruction"** — not a statement of the revised Paper A. It was a claim of the
  superseded consolidated draft (its Propositions 7.1 and 8.2), and the revision removed it; the
  remaining order-3 material is in the companion paper (Paper B), where a collineation of order 3
  is used *constructively*. No row is given for it, and the paper does not mention it.
* **"the normaliser and orbit-count argument used for the 8 AΓL / 16 AGL class counts"** — the
  argument is §3.2 of the paper (after Table 4); its arithmetic is `TwoInt.normaliser_orbits`, the
  group-theoretic identification is not formalised (row 3.3 and the paragraph after Table 4).

## What "partly" means for the paper's claims

Three claims are safe as written because the formalised part is exactly the part the claim rests
on: the definition of type (§1.3, D1–D2), the complement and singleton facts (F1–F2), and the
arithmetic of §2.1/§3.1. Everything the paper calls a *classification* is outside the Lean tree,
and §4.3 says so in one paragraph rather than leaving the reader to infer it.
