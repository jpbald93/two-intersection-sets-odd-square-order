# Addendum — the two q = 81 computations that did not finish locally

Date: 2026-12-02. Companion to `REPRODUCTION_REPORT.md`, whose rows **R15** and **R16** were the
only items marked "not completed". Both are now reproduced independently, on two different
machines, with a different automorphism engine from the deposited `pynauty` run.

The local box used for the main report has 2 cores and 7 GB of RAM; `pynauty.autgrp` on the
13 203-vertex incidence graph did not finish within 15 minutes there. Two spare machines were used,
and the two classifications that the report ran locally were repeated on john as a second-machine
control:

| host | hardware | OS | role |
|---|---|---|---|
| jack (`jackagent@100.72.132.55`) | AMD Ryzen AI MAX+ 395, 32 cores | Linux 7.0.0 | nauty 2.8.9 built from source; the three stabiliser orders |
| john (`john@100.101.160.66`) | Apple M5 Pro, 18 cores | macOS 27.0 | q = 25 and q = 49 classifications; the 25-representative invariance check |

Independence: neither host has `pynauty`. On jack the graph is handed to nauty's `densenauty`
through a purpose-written 70-line C driver (`caut.c`, in this folder) with the vertex colouring
given as the initial partition (`options.defaultptn = FALSE`); the graph is built by an
independent Python script (`mkgraphs.py`, in this folder) that writes a plain edge list. So the
engine, the driver, the input format and the machine all differ from the deposited run.

## R15 — full stabiliser in AΓL(2,81) of the committed q = 81 example

Graph: points 0 … 6560 of AG(2,81) (vertex colour 0 = in K, 1 = outside K) joined to lines
6561 … 13202 (colour 2); 13 203 vertices, 538 002 edges, 3 colour cells.

```
$ ./caut graphs/q81_committed.graph
graphs/q81_committed.graph n=13203 cells=3 edges=538002 order=82
  wall 139.14 s, rss 23148 KB
```

Input: `q81/cpsat81_found_dih_s0.json`, sha256
`6240008319167421579790eb0064dbd195d0150f04f620d0d2e4db50751dee35` (|K| = 3240).

Deposited `aut81.out`: order 82 in 337 s. **Reproduced: 82.**

## R16 — stabilisers of the two published Feng–Momihara–Xiang sets K_S

Built in the GF(3^12) model exactly as `ks81.py` builds them (S = two adjacent quartic classes),
line-intersection numbers computed directly:

```
K_S C0uC1  |K| = 3321  intersection numbers [36, 45]
K_S C1uC2  |K| = 3240  intersection numbers [36, 45]

graphs/q81_KS_C0uC1.graph n=13203 cells=3 edges=538002 order=6   wall 84.69 s
graphs/q81_KS_C1uC2.graph n=13203 cells=3 edges=538002 order=6   wall 61.42 s
```

Deposited `ks81.out`: both 6, 41 ∤ 6. **Reproduced: 6 and 6, and 41 ∤ 6.**

## The "25 new classes" argument, checked representative by representative

The paper's q = 81 novelty statement does not need the stabiliser of every representative: it
needs (i) that each of the 25 deposited representatives carries a subgroup of order 41, and
(ii) that the published sets do not. Both were checked directly, in the GF(3^8) model, with the
multiplier m = x^160 (order 41) applied to the whole point set:

```
order-41 multiplier m = 2391 verified (m acts on all 6561 points)
AG2_81_rep01.json |K| = 3240  m41-invariant = True  intersections = [36, 45]  OK
...
AG2_81_rep25.json |K| = 3240  m41-invariant = True  intersections = [36, 45]  OK
K_S C0uC1 |K| = 3321  intersections = [36, 45]  OK
K_S C1uC2 |K| = 3240  intersections = [36, 45]  OK
PASS
```

25/25 representatives are invariant under the order-41 multiplier, so 41 divides their stabiliser
in AΓL(2,81); both published sets have stabiliser 6, and 41 ∤ 6. Stabiliser order is invariant
under conjugation, so none of the 25 is AΓL(2,81)-equivalent to either published set. Run
independently on both john (33.0 s) and jack (43.7 s), same result.

Hashes of the inputs read (paths under `support_code_and_data/affine/`): `q81/agqg.py`
`11e56753…` (the copy `aut81.py` imports; `affine/agqg.py` `52e6d97c…` differs only by one
`sys.path` line), `agq.py` `7f6d5b2e…`, `cameron_liebler/klein.py` `c8994da2…`, and the 25
representatives as a set `f7e5523e…` (`AG2_81_rep01.json` `7d2bad71…`, `AG2_81_rep25.json`
`8a388d27…`).

## Independent re-run of the q = 25 classification on john

Same script as R3, run unpatched-except-for-the-logged-patch on a second machine:

```
$ python3 linalg25.py
distinct line rows (50, 49)
rank over GF(5): 17  free variables: 32
candidates after first 8 coordinates: 2816746 1.4 s
0/1 points of the GF(5) solution space: 2114
0/1 solutions with intersections {10,15}: 1344  time 1.6 s
identical to the CP-SAT list: True
real 2.06 s
```

**1344 sets reproduced**, identical to the deposited CP-SAT list (local run: 11.65 s).

## q = 49 classification on a second machine

Also run on john (Python 3.12.15, numpy 2.5.5, ortools from PyPI), same script as R9/R10:

```
$ python3 linalg49.py 20        $ python3 linalg49.py 27
x0 candidates: 3227750          x0 candidates: 4506363
x1 candidates: 8011312          x1 candidates: 7746600
mod-7 compatible pairs: 160     mod-7 compatible pairs: 216
normaliser orbits: 2 [(384, 80), (384, 80)]
                                normaliser orbits: 2 [(384, 108), (384, 108)]
real 35.75 s                    real 37.00 s
```

**160 and 216 pairs in the same two orbits, reproduced** (local run: 183 s / 180 s, same numbers).

## The deposited-script defect, seen from a clean machine

`linalg25.py` and `classify25.py` exec `probe_cpsat.py` with a bare `G = {}` namespace, and
`probe_cpsat.py` uses `__file__`. On a machine that has never run the code this fails at once:

```
NameError: name '__file__' is not defined
```

The one-line patch already logged in the main report fixes it:
`G = {'__file__': 'probe_cpsat.py'}; exec(src, G)`. This is a packaging defect, not a
mathematical one, and it is worth fixing in the deposited archive before anything is submitted.

## What this changes

Nothing in the paper text: the §6/§7 statements about q = 81 already rest on the published
stabiliser order 6 and 41 ∤ 6, and those numbers now have an independent, second-engine
confirmation. R15 and R16 move from "not completed" to "reproduced on a second machine".

Files added to this folder: `ADDENDUM_jack_john_2026-12-02.md`, `mkgraphs.py`, `caut.c`,
`john_jobs.py`.
