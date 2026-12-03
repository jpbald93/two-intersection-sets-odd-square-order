# Pin

| item | value |
|---|---|
| Lean | `leanprover/lean4:v4.33.1` (elan) |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| package | `TwoInt`, default target `TwoInt` |
| `lake build` | `Build completed successfully (8710 jobs).` |
| `#print axioms` on all 15 theorems | `[propext, Classical.choice, Quot.sound]` only |
| modules | 3 files under `TwoInt/` plus the root `TwoInt.lean`, 263 lines (266 with the root) |
| declarations | 19 |
| forbidden constructs | none (`sorry`, `admit`, `native_decide`) |
| Lean tree pin | commit `bedd20f80371` of this repository |

The audit layers 13–15 and the independent review of 2026-12-03 were run on this tree and on the
paper text at this pin. The Lean sources are unchanged since that commit; the later commits in this
repository add the paper, the reports and the computational package only.

`lakefile.toml` as committed carries a local `path` dependency for Mathlib, the checkout the
development ran on. On another machine, replace the `[[require]]` block with the git pin:

    [[require]]
    name = "mathlib"
    git = "https://github.com/leanprover-community/mathlib4"
    rev = "0df444a360eaa60ab8c11dca51a86af692955474"

File hashes: `REPORT_COMPLETION.md` lists the SHA-256 of every Lean source file at the moment the
axiom print was taken, and `git ls-files -s bedd20f80371` pins the same bytes in git.
