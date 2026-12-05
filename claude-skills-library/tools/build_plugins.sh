#!/usr/bin/env bash
# Genera 5 plugins (.zip) para subir en la app de Claude (límite de 200 archivos por ZIP).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/descargas/plugins"
TMP="$(mktemp -d)"
rm -rf "$OUT" && mkdir -p "$OUT"
build() {  # nombre descripción bloques...
  local name="$1" desc="$2"; shift 2
  local dir="$TMP/$name"
  mkdir -p "$dir/.claude-plugin" "$dir/skills"
  printf '{\n  "name": "%s",\n  "version": "1.0.0",\n  "description": "%s"\n}\n' "$name" "$desc" > "$dir/.claude-plugin/plugin.json"
  for b in "$@"; do cp -R "$ROOT/skills/$b"/* "$dir/skills/"; done
  find "$dir" -name '__pycache__' -prune -exec rm -rf {} +
  (cd "$dir" && zip -qrD "$OUT/$name.zip" .claude-plugin skills)
  echo "$name.zip: $(find "$dir/skills" -name SKILL.md | wc -l) skills, $(unzip -l "$OUT/$name.zip" | tail -1 | awk '{print $2}') archivos"
}
build skills-estudio-investigacion "Estudio universitario, TFG/TFM e investigación científica, con la skill coordinadora" 00-coordinacion 01-universidad-estudio 02-tfg-tfm-investigacion 03-investigacion-cientifica
build skills-ciencias-salud "Anatomía, fisiología, biomecánica, ejercicio terapéutico, fisioterapia y nutrición" 04-anatomia 05-fisiologia 06-biomecanica-control-motor 10-diseno-ejercicios 11-fisioterapia 12-nutricion
build skills-futbol-preparacion-fisica "Entrenamiento de fútbol, táctica y preparación física" 07-futbol-entrenamiento 08-preparacion-fisica
build skills-lesiones-readaptacion "Lesiones deportivas, readaptación y vuelta a la competición" 09-lesiones-readaptacion
build skills-negocio-tecnologia-pesca "Negocios y marketing, programación e IA, diseño, datos deportivos, carrera profesional y pesca" 13-negocios 14-programacion-ia 15-diseno-productividad 16-datos-deportivos 17-carrera-profesional 18-pesca
rm -rf "$TMP"
