#!/usr/bin/env python3
"""Genera INDICE.md a partir del frontmatter de cada SKILL.md.

Uso: python3 tools/generar_indice.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
TITULOS = {
    "00-coordinacion": "00 · Coordinación",
    "01-universidad-estudio": "01 · Universidad, apuntes y estudio",
    "02-tfg-tfm-investigacion": "02 · TFG, TFM e investigación académica",
    "03-investigacion-cientifica": "03 · Investigación científica",
    "04-anatomia": "04 · Anatomía humana",
    "05-fisiologia": "05 · Fisiología",
    "06-biomecanica-control-motor": "06 · Biomecánica y control motor",
    "07-futbol-entrenamiento": "07 · Fútbol: entrenamiento y dirección",
    "08-preparacion-fisica": "08 · Preparación física y rendimiento",
    "09-lesiones-readaptacion": "09 · Lesiones y readaptación",
    "10-diseno-ejercicios": "10 · Diseño de ejercicios",
    "11-fisioterapia": "11 · Fisioterapia, terapia manual y dolor",
    "12-nutricion": "12 · Nutrición",
    "13-negocios": "13 · Negocios, marketing y legal",
    "14-programacion-ia": "14 · Programación e IA",
    "15-diseno-productividad": "15 · Diseño y productividad",
    "16-datos-deportivos": "16 · Datos deportivos",
    "17-carrera-profesional": "17 · Carrera y desarrollo profesional",
    "18-pesca": "18 · Pesca",
}


def leer(skill_md):
    texto = skill_md.read_text(encoding="utf-8")
    fm = texto.split("\n---", 1)[0]
    nombre = re.search(r"^name:\s*(.+)$", fm, re.M).group(1).strip()
    desc = re.search(r"^description:\s*(.+)$", fm, re.M).group(1).strip()
    primera = re.split(r"(?<=\.)\s", desc, maxsplit=1)[0]
    extras = [p.name for p in skill_md.parent.iterdir() if p.is_dir() and p.name in ("scripts", "templates")]
    return nombre, primera, extras


def main():
    bloques = sorted(d for d in SKILLS.iterdir() if d.is_dir())
    total = sum(1 for _ in SKILLS.rglob("SKILL.md"))
    out = [
        "# Índice de la biblioteca de Agent Skills",
        "",
        f"**{total} Skills** en {len(bloques)} bloques. Cada Skill es una carpeta independiente con `SKILL.md` "
        "(instrucciones y cuándo se activa), `references/` (conocimiento detallado) y, cuando aporta, "
        "`templates/` (plantillas) y `scripts/` (herramientas en Python).",
        "",
        "Leyenda: 🧰 incluye scripts · 📄 incluye plantillas.",
        "",
    ]
    for b in bloques:
        out += [f"## {TITULOS.get(b.name, b.name)}", "", "| Skill | Qué hace | Extras |", "|---|---|---|"]
        for sk in sorted(b.glob("*/SKILL.md")):
            nombre, primera, extras = leer(sk)
            marca = ("🧰 " if "scripts" in extras else "") + ("📄" if "templates" in extras else "")
            ruta = sk.parent.relative_to(ROOT).as_posix()
            out.append(f"| [`{nombre}`]({ruta}/SKILL.md) | {primera} | {marca.strip()} |")
        out.append("")
    (ROOT / "INDICE.md").write_text("\n".join(out), encoding="utf-8")
    print(f"INDICE.md generado: {total} Skills")


if __name__ == "__main__":
    main()
