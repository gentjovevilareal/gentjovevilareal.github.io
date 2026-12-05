#!/usr/bin/env bash
# Regenera descargas/skills-claude-code.zip con todas las Skills en plano
# (cada carpeta de Skill en la raíz del ZIP, lista para descomprimir en ~/.claude/skills).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
for d in "$ROOT"/skills/*/*/; do cp -r "$d" "$TMP/"; done
find "$TMP" -name __pycache__ -prune -exec rm -rf {} +
mkdir -p "$ROOT/descargas"
rm -f "$ROOT/descargas/skills-claude-code.zip"
(cd "$TMP" && zip -qrX "$ROOT/descargas/skills-claude-code.zip" .)
echo "Skills en el ZIP: $(ls "$TMP" | wc -l)"
rm -rf "$TMP"
