## 1. Declaration table

The tree contains **19** declarations: 4 `def` and 15 `theorem`. This matches the paper's own count in §1.2 and §4.2. The brief asked for 20 rows. The 20th row below is the root module `TwoInt.lean`, which consists only of three `import` lines and declares nothing. No declaration is missing; the "20" in the brief is an over-count.

| # | declaration | paper claim (locus) | Lean statement in one line | verdict | witness / reason |
|---|---|---|---|---|---|
| 1 | `TwoInt.meetCount` (def) | "the intersection number of a line with a set" (§1.2; Defs.lean) | `|{p : mem p L ∧ p ∈ K}|` over a `Fintype` of points | EQUIVALENT | This is \|ℓ ∩ K\|. It works over an arbitrary incidence relation, which is a harmless generalisation. |
| 2 | `TwoInt.lineCard` (def) | implicit: "every line has q points" (§2.1, last paragraph) | `|{p : mem p L}|` | EQUIVALENT | This is \|ℓ\|. §1.2's list of definitions omits it. |
| 3 | `TwoInt.IsOfType` (def) | "every line meets K in m or in n points, with m < n, and both values occur" (§1.1); `Defs.lean:32` | `m < n ∧ ∀ℓ, meet = m ∨ meet = n ∧ ∃ℓ, meet = m ∧ ∃ℓ, meet = n` | EQUIVALENT | Matches the §1.1 definition exactly. The locus `Defs.lean:32` is correct. It does not encode "proper"; §3.5 says so, and see F4. |
| 4 | `TwoInt.shift` (def) | listed as one of the "four definitions" (§4.2) | `shift ρ t s = s.image (ρ t)` | EQUIVALENT | This is ρ(t)·S. It is **dead code**: no theorem uses it, because `corr_count` writes `L.image (ρ t)` directly. |
| 5 | `TwoInt.filter_meetCount_eq_inter` | auxiliary (no prose counterpart) | `filter (mem p L ∧ p ∈ K) = filter (mem p L) ∩ K` | EQUIVALENT | Auxiliary rewriting lemma; true. |
| 6 | `TwoInt.meetCount_le_lineCard` | auxiliary | `meetCount K ℓ ≤ lineCard ℓ` | EQUIVALENT | This is \|ℓ∩K\| ≤ \|ℓ\|; true. |
| 7 | `TwoInt.isOfType_compl` | "if every line has q points and K has type (m,n), then the complement of K has type (q−n, q−m)" (§2.1 end; §1.2) | `(∀ℓ, lineCard ℓ = q) → IsOfType K m n → IsOfType (univ \ K) (q−n) (q−m)` | EQUIVALENT | ℕ-truncated subtraction is harmless, because n ≤ q follows from the existence of an n-line. At q = 25, (q−n, q−m) = (10, 15), so the type is self-complementary as §2.1 says. The line-size hypothesis is stated in §2.1 and in §3.5. |
| 8 | `TwoInt.meetCount_singleton` | auxiliary (behind §1.1 "a singleton has type (0,1)") | `meetCount {p} ℓ = if mem p ℓ then 1 else 0` | EQUIVALENT | Auxiliary; true. |
| 9 | `TwoInt.singleton_zero_one` | "a singleton has type (0, 1) in every order" (§1.1; §1.2) | `(∃ℓ, p ∈ ℓ) → (∃ℓ, p ∉ ℓ) → IsOfType {p} 0 1` | STRONGER | Holds in any incidence structure. The two hypotheses are exactly what is needed: if p lies on no line, only value 0 occurs. Both hold in every affine or projective plane of order ≥ 2. The prose does not state them; see §4 below. |
| 10 | `TwoInt.image_inter_perm` | auxiliary | `e '' s ∩ e '' u = e '' (s ∩ u)` for a permutation e | EQUIVALENT | Auxiliary; true. |
| 11 | `TwoInt.fibre_eq` | "$g^tL_0 \cap D_i = g^t(L_0\cap D_{i-t})$" (§2.3 proof of Lemma 2.4(a)) | under `hρ` and `hD` only: `ρt·L ∩ D i = ρt·(L ∩ D(i−t))` | EQUIVALENT | Faithful to the sentence. It does **not** use `hdisj`, which contradicts §3.5's claim that "the proof of the fibre identity fails without" both `hρ` and `hdisj` (F3). |
| 12 | `TwoInt.corr_count` | Lemma 2.4(a): GF(q²)* acts regularly on the q²−1 lines not through 0, the C-orbits are represented by $g^tL_0$, and $\|g^tL_0\cap K\| = \sum_{i\in I}c_{i-t}$ (§2.3; §1.2 "correlation formula"; `Cyclic.lean:51`) | `hρ` (ρ a hom ℤ/M → Perm Ω), `hD` (D i = ρ i·D 0), `hdisj` ⊢ `|ρt·L ∩ ⋃_{i∈I} D i| = Σ_{i∈I} |L ∩ D(i−t)|` | WEAKER | (i) The regularity clause and the orbit-representative clause of 2.4(a) are absent. (ii) The union omits the point 0 of K. (iii) 2.4(b) and the "Consequently … iff" reformulation are absent. (iv) The instantiation the paper names, "ρ is the action of g", does **not** satisfy `hρ`: g has order q²−1, not M. At q = 25, g⁴⁸ generates C ≠ 1. See F1. The statement itself is true and the locus `:51` is correct. |
| 13 | `TwoInt.corr_count_kernel` | "the same count in the paper's notation, $c_j = \|L\cap D_j\|$" (docstring; §4.2) | identical to 12 with the index written `0 − (t − i)` | WEAKER | Same as 12. It is a pure reindexing (`i − t = 0 − (t − i)`). No kernel `c` is introduced, so it adds nothing to `corr_count`. |
| 14 | `TwoInt.card_B` | "the step from \|I\| = q−2 to \|B\| = q−s−1" (§1.2; §2.5; `Counts.lean:16`) | `1 ≤ s, q = s², 2m+s = q, I = q−2, qI = 2(q−1)m + sB ⊢ B = q−s−1` over ℤ | WEAKER | Checked: sB = q(q−2) − (q−1)(q−s) = qs − q − s = s(s²−s−1) when q = s². The conclusion is true and every hypothesis is needed. But the paper's step "Summing over t gives q\|I\| = Mm + s\|B\|" is **assumed** as `hsum`, not proved. Only the final cancellation is checked. Locus `:16` correct. |
| 15 | `TwoInt.delta_identity` | "the difference identity" (§1.2; §2.5): Δ_I(u) − Δ_B(u) = s−1 (u even), s−2 (u odd) | `(s²−2)² − (s²−s−1)² = (s−1)(s+1)(2s−3)` for all s ∈ ℤ | OTHER | This is only the auxiliary factorisation used inside the last display (true: the difference of squares gives (s−1)(2s²−s−3)). It is not the Δ identity, and not the division step yielding (2s−3)/2 ± 1/2. The docstring's "= s²−1-weighted form" is garbled. |
| 16 | `TwoInt.q25_line_counts` | "29·13+13 = 390, 19·13+13 = 260 … 390+260 = 650" (§1.2; §3.1) | `29*13+13 = 390 ∧ 19*13+13 = 260 ∧ 390+260 = 650` | EQUIVALENT | Checked: 377+13 = 390, 247+13 = 260, 650 = q²+q. It is closed arithmetic with no geometric content, as the paper says. The docstring's "every line is counted once" is not proved. |
| 17 | `TwoInt.q25_size` | "1 + 10·26 + 3·13 = 300" (§1.2; §3.1) | `1 + 10*26 + 3*13 = 300` | EQUIVALENT | Checked: 1 + 260 + 39 = 300. |
| 18 | `TwoInt.normaliser_orbits` | "2496/26 = 96 and 2496/13 = 192" (§1.2; §3.2) | `2496 / 26 = 96 ∧ 2496 / 13 = 192` in ℕ | EQUIVALENT | Checked: 26·96 = 13·192 = 2496 = 624·4. ℕ floor division does not assert divisibility, but the division is exact here. Also 96 + 3·192 = 672. |
| 19 | `TwoInt.q25_B` | \|B\| = 19 at q = 25 (§4.2 "four closed arithmetic facts"; not in §1.2's list) | `(25:ℤ) − 5 − 1 = 19` | EQUIVALENT | Checked; it agrees with the 19 entries F = 15 in Tables 2–3. |
| 20 | `TwoInt.lean` (root) | "plus the root module" (§4.2) | three `import`s, no declarations | n/a | Not a declaration. Listed only to reach the requested 20 rows. |

## 2. Counts

**EQUIVALENT 14 · WEAKER 3 · STRONGER 1 · OTHER 1 · NONSTANDARD 0** (19 declarations; root module n/a).

## 3. Findings

**F1. The advertised instantiation of `corr_count` fails its own hypothesis `hρ`.**
- **What the paper says.** §2.3 says: "The paper's `g` has order $M$, so `ρ` is the action of `g`". §3.5 repeats: "The paper's $g$ has order $M = 2(q-1)$ and the $D_i$ are its cosets, so the action of $g$ factors through $\mathbb{Z}_M$."
- **Why this is false.**
  - $g$ is a primitive element of GF$(q^2)$, of order $q^2-1$.
  - The paper itself writes $C = \langle g^M\rangle$ (proof of Lemma 2.5(b)) and $C = \langle g^{48}\rangle$ of order 13 (§3.1). So $g^M \neq 1$.
  - Hence $i \mapsto (z\mapsto g^{\mathrm{val}\,i}z)$ is not a homomorphism from $\mathbb{Z}_M$. At $q = 25$ it fails at $a = b = 24$, because $g^{48}\neq 1$.
  - The $D_i$ are cosets of $C$, not "cosets of $g$".
- **Why the theorem still applies.** Because $(q+1)/2$ is odd, $\gcd(M,(q+1)/2) = 1$ and GF$(q^2)^* \cong \mathbb{Z}_M\times C$.
  - Take $u \equiv 1 \pmod M$ and $u \equiv 0 \pmod{(q+1)/2}$; at $q = 25$, $u = 481$.
  - Then $\rho(i) = (z\mapsto g^{ui}z)$ is a $\mathbb{Z}_M$-action (since $g^u$ has order $M$) with $\rho(i)D_0 = D_i$.
  - $g^{ut}L_0$ lies in the $C$-orbit of $g^tL_0$, so $C$-invariance of $K$ transfers the count.
- **Repair.** Both sentences should be rewritten to say: "ρ is the action of $g^u$, the element of order $M$ in the coset $gC$; since $K$ is $C$-invariant, $|g^{ut}L_0\cap K| = |g^tL_0\cap K|$." The paper's claim that the formal statement is "in the abstract form in which the paper uses it" is false as written, and true only after this repair.

**F2. "The reformulation" is not machine-checked; only one counting identity is.**
- **What is overclaimed.**
  - The abstract: "We machine-check the reformulation".
  - §5: "first machine-checked statement of the cyclic reformulation".
  - §4.3: "the step on which … the exhaustive searches … rest".
- **What Lemma 2.4 actually contains, and what Lean has of it.**
  - (a) Regularity of GF$(q^2)^*$ on lines not through 0, and the $g^tL_0$ as orbit representatives: not in Lean.
  - The count: in Lean as `corr_count`, without the point 0.
  - (b) Lines through 0: not in Lean.
  - The final "$K$ is of type $(m,n)$ iff $\{|I_0|+1,|I_1|+1\}\subseteq\{m,n\}$ and $F(t)\in\{m,n\}$": not in Lean.
- **Why it matters.** The searches use the iff, and the orbit count "every orbit consists of 13 lines" uses regularity. The docstring of `q25_line_counts` asserts "every line is counted once", which no theorem proves.
- **Repair.** These sentences should say: "We machine-check the correlation count of Lemma 2.4(a) for an abstract cyclic action; regularity, part (b) and the equivalence are not formalised."

**F3. §3.5's account of the hypotheses of the correlation is wrong in two ways.**
- **Wrong attribution.** It says the fibre identity "fails without" `hρ` and `hdisj`. But `fibre_eq` takes `hρ` and `hD` and no disjointness. `hdisj` is used only in `corr_count`, for `card_biUnion`.
- **Omission.** It omits `hD` (each $D_i = \rho(i)D_0$) altogether.
  - `hD` is a genuine hypothesis, not a consequence.
  - Disjointness is also genuinely needed in `corr_count`. With $D_0 = \Omega$, all cells equal $\Omega$, and the right side is $|I|\cdot|L|\neq|L|$.
  - In the paper's setting `hD` holds only with the ρ of F1. With ρ = "multiplication by $g^{\mathrm{val}\,i}$" it holds trivially but `hρ` fails.
- **Repair.** The paragraph should read: "the fibre identity needs `hρ` and `hD`; the sum needs `hdisj`. With ρ as in F1 all three hold, the last because the $D_i$ are the $M$ distinct cosets of $C$, of index $(q^2-1)/((q+1)/2) = M$."

**F4. "Proper" is not made explicit anywhere in Lean, and it is more than 0 < m.**
- **No Lean hypothesis carries it.** §3.5 says "the formal development made it explicit rather than folding it into the definition". No Lean theorem has a hypothesis $0<m$ (or $n<q$); the development simply never states a result that needs properness. The sentence should say that properness is absent from the formal development, not made explicit.
- **0 < m is not enough.** "Both intersection numbers proper" (cf. §2.1's $0<m<n<q$) also requires $n<q$.
  - Witness: the complement of a singleton.
  - By `singleton_zero_one` and `isOfType_compl` it has type $(q-1,q)$, which has $m>0$.
  - It is still not a proper two-intersection set.
- **Repair.** §3.5 should say that "proper" means $0<m$ and $n<q$.

**F5. `card_B` assumes the substantive half of the step it is cited for.**
- **What the paper claims.** §1.2 calls it "the step from |I| = q−2 to |B| = q−s−1".
- **What is assumed rather than proved.**
  - `hsum`, i.e. $q|I| = Mm+s|B|$, is the paper's "Summing over $t$". That summation uses $\sum_j c_j = q$ (the $L_0\cap D_j$ partition $L_0$, since $0\notin L_0$) and $F\in\{m,m+s\}$.
  - `hI` ($|I| = q-2$) is also assumed. It follows from $0\in K$, $|K| = 1+|I|(q+1)/2\in\{(q^2\pm q)/2\}$ and integrality: $(q^2+q-2)/(q+1)$ is not an integer, while $(q^2-q-2)/(q+1) = q-2$.
- **What is checked.** Only the final cancellation by $s$.
- **Arithmetic check.** At $q = 25$: $25\cdot23 = 575 = 48\cdot10+5\cdot19$. From Tables 2–3, $\sum a = 299 = 23\cdot13$, $\sum b = 138 = 23\cdot6$, and $\sum F = 575$.
- **Repair.** The paper should say "the final arithmetic step, given the summation identity".

**F6. `delta_identity` is not "the difference identity".**
- **What the paper means.** In §2.5 and the §5 table, "the difference identity" is "$\Delta_I(u)-\Delta_B(u) = s-1$ (even $u$), $s-2$ (odd $u$)".
- **What Lean proves.** Only $(s^2-2)^2-(s^2-s-1)^2 = (s-1)(s+1)(2s-3)$. This is a ring identity, used inside the last display.
- **Arithmetic check of the paper's display.**
  - With $M = 2(s^2-1)$, $|\hat I(M/2)|^2-|\hat B(M/2)|^2 = s^2-1$ gives $(2s-3)/2+(-1)^u/2$.
  - At $q = 25$, $u = 0$: $|I|-|B| = 23-19 = 4 = s-1$.
- **Minor inconsistency.** §3.5 says the identity "needs $q=s^2$". §2.5 says it "holds for every integer $s$". The Lean form has $q$ substituted, so no $q=s^2$ hypothesis exists.
- **Repair.** §1.2 and §2.5 should say "the polynomial factorisation used in the last display of the proof".

**F7. Bookkeeping claims that should be corrected.**
- `shift` is listed as one of four definitions but supports no theorem.
- §1.2's definitions list names "a point–line system", which is not a Lean declaration (it is the variables `P`, `L`, `mem`). The same list omits `lineCard` and `shift`.
- Docstrings cite "§2.6" for Proposition 2.6, which is in §2.5.
- The §4.2 axiom row says each theorem uses `propext, Classical.choice, Quot.sound` and in the same cell says "the six arithmetic lemmas use `propext` (and `Quot.sound`) only". The second half cannot be confirmed from source. It is doubtful for `card_B`: `nlinarith`/`linarith` and `mul_left_cancel₀` usually pull in `Classical.choice`. The `#print axioms` output should be quoted, not paraphrased.
- The loci `Defs.lean:32`, `Cyclic.lean:51` and `Counts.lean:16` are correct.
- The count of 19 declarations is correct.

**F8. Checked arithmetic outside Lean: no errors found.**
- Line counts and orbit sizes:
  - 390 and 260 lines: correct.
  - 650 = $q^2+q$: correct.
  - The two 13-orbits of lines through 0: $g^{48}$ shifts the direction index by $22$ in $\mathbb{Z}_{26}$.
  - 1 + |I₀| = 10 and 1 + |I₁| = 15, with $|I_1| = 23$ (9 even, 14 odd).
- Size of $K_1$ and its ellipse decomposition:
  - 300 = 1 + 260 + 39.
  - The ten ellipse pairs $j, j+24$ are all in $I_1$; 14, 30 and 46 are unpaired.
  - Their norms are $h^6\langle h^8\rangle$.
- Normaliser and group orders:
  - 2496 = 624·4.
  - 96 and 192 are correct, with $96+3\cdot192 = 672$.
  - $|\mathrm{A\Gamma L}(2,25)| = 468\,000\,000 = 2^8 3^2 5^6 13$.
  - $|\mathrm{A\Gamma L}(2,49)| = 2^{10}3^25^27^6$.
  - $|\mathrm{A\Gamma L}(2,81)| = 2^{11}3^{12}5^241$, using $|\mathrm{Aut\,GF}(81)| = 4$.
- Tables 2–3: $a+2b = F$ in every row checked, and there are 19 entries equal to 15.
- Duality counts:
  - $q-s-1 = 19$ at $q = 25$.
  - Lemma 2.5(a) totals: $(q+1)/2 + 2\cdot(q-1)/4 = q$.

## 4. Hypotheses the prose does not state

| Lean hypothesis | in | true in the paper's setting? | prose | in §3.5? |
|---|---|---|---|---|
| `hline : ∀ℓ, lineCard ℓ = q` | `isOfType_compl` | Yes: lines of AG(2,q) have q points. | Stated in §2.1. | Yes. |
| `hon`, `hoff` (p on some line, off some line) | `singleton_zero_one` | Yes in any plane of order ≥ 2: q+1 lines pass through p, and a parallel to one of them misses p. | Not stated ("in every order"). | **No.** |
| `hρ` (ρ a hom $\mathbb{Z}_M$ → Perm Ω) | `fibre_eq`, `corr_count` | Yes for ρ(i) = mult. by $g^{ui}$; **false** for the action of $g$ that the prose names (F1). | Stated, with a false justification. | Yes, with a wrong justification. |
| `hD` (D i = ρ(i)·D 0) | `fibre_eq`, `corr_count` | Yes with the ρ of F1, since $g^{ui}C = g^iC$. | Supplied only by the definition $D_i = g^iC$. | **No.** |
| `hdisj` (cells pairwise disjoint) | `corr_count` | Yes: the $D_i$ are the M distinct cosets of C. | Hidden in the definition of $D_i$. | Yes, but wrongly attributed to the fibre identity (F3). |
| 0 ∉ ρt·L and 0 ∉ any cell (the union omits $\{0\}$ of K) | applying `corr_count` to K | Yes: $L_0$ misses 0, multiplication fixes 0, and $0\notin D_i$. | Implicit. | **No.** |
| `hs : 1 ≤ s` (used as s ≠ 0) | `card_B` | Yes: s = √q ≥ 3. | Implicit. | **No.** |
| `hq : q = s*s`, `hmn : 2m+s = q` | `card_B` | Yes: standing notation of §2.3. | Hidden in notation. | Yes. |
| `hI : I = q−2` | `card_B` | Yes, but only via $0\in K$, the size equation and integrality (F5). | Used ("with \|I\| = q−2") but never derived. | **No.** |
| `hsum : qI = 2(q−1)m + sB` | `card_B` | Yes: it is the summation of $F$, using $\sum c_j = q$ and $F = m+s\mathbf 1_B$. | Stated as a proof step; **assumed** in Lean (F5). | **No.** This is the most substantive omission. |
| properness $0<m$ **and** $n<q$ | none (no Lean statement carries it) | Needed for Tallini Scafati; not used by any Lean theorem. | "proper" (§1.1, §2.1). | Partly: §3.5 lists only $0<m$ and wrongly says Lean makes it explicit (F4). |