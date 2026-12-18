#!/bin/bash
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O2 conferir_otimo.cpp -o "$tmp/otimo"
"$tmp/otimo" < ../../Instances/KP/10_14_customers/Instance_L_10_01.txt
for n in 3 4; do
  g++ -std=c++17 -O2 -DN$n testar.cpp -o "$tmp/teste"
  printf 'N%s (chaves salvas): ' "$n"
  "$tmp/teste" < "N$n.txt"
done
