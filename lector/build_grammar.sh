#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
GRAMMAR_DIR="$ROOT/gramatica/tree-sitter-blood"
OUT_SO="$ROOT/gramatica/libtree-sitter-blood.so"

cd "$GRAMMAR_DIR"
npx --yes tree-sitter-cli generate
gcc -O2 -shared -fPIC -I src src/parser.c src/scanner.c -o "$OUT_SO"
echo "Compilada gramática oficial: $OUT_SO"
