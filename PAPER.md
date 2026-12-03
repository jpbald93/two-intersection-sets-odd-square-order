# Two-intersection sets of odd square order: affine constructions, classifications, and a Lean 4 cyclic reformulation

*Final version, 2026-12-03. The Lean development is pinned at commit `bedd20f80371` (Lean 4.33.1,
Mathlib `0df444a360`); the public repository, the verification record and the reports of the layer
13–15 audit and of an independent review are at
https://github.com/jpbald93/two-intersection-sets-odd-square-order.*

## Abstract

A set of points of an affine plane is of type (m, n) if every line meets it in exactly m or exactly n
points and both values occur. In AG(2, q) with q odd a set with both intersection numbers proper can
exist only when q is a square, and the numbers are then ((q − √q)/2, (q + √q)/2). To our knowledge
every example published so far has q a power of 3. We construct sets of type (10, 15) in AG(2, 25)
and of type (21, 28) in AG(2, 49) as unions of cosets of the subgroup of order (q + 1)/2 of the
multiplicative group of GF(q²), possibly together with the origin, and we classify such sets: up to AΓL(2, 25) there are exactly eight
sets of type (10, 15) admitting a collineation of order 13, and up to AΓL(2, 49) exactly four sets of
type (21, 28) admitting a collineation of order 25. The same method gives at least 25 inequivalent
sets of type (36, 45) in AG(2, 81); the two plane sections of §3.4, which are how the published examples enter the comparison, have
stabiliser of order 6, so none of the 25 is equivalent to either of them. A cyclic reformulation turns the problem into a
correlation of one integer sequence, and a Fourier duality constrains every solution. We machine-check
the definitions, the counting identity behind the reformulation, and the arithmetic of the duality in
Lean 4 with Mathlib. The classifications themselves are exhaustive computation, not proof, and the
paper separates the two throughout.

## 1. Introduction

### 1.1 The theorem

Let π be an affine or projective plane of order q. A set K of points of π is a *set of type (m, n)*,
or a *two-intersection set*, if every line meets K in m or in n points, with m < n, and both values
occur. Two-intersection sets in projective planes are plentiful: unitals, Baer subplanes, maximal arcs
and many sporadic examples [Penttila–Royle 1995]. In affine planes of odd order the situation is very
different. Tallini Scafati [1981] showed that a set of type (m, n) in AG(r, q), q odd, with both
intersection numbers proper requires q to be a square, and the numbers are then ((q − √q)/2, (q + √q)/2); see
also [Durante 2014]. The hypothesis that both numbers be proper is essential: a singleton has type
(0, 1) in every order.

Examples are scarce. Penttila and Royle [1995] found two inequivalent sets of type (3, 6) of size 36 in the
affine planes of order 9 by computer, and their complements of size 45. Rodgers [2013] found an example in AG(2, 81) via Cameron–Liebler line classes.
Feng, Momihara and Xiang [2015], and independently De Beule, Demeyer, Metsch and Rodgers [2016],
constructed an infinite family in AG(2, $3^{2e}$). To our knowledge every published example lives in a
plane of order a power of 3, and Rodgers calls affine examples of odd order "extremely scarce"
[2013, 2020].

The purpose of this paper is to give examples in other characteristics and to classify the coset-union
sets at q = 25 and q = 49, the two orders where a complete restricted classification is available. The Cameron–Liebler
line classes and the projective case in dimension three are treated separately and are not part of
this paper.

**Theorem 1.1.**

(a) AG(2, 25) contains sets of type (10, 15) of both admissible sizes, 300 and 325.

(b) Up to AΓL(2, 25) there are exactly eight sets of type (10, 15) in AG(2, 25) admitting a collineation
of order 13: the sets K₁, …, K₄ of Table 4, each of size 300, and their complements. The stabiliser of
K₁ in AΓL(2, 25) is dihedral of order 26, and the stabilisers of K₂, K₃, K₄ have order 13.

(c) Up to AΓL(2, 49) there are exactly four sets of type (21, 28) in AG(2, 49) admitting a collineation
of order 25: two inequivalent sets of size 1176 and their complements, of size 1225. All four have
stabiliser of order 25.

(d) AG(2, 81) contains at least 25 inequivalent sets of type (36, 45) admitting a collineation of order
41. On the identification of §3.4, the published examples at q = 81 (Rodgers' set and the characteristic-3
family) are the two sets in the plane-section form of [Feng–Momihara–Xiang 2015, Theorem 5.3], each
with stabiliser of order 6 in AΓL(2, 81). Since 41 ∤ 6, none of the 25 is equivalent to either set.

Part (a) is proved by explicit construction (§3.1). Using the cyclic reformulation of §2.3, the proof
reduces to 48 short sums of small integers, listed in Tables 2 and 3; given the kernel of §2.4 (listed for $q = 25$ in §3.1) they
can be checked by hand.
Part (b) is an exhaustive computer classification (§3.2). Part (c) is again an exhaustive
classification, and part (d) a computer search (§3.3–§3.4). For part (c) we use the cyclic
reformulation to split the problem into two halves, which makes an exhaustive search without any
solver take about three minutes per normalisation. All the constructions are of the same form: a union of cosets of the
subgroup of order (q + 1)/2 of GF(q²)*, possibly together with 0.

Section 2.3 turns the coset-union problem into a problem about a single explicit integer sequence of
length 2(q − 1), and §2.5 proves a Fourier duality that any solution must satisfy. Sections 3.3 and
3.4 report what this approach gives for larger q. The searches find the examples for q = 49 in
minutes, and for q = 81, where examples are known, they find at least 25 inequivalent classes, all new
relative to the two plane sections of §3.4, on the identification stated there. The time-limited searches returned no witness for q = 121 or
q = 169. The q = 81 test shows that both this negative result and a natural counting heuristic
(Table 6) are weak evidence.

The Cameron–Liebler line classes, Rodgers' construction and the norm plane sections are treated in a
companion paper; the search in PG(3, 9) is recorded in a separate note.

### 1.2 What is formalised

The classifications in Theorem 1.1(b) and (c) rest on exhaustive computation; part (d) is a lower
bound from a stopped enumeration with verified representatives and orbit comparisons. None of these
computational conclusions is certified by the Lean development. What is formalisable, and is
formalised here in Lean 4 with Mathlib, is the layer the computation rests on:

* the definitions — an incidence structure of points and lines (the variables `P`, `L`, `mem`), the
  intersection number of a line with a set (`meetCount`), the number of points on a line (`lineCard`),
  and the predicate "K is of type (m, n)" (`TwoInt/Defs.lean:32`);
* the elementary consequences used in §2 — the complement of a set of type (m, n) is of type
  (q − n, q − m) (`TwoInt.isOfType_compl`), and a singleton has type (0, 1)
  (`TwoInt.singleton_zero_one`);
* the counting identity of the cyclic reformulation, Lemma 2.4(a), in the abstract form in which the
  paper uses it: a cyclic action of order $M$, cells that are translates of one cell, and the count of
  a translate over a union of cells as a correlation of the two incidence sequences
  (`corr_count`, `TwoInt/Cyclic.lean:51`). The regularity of the action, the orbit representatives
  and part (b) are not formalised;
* the arithmetic of the Fourier duality, Proposition 2.6: the final step from |I| = q − 2 to
  |B| = q − s − 1, given the summation identity (`TwoInt.card_B`, `TwoInt/Counts.lean:16`), and the
  polynomial factorisation used in the last display of the proof (`TwoInt.delta_identity`);
* the numbers of §§3.1–3.2 as closed arithmetic: 29·13 + 13 = 390, 19·13 + 13 = 260, 1 + 10·26 + 3·13 =
  300, and the integer quotients 2496/26 = 96 and 2496/13 = 192 for the normaliser orbits
  (`TwoInt/Counts.lean`; stated with division, so exactness is not part of the statement).

Nineteen declarations in three modules, 263 lines; §4.2 records the build and the axioms.

### 1.3 What is not formalised

The classifications of Theorem 1.1(b) and (c), the q = 81 lower bound, the searches for q = 121 and
q = 169, and the heuristic count of Table 6 are computation. They are reproduced from deposited scripts
(§4.1) and are labelled as computation wherever they appear; they are not formalised and no Lean
statement asserts them.

Nor is the field-theoretic input of §2.4 formalised: the kernel values $c_j$ ∈ {0, 1, 2}, their counts
(q + 1)/2 and (q − 1)/4, and the Gauss-sum magnitudes |ĉ(k)| = s. These need the arithmetic of
GF(q²) over GF(q), the quadratic character of GF(q) and a character-sum computation. Mathlib at the
pin has Gauss sums for an arbitrary multiplicative character on a finite commutative ring
(`gaussSum`, `NumberTheory/GaussSum.lean`), and over a finite field the identity
`gaussSum_mul_gaussSum_eq_card`, which together with $g(\chi^{-1},\psi^{-1}) = \overline{g(\chi,\psi)}$
for nontrivial complex-valued characters gives $|G| = \sqrt{q}$; what it does not have is the
evaluation of the sum of Lemma 2.5(b) over the affine line $\iota + \mathrm{GF}(q)$, which needs the
bookkeeping of norms, traces and the induced characters of GF(q²) over GF(q); that would be a
development of its own.

The Fourier duality itself is stated in §2.5 and its arithmetic is machine-checked; neither the cyclic
convolution identity $\hat F(k) = \hat I(k)\,\hat c(-k)$ nor its consequence
$|\hat I(k)| = |\hat B(k)|$ for $k \notin \{0, M/2\}$ is formalised, the latter because it uses the
field-theoretic magnitudes of Lemma 2.5(b).

## 2. Setup and statements

### 2.1 Parameters and the two sizes

Let $K$ be a $k$-set of type $(m,n)$ in AG$(2,q)$ with $0 < m < n < q$. For a point $P$ let $r_P$ be
the number of $n$-lines through $P$. Counting the points of $K - \{P\}$ on the $q+1$ lines through $P$
gives

$$ k - 1 = (q+1)(m-1) + r_P(n-m) \ \ (P \in K), \qquad k = (q+1)m + r_P(n-m) \ \ (P \notin K). $$

Within a parallel class the $q$ lines partition the points, so each parallel class contains exactly
$b = (k - qm)/(n-m)$ lines meeting $K$ in $n$ points. Comparing the two equations shows
$(n-m) \mid q$. Counting pairs of points of $K$ on lines gives the standard quadratic equation
[De Beule–Demeyer–Metsch–Rodgers 2016, Lemma 6.9]

$$ k^2 - k\big(q(n+m-1)+n+m\big) + mnq(q+1) = 0. $$

For $q = s^2$ and $(m,n) = ((q-s)/2, (q+s)/2)$ this becomes $k^2 - q^2 k + q^2(q^2-1)/4 = 0$, so
$k = (q^2 \pm q)/2$. The complement of a set of type $(m,n)$ is a set of type $(q-n, q-m)$, and for
these parameters this is the same type; the two sizes are therefore complementary.

| q | type | sizes | n-lines through P ∈ K / P ∉ K | n-lines per parallel class |
|---|---|---|---|---|
| 25 | (10, 15) | 300 | 13 / 8 | 10 |
| 25 | (10, 15) | 325 | 18 / 13 | 15 |
| 49 | (21, 28) | 1176 | 25 / 18 | 21 |
| 49 | (21, 28) | 1225 | 32 / 25 | 28 |

Table 1. Parameters forced by the two display equations above.

The complement statement is one of the formalised items (`TwoInt.isOfType_compl`), in the form the
paper uses it: if every line has $q$ points and $K$ has type $(m,n)$, then the complement of $K$ has
type $(q-n, q-m)$.

### 2.2 The model: ellipses and half-ellipses

Identify AG$(2,q)$ with the field GF$(q^2)$, viewed as a 2-dimensional vector space over GF$(q)$. The
lines are the sets $a + \mathrm{GF}(q)d$ with $a \in \mathrm{GF}(q^2)$ and $d \in \mathrm{GF}(q^2)^*$.
The norm $N(z) = z^{q+1}$ is an anisotropic quadratic form over GF$(q)$. For $a \in \mathrm{GF}(q)^*$
its level set $E_a = N^{-1}(a)$ has $q+1$ points. The projective closure of $E_a$ is a conic missing the
line at infinity, so we call the $E_a$ the *ellipses* of the pencil; together with $\{0\}$ they
partition the plane.

Let $g$ be a primitive element of GF$(q^2)$ and put $h = g^{q+1}$, a primitive element of GF$(q)$. Let
$C$ be the subgroup of order $(q+1)/2$ of GF$(q^2)^*$, and $D_i = g^i C$ for $i \in \mathbb{Z}_{2(q-1)}$.
Then $N(D_i) = h^i$, so

$$ E_{h^j} = D_j \cup D_{j+q-1} \qquad (j \in \mathbb{Z}_{q-1}). $$

Each ellipse is the union of two *half-ellipses*, the two $C$-orbits on it. A union of $\{0\}$ or the
empty set with some of the $D_i$ is thus a union of full ellipses and half-ellipses. Section 2.3
describes the action of $C$ on lines.

### 2.3 The cyclic reformulation

In this section $q = s^2$ is an odd square, $M = 2(q-1)$, $m = (q-s)/2$ and $n = (q+s)/2$. By
complementation it is enough to treat sets containing $0$, so let

$$ K = \{0\} \cup \bigcup_{i \in I} D_i, \qquad I \subseteq \mathbb{Z}_M, $$

and write $I_0, I_1$ for the even and odd elements of $I$. Fix $\iota \in \mathrm{GF}(q^2)$ with
$\iota^q = -\iota \neq 0$. Then $L_0 = \iota + \mathrm{GF}(q)$ is a line not through $0$. Define the
*kernel* $c \in \mathbb{Z}^M$ by $c_j = |L_0 \cap D_j|$.

**Lemma 2.4** (cyclic reformulation).

(a) GF$(q^2)^*$ acts regularly on the $q^2-1$ lines not through $0$. Hence the $C$-orbits of these
lines are represented by the lines $g^t L_0$, $t \in \mathbb{Z}_M$, and

$$ |g^t L_0 \cap K| = F(t) := \sum_{i \in I} c_{i-t}. $$

(b) The line $\mathrm{GF}(q)g^k$ through $0$ meets $D_i$ in one point if $i \equiv k \pmod 2$, and
otherwise not at all. Hence $|\mathrm{GF}(q)g^k \cap K| = 1 + |I_{k \bmod 2}|$.

Consequently $K$ is of type $(m,n)$ if and only if $\{|I_0|+1, |I_1|+1\} \subseteq \{m,n\}$ and
$F(t) \in \{m,n\}$ for all $t \in \mathbb{Z}_M$.

*Proof.* (a) Let $L = a + \mathrm{GF}(q)d$ with $0 \notin L$, and suppose $\lambda L = L$ for some
$\lambda \in \mathrm{GF}(q^2)^*$. Then $\lambda$ fixes the direction of $L$, so
$\lambda \in \mathrm{GF}(q)^*$. Also $(\lambda-1)a \in \mathrm{GF}(q)d$, and since
$a \notin \mathrm{GF}(q)d$ this forces $\lambda = 1$. So the action is semiregular, and it is regular
because there are $q^2+q-(q+1) = q^2-1$ such lines. The formula follows from
$g^t L_0 \cap D_i = g^t(L_0 \cap D_{i-t})$. (b) The non-zero points of $\mathrm{GF}(q)g^k$ are
$g^{k+j(q+1)}$, $j \in \mathbb{Z}_{q-1}$. Since $q \equiv 1 \pmod 8$ we have $\gcd(q+1,M) = 2$, so
$k + j(q+1)$ runs exactly once through the residues in $\mathbb{Z}_M$ that are congruent to $k$
modulo 2. Finally, the two conditions give every line an intersection number in $\{m,n\}$, and both
values occur: if every line met $K$ in the same $d \in \{m,n\}$, a parallel class would give $|K| = qd$,
whereas the lines through $0 \in K$ would give $|K| = 1 + (q+1)(d-1)$; hence $d = q$, contrary to
$n < q$.

The formal statement of part (a) is the abstract count that the proof performs, for a cyclic action
`ρ` of order `M` and cells `D i` that are translates of `D 0`. The abstract theorem uses an action of
$\mathbb{Z}_M$; in this application its generator acts by $g^u$, where $u \equiv 1 \pmod M$ and
$u \equiv 0 \pmod{(q+1)/2}$, which has order $M$ and satisfies $g^{ui}C = g^iC$. Since $K$ is invariant
under $C$, the count is the same for $g^{ut}$ and $g^t$; the cells `D i` are the translates of $D_0 = C$,
hence cosets of $C$. `D` is the family of half-ellipses, and `L` is the line
$L_0$. The statement is in `TwoInt/Cyclic.lean:51`:

```lean
theorem corr_count (ρ : ZMod M → Equiv.Perm Ω) (hρ : ∀ a b, ρ (a + b) = ρ a * ρ b)
    (L : Finset Ω) (D : ZMod M → Finset Ω)
    (hD : ∀ i, D i = (D 0).image (ρ i))
    (hdisj : ∀ i j : ZMod M, i ≠ j → Disjoint (D i) (D j))
    (I : Finset (ZMod M)) (t : ZMod M) :
    (L.image (ρ t) ∩ I.biUnion D).card = ∑ i ∈ I, (L ∩ D (i - t)).card := by
```

The fibre identity inside the proof, `TwoInt.fibre_eq`, is exactly the paper's sentence
$g^t L_0 \cap D_i = g^t(L_0 \cap D_{i-t})$; the sum over $I$ is `Finset.card_biUnion`, and
disjointness of the cells is a hypothesis. Section 3.5 says what the formal statement had to add.

### 2.4 The kernel and its Fourier magnitudes

So the whole problem lives on the cyclic group $\mathbb{Z}_M$. It asks for a subset $I$ whose
correlation with one fixed sequence $c$ takes only two values. The kernel itself is quite rigid.

**Lemma 2.5.**

(a) Every $c_j$ lies in $\{0,1,2\}$. Exactly $(q+1)/2$ of them equal $1$ and exactly $(q-1)/4$
equal $2$.

(b) Let $\zeta = e^{2\pi i/M}$ and $\hat c(k) = \sum_j c_j \zeta^{jk}$. Then $\hat c(0) = q$,
$|\hat c(M/2)| = 1$, and $|\hat c(k)| = s$ for every other $k \in \mathbb{Z}_M$.

*Proof.* (a) The points of $L_0$ are $\iota + t$ with $t \in \mathrm{GF}(q)$, and
$N(\iota+t) = t^2 - \iota^2$. So $\iota+t$ and $\iota-t$ lie on the same ellipse. A line meets an
ellipse in at most two points, so $c_j \le 2$. Moreover $c_j = 2$ exactly when, for some $t \neq 0$,
the two points $\iota \pm t$ lie in the same half-ellipse $D_j$. The cosets $D_j$ are the fibres of
$\varphi(z) = z^{(q+1)/2}$, because $C = \ker \varphi$. Since $\iota - t = -(\iota+t)^q$ and
$\varphi(-1) = -1$ (as $(q+1)/2$ is odd), we get
$\varphi(\iota-t) = -\varphi(\iota+t)^q$. Now $w = \varphi(\iota+t)$ satisfies
$w^2 = t^2 - \iota^2 \in \mathrm{GF}(q)$. Hence $w^q = w$ if $t^2 - \iota^2$ is a square in
GF$(q)$, and $w^q = -w$ otherwise. So $\iota \pm t$ lie in the same half exactly when
$t^2 - \iota^2$ is a non-square. The element $\iota^2$ is a non-square of GF$(q)$, so
$(t-u)(t+u) = \iota^2$ has $q-1$ solutions, all with $u \neq 0$. Thus exactly $(q-1)/2$ values of $t$
make $t^2-\iota^2$ a non-zero square, and $t = 0$ is not one of them, because $-1$ is a square in
GF$(q)$. The remaining $(q-1)/2$ non-zero values of $t$ give $(q-1)/4$ entries equal to $2$. The
$(q-1)/2$ "square" values of $t$, together with $t = 0$, give $(q+1)/2$ entries equal to $1$.

(b) Let $\psi$ be the multiplicative character of GF$(q^2)$ with $\psi(g) = \zeta^k$. It is trivial on
$C = \langle g^M \rangle$, so $\hat c(k) = \sum_{t \in \mathrm{GF}(q)} \psi(\iota+t)$, and
$\hat c(0) = q$. Let $k \neq 0$, let $\chi$ be the canonical additive character of GF$(q^2)$, and let
$G(\bar\psi) = \sum_y \bar\psi(y)\chi(y)$, so $|G(\bar\psi)| = q$. The standard expansion
$\psi(x) = G(\bar\psi)^{-1}\sum_y \bar\psi(y)\chi(xy)$ for $x \neq 0$ [Lidl–Niederreiter 1997, Ch. 5]
gives

$$ \hat c(k) = G(\bar\psi)^{-1} \sum_y \bar\psi(y)\chi(\iota y) \sum_{t \in \mathrm{GF}(q)} \chi(ty). $$

The inner sum is $q$ if $y + y^q = 0$, i.e. $y = \iota u$ with $u \in \mathrm{GF}(q)$, and $0$
otherwise. Hence

$$ \hat c(k) = q\, G(\bar\psi)^{-1} \bar\psi(\iota) \sum_{u \in \mathrm{GF}(q)^*} \bar\psi(u) \chi_q(2\iota^2 u), $$

where $\chi_q$ is the canonical additive character of GF$(q)$. If $\psi$ is non-trivial on
GF$(q)^*$, the last sum is a Gauss sum of GF$(q)$ up to a root of unity, of absolute value $s$, so
$|\hat c(k)| = s$. If $\psi$ is trivial on GF$(q)^*$, the sum equals $-1$ and $|\hat c(k)| = 1$.
Finally, $\psi$ is trivial on $\mathrm{GF}(q)^* = \langle g^{q+1} \rangle$ iff $M \mid k(q+1)$.
Since $\gcd(q+1,M) = 2$ and $\gcd((q+1)/2, q-1) = 1$, this happens iff $(q-1) \mid k$, i.e.
$k \in \{0, M/2\}$.

Lemma 2.5 is not formalised: it is the field-theoretic input, and §1.3 says why.

### 2.5 Fourier duality

For $X \subseteq \mathbb{Z}_M$ write $\hat X(k) = \sum_{x \in X} \zeta^{kx}$ and
$\Delta_X(u) = |X \cap (X+u)|$.

**Proposition 2.6** (Fourier duality). Let $K = \{0\} \cup \bigcup_{i \in I} D_i$ be a set of type
$(m,n)$ in the setting of §2.3, and let $B = \{t \in \mathbb{Z}_M : F(t) = n\}$ index the orbits of
$n$-lines not through $0$. Then $|B| = q-s-1$ and

$$ |\hat I(k)| = |\hat B(k)| \qquad \text{for all } k \in \mathbb{Z}_M \setminus \{0, M/2\}. $$

Equivalently, $\Delta_I(u) - \Delta_B(u)$ equals $s-1$ for every even $u$ and $s-2$ for every odd $u$.

*Proof.* Put $h_C = (q+1)/2$. By §2.1 the two possible sizes of $K$ are $1+(q-2)h_C$ and $qh_C$.
Since $|K| = 1 + h_C|I|$, only the former is possible, so $|I| = q-2$. The two parity counts each
belong to $\{m-1,n-1\}$ and sum to $q-2 = (m-1)+(n-1)$; hence one has each value. Write
$F = m + s \cdot \mathbf{1}_B$. Summing over $t$ gives $q|I| = Mm + s|B|$. With $|I| = q-2$ this
yields $|B| = q-s-1$. On the Fourier side $\hat F(k) = \hat I(k)\hat c(-k)$ for all
$k$, and $\hat F(k) = s\hat B(k)$ for $k \neq 0$. Since $c$ is real,
$|\hat c(-k)| = |\hat c(k)| = s$ for $k \notin \{0, M/2\}$ by Lemma 2.5, which proves the first claim.
For the second, $\Delta_X(u) = M^{-1}\sum_k |\hat X(k)|^2 \zeta^{-ku}$, so only $k = 0$ and $k = M/2$
contribute to $\Delta_I - \Delta_B$. By Lemma 2.4(b), $\{|I_0|, |I_1|\} = \{m-1, n-1\}$, so
$\hat I(M/2) = |I_0| - |I_1| = \pm s$. Then
$|\hat B(M/2)| = |\hat I(M/2)|\,|\hat c(M/2)|/s = 1$. Therefore

$$ \Delta_I(u) - \Delta_B(u) = \frac{(q-2)^2 - (q-s-1)^2 + (-1)^u(s^2-1)}{2(s^2-1)} = \frac{2s-3}{2} + \frac{(-1)^u}{2}, $$

using $(q-2)^2 - (q-s-1)^2 = (s-1)(s+1)(2s-3)$.

Since $\hat c(k) \neq 0$ for all $k$, the set $B$ determines $I$, and conversely. We checked
Lemma 2.5 numerically for $q \in \{25, 49, 121, 169\}$, and Proposition 2.6 on all 672 solutions for
$q = 25$ that contain $0$ and on both representatives for $q = 49$.

The two arithmetic steps of the proof are machine-checked. The first is the step from $|I| = q-2$ to
$|B| = q-s-1$, which needs $2m+s = q$ as well as $q = s^2$; it is `TwoInt.card_B`
(`TwoInt/Counts.lean:16`):

```lean
theorem card_B (q s m B I : ℤ) (hs : 1 ≤ s) (hq : q = s * s)
    (hmn : 2 * m + s = q) (hI : I = q - 2)
    (hsum : q * I = 2 * (q - 1) * m + s * B) : B = q - s - 1 := by
  have key : s * B = s * (q - s - 1) := by nlinarith
  have hs0 : s ≠ 0 := by linarith
  exact mul_left_cancel₀ hs0 key
```

The second is the polynomial factorisation (`TwoInt.delta_identity`), which holds for every integer $s$.
The convolution identity that produces the first claim of the proposition is *not* formalised; §1.3
says why, and §4.3 says what that means for the claim.

### 2.6 Symmetries

Lemma 2.4 also controls the symmetries. The normaliser of $C$ in ΓL(1, q²) is the whole group
of maps $z \mapsto az^\tau$, $\tau \in \mathrm{Aut}(\mathrm{GF}(q^2))$. On indices it acts by
$i \mapsto \log_g a + p^e i$.

**Proposition 2.7.** Let $q = p^2$ and let $K$ be a $C$-invariant set of type $(m,n)$, with stabiliser
$S$ in ΓL(1, q²). Then $S \cap \mathrm{GF}(q^2)^* = C$. If $S \neq C$, then $\lambda K$ is
invariant under $\sigma : z \mapsto z^q$ for some $\lambda \in \mathrm{GF}(q^2)^*$.

*Proof.* Multiplication by $g^u$ shifts indices by $u$. If it preserves $K$ then $u$ preserves $I$,
so the orbits of $\langle u \rangle$ on $\mathbb{Z}_M$ partition $I$. But $|I| \in \{q-2, q\}$ is
coprime to $M$, so $u = 0$. Now let $\varphi : z \mapsto az^{p^j}$ be in $S \setminus C$, so
$j \neq 0$. If $j = 2$ put $\psi = \varphi$. If $j$ is odd put $\psi = \varphi^2$, which is
$z \mapsto a^{1+p^j} z^{p^{2j}} = a^{1+p^j} z^q$. Either way $S$ contains some
$\psi : z \mapsto bz^q$. Then $\psi^2$ is multiplication by $b^{q+1}$, so $b^{q+1} \in C$. Hence the
order of $b$ divides $\gcd(q^2-1, (q+1)^2/2) = q+1$, i.e. $N(b) = 1$. By Hilbert's Theorem 90,
$b = \lambda^{1-q}$ for some $\lambda$. Then $\psi$ is the conjugate $z \mapsto \lambda\sigma(\lambda^{-1}z)$
of $\sigma$, so $\sigma$ preserves $\lambda^{-1}K$.

Proposition 2.7 is not formalised: it would need the norm-one group of GF$(q^2)$, Hilbert 90 in the
form the proof uses (Mathlib has Hilbert 90 for group cohomology, not this specialisation), the action
of $\sigma$ on that group, and the conjugation bookkeeping. The order of AΓL$(2,q)$
and the Sylow arguments belong to Lemma 3.3 and §3.2, not to this proposition. What is formalised is
the arithmetic of the orbit counts of §3.2 (`TwoInt.normaliser_orbits`, which is integer division and
so does not by itself certify the divisibility).

## 3. How the proof goes

### 3.1 The construction in AG(2, 25)

Let $g$ be a root of the primitive polynomial $x^4+x^3+2x^2+2$ over GF$(5)$, so
$\mathrm{GF}(625) = \mathrm{GF}(5)(g)$. Then $h = g^{26}$ generates GF$(25)^*$, $C = \langle g^{48} \rangle$
has order 13, and $D_i = g^i C$ for $i \in \mathbb{Z}_{48}$. Define

$$ K_1 = \{0\} \cup \bigcup_{i \in I_1} D_i, $$

where $I_1 = \{0, 5, 7, 8, 10, 11, 13, 14, 15, 19, 21, 24, 29, 30, 31, 32, 34, 35, 37, 39, 43, 45, 46\}$.
By the ellipse identity, $K_1$ consists of the centre $0$, the ten ellipses $E_{h^j}$ with
$j \in \{0, 5, 7, 8, 10, 11, 13, 15, 19, 21\}$, and three half-ellipses $D_{14}, D_{30}, D_{46}$.
These lie on the ellipses $E_{h^{14}}, E_{h^6}$ and $E_{h^{22}}$, whose norms $h^6\langle h^8 \rangle$
form a coset of the cube roots of unity in GF$(25)^*$. Hence $|K_1| = 1 + 10\cdot 26 + 3\cdot 13 = 300$.

**Theorem 3.1.** $K_1$ is a set of type $(10,15)$ in AG$(2,25)$: 390 lines meet it in 10 points and
260 lines in 15 points. Its complement is a set of type $(10,15)$ of size 325. The stabiliser of $K_1$
in AΓL$(2,25)$ is the dihedral group of order 26 generated by $C$ and the reflection $z \mapsto z^{25}$.

*Proof.* We apply Lemma 2.4 with $\iota = g^{13}$; indeed $\iota^{24} = g^{312} = -1$, so
$\iota^{25} = -\iota$. Computing the coset indices of the 25 points $\iota + t$, $t \in \mathrm{GF}(25)$,
gives the kernel: $c_j = 1$ for

$$ j \in S_1 = \{0, 10, 13, 14, 18, 20, 22, 24, 34, 38, 42, 44, 46\}, $$

$c_j = 2$ for $j \in S_2 = \{15, 23, 27, 29, 35, 45\}$, and $c_j = 0$ otherwise, as Lemma 2.5(a)
predicts. Hence

$$ F(t) = a(t) + 2b(t), \qquad a(t) = |I_1 \cap (S_1 + t)|, \qquad b(t) = |I_1 \cap (S_2 + t)|. $$

Tables 2 and 3 list $a(t)$, $b(t)$ and $F(t)$ for all $t \in \mathbb{Z}_{48}$; each entry is a count
over a set of at most 13 indices and can be checked by hand. We find $F(t) = 10$ for 29 values of $t$
and $F(t) = 15$ for the other 19. Moreover $I_1$ has 9 even and 14 odd elements, so by Lemma 2.4(b)
the lines through $0$ meet $K_1$ in 10 or 15 points. Every orbit consists of 13 lines, so
$(29+1)\cdot 13 = 390$ lines meet $K_1$ in 10 points and $(19+1)\cdot 13 = 260$ lines in 15 points. We
also confirmed these numbers with two independent programs that do not use Lemma 2.4: one uses
discrete-logarithm tables; the other uses plain polynomial arithmetic and the coordinates
GF$(25)^2$, with lines $y = mx+c$ and $x = c$.

The complement statement follows from §2.1. The map $\sigma : z \mapsto z^{25}$ is GF$(25)$-linear and
preserves the norm. On $\ker N \supseteq C$ it acts as inversion, so $\sigma$ normalises $C$ and maps
$D_i$ to $D_{25i}$; one checks $25I_1 = I_1$ in $\mathbb{Z}_{48}$. So $\langle C, \sigma \rangle$ is
dihedral of order 26 and stabilises $K_1$. That the stabiliser is no larger was computed with nauty
[McKay–Piperno 2014]. The incidence graph of AG$(2,25)$ with its point and line classes distinguished has
automorphism group AΓL$(2,25)$, of order 468 000 000; with $K_1$ additionally distinguished among the
points, nauty returns its stabiliser, of order 26.

**Remark 3.2.** In the coordinates GF$(25)^2$, $\sigma$ is an affine reflection fixing the line
GF$(25)$ pointwise. Since $|I_1 \cap 2\mathbb{Z}| = 9$, the lines through the centre in directions
$g^k$ with $k$ even meet $K_1$ in 10 points, the others in 15 points.

The four numbers $29\cdot 13 + 13 = 390$, $19\cdot 13 + 13 = 260$, $1 + 10\cdot 26 + 3\cdot 13 = 300$
and $390 + 260 = 650$ are machine-checked as closed arithmetic (`TwoInt.q25_line_counts`,
`TwoInt.q25_size`). The table itself is not formalised: given the kernel $S_1$, $S_2$ and the set $I_1$ it is arithmetic
in $\mathbb{Z}_{48}$, but the kernel needs GF$(625)$, which §1.3 records as out of scope; given the kernel, a reader can
check the whole table by hand, and the machine checks only the four sums.

| t | a | b | F | t | a | b | F |
|---|---|---|---|---|---|---|---|
| 0 | 7 | 4 | 15 | 12 | 6 | 2 | 10 |
| 1 | 9 | 3 | 15 | 13 | 6 | 2 | 10 |
| 2 | 4 | 3 | 10 | 14 | 7 | 4 | 15 |
| 3 | 4 | 3 | 10 | 15 | 8 | 1 | 10 |
| 4 | 4 | 3 | 10 | 16 | 5 | 5 | 15 |
| 5 | 6 | 2 | 10 | 17 | 9 | 3 | 15 |
| 6 | 4 | 3 | 10 | 18 | 4 | 3 | 10 |
| 7 | 6 | 2 | 10 | 19 | 9 | 3 | 15 |
| 8 | 5 | 5 | 15 | 20 | 4 | 3 | 10 |
| 9 | 6 | 2 | 10 | 21 | 11 | 2 | 15 |
| 10 | 7 | 4 | 15 | 22 | 4 | 3 | 10 |
| 11 | 9 | 3 | 15 | 23 | 6 | 2 | 10 |

Table 2. The correlation values for $t \in \{0, \dots, 23\}$, with $S_1$, $S_2$ and $I_1$ as in the
proof of Theorem 3.1: $a(t) = |I_1 \cap (S_1+t)|$, $b(t) = |I_1 \cap (S_2+t)|$,
$F(t) = a(t) + 2b(t) = |g^t L_0 \cap K_1|$, where $L_0 = g^{13} + \mathrm{GF}(25)$.

| t | a | b | F | t | a | b | F |
|---|---|---|---|---|---|---|---|
| 24 | 7 | 4 | 15 | 36 | 6 | 2 | 10 |
| 25 | 8 | 1 | 10 | 37 | 6 | 2 | 10 |
| 26 | 4 | 3 | 10 | 38 | 7 | 4 | 15 |
| 27 | 4 | 3 | 10 | 39 | 8 | 1 | 10 |
| 28 | 4 | 3 | 10 | 40 | 5 | 5 | 15 |
| 29 | 6 | 2 | 10 | 41 | 8 | 1 | 10 |
| 30 | 4 | 3 | 10 | 42 | 4 | 3 | 10 |
| 31 | 6 | 2 | 10 | 43 | 9 | 3 | 15 |
| 32 | 5 | 5 | 15 | 44 | 4 | 3 | 10 |
| 33 | 7 | 4 | 15 | 45 | 11 | 2 | 15 |
| 34 | 7 | 4 | 15 | 46 | 4 | 3 | 10 |
| 35 | 9 | 3 | 15 | 47 | 6 | 2 | 10 |

Table 3. The correlation values for $t \in \{24, \dots, 47\}$. Together with Table 2 this is the
48-entry hand check of Theorem 3.1: 19 entries equal 15 and 29 equal 10.

### 3.2 The classification under a collineation of order 13

**Lemma 3.3.** Every subgroup of order 13 of AΓL$(2,25)$ is conjugate to $C$.

*Proof.* We have $|\text{AΓL}(2,25)| = 625\cdot|\mathrm{GL}(2,25)|\cdot 2 = 2^8\cdot 3^2\cdot 5^6\cdot 13$,
so a subgroup of order 13 is a Sylow subgroup. Since $C$ (acting by multiplication) is a subgroup of
order 13, Sylow's theorem gives the claim.

By Lemma 3.3, a set of type $(10,15)$ admitting a collineation of order 13 is equivalent to a
$C$-invariant one. The $C$-orbits on points are $\{0\}$ and the 48 cosets $D_i$, so such a set is
determined by whether it contains $0$ and a subset $I \subseteq \mathbb{Z}_{48}$. We determined all
such sets in two independent ways.

* *Constraint solving.* The conditions "$|\ell \cap K| \in \{10,15\}$ for one line in each of the 50
  line orbits" form a model on 49 Boolean variables. The CP-SAT solver of OR-Tools [Perron–Didier]
  enumerates all its solutions.
* *Linear algebra over GF(5), no solver.* Since $10 \equiv 15 \equiv 0 \pmod 5$, the indicator vector
  $x \in \{0,1\}^{49}$ of the chosen orbits satisfies $Ax \equiv 0 \pmod 5$. Here $A$ is the
  $50 \times 49$ matrix of orbit–line incidence counts. Over GF(5) this matrix has rank 17. We
  enumerated all 0/1 vectors in its 32-dimensional null space by a meet-in-the-middle search over the
  free variables, finding 2114 of them. Then we kept those with all intersection numbers in
  $\{10,15\}$.

Both methods produce exactly the same 1344 sets, and each was re-checked by direct line counting.

**Proposition 3.4.** There are exactly 1344 sets of type $(10,15)$ in AG$(2,25)$ that are unions of
$C$-orbits: 672 of size 300, all containing $0$, and their 672 complements.

To sort these into equivalence classes we computed, for each of them, a canonical form under
AΓL$(2,25)$ with nauty. We used the vertex-coloured incidence graph on $625+650$ vertices. The result
is Table 4.

| set | size | stabiliser | full ellipses | half-ellipses | I ⊆ Z_48 (0 ∈ K) |
|-----|------|------------|---------------|---------------|----------------------------------------------------|
| K₁ | 300 | 26 | 10 | 3 | 0, 5, 7, 8, 10, 11, 13, 14, 15, 19, 21, 24, 29, 30, 31, 32, 34, 35, 37, 39, 43, 45, 46 |
| K₂ | 300 | 13 | 6 | 11 | 0, 5, 6, 8, 11, 13, 14, 16, 20, 22, 23, 24, 26, 27, 28, 29, 36, 37, 42, 43, 44, 46, 47 |
| K₃ | 300 | 13 | 6 | 11 | 4, 5, 9, 10, 11, 13, 14, 15, 17, 19, 20, 21, 23, 26, 27, 28, 31, 35, 37, 38, 39, 42, 44 |
| K₄ | 300 | 13 | 7 | 9 | 0, 7, 8, 9, 10, 11, 13, 14, 15, 19, 24, 25, 29, 30, 31, 32, 34, 35, 39, 41, 43, 45, 46 |

Table 4. The four classes of size 300; the remaining four are their complements, with the same
stabiliser orders. Notation as in §3.1. Within the family of $C$-invariant sets each class is a single
orbit of the normaliser, the semidirect product of GF$(625)^*$ with $\langle z \mapsto z^5 \rangle$
(order 2496): 96 sets for $K_1$, 192 for each of the others.

This proves Theorem 1.1(b). The normaliser of $C$ in AΓL$(2,25)$ has order 2496, and the orbit sizes
$96 = 2496/26$ and $192 = 2496/13$ agree with the stabiliser orders computed separately by nauty; they
are consistency checks, not a proof of the stabiliser bound. The normaliser computation is short. The
origin is the unique fixed point of $C$, so every affine normaliser fixes it. A generator of $C$ has
order 13 and therefore cannot lie in GF$(25)^*$ (of order 24), so it is irreducible over GF$(25)$ and
generates GF$(625)$ as a GF$(25)$-algebra; a semilinear normaliser preserves this algebra and hence
acts as a field automorphism followed by multiplication. Applying Sylow conjugacy inside the target
stabiliser gives the counts with the group attached: eight classes under AΓL$(2,25)$, and sixteen
under the index-two subgroup AGL$(2,25)$. Every class contains half-ellipses, and $K_1$ has the fewest
of them (three).

### 3.3 The classification in AG(2, 49)

Let $g$ be a root of the primitive polynomial $x^4+x^3+x^2+3$ over GF$(7)$, so
$\mathrm{GF}(2401) = \mathrm{GF}(7)(g)$. Then $C = \langle g^{96} \rangle$ has order 25 and
$D_i = g^i C$ for $i \in \mathbb{Z}_{96}$. We have
$|\text{AΓL}(2,49)| = 2401\cdot|\mathrm{GL}(2,49)|\cdot 2 = 2^{10}\cdot 3^2\cdot 5^2\cdot 7^6$.
So $C$ is a Sylow 5-subgroup, and, as in Lemma 3.3, every collineation group of order 25 is conjugate
to $C$.

**Theorem 3.5.** Up to AΓL$(2,49)$ there are exactly four sets of type $(21,28)$ in AG$(2,49)$
admitting a collineation of order 25: the sets $K'_1, K'_2$ of Table 5, each of size 1176, and their
complements. Each of the four has stabiliser $C$ in AΓL$(2,49)$. Altogether there are exactly 1536
sets of type $(21,28)$ that are unions of $C$-orbits: 768 of size 1176, all containing $0$, and their
complements.

The exhaustiveness of this classification rests on the solver-free meet-in-the-middle search described
below; its join step has been re-implemented independently and returns the same 160 pairs, while the
CP-SAT cross-check did not terminate.

| set | full | half | I ⊆ Z_96 (with 0 ∈ K) |
|-----|------|------|---------------------------------------------------------|
| K′₁ | 8 | 31 | 0, 2, 4, 6, 7, 8, 10, 11, 13, 15, 16, 17, 20, 21, 23, 27, 29, 31, 33, 35, 36, 37, 38, 39, 43, 44, 51, 53, 55, 58, 59, 62, 64, 65, 66, 67, 70, 71, 72, 73, 76, 81, 90, 91, 93, 94, 95 |
| K′₂ | 8 | 31 | 0, 2, 3, 7, 8, 9, 10, 12, 14, 17, 18, 19, 22, 23, 25, 27, 28, 29, 32, 33, 35, 36, 37, 40, 43, 45, 49, 54, 55, 59, 63, 64, 67, 68, 70, 71, 74, 76, 77, 78, 79, 82, 83, 87, 89, 93, 95 |

Table 5. The two classes of size 1176 in AG$(2,49)$, with the numbers of full and half-ellipses. In
each, 1400 lines meet $K$ in 21 points and 1050 lines in 28 points.

*Proof (method).* The proof is a computation that needs no solver; it uses Lemma 2.4. By
complementation and multiplication by a power of $g$ we may assume $0 \in K$, $0 \in I$ and
$|I_0| = 20$, $|I_1| = 27$. Write $x_0, x_1 \in \{0,1\}^{48}$ for the indicator vectors of $I_0$ and
$I_1$, indexed by $a$ and $b$ where $i = 2a$ and $i = 2b+1$. Since $21 \equiv 28 \equiv 0 \pmod 7$,
Lemma 2.4 gives

$$ Vx_0 + Wx_1 = 0 \ \text{ over } \mathrm{GF}(7), \qquad V_{t,a} = c_{2a-t}, \quad W_{t,b} = c_{2b+1-t}. $$

Over GF$(7)$ both $V$ and $W$ have rank 23, and $(V\ W)$ has rank 31. So the column spaces meet in a
space $U$ of dimension 15. The condition $Vx_0 \in U$ is a system of 8 linear equations in $x_0$
alone, and similarly for $x_1$. A meet-in-the-middle search found all 3 227 750 vectors $x_0$ of
weight 20 with first entry 1 that satisfy their 8 equations, and all 8 011 312 vectors $x_1$ of weight
27 that satisfy theirs. Matching them on $Vx_0 = -Wx_1$ leaves 160 pairs, and every one of them
satisfies $F(t) \in \{21,28\}$ exactly. These 160 sets fall into two orbits of the normaliser
$z \mapsto az^{7^e}$, each of size 384. Each orbit contains 80 normalised sets and 188 sets with
$0 \in I$. nauty shows that the two orbit representatives are inequivalent under AΓL$(2,49)$ and that
both have stabiliser of order 25. Each normalisation of the search takes about three minutes. Repeating the search
with the other normalisation, $|I_0| = 27$, gives 216 sets, which lie in the same two orbits. A second
program, which uses plain polynomial arithmetic and the coordinates GF$(49)^2$, confirms the
intersection numbers of $K'_1$ and $K'_2$. As checks, an independent dynamic-programming count, using
a separate elimination routine, gives the same numbers 3 227 750 and 8 011 312, and the key used for
matching is injective on $U$. A plain CP-SAT run on the model of Lemma 2.4, with the 160 sets
excluded, did not terminate within 90 minutes. So, unlike for $q = 25$, this classification rests on
one exhaustive *method*. To test the join step itself, we replaced the 15-coordinate injective key by
a second, independent implementation: it hashes the full 96-coordinate vector $Vx_0$ and the full
vector $-Wx_1$ into 64-bit keys, sort-merges the two candidate lists, and verifies every candidate on
the full vectors. It returns the same 160 pairs and the same two normaliser orbits for $|I_0| = 20$,
and the same agreement holds for $|I_0| = 27$.

The set in the supplementary file `affine/AG2_49_set.json`, found earlier by CP-SAT, belongs to the
class of $K'_1$. So does a second set found by an independent CP-SAT run. All four stabilisers are
linear, so under the index-two subgroup AGL$(2,49)$ the four AΓL$(2,49)$-classes split into eight.

For $q = 25$ the set $K_1$ is $\sigma$-invariant, with $\sigma$ as in Proposition 2.7. For $q = 49$,
Theorem 3.5 shows that no $C$-invariant example is (up to multiplication) $\sigma$-invariant. For
$q = 121$, CP-SAT shows that no $C$-invariant set of type $(55,66)$ is $\sigma$-invariant: the model
is infeasible after 111 seconds (a computational result; no certificate is deposited for this run).
Read with Proposition 2.7, it says that every $C$-invariant example in AG$(2,121)$ would have
stabiliser exactly $C$ in ΓL(1, q²), so a larger group of this kind cannot shrink the search. For $q = 169$ the corresponding run did not finish in 3000 seconds.

**Remark 3.6.** For $q = 9$ the analogous family is empty: no set of type $(3,6)$ in AG$(2,9)$ is
invariant under the subgroup of order 5 of GF$(81)^*$ (exhaustive search).

### 3.4 The case q = 81, and larger orders

For $q = 81$ examples of type $(36,45)$ are known [Rodgers 2013, 2020; Feng–Momihara–Xiang 2015;
De Beule–Demeyer–Metsch–Rodgers 2016], so this order tests the method. Here $C$ has order 41,
$M = 160$, and $|\text{AΓL}(2,81)| = 2^{11}\cdot 3^{12}\cdot 5^2\cdot 41$, so $C$ is a Sylow
41-subgroup. Hence the $C$-invariant sets are, up to equivalence, exactly the sets admitting a
collineation of order 41. Moreover, two $C$-invariant sets are equivalent if and only if they lie in
the same orbit of ΓL(1, 81²). Indeed, by Sylow's theorem inside the stabiliser, any
equivalence can be replaced by one that normalises $C$. Lemmas 2.4 and 2.5 hold as stated; numerically
the kernel has 41 ones, 20 twos and $|\hat c(k)| = 9$ for $k \neq 0, M/2$.

With the extra condition of $\sigma$-invariance ($\sigma : z \mapsto z^{81}$), CP-SAT finds a set of
size 3240 in about one second. A second, independent program confirms that 3690 lines meet it in 36
points and 2952 lines in 45 points. nauty gives its stabiliser in AΓL$(2,81)$ as the dihedral group
$\langle C, \sigma \rangle$ of order 82. To compare with the literature, recall that the published
examples at $q = 81$ are Rodgers' set [Rodgers 2013, 2020] and the $q = 81$ members of the
characteristic-3 family of [Feng–Momihara–Xiang 2015; De Beule–Demeyer–Metsch–Rodgers 2016]. In the
plane-section form of [Feng–Momihara–Xiang 2015, Theorem 5.3] these are the sets
$\{v \in \mathrm{GF}(81^3) : \mathrm{Tr}(v) = 1,\ N(v) \in S\}$, where Tr and $N$ are the trace and
norm from GF$(81^3)$ to GF$(81)$ and $S$ is a union of two adjacent quartic classes of GF$(81)^*$;
there are two choices of $S$ up to equivalence (the four adjacent pairs of quartic classes fall into
two orbits under $x \mapsto x^3$). nauty gives both of these plane sections stabiliser of order 6 in
AΓL$(2,81)$ (script `ks81.py`). Since $41 \nmid 6$, neither of the two plane sections is equivalent to
any of the 25 sets, whose stabilisers contain $C$ of order 41. The identification of Rodgers' set with
one of these two plane sections is the condition recorded in §6; the comparison with every published
example therefore carries that condition. Enumerating the $\sigma$-invariant sets with CP-SAT gave
7799 sets in 50 minutes before the run was stopped; 3419 of them contain $D_0$ (index $0$ in $I$), and
they lie in 25 distinct orbits, each containing 320 $\sigma$-invariant sets. So AG$(2,81)$ contains at
least 25 inequivalent sets of type $(36,45)$ with a collineation of order 41, all new relative to the
two plane sections of §3.4, on the identification stated there.

Two further lessons concern the method itself. First, the plain model without $\sigma$ found no
solution in a one-hour run (two threads), although solutions exist. So the unsuccessful runs for
$q = 121$ and $q = 169$ are weak evidence. Second, the heuristic below underestimates the $q = 81$
count by more than two orders of magnitude.

*Searches for q = 121 and q = 169.* We ran the cyclic model of Lemma 2.4 for $q = 121$ (type
$(55,66)$, $C$ of order 61, $M = 240$) and $q = 169$ (type $(78,91)$, $C$ of order 85, $M = 336$). The
model has one Boolean $x_i$ per coset and one Boolean $y_t$ per orbit of lines not through $0$, with
the constraints $\sum_i c_{i-t} x_i = m + s y_t$, $\sum_i x_i = q-2$, and the parity condition of
Lemma 2.4(b). We may assume $0 \in K$ (complementation) and $D_0 \subseteq K$ (multiplication by a
power of $g$). The same model finds the $q = 49$ example in about two minutes on one thread. For
$q = 121$ and $q = 169$, CP-SAT found no solution in a run of 6000 seconds each (one thread, about 70
CPU-minutes each on a shared two-core machine). For $q = 121$ an earlier 1000-second run of a slightly
different model also found nothing. These runs did not finish, so they prove nothing about existence.
Coarse necessary conditions do not rule out $q = 121$ either. If $I$ is replaced by the number of its
elements in each residue class modulo $d$, the projected problem is still feasible for
$d \in \{8, 16, 24, 30, 40\}$.

*A heuristic.* The runs above do not settle anything, and a simple count only gives a rough guide.
Since $m \equiv n \equiv 0 \pmod s$, the indicator vector of a solution satisfies
$Ax \equiv b \pmod s$, where $A$ is the $2q \times M$ matrix of line-orbit counts. Let Im be the image
of $A$ modulo $s$. For $q = p^2$ it is a GF$(p)$-space of dimension $r = \operatorname{rank}_p A$;
for $q = 81$ it has order $9^{32}3^{32}$. Fix $x_0 = 1$ and the exact sizes $|I_0|, |I_1|$; two of
these conditions are already implied modulo $s$. A random 0/1 vector then satisfies the system with
probability about $s^2/|\mathrm{Im}|$. This gives the estimate

$$ N_{\mathrm{heur}}(q) = \frac{s^2}{|\mathrm{Im}|} \left[ \binom{M/2-1}{m-2}\binom{M/2}{n-1} + \binom{M/2-1}{n-2}\binom{M/2}{m-1} \right] $$

for the number of normalised $C$-invariant solutions ($0 \in K$, $D_0 \subseteq K$). The estimate
ignores the stronger requirement that each intersection number be exactly $m$ or $n$, and not just
congruent to them modulo $s$. That requirement only removes solutions. For $q = 25$ it keeps 1344 of
the 2114 admissible 0/1 vectors, and for $q = 49$ it keeps all 160 (with the normalisation used in the
proof of Theorem 3.5).

| q | M | \|Im\| | $N_{\mathrm{heur}}$ | normalised solutions found |
|---|---|---|---|---|
| 9 | 16 | 3⁸ | 1.9 | 0 (exhaustive) |
| 25 | 48 | 5¹⁷ | 80 | 322 (exhaustive) |
| 49 | 96 | 7³² | 16 | 376 (exhaustive) |
| 81 | 160 | 9³²3³² | 53 | ≥ 3419 $\sigma$-invariant, normalised (not exhaustive) |
| 121 | 240 | 11⁷² | 4×10⁻⁴ | none found |
| 169 | 336 | 13⁹⁷ | 3×10⁻⁸ | none found |

Table 6. The heuristic count against what was found. For $q = 81$ the last column counts the
$\sigma$-invariant sets with $D_0 \subseteq K$; the enumeration is not exhaustive, so the figure is a
lower bound, and the ratio to $N_{\mathrm{heur}}$ is a lower bound only.

Where the truth is known, the estimate is too low by a factor of 4 for $q = 25$ and 23 for $q = 49$,
and too high for $q = 9$. At $q = 81$ the comparison is with a lower bound — $\sigma$-invariant sets
only — and the estimate is too low by a factor of at least 60. Restricted to $\sigma$-invariant sets for
$q = 81$ it predicts about 24 sets, against at least 3419 found. The error grows with $q$, so the
estimates of $4\times 10^{-4}$ and $3\times 10^{-8}$ for $q = 121$ and $q = 169$ do not justify any
conclusion about existence. The same count without any symmetry gives a similar picture. The $p$-ary
code of AG$(2,p^2)$ has dimension $\binom{p+1}{2}^2$ [Assmus–Key 1992]; we confirmed this value for
$q = 9, 25$. So the expected number of 0/1 vectors meeting every line in $0 \bmod p$ points is about
$2^{q^2} p^{-\binom{p+1}{2}^2}$. Its base-2 logarithm is $+24$, $+103$, $+200$, $-428$ and $-2082$ for
$p = 3, 5, 7, 11, 13$. The sign changes between $p = 7$ and $p = 11$. Imposing a group of order $|G|$
roughly divides this exponent by $|G|$. A heuristic of this kind is no proof: structured
constructions, like the known family in characteristic 3, can beat it. The companion paper constructs
such sets for $p = 11, 19, 23$ with a collineation of order 3. For $p \equiv 1 \pmod 4$, however,
neither construction gives anything beyond $p = 5$.

### 3.5 Hypotheses the formalisation made explicit

Four places where the Lean statements carry something the prose leaves implicit, or where the prose
and the code assume different things. Each is a hypothesis the reader is expected to supply from the
surrounding construction, and in three of them — the line size, the cyclic action and the arithmetic —
the omission is harmless in the paper's setting but would not be in a general statement; the first
(properness) is not.

*"Proper" is a hypothesis, and it has two halves.* The prose says a set of type $(m,n)$ with "both
intersection numbers proper", and the phrase means $0 < m$ **and** $n < q$: a set with $0 < m$ need
not have $n < q$, as the complement of a singleton shows — by `TwoInt.singleton_zero_one` and
`TwoInt.isOfType_compl` it has type $(q-1,q)$, which has $m > 0$ and is not a proper two-intersection
set. The definition of `IsOfType` requires only $m < n$, and under it a singleton has type $(0,1)$ —
`TwoInt.singleton_zero_one` proves exactly that, for any point that lies on some line and misses
another. No statement of the development carries properness: the development never needs it. So
"proper" is a genuine hypothesis, not a consequence of being of type — and it is not folded into the
definition either.

*The complement needs the line size.* `TwoInt.isOfType_compl` carries the hypothesis that every line
has exactly $q$ points. In AG$(2,q)$ that is definitional, but the definition of type does not know
it, and without it the complement statement is false.

*The correlation needs a cyclic action, cells that are translates of one cell, and disjoint cells.*
The element $g$ itself has order $q^2-1$, not $M = 2(q-1)$; the action is that of $g^u$ as in §2.3,
and the $D_i$ are then its cosets. `TwoInt.corr_count` carries three hypotheses: `hρ`
($\rho(a+b) = \rho a \cdot \rho b$), `hD` (each cell is a translate of $D_0$), and `hdisj`. The
fibre identity needs `hρ` and `hD`; the sum over the cells needs `hdisj`. With the action of $g^u$
all three hold, the last because the $D_i$ are the $M$ distinct cosets of $C$, of index
$(q^2-1)/((q+1)/2) = M$. None is a new mathematical fact, but the paper's one-line justification of
the formula silently uses all three.

*The duality's arithmetic needs 2m + s = q and the summation identity as separate hypotheses.* The
prose derives $|B| = q-s-1$ "with $|I| = q-2$", but the derivation also divides by $s$ and uses
$m = (q-s)/2$, i.e. $2m+s = q$. `TwoInt.card_B` takes `hmn : 2 * m + s = q` and `hq : q = s * s` as
hypotheses; without them the conclusion is false, and the paper's notation hides both in the
definition of $m$. It also takes $q|I| = 2(q-1)m + s|B|$, the summation of $F = m + s\cdot\mathbf{1}_B$
over $t$, as a hypothesis: what is checked is the final step, not the summation. The polynomial
factorisation `TwoInt.delta_identity` needs no hypothesis; the display it feeds uses $q = s^2$, the
standing hypothesis of the section.

### 3.6 Three remarks

*No strongly regular graph.* The character values of $K_1$ on $\mathrm{GF}(5)^4$ take more than two
non-principal values, so $K_1$ is not a partial difference set and gives no new strongly regular
Cayley graph.

*Projective closure.* In PG$(2,25)$, $K_1$ is a set with line intersections $\{0, 10, 15\}$, the line
at infinity being the unique external line.

*Higher dimensions.* Sets of type $((q-\sqrt q)/2, (q+\sqrt q)/2)$ with respect to lines in
AG$(r,q)$ are trivial for $r$ large [Ihringer 2024]. No example with $r \ge 3$ seems to be known. A
computer search found none in AG$(3,9)$ invariant under any multiplicative subgroup of GF$(729)^*$ of
order $\ge 4$.

## 4. Verification

### 4.1 What was computed

The computations listed below were re-run from a clean copy of the deposited support tree
(`support.zip`, folder `affine/`) with the inputs hashed before the run (124 files). The summary below
is the reproduction record; the full record, with the exact commands, versions, wall times, exit
statuses and log paths, is the reproduction report in the deposit, and `NUMBERS.md` maps each number in
the paper to the run that produced it.

| run | what | wall | result |
|---|---|---|---|
| R1–R2 | generic intersection verifier, q = 25, K₁–K₄ and the complement of K₁ | 0.11–0.13 s | all: 390 lines in 10, 260 in 15; complement 325 points, counts swapped |
| R3 | q = 25 classification without a solver (`linalg25.py`) | 11.7 s | rank 17, 32 free variables, 2114 vectors, 1344 sets, identical to the CP-SAT list |
| R4 | kernel and duality check (`fourier_check.py`) | 3.0 s | Lemma 2.5 for q = 25, 49, 121, 169; Proposition 2.6 on all 672 sets at q = 25 and both at q = 49 |
| R5 | q = 81 kernel (`q81_system.py`) | 0.24 s | 41 ones, 20 twos, \|ĉ\| = 81, 1, 9; image 9³²3³²; $N_h$eur 52.7 |
| R6–R8 | verifier, q = 49 representatives; q = 81 example; all 25 q = 81 representatives | 0.6 s; 7.4 s; 25 runs of 7.4–8.0 s | 1400 lines in 21, 1050 in 28; 3690 in 36, 2952 in 45 (25/25) |
| R9, R10 (one run each), R11 (two runs), R12 | q = 49 classification both normalisations; second join implementation; independent dynamic-programming count | 183 s, 180 s; 270 s each; 234 s | 3 227 750 / 8 011 312 halves, 160 pairs, two orbits of 384; 216 pairs for \|I₀\| = 27; identical solutions; counts reproduced |
| R13–R14 | q = 25 and q = 49 nauty classification | 117 s; 163 s + 3.8 s | 8 classes at q = 25 (96, 192, 192, 192 and complements); two representatives at q = 49 inequivalent, stabiliser 25 |
| R15–R16 | q = 81 stabiliser of the constructed set and of both published plane sections (nauty 2.8.9) | 139 s; 85 s and 61 s | order 82, reproduced on a second machine; order 6 for both published sets, so 41 ∤ 6 |

Computations not in the table are computation too — the q = 81 $\sigma$-invariant enumeration, the
q = 121 infeasibility check of §3.3, Remark 3.6, §3.6, the Assmus–Key dimension check and the §3.4
projections — and their runs are in the reproduction report and `NUMBERS.md`.

Runs that did not complete are recorded as such: the CP-SAT cross-check at q = 49 (90 minutes, no
termination); the q = 169 searches (3000 s, and a 6000 s run with no solution found); the q = 121 runs
(6000 s and 1000 s); the q = 81 plain CP-SAT run (one hour); and the q = 81 $\sigma$-invariant
enumeration, stopped after 50 minutes. An incomplete enumeration gives no exhaustiveness or infeasibility conclusion, and the text says so at
each place where it is relevant; verified witnesses still give a lower bound.

The supplementary archive `support.zip` contains, in the folder `affine/`: the point sets; the search
code (CP-SAT and CaDiCaL encodings); the two enumerations of Proposition 3.4 (CP-SAT, `enum25.py`, and
the solver-free GF(5) linear-algebra search, `linalg25.py`); the nauty classification script
`classify25.py`; two independent verification programs for the intersection numbers (`verify.py`,
`verify_gen.py`); the cyclic model of §2.3 with the runs for $q \le 169$ (`agq.py`, `orbsys2.py`,
`cpsat_big.py`, with logs); `fourier_check.py`, which checks Lemma 2.5 and Proposition 2.6
numerically; and, for Theorem 3.5, the solver-free search `linalg49.py`, its independently
re-implemented join step `linalg49_join2.py`, the nauty scripts `classify49.py` and `aut49.py`, and the
CP-SAT cross-check `crosscheck49.py`. For $q = 81$: `agqg.py`, `q81_system.py`, `cpsat81.py`,
`enum81_dih.py`, `aut81.py` and `ks81.py`, in the folder `affine/q81/`. The verifiers rebuild the field
by plain polynomial arithmetic and check the axioms of the affine plane before counting intersections.

### 4.2 What was proved in Lean

The Lean development is three modules (`TwoInt/Defs.lean`, `TwoInt/Cyclic.lean`, `TwoInt/Counts.lean`),
263 lines (266 with the root module `TwoInt.lean`), 19 declarations, built with
Lean 4.33.1 (toolchain `leanprover/lean4:v4.33.1`) and Mathlib `0df444a360`, from the tree pinned at
`bedd20f80371`.

| gate | result |
|---|---|
| `lake build` (default target) | 8710 jobs, exit 0, all four modules in the target |
| axioms of each of the 15 theorems | all on `propext`, `Classical.choice`, `Quot.sound`; of them, the four closed arithmetic facts (`q25_line_counts`, `q25_size`, `normaliser_orbits`, `q25_B`) need only `propext`, `delta_identity` needs `propext` and `Quot.sound`, and the remaining ten use all three |
| `sorry` / `admit` / `native_decide` in `TwoInt/` | none |
| declarations / lines | 19 / 263 |
| `#print axioms` on every theorem | printed and recorded in `checks/Axioms.lean` |

The fifteen theorems are the five of `TwoInt/Defs.lean` (the two filter lemmas,
`meetCount_singleton`, `isOfType_compl`, `singleton_zero_one`), the four of `TwoInt/Cyclic.lean`
(`image_inter_perm`, `fibre_eq`, `corr_count`, `corr_count_kernel`) and the six of
`TwoInt/Counts.lean` (`card_B`, `delta_identity` and the four closed arithmetic facts), over the
four definitions (`meetCount`, `lineCard`, `IsOfType`, `shift`), of which `shift` supports no theorem.

**The three audit layers.** The development was audited on the text that preceded the final review
pass, and on this pin, by three layers whose reports are in `layers/`; the review pass changed no
numbered statement. Layer 13 rebuilt the statements from the prose alone:
a model that wrote neither the paper nor the code was given the paper with every trace of the Lean
removed — 43,031 characters (43,264 bytes), in which no declaration name, dotted identifier, URL or pin survives —
and wrote one Lean statement per numbered result; the nine statements type-check with only `sorry`
warnings, and a second model compared them with the development in Lean. Layer 14 audited all
nineteen declarations against the prose, one row each. Layer 15 compared each claim with the source
literature, quote by quote. Two separate review passes by models that wrote neither the paper nor the
Lean are in `reports/` (the second, of 2026-12-03, is the final pre-deposit review); their findings
are applied, and the two honesty findings of the first pass (an unconditional q = 81 comparison and an
over-broad sentence about the kernel in §7) are what the wording below and in §7 answers. The reports state exactly what the comparison gives, and it is less than "the reformulation
is machine-checked":

- The definition of type in the development and in the blind reconstruction are the same definition:
  `type_transport` in `layers/layer13/BlindCompare.lean` proves the equivalence, and that file
  elaborates with no `sorry`.
- The correlation count is formalised for an abstract cyclic action with disjoint cells. It is the
  *count* of Lemma 2.4(a); the regularity of the action, the orbit representatives, part (b) and the
  criterion "$K$ is of type $(m,n)$ iff …" are not formalised. Of Proposition 2.6 the development
  contains the final arithmetic step, given the summation identity, and the polynomial factorisation
  inside the last display — not the convolution identity and not the identity for $\Delta_I-\Delta_B$.
- None of the nine numbered results — Theorem 1.1, Lemmas 2.4, 2.5, 3.3, Propositions 2.6, 2.7, 3.4,
  Theorems 3.1, 3.5 — is proved in full in the three production modules; the separate blind
  reconstruction contains proposed statements, with `sorry`, for all nine. Five of them (2.5, 2.7, 3.3, 3.4, 3.5) have no counterpart
  at all, as §1.3 and §2.6 say; the other four have fragments that are strictly narrower than the
  prose.

Three docstrings in the tree at this pin are known to be wrong and are left for a deliberate re-pin,
so that the audited tree stays byte-identical: `Cyclic.lean`'s header still says `g` has order $M$,
`Counts.lean` cites §2.6 for Proposition 2.6 (it is §2.5), and the `delta_identity` docstring is
garbled.

What was **not** run at this pin: there is no tamper suite and no mutation test — the development is
263 lines of definitions, counting and arithmetic, and a tamper test would test Lean rather than the
mathematics. There is no second-machine rebuild. What the numbers above support is exactly this: the
statements listed in §1.2 are proved, in Lean 4, on the three standard axioms, with no `sorry`.

### 4.3 What the verification does not support

The Lean development does not verify any classification, any search, or any number obtained by search.
In particular it does not verify that there are eight classes at q = 25, four at q = 49 or 25 orbits at
q = 81; those are the computations of §4.1, and their evidence is reproduction, not proof. It does not
verify Lemma 2.5 (the kernel counts and the Gauss-sum magnitudes), Proposition 2.6's convolution
identity, or Proposition 2.7. It verifies the counting identity of the cyclic reformulation — the
correlation count of Lemma 2.4(a), for an abstract cyclic action — and the arithmetic of the duality
and of the q = 25 counts. It does not verify the regularity of the action, part (b) of Lemma 2.4 or
the criterion that turns the count into the type condition, which the hand check of Theorem 3.1 and
the searches of §3.2–§3.3 also use; §1.3 and the layer-13 report say so.

A reader who wants the classification statement machine-checked would need the search itself
formalised: a verified enumeration of the 49 Boolean variables under the 50 orbit conditions at
q = 25,
and the meet-in-the-middle linear algebra at q = 49. That is a different project, and this paper does
not claim it.

### 4.4 Availability

Everything is public at
https://github.com/jpbald93/two-intersection-sets-odd-square-order, tag `v1.0.0`: the paper
(`paper.pdf`, LaTeX source `paper.tex`), the Lean development (`TwoInt/`, `TwoInt.lean`, `checks/`,
`lakefile.toml`, `lean-toolchain`, pinned at commit `bedd20f80371` of the same repository), the
computational package (`code/support.zip`, the archive `support.zip` of §4.1), the reproduction report
(`reproduction/`), and the audit and review reports (`layers/`, `reports/`, `VERIFICATION.md`,
`NUMBERS.md`, `STATEMENT_SHEET.md`). `check.sh` runs `lake build`, prints the axioms of the fifteen
theorems and rejects any forbidden construct; `PIN.md` gives the toolchain, the Mathlib commit and
the instruction for repointing the path dependency of `lakefile.toml`.

## 5. Prior art

The record below is the search of 2026-12-02; the full table with per-claim verdicts, queries and
screened records is the literature table in the deposit.

*Engines and queries.* The arXiv API: `all:"two-intersection sets"` (8 records), `all:"affine
two-intersection"` (1), `all:"two-intersection"` (217, screened by title and abstract),
`all:"Cameron-Liebler"` (33, all listed). zbMATH Open: `two-intersection sets` (47),
`two-intersection affine` (6), `Cameron-Liebler line classes` (36), `set of type (m,n) affine` (550,
screened). OpenAlex: `title.search:"two-intersection"` (47) and the Cameron–Liebler records of
2023–2026. Journal sites (JCTA, Designs, Codes and Cryptography, Journal of Combinatorial Designs,
Electronic Journal of Combinatorics) through Crossref/OpenAlex metadata and article pages.
hexagonmath.org: site search `two-intersection`, 0 works. Google Scholar through a general web
interface for `"two-intersection sets" affine`, `"two-intersection" AG(2,25)`,
`Cameron-Liebler "q=13"`, `Morgan Rodgers thesis two-intersection`. The Rodgers thesis was located at
Digital Auraria (AA00007313); a 2025 doctoral thesis (Ghiandoni) mentions two-intersection sets in the
context of blocking sets and has no affine construction.

*Formal libraries.* Mathlib at the pin `0df444a360`: no definition of a blocking set or of a
two-intersection set, and no affine plane (a search for `two intersection` returns two unrelated files
and `blocking` returns none; `Configuration.ProjectivePlane` exists, with no affine counterpart);
Gauss sums exist for an arbitrary multiplicative character on a finite commutative ring, but the
evaluation of the sums of Lemma 2.5, which needs the norm and trace bookkeeping of GF(q²) over GF(q),
is not developed.
The Archive of Formal Proofs, the Coq/Rocq, HOL and Mizar libraries were searched for "two-intersection"
and "blocking set" and returned nothing on affine two-intersection sets. The `atlas-lean` library's
`WantedExt/` tree of named open statements contains no entry on two-intersection sets.

*Overlap.* The mathematics has four neighbours, and the table separates them.

| our claim | nearest prior work | what differs |
|------------------------|-----------------------------|-----------------------------|
| necessary condition: q an odd square, {m, n} = ((q ∓ s)/2) | Tallini Scafati 1981; Durante 2014 | the necessity theorem itself; this paper cites it and adds nothing |
| existence at q = 25, 49 in characteristic 5, 7 | Penttila–Royle 1995 (q = 9); Rodgers 2013 (q = 81); Feng–Momihara–Xiang 2015 and De Beule–Demeyer–Metsch–Rodgers 2016 (q = $3^{2e}$) | no published affine two-intersection set outside characteristic 3 was found, at these or any other orders |
| the eight and four classes; 25 orbits at q = 81 | no symmetry-restricted classification of affine two-intersection sets found | first classification of the coset-union family |
| cyclic reformulation and Fourier duality | technique: character sums on norm-one representatives, used by Feng–Momihara–Xiang 2015 §5; Gauss-sum magnitudes are classical | the particular correlation identity and the difference identity were not found; a technique citation, not a novelty claim |
| the counting identity of §1.2 | none found | to our knowledge the first machine-checked part of the cyclic reformulation |

*Coverage limits.* Google Scholar was reached through a general web interface, not its API; the
journal sites were screened through metadata and article pages, not every issue's table of contents.
A search cannot see private work, forks, unindexed mirrors or non-default branches, and a negative
literature claim cannot be certified by search at all; the paper states it as "to our knowledge".

For the mathematics we claim no priority: the necessity theorem is Tallini Scafati's, the existence
of examples is Rodgers' and the characteristic-3 family's, and the cyclic technique is standard. For
the formalisation, to our knowledge the counting identity of §1.2 is the first machine-checked part of
the cyclic reformulation of the coset-union problem; we claim no priority over the mathematics, and no
priority for the reformulation itself, which is a technique the characteristic-3 papers use.

## 6. What is not claimed

The classification results are computational. At q = 25 the classification rests on two independent
exhaustive methods that agree (CP-SAT and the solver-free GF(5) enumeration); at q = 49 it rests on one
exhaustive method, with an independently re-implemented join step, because the CP-SAT cross-check did
not terminate. At q = 81 the result is a lower bound — at least 25 inequivalent sets — not a
classification, and the comparison with the published examples is conditional on the catalogue of
published q = 81 sets being exactly the two plane sections described in §3.4.

Existence in the full $C$-invariant family is unresolved at q = 121 and q = 169. At q = 121 the more
restrictive $\sigma$-invariant model was reported infeasible (§3.3); the time-limited searches in §3.4
found no witness and do not prove non-existence. §3.4 says why the heuristic does not settle it either,
and the q = 81 test shows the heuristic erring by more than two orders of magnitude in the direction
that matters.

Theorem 1.1(b) and (c) classify sets admitting a collineation of the stated order, not all sets of the
stated type. The unrestricted classification at q = 25 and q = 49 is not claimed and is not attempted.
The "eight classes" and "sixteen classes" of §3.2 are the same sets counted in two groups: at q = 25
the eight AΓL-classes are four sets and their complements, and each splits into two AGL-classes, so
there are sixteen; at q = 49 the four split into eight. They are not additional sets.

Proposition 2.6 is a structural constraint, not a tool used in any proof: no classification in this
paper uses the duality, and the check of it is numerical (R4). The Lean development formalises the
counting identity of the reformulation and the arithmetic of the duality, not the duality's
convolution identity, and §4.3 says so.

## 7. Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts,
to run the prior-art searches, the numerical checks and the verification battery, and to draft this
paper. The research idea, the choice of problem and the direction of the work were the author's, and
the assistant worked under the author's direction throughout. The author reviewed the paper, checked
each numbered statement against its informal counterpart by hand, and takes responsibility for all
content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean
formalisation, the paper says so in its verification section. The Lean kernel checked the fifteen
production theorems listed in §4.2. The nine numbered results of this paper rest on the prose arguments
of §§2–3 and on the computations of §4.1; none of them has a Lean proof, so there is no Lean
counterpart against which they could be checked. Parts of the checking were done by a different model
from the one who wrote the proofs.

## References

* E. F. Assmus, Jr., J. D. Key, *Designs and their Codes*, Cambridge Tracts in Mathematics 103,
  Cambridge University Press, 1992.
* J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, *A new family of tight sets in Q⁺(5, q)*, Des. Codes
  Cryptogr. (2016); arXiv:1409.5634.
* N. Durante, *On sets with few intersection numbers in finite projective and affine spaces*,
  Electron. J. Combin. 21(4) (2014), #P4.13.
* T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q² − 1)/2*,
  J. Combin. Theory Ser. A 133 (2015) 307–338.
* F. Ihringer, *The classification of Boolean degree 1 functions in high-dimensional finite vector
  spaces*, arXiv:2312.03975 (2024).
* R. Lidl, H. Niederreiter, *Finite Fields*, 2nd ed., Encyclopedia of Mathematics and its
  Applications 20, Cambridge University Press, 1997.
* B. D. McKay, A. Piperno, *Practical graph isomorphism, II*, J. Symbolic Comput. 60 (2014) 94–112.
* T. Penttila, G. F. Royle, *Sets of type (m, n) in the affine and projective planes of order nine*,
  Des. Codes Cryptogr. 6 (1995) 229–245.
* L. Perron, F. Didier, *CP-SAT*, Google OR-Tools, https://developers.google.com/optimization.
* M. Rodgers, *Cameron–Liebler line classes*, Des. Codes Cryptogr. 68 (2013) 33–37.
* M. Rodgers, *Cameron–Liebler line classes (extended version)*, arXiv:2006.16352 (2020).
* M. Tallini Scafati, *I k-insiemi di tipo (m, n) di uno spazio affine $A_{r,q}$*, Rend. Mat. (7) 1
  (1981) 63–80.
* The Mathlib Community, *The Lean mathematical library*, commit `0df444a360`.
