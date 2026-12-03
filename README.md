# Two-intersection sets of odd square order

Lean 4 / Mathlib development and computational package accompanying the paper
`Two-intersection sets of odd square order.pdf` (LaTeX source `paper.tex`).

The paper constructs two-intersection sets of type (10, 15) in AG(2, 25) and of type (21, 28) in
AG(2, 49), classifies the coset-union sets at those orders under a collineation of the stated order,
finds at least 25 inequivalent sets of type (36, 45) in AG(2, 81), and gives a cyclic reformulation of
the coset-union problem with a Fourier duality.

The classifications are exhaustive computer searches. What is formalised in Lean is the layer the
computation rests on: the definition of a set of type (m, n), the complement and singleton facts, the
correlation count behind the cyclic reformulation (`TwoInt.corr_count`), the arithmetic of the Fourier
duality (`TwoInt.card_B`, `TwoInt.delta_identity`), and the arithmetic of the q = 25 counts. There is
no `sorry`, `admit` or `native_decide` under `TwoInt/`, and every theorem depends only on the three
standard axioms `[propext, Classical.choice, Quot.sound]`. The paper's §1.2–§1.3 and §4.2–§4.3 state
exactly which numbered results have a formal counterpart (none of the nine) and which do not.

## Layout

| path | what it is |
|---|---|
| `TwoInt/` | the development: three modules (`Defs`, `Cyclic`, `Counts`), 263 lines, 19 declarations |
| `TwoInt.lean` | the default build target |
| `checks/Axioms.lean` | the axiom print for all fifteen theorems |
| `check.sh` | builds, prints the axioms, requires the three standard ones, and rejects `sorry`/`admit`/`native_decide` |
| `code/support.zip` | the computational package: point sets, CP-SAT and CaDiCaL encodings, the solver-free q = 25 and q = 49 searches, the nauty scripts, the verifiers, the cyclic model |
| `reproduction/` | the reproduction report of 2026-12-02 and the q = 81 nauty re-runs on jack and john |
| `PIN.md` | toolchain, Mathlib revision, job count, axiom line, pin |
| `REPORT_COMPLETION.md` | completion receipt with the SHA-256 of every Lean source file |
| `reports/` | the independent reviews of 2026-12-03: the referee report, re-review and targeted check, and the final pre-deposit review |
| `layers/` | the layer 13–15 audit: blind re-statement and bidirectional comparison, restatement audit, literature claims, reconciliation |
| `literature/` | the literature search record (2026-12-02) and a pointer to the current claim table |
| `VERIFICATION.md` | the full verification record: what was run, what was not, and what it supports |
| `NUMBERS.md` | every number in the paper mapped to the run that produced it |
| `STATEMENT_SHEET.md` | a formalisability verdict per numbered statement |
| `paper.pdf`, `paper.tex` | the paper |

## Build and check

Requires [elan](https://github.com/leanprover/elan) with `leanprover/lean4:v4.33.1`, and a Mathlib
checkout at `0df444a360` (see `PIN.md` for the git pin to use in `lakefile.toml`).

```
lake build      # -> Build completed successfully (8710 jobs).
bash check.sh   # -> CHECK PASS (15 theorems, standard axioms only)
```

The job count is from the machine the development ran on, with Mathlib at the pin above. `check.sh`
prints the axiom line for every theorem and refuses anything that is not
`[propext, Classical.choice, Quot.sound]`.

## Computations

The package `code/support.zip` reproduces the numbers of §3 and §4.1: extract it and run the commands
listed in `NUMBERS.md` and in the reproduction report. Versions used: Python 3.12.3, numpy 2.4.3,
ortools 9.15.6755, pynauty 2.8.8.1, python-sat 1.9.dev25, nauty 2.8.9. The q = 81 nauty runs used
nauty 2.8.9 built from source; the re-runs on two machines are in `reproduction/`.

## What is not here

No tamper or mutation battery was run on the Lean tree: it is 263 lines of definitions, counting and
arithmetic, and a tamper test would test Lean rather than the mathematics. There is no second-machine
rebuild of the Lean tree. The classifications and searches are Python and nauty, not Lean; the paper
labels every one of them as computation. The Lean docstrings in `TwoInt/` are the ones audited at the
pin and are left unchanged.
