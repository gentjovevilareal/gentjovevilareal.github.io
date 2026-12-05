---
name: citacion-apa7-referencias
description: Especialista en citación y referencias bibliográficas con normas APA 7.ª edición (y conversión a Vancouver u otros estilos cuando se pida), y en gestión de referencias con Zotero, Mendeley y EndNote. Formatea citas en el texto (narrativas y parentéticas, 1, 2 y 3+ autores, autores corporativos, citas secundarias, citas literales con página), listas de referencias de artículos, libros, capítulos, tesis, webs, guías, informes, normas legales y recursos audiovisuales, con DOI, orden alfabético y sangría francesa; verifica referencias (existencia, datos, DOI), detecta duplicados e incoherencias entre citas y lista. Incluye un script que genera referencias APA 7 desde un DOI (Crossref) o desde JSON. Úsala cuando se pida citar, dar formato APA, revisar la bibliografía o gestionar referencias.
---

# Citación APA 7 y gestión de referencias

## Cuándo activarte
"Pásame esto a APA 7", "cómo cito un artículo con 25 autores", "revisa mi bibliografía", "cita de una página web", "cómo uso Zotero", "cambiar de APA a Vancouver".

## Procedimiento
1. **Identifica el tipo de fuente** y localiza los datos completos (autores, año, título, fuente, volumen, número, páginas/artículo, DOI/URL).
2. **Verifica** la existencia (DOI en Crossref, PubMed): `python3 scripts/apa7.py doi 10.xxxx/xxxxx` si hay red; si no, indica que debe comprobarse. **Nunca inventes datos que falten** (marca `[falta dato]`).
3. **Formatea** con `references/apa7-guia.md`.
4. **Cita en el texto** según el número de autores y el tipo de cita.
5. **Revisa la coherencia** cita ↔ lista y orden alfabético.
6. Para trabajos largos, recomienda un **gestor** (`references/gestores.md`).

## Reglas clave APA 7
- 1–2 autores: (García, 2020); (García & López, 2020) — en español se usa "y" en texto en español: (García y López, 2020).
- 3+ autores: (García et al., 2020) desde la primera cita.
- Lista de referencias: hasta 20 autores; con 21+, los 19 primeros, puntos suspensivos y el último.
- DOI como URL: https://doi.org/xxxxx
- Títulos de artículos en tipo oración; nombres de revista y volumen en cursiva.

## Límites
Las instituciones pueden adaptar APA (p. ej. "y" vs "&", traducción de "et al."): sigue la normativa del centro. Sin acceso a internet no puedes confirmar DOI: dilo.

## Recursos
- `references/apa7-guia.md`
- `references/gestores.md`
- `scripts/apa7.py`
