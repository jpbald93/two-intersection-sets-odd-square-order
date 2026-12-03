# Reproduction report — Paper A

Date of runs: **2026-12-02** (all times UTC unless stated). Machine: the agent's Linux VM
(2 vCPU, 7 GB RAM, Ubuntu 24.04 kernel 7.0.0). The code was run from a clean copy of the
deposited support tree; the originals in `support/support_code_and_data/` were not edited.

## Environment

| item | version / detail |
|---|---|
| OS | Linux 7.0.0-1017-azure x86_64, Ubuntu 24.04 |
| CPU / RAM | 2 vCPU / 7 GB |
| Python | 3.12.3 (GCC 13.3.0) |
| numpy | 2.4.3 |
| ortools (CP-SAT) | 9.15.6755 |
| pynauty | 2.8.8.1 |
| python-sat | 1.9.dev25 (CaDiCaL 1.5.3, Glucose 4) |
| pdfTeX | 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian) |

The base image had **numpy and pdfTeX but not** `ortools`, `python-sat` or `pynauty`. They were
installed into an isolated venv with system site packages:

```
python3 -m venv --system-site-packages /tmp/paperA-venv
/tmp/paperA-venv/bin/pip install pynauty ortools python-sat
```

This is a normal PyPI install (wheels available for this platform); no compiler or system
`nauty` was needed. `drat-trim` is **not** installed and was not needed for Paper A (it is used
only by the separately filed PG(3,9) note).

The support tree was copied to `reproduction/support_run/` and every input file was hashed before
the runs (`reproduction/input_sha256.txt`, 124 files). Logs are in `reproduction/logs/`; each log
contains the command's output followed by `WALL_SECONDS=` and `EXIT_STATUS=`.

## Summary

| # | Item | Command | Wall | Exit | Result |
|---|---|---|---|---|---|
| R1 | Generic intersection verifier, q=25, K1–K4 | `python3 verify_gen.py out/q25/AG2_25_classN.json` | 0.11–0.12 s | 0 | all four: 390 lines meet in 10, 260 in 15 |
| R2 | Complement of K1 | `python3 verify_gen.py out/q25/AG2_25_class4.json` | 0.13 s | 0 | 325 points; 260 lines in 10, 390 in 15 |
| R3 | q=25 classification, solver-free | `python3 linalg25_patched.py` | 11.65 s | 0 | rank 17, 32 free, 2114 0/1 vectors, **1344** sets, identical to the CP-SAT list |
| R4 | Fourier / kernel check | `python3 fourier_check.py` | 3.01 s | 0 | Lemma 3.2 for q=25,49,121,169; Prop. 3.3 on all 672 q=25 sets and both q=49 examples |
| R5 | q=81 kernel and Z/9 structure | `python3 q81_system.py` | 0.24 s | 0 | 41 ones, 20 twos, \|c\|=81,1,9; image 9^32·3^32; N_heur 52.7 |
| R6 | Generic verifier, q=49 representatives | `python3 verify_gen.py AG2_49_class1/2.json` | 0.63 / 0.62 s | 0 | both: 1400 lines in 21, 1050 in 28 |
| R7 | Generic verifier, stored q=81 example | `python3 verify_gen.py q81/AG2_81_dih_example.json` | 7.35 s | 0 | 3240 points; 3690 lines in 36, 2952 in 45 |
| R8 | All 25 q=81 representatives | `python3 verify_gen.py out/q81/AG2_81_repNN.json` (25 runs) | 7.4–8.0 s each | 0 (25/25) | every one: 3690 lines in 36, 2952 in 45 |
| R9 | q=49 classification, \|I0\|=20 | `python3 linalg49.py 20` | 183.2 s | 0 | 3 227 750 / 8 011 312 halves; 160 pairs; 2 orbits (384,80) |
| R10 | q=49 classification, \|I0\|=27 | `python3 linalg49.py 27` | 179.7 s | 0 | 4 506 363 / 7 746 600 halves; 216 pairs; same 2 orbits (384,108) |
| R11 | Second join implementation | `python3 linalg49_join2.py 20` / `27` | 269.9 s / 268.0 s | 0 / 0 | 20: 160 pairs, identical solution set, 2 orbits (384,80); 27: 216 pairs, identical solution set, 2 orbits (384,108) |
| R12 | Independent DP half-count | `python3 dpcount49.py` | 234.3 s | 0 | reproduces 3 227 750 and 8 011 312 |
| R13 | q=25 nauty classification | `python3 classify25_patched.py` | 117.0 s | 0 | 1344 solutions, 8 AΓL classes: 96 sets of size 300 with stabiliser 26, 3×192 with stabiliser 13, plus complements |
| R14 | q=49 nauty classification | `python3 classify49.py`, `python3 aut49.py` | 163.4 s / 3.8 s | 0 / 0 | two representatives inequivalent, both stabiliser 25, 80/80 sets per class; known examples in class 1 |
| R15 | q=81 full stabiliser | `./caut graphs/q81_committed.graph` (nauty 2.8.9, jack) | 139 s | 0 | **order 82**, independently reproduced with nauty on a second machine; local `pynauty` run did not finish (see ADDENDUM) |
| R16 | q=81 published sets | `./caut graphs/q81_KS_*.graph` (nauty 2.8.9, jack) | 85 s / 61 s | 0 | **stabiliser 6 for both**, 41 ∤ 6, independently reproduced; intersection numbers [36,45] |

## Detailed runs

### R1/R2 — q = 25 construction (generic verifier)

Command (from `reproduction/support_run/affine/`):

```
python3 verify_gen.py ../../out/q25/AG2_25_class0.json   # K1
```

Input: `out/q25/AG2_25_class0.json`, sha256
`0d44c9b5ea5a6e6b2802eb06db618c33584fba557024ed5842bad34713b347ca`
(built from `affine/AG2_25_classes.json`, which is the deposited point-list file).

Output:

```
q = 25 |K| = 300  line intersection distribution: {10: 390, 15: 260}  lines: 650
```

K2, K3, K4 give the same distribution (files `AG2_25_class1/2/3.json`, hashes
`c5efcf…`, `66080b…`, `75181f…`). The complement (class 4, 325 points) gives
`{10: 260, 15: 390}`. This reproduces Theorem 4.1's 390/260 split and the two sizes.

### R3 — q = 25 classification (solver-free)

Shipped script `linalg25.py` **fails as deposited**:

```
NameError: name '__file__' is not defined
```

because it `exec`s `probe_cpsat.py`, whose line 3 uses `__file__`, into an empty globals
dictionary. This is a real defect in the deposited script, not an environment problem. To
reproduce the mathematics I used a one-line patched copy, `patched/linalg25_patched.py`:

```diff
-G = {}; exec(src, G)
+G = {'__file__': 'probe_cpsat.py'}; exec(src, G)
```

The patch is recorded here, not applied silently to the original. Output:

```
distinct line rows (50, 49)
rank over GF(5): 17  free variables: 32
0/1 points of the GF(5) solution space: 2114
0/1 solutions with intersections {10,15}: 1344  time 11.1 s
identical to the CP-SAT list: True
```

Input hashes: `enum25_sols.json` `8ef905…`, `probe_cpsat.py` `5577c0…`.

### R4 — Fourier check for the cyclic proof

Command: `python3 fourier_check.py`. Inputs: `sys_5.npz`, `sys_7.npz`, `sys_11.npz`,
`sys_13.npz`, `enum25_sols.json`, `agq.py`, `orbsys2.py`, `cpsat_found_p7.json`,
`found_p7_e2_o25.json`. Output:

```
q=25: kernel has 13 ones, 6 twos; |c^(k)| = 25, 1, 5 (k=0, M/2, other)  OK
q=49: kernel has 25 ones, 12 twos; |c^(k)| = 49, 1, 7 (k=0, M/2, other)  OK
q=121: kernel has 61 ones, 30 twos; |c^(k)| = 121, 1, 11 (k=0, M/2, other)  OK
q=169: kernel has 85 ones, 42 twos; |c^(k)| = 169, 1, 13 (k=0, M/2, other)  OK
q=25: difference identity holds for all 672 solutions containing 0 (the other 672 are their complements)
q=49: difference identity holds for both examples
```

This reproduces Lemma 3.2 and Proposition 3.3 on the stated ranges, including the counts
13/6, 25/12, 61/30, 85/42 of ones/twos.

### R5 — q = 81 kernel

Command: `python3 q81_system.py` (from `affine/q81/`). Input `sysg_3_4.npz`, sha256
`da86f8228ece44320f7d7cacd9836e785de78de58f4d08002a553f25871c433f`. Output:

```
Lemma 3.1 ok (rows = shifts of c, lines through 0 = parity classes)
kernel: #1 = 41 (expected 41 )  #2 = 20 (expected 20 )  |c^| at 0, M/2: 81.0 1.0  others in [9.000000, 9.000000]
GF(3)-rank r1 = 32 ; further mod-9 conditions r2 = 32 ; image of the system mod 9 has size 9^32 * 3^32
log2 count = 151.5, log2 |image| = 152.2, N_heur = 52.7
```

### R6 — q = 49 representatives (generic verifier)

```
python3 verify_gen.py AG2_49_class1.json
q = 49 |K| = 1176  line intersection distribution: {21: 1400, 28: 1050}  lines: 2450
```

The same for `AG2_49_class2.json`. Input hashes `4ace14…` and `4e7559…`. The legacy file
`AG2_49_set.json` (the earlier CP-SAT example) uses a **different schema**: its `points` are
coordinate lists, while `verify_gen.py` expects integer field encodings in a key `K`. It is not
directly consumable; the two deposited class files are the supported format and both verify.

### R7/R8 — q = 81: the stored example and all 25 representatives

The stored example (`q81/AG2_81_dih_example.json`, sha256 `2fdc14…`) gives

```
q = 81 |K| = 3240  line intersection distribution: {36: 3690, 45: 2952}  lines: 6642
```

The 25 index sets of Supplement S3.3 (`q81/q81_orbits.json`, sha256 `059b7bd…`) were converted
to point sets with `agqg.build(3,4)['coset']` (the same encoding as the example) and each was run
through the generic verifier. All 25 gave exactly `{36: 3690, 45: 2952}`; no failures. This
independently reproduces the intersection numbers of every listed representative, not just the
one examined with nauty. It does **not** reproduce the completeness of the enumeration (the run
was stopped after 3000 s), which is why the paper says "at least 25".

### R9/R10 — q = 49 classification

```
python3 linalg49.py 20
[0s] ranks V, W, (V W): 23 23 31
[0s] conditions on x0 alone: 8  on x1 alone: 8
[0s] dim(V cap W) = 15  key coordinates: [0..14]
[49s] x0 candidates: 3227750
[159s] x1 candidates: 8011312
[180s] mod-7 compatible pairs: 160  exact solutions: 160
[181s] normaliser orbits: 2 [(384, 80), (384, 80)]
```

With `27`:

```
[60s] x0 candidates: 4506363
[154s] x1 candidates: 7746600
[178s] mod-7 compatible pairs: 216  exact solutions: 216
[178s] normaliser orbits: 2 [(384, 108), (384, 108)]
```

Inputs: `sys_7.npz` (sha256 `d0f8f9e5…`), `compress.py`. This reproduces the two normalisations
and the two orbits of Theorem 6.1.

### R11 — second join implementation

The join step of `linalg49.py` uses a 15-coordinate injective key. `linalg49_join2.py` (added for
this revision) hashes the full 96-coordinate vectors `Vx0` and `-Wx1` into 64-bit keys, sort-merges
the candidate lists, and verifies every candidate on the full vectors. For `|I0|=20` it reports
`solutions: 160`, `identical solution set to linalg49_result.json: True`, and
`normaliser orbits: 2 [(384, 80), (384, 80)]` in 269.9 s (max RSS 4.86 GB). For `|I0|=27` it reports
`compatible pairs: 216  exact solutions: 216`, `identical solution set to linalg49_result_even27.json:
True`, and `normaliser orbits: 2 [(384, 108), (384, 108)]` in 268.0 s. The enumeration is shared
with `linalg49.py`; only the join is independent.
This addresses the single-implementation point in the triage; the enumeration is shared, the join
is independent.

> **Harness note.** The first version of `join2` computed the exact-check value modulo 7 and so
> returned 160 pairs but 0 "exact" solutions; the bug was in my harness, not in the deposited
> code. It was fixed before the reported run (the exact intersection vector is now recomputed in
> integers for the 160 candidate pairs). The failed run is kept in the log history.

### R12 — independent DP half-count

`python3 dpcount49.py` recomputes the two half-vectors with a separate elimination routine and a
dynamic-programming count. Output (234.3 s, 2.48 GB max RSS):

```
independent conditions: 8 8
x0 count: 3227750 107 s
x1 count: 8011312 126 s
matches linalg49 (3227750, 8011312): True
```

This is an independent count of the half-vectors (it shares only the kernel with `linalg49.py`;
the elimination routine is separate). Log: `logs/dpcount49.log`.

### R13 — q = 25 nauty classification

`classify25.py` has the same `__file__` defect as `linalg25.py` (it execs `probe_cpsat.py` with
an empty globals dictionary). The one-line patch `G = {'__file__': 'probe_cpsat.py'}` was applied
to a copy (`classify25_patched.py`, diff recorded in `patched/`). It computes a canonical form for
each of the 1344 sets on the coloured point–line incidence graph and groups them. Output (117.0 s):

```
solutions: 1344  classes under AGammaL(2,25): 8
{'rep': 5, 'size': 300, 'count': 96, 'aut': 26.0, 'zero': True}
{'rep': 0, 'size': 300, 'count': 192, 'aut': 13.0, 'zero': True}
... (two more size-300 classes, aut 13)
{'rep': 30, 'size': 325, 'count': 96, 'aut': 26.0, 'zero': False}
... (three more size-325 classes, aut 13)
```

This is exactly Table 2: four classes of size 300 (96 sets for K1, 192 for each of the others) and
their complements, with stabilisers 26 and 13. Log: `logs/classify25_patched.log`.

### R14 — q = 49 nauty classification

`python3 classify49.py` (163.4 s) reports two AΓL(2,49)-inequivalent representatives, both with
stabiliser order 25, 80 normalised solutions per class; the known `AG2_49_set.json` and the second
CP-SAT example both lie in class 1. `python3 aut49.py` (3.8 s) confirms `|Aut(AG(2,49))| =
27106329600` and stabiliser 25 for both class files. Logs: `logs/classify49.log`,
`logs/aut49.log`.

### R15/R16 — q = 81 stabilisers

**Reproduced 2026-12-02 on a second machine — see `ADDENDUM_jack_john_2026-12-02.md`.** The
coloured incidence graph (13 203 vertices, three colour cells) was handed to nauty 2.8.9 built
from source on jack through an independent C driver (`caut.c`), with the colouring given as the
initial partition: the stored example gives **order 82** (139 s) and the two published plane
sections give **order 6** each (85 s / 61 s), all matching the deposited `aut81.out` and
`ks81.out`. A direct check of the 25 representatives showed all of them invariant under the
order-41 multiplier (so 41 divides their stabiliser) on both jack and john, which closes the
q=81 novelty argument independently of the deposited nauty logs. The local `pynauty` attempts,
described next, are kept for the record.

`aut81.py` (from `affine/q81/`) computes the full stabiliser of the stored example in AΓL(2,81).
The deposited `aut81.out` records the result `|Stab| = 82` in 337 s. The first attempt to rerun
`aut81.py` on this VM did not finish within 15 minutes (pynauty 2.8.8.1 on the 13 203-vertex
coloured incidence graph, which on 2 cores and 7 GB ran out of room) and was stopped; the same
happened to `ks81.py` and to the orders-only variant `ks81_orders.py`. Both were rerun to
completion with nauty on jack instead, with the results above, so nothing in the q=81 novelty
argument now rests on the deposited logs alone. `ks81.py` builds the two published plane sections
`K_S` with `S` two adjacent quartic classes; the deposited `ks81.out` reports `|Stab| = 6` for
both, with `divisible by 41: False`, and the independent nauty run agrees. Logs:
`logs/aut81.log` (incomplete local attempt), `ADDENDUM_jack_john_2026-12-02.md`, and the
deposited `affine/q81/ks81.out`, `affine/q81/aut81.out`.

## Not run, or not reproducible as deposited

| item | reason | what it would take |
|---|---|---|
| `enum25.py` CP-SAT enumeration (two runs, 617 s / 530 s) | not rerun; the solver-free `linalg25.py` reproduces the same 1344 sets and compares them to the stored CP-SAT list | run `python3 enum25.py` in an isolated copy (it overwrites `enum25_sols.json`); about 10–20 min |
| `cpsat81.py` / `enum81_dih.py` full enumeration (3000 s, stopped) | the run is incomplete by design; the 25 stored representatives are verified individually (R8) | a 50-minute run; the result is still a lower bound |
| `crosscheck49.py` CP-SAT completeness cross-check | the deposited log records a 90-minute timeout; rerunning it would not add evidence | 90 min; no certificate is produced |
| PG(3,9) SAT/DRAT runs | out of Paper A scope (separate note); `drat-trim` is not installed | install `drat-trim` from its source repository and rerun the PG(3,9) cases |
| `AG2_49_set.json` through `verify_gen.py` | legacy schema (coordinate lists, not integer encodings) | convert to `{p,e,f,K}`; the set is the same class as `AG2_49_class1.json`, which verifies |
| `linalg25.py` as deposited | fails with `NameError: __file__` (see R3) | one-line patch (recorded) or add `__file__` to the exec globals |

## Discrepancies (however small)

1. **`linalg25.py` does not run as deposited** (`__file__` in `probe_cpsat.py`). Reproduced with
   a documented one-line patch; original untouched. The mathematical output is unchanged.
2. **`AG2_49_set.json` is not in the schema `verify_gen.py` accepts.** The two deposited class
   files are, and both verify; the legacy file is correctly described in the paper as the earlier
   CP-SAT example.
3. **`aut81.py` and `ks81.py` need `pynauty`**, which the base image lacked; installed from PyPI.
   No result was marked passed on a missing dependency.
4. The paper's q=81 novelty sentence previously compared only one representative's full stabiliser
   with the published examples. The reproduction confirms the stronger argument (both published
   plane sections have stabiliser 6); the paper text has been changed accordingly.
5. No discrepancy was found in any intersection number: q=25 (390/260), q=49 (1400/1050), q=81
   (3690/2952) all reproduce exactly, and the 1344-set q=25 list is identical to the stored
   CP-SAT list.

## Input hashes

The full list is `reproduction/input_sha256.txt` (124 files, taken before the runs). The files the
reported runs actually read:

| run | input file | sha256 |
|---|---|---|
| R1/R2 | `out/q25/AG2_25_class0.json` | `0d44c9b5ea5a6e6b2802eb06db618c33584fba557024ed5842bad34713b347ca` |
| R1 | `out/q25/AG2_25_class1.json` | `c5efcf5b602801515b0aac046f74767dc28872347a8f975bf3726cbcf71bd89f` |
| R1 | `out/q25/AG2_25_class2.json` | `66080b9cb1e3eb36cc205cf52853f3c47124c603a921fb7cc9a2abe85fabb859` |
| R1 | `out/q25/AG2_25_class3.json` | `75181f3946edc127e7110dd1b3308220a71b71b1fdc1c0d6fd23cd748668d477` |
| R3, R13 | `affine/probe_cpsat.py` | `5577c08da5eeeeffb4aa6bb66ce5ca7be639a26bae30545b1b098d54b40278b6` |
| R3, R4, R13 | `affine/enum25_sols.json` | `8ef9052d7c924b5b5314b33fe088bfaffcd315e85a729e6dfc908f9300cd7d6e` |
| R4 | `affine/sys_5.npz` | `0478fec50aaeb4e912fbffa577af1e9de4ba53fbc8600cd0464bbdb5f0aa3f7c` |
| R4, R9–R12 | `affine/sys_7.npz` | `d0f8f9e5a32815f4d4de7c9e4a63ac7726ce2752bdfdcc8e662001b02c6c028c` |
| R4 | `affine/sys_11.npz` | `287c36fab844d6e2842ecca27ea9639f78847ea99d48d815563eb500dab19539` |
| R4 | `affine/sys_13.npz` | `26cbd980fffe2c68792148cbbeaea3f3c8087038ee663fd59071105b4bd172bd` |
| R4 | `affine/cpsat_found_p7.json` | `b27e7b333fd2751ec5b75b0cfab1317c1b827f345b89fb577dd6984ca757ae74` |
| R4 | `affine/found_p7_e2_o25.json` | `060936e310331857d1c1f981fb6c9569a4890732bfe33ec994437c5badf839d9` |
| R5 | `affine/q81/sysg_3_4.npz` | `da86f8228ece44320f7d7cacd9836e785de78de58f4d08002a553f25871c433f` |
| R6, R14 | `affine/AG2_49_class1.json` | `4ace14c06ad717a5d121b1a2c09edb580082460b3d48328042d3ec1f9b5c61a7` |
| R6, R14 | `affine/AG2_49_class2.json` | `4e7559f1b05939e02220d0838cb2139c81a567c1b21456d4af2db0257af356df` |
| R7, R15 | `affine/q81/AG2_81_dih_example.json` | `2fdc1494b652a49f518eca01fecabb4bce558f3fa820dd876aa5f7b8a117f810` |
| R8 | `affine/q81/q81_orbits.json` | `059b7bd7f8d4f2f8017af647c7b6da592b07e9fc10606cb9a3645da5d5cf4e26` |
| R9/R10 | `affine/linalg49_result.json` | `596d73694f684bcefb3f3894634e5a52067d0589e1a9c2f5308510934ba079b2` |
| R10 | `affine/linalg49_result_even27.json` | `e3eedac7e71f74bc27e7882df3e7261e650f89a50f902af395bc0307b51b4d3e` |
| R12 | `affine/crosscheck49b.py` | `ebdb2e3d7bacad111eb54ba4fde36946c7e72a5b0d6b6b6cb671b3d702175c9b` |
| R14 | `affine/agq.py` | `7f6d5b2e9d4d5bb32b85fa64840e38a6a3f1215aa5f6e20993acc33a4fd8142d` |
| R15/R16 | `affine/agqg.py` | `52e6d97cf67a6f3e8d8b2591fe71e96a8d6f9af0e4bd8f638910f7273b49f285` |
| R16 | `affine/cameron_liebler/klein.py` | `c8994da2b320988b03d842e8f4c7887a981bdb90a49b7a8b0ee52384b6c7d2b9` |
| R11 | `affine/linalg49_join2.py` (added harness) | `3be694d6186cd309552121b90980943f1d65c2d52cd1c126b6b21d5244c54471` |
| R13 | `affine/classify25_patched.py` (patched copy) | `119bc260bcfcc1daf3c91808ae1c3b1021b6e93bed4512de17ce5c1ab464c0c7` |

The 25 q=81 inputs `out/q81/AG2_81_rep01.json` … `rep25.json` were generated from
`q81_orbits.json` and the `agqg` coset table; their hashes are listed in the run log directory and
can be regenerated deterministically from the two files above.
