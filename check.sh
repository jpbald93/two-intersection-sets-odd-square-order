#!/usr/bin/env bash
# Build the development and check the axiom footprint of every theorem.
set -euo pipefail
cd "$(dirname "$0")"

echo "== lake build"
lake build

echo "== axioms of the fifteen theorems"
out="$(lake env lean checks/Axioms.lean)" || { echo "CHECK FAIL: axiom print did not elaborate"; exit 1; }
echo "$out"

if echo "$out" | grep -vE '\[propext, Classical.choice, Quot.sound\]|^$'; then
  echo "CHECK FAIL: unexpected axiom footprint"
  exit 1
fi

if grep -rn --include='*.lean' -E '\b(sorry|admit)\b|native_decide' TwoInt/ TwoInt.lean ; then
  echo "CHECK FAIL: forbidden construct found"
  exit 1
fi
echo "CHECK PASS (15 theorems, standard axioms only)"
echo "CHECK PASS (no sorry, admit or native_decide under TwoInt/)"
