# Numbers in Paper A and what produced each

House rule: every count in the paper is traceable to a command in the deposit, or to a Lean
declaration. The run numbers R1–R16 are those of `Papers/two_intersection/reproduction/
REPRODUCTION_REPORT.md` (runs of 2026-12-02, from a clean copy of `support.zip`, inputs hashed
before the run); the full logs are in `reproduction/logs/`. The Lean declarations are in
`AFM/PaperA/lean/`. `NUMBERS.md` identifies computational, Lean and hand-derived
sources; a number tagged hand-derived is not re-derived by a command.

## Computed

| number in the paper | where | produced by |
|---|---|---|
| 390 lines in 10, 260 in 15 (K₁) | §3.1, Table 1 of the draft | R1: `python3 verify_gen.py out/q25/AG2_25_class0.json`; independently by the 48-row kernel table (R4) and by `verify.py` |
| 325 points for the complement | §3.1 | R2: `python3 verify_gen.py out/q25/AG2_25_class4.json` |
| 29 tens and 19 fifteens among the 48 orbits | §3.1 | the table itself (Appendix A of the draft, Tables 2–3 here); 29·13+13 = 390 and 19·13+13 = 260 check out |
| 300 = 1 + 10·26 + 3·13 | §3.1 | construction; also `TwoInt.q25_size` (arithmetic) |
| 1344 sets, 672 of size 300, 2114 admissible vectors, rank 17, 32 free variables | §3.2, Prop 3.4 | R3: `python3 linalg25.py` (11.7 s); identical to the CP-SAT enumeration `enum25.py` |
| eight classes, stabilisers 26/13/13/13, orbit sizes 96 and 192, 2496 | §3.2, Table 4 | R13: `python3 classify25.py` (117 s, nauty); 2496 from the normaliser computation, 96 = 2496/26 and 192 = 2496/13 also `TwoInt.normaliser_orbits` |
| 1536 C-invariant sets, 768 of size 1176 | §3.3, Thm 3.5 | R9: `python3 linalg49.py 20` and `linalg49.py 27` |
| 3 227 750 and 8 011 312 half-vectors; 160 pairs; 216 for the other normalisation; 384, 80, 188 | §3.3, Thm 3.5 | R9, R10; the two half-counts independently by R12: `python3 dpcount49.py` (234 s) |
| 1400 lines in 21, 1050 in 28 (K′₁, K′₂) | §3.3, Table 5 | R6: `python3 verify_gen.py AG2_49_class1/2.json` |
| same 160 pairs from a second join implementation | §3.3 | R11: `python3 linalg49_join2.py 20` / `27` (270 s each) |
| 3240 points, 3690 lines in 36, 2952 in 45, stabiliser 82 | §3.4 | R7 (7.35 s), R8 (25/25 representatives), R15: `./caut graphs/q81_committed.graph` (139 s, nauty 2.8.9 on a second machine) |
| published q=81 sets: stabiliser 6, 41 ∤ 6 | §3.4, Thm 1.1(d) | R16: `./caut graphs/q81_KS_*.graph` (85 s, 61 s), reproduced on a second machine |

## Searches (negative or partial results)

| statement | produced by |
|---|---|
| 41 ones and 20 twos in the q=81 kernel; \|ĉ\| = 81, 1, 9; image 9³²3³²; $N_{\mathrm{heur}}$ 52.7 | R5: `python3 q81_system.py` |
| 7799 σ-invariant sets in 50 min, of which 3419 have D₀ ⊆ K; 25 orbits, each of 320 σ-invariant sets (640 sets in all) | §3.4; CP-SAT run `enum81_dih.py`, log in `reproduction/logs/` |
| q=121: infeasible after 111 s (σ-invariant model); no solution in 1000 s and 6000 s (plain model) | §3.3, §3.4; `logs/` |
| q=169: no solution in 3000 s and 6000 s | §3.3, §3.4; `logs/` |
| q=49 CP-SAT cross-check did not terminate in 90 min | §3.3; `logs/` |
| no set of type (3,6) in AG(2,9) invariant under the order-5 subgroup | R6/§3.6; exhaustive search log |
| no example in AG(3,9) invariant under a subgroup of order ≥ 4 | §3.6; search log |

## Formalised (Lean)

| number / identity | declaration |
|---|---|
| \|I\| = q−2 and q\|I\| = Mm + s\|B\| imply \|B\| = q−s−1 | `TwoInt.card_B` |
| (q−2)² − (q−s−1)² = (s−1)(s+1)(2s−3) | `TwoInt.delta_identity` |
| 29·13 + 13 = 390, 19·13 + 13 = 260, 390 + 260 = 650 | `TwoInt.q25_line_counts` |
| 1 + 10·26 + 3·13 = 300 | `TwoInt.q25_size` |
| 2496/26 = 96, 2496/13 = 192 | `TwoInt.normaliser_orbits` |
| 25 − 5 − 1 = 19 | `TwoInt.q25_B` |

## Numbers that are not here

The paper's §2.1 parameters table (13/8, 18/13, 25/18, 32/25, 10, 15, 21, 28) is the draft's
Table 1, computed from the two displayed equations by hand in the draft; it is reproduced in the
paper unchanged and is not re-derived by a command. The heuristic values (1.9, 80, 16, 53,
4×10⁻⁴, 3×10⁻⁸) are the draft's Table 5 (Table 6 here), from `agq.py`; R5 reproduces the q=81
entry (52.7 → 53).
