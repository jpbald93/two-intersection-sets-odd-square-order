# TwoInt Lean development — completion receipt (2026-12-03)

Machine: jack `jackagent@100.72.132.55`, tree `~/twoint` (package `TwoInt`, Lean 4.33.1,
Mathlib pin `0df444a360` at `~/paperN/.lake/packages/mathlib`).

Result: the definitions and arithmetic listed in §1.2 of the paper, in Lean 4 with Mathlib, with no
`sorry`/`admit`/`native_decide` under `TwoInt/`.

- `lake build`: `Build completed successfully (8710 jobs).`
- `lake env lean checks/Axioms.lean`: all fifteen theorems on `[propext, Classical.choice, Quot.sound]`.
- modules: three files under `TwoInt/` plus the root `TwoInt.lean`, 263 lines (266 with the root),
  19 declarations.

## sha256 of the tree at the pin `bedd20f80371`

```
d2f3827860134420a6790e8d02edced1f7bff7d0c0b5196de43acf234d2cf045  TwoInt.lean
de842d232e242c9d02e2092904a55e14d0bc88cf581abbc6b9c2be82ff81ca0d  TwoInt/Counts.lean
03aeccda29d1c2043769c969bb65d0925c0bf6098f15cf90d2a12c5b465835cf  TwoInt/Cyclic.lean
928c1d868cc36527b57c7e344fc1118117d7bc051151bfc8fa96a19ae1917c24  TwoInt/Defs.lean
667a2c075b15de6f0f77a7e078d01675f948cba7137b1fde99427990b6138c16  checks/Axioms.lean
df96aaadad1332af3c7e38a1d2e2adc8d31354157f7c9ab12e10cf299b9ca7b7  lakefile.toml
3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71  lean-toolchain
```

The later commits of this repository add the paper, the audit reports and the computational package;
they do not change any file above. `git ls-files -s bedd20f80371` reproduces these bytes.
