#!/usr/bin/env python3
"""Valida la biblioteca de Agent Skills.

Comprueba para cada carpeta que contenga SKILL.md:
  - Frontmatter YAML delimitado por '---' al inicio del fichero.
  - Campo `name`: obligatorio, <=64 caracteres, solo [a-z0-9-], sin palabras
    reservadas ('anthropic', 'claude'), y coincide con el nombre de la carpeta.
  - Campo `description`: obligatorio, no vacío, <=1024 caracteres, sin etiquetas XML.
  - Nombres de Skill únicos en toda la biblioteca.
  - Cuerpo de SKILL.md con menos de 500 líneas (recomendación oficial).
  - Todos los enlaces relativos Markdown y rutas `references/...`, `templates/...`,
    `scripts/...` citadas en SKILL.md existen dentro de la Skill.
  - Los scripts .py compilan.
  - Referencias cruzadas: todo nombre con guiones entre comillas invertidas que
    parezca un nombre de Skill (p. ej. `lesiones-musculares`) existe en la biblioteca.

Uso:  python3 tools/validate_skills.py [ruta_a_skills]
Sale con código 1 si hay errores.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED = ("anthropic", "claude")
LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SKILLREF_RE = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`")
PLACEHOLDERS = {"nombre-skill"}
PATH_RE = re.compile(r"`((?:references|templates|scripts|assets)/[^`\s]+)`")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "El fichero no empieza por '---'"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "Frontmatter sin cierre '---'"
    block = text[4:end]
    data = {}
    current = None
    for line in block.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m and not line.startswith(" "):
            current = m.group(1)
            val = m.group(2).strip()
            if val in (">", "|", ">-", "|-"):
                val = ""
            data[current] = val.strip('"').strip("'")
        elif current:
            data[current] = (data[current] + " " + line.strip()).strip()
    return (data, text[end + 4:]), None


def main():
    errors, warnings, names = [], [], {}
    skills = sorted(p.parent for p in ROOT.rglob("SKILL.md"))
    for sk in skills:
        rel = sk.relative_to(ROOT)
        text = (sk / "SKILL.md").read_text(encoding="utf-8")
        parsed, err = parse_frontmatter(text)
        if err:
            errors.append(f"{rel}: {err}")
            continue
        fm, body = parsed
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not name:
            errors.append(f"{rel}: falta 'name'")
        else:
            if len(name) > 64:
                errors.append(f"{rel}: name >64 caracteres")
            if not NAME_RE.match(name):
                errors.append(f"{rel}: name con caracteres no permitidos: {name}")
            if any(r in name for r in RESERVED):
                errors.append(f"{rel}: name contiene palabra reservada")
            if name != sk.name:
                errors.append(f"{rel}: name '{name}' no coincide con la carpeta '{sk.name}'")
            if name in names:
                errors.append(f"{rel}: name duplicado (también en {names[name]})")
            names[name] = rel
        if not desc:
            errors.append(f"{rel}: falta 'description'")
        else:
            if len(desc) > 1024:
                errors.append(f"{rel}: description de {len(desc)} caracteres (>1024)")
            if re.search(r"<[^>]+>", desc):
                errors.append(f"{rel}: description contiene etiquetas XML")
            if len(desc) < 150:
                warnings.append(f"{rel}: description corta ({len(desc)}); puede activarse mal")
        nlines = body.count("\n")
        if nlines >= 500:
            errors.append(f"{rel}: cuerpo de SKILL.md con {nlines} líneas (>=500)")
        # Enlaces y rutas en todos los .md de la Skill
        for md in sk.rglob("*.md"):
            content = md.read_text(encoding="utf-8")
            targets = set(LINK_RE.findall(content))
            if md.name == "SKILL.md":
                targets |= set(PATH_RE.findall(content))
            for t in targets:
                if t.startswith(("http://", "https://", "mailto:")):
                    continue
                base = sk if md.name == "SKILL.md" or t.split("/")[0] in ("references", "templates", "scripts", "assets") else md.parent
                if not (base / t).exists() and not (sk / t).exists():
                    errors.append(f"{rel}/{md.relative_to(sk)}: ruta inexistente -> {t}")
        for py in sk.rglob("*.py"):
            try:
                compile(py.read_text(encoding="utf-8"), str(py), "exec")
            except SyntaxError as e:
                errors.append(f"{rel}/{py.relative_to(sk)}: no compila: {e}")
        if not (sk / "references").is_dir():
            warnings.append(f"{rel}: sin carpeta references/")
    # Referencias cruzadas entre Skills
    for sk in skills:
        for md in sk.rglob("*.md"):
            for ref in set(SKILLREF_RE.findall(md.read_text(encoding="utf-8"))):
                if ref not in names and ref not in PLACEHOLDERS:
                    errors.append(f"{sk.relative_to(ROOT)}/{md.relative_to(sk)}: cita una Skill inexistente -> {ref}")
    print(f"Skills encontradas: {len(skills)}")
    for w in warnings:
        print("AVISO:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"Resultado: {len(errors)} errores, {len(warnings)} avisos")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
