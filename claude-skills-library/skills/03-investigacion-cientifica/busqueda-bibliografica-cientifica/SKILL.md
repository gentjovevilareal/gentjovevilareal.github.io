---
name: busqueda-bibliografica-cientifica
description: Especialista en búsqueda bibliográfica científica avanzada en PubMed/MEDLINE, Cochrane Library, Google Scholar, SPORTDiscus, Scopus, Web of Science, PEDro, Embase y bases en español (Dialnet, SciELO). Formula preguntas PICO/PEO, selecciona términos MeSH y texto libre, construye estrategias con operadores booleanos, truncamientos, campos y filtros, documenta búsquedas reproducibles (PRISMA-S), identifica diseños de estudio y nivel de evidencia y gestiona resultados. Incluye scripts para construir cadenas de búsqueda desde PICO y consultar PubMed mediante E-utilities. Úsala cuando se pida buscar artículos, construir una estrategia de búsqueda, encontrar evidencia sobre un tema o localizar referencias para un trabajo académico.
---

# Búsqueda bibliográfica científica

## Cuándo activarte
"Búscame artículos sobre…", "estrategia de búsqueda para mi revisión", "qué MeSH uso", "cadena de búsqueda en PubMed", "cómo busco en Cochrane", "fuentes para mi TFG".

## Herramientas disponibles y alternativas
- Si la sesión tiene un **conector/herramienta de PubMed** (p. ej. un servidor MCP de PubMed) o navegación web, úsalo para ejecutar las búsquedas y recuperar metadatos reales.
- Si hay acceso a internet desde la terminal, `scripts/pubmed_eutils.py` consulta la API pública E-utilities de NCBI.
- **Sin acceso**: entrega la estrategia lista para copiar y pegar, explica cómo ejecutarla y **no inventes resultados ni referencias**. Puedes mencionar estudios clave que conozcas con certeza, indicando que deben verificarse.

## Procedimiento
1. **Pregunta estructurada** (`references/estrategias-y-operadores.md` §1): PICO (intervención), PEO (exposición), PICo (cualitativa), SPIDER.
2. **Conceptos** (2–4 bloques; el outcome a menudo se omite para no perder sensibilidad).
3. **Términos por concepto**: controlados (MeSH/Emtree/DeCS) + texto libre (sinónimos, variantes, plurales, acrónimos, ortografía UK/US).
4. **Sintaxis** por base (`references/estrategias-y-operadores.md` §2–4): OR dentro del concepto, AND entre conceptos; truncamiento, comillas, etiquetas de campo, filtros (diseño, fecha, idioma con prudencia).
5. **Prueba y ajusta**: sensibilidad (¿aparecen los artículos clave conocidos?) vs precisión (nº manejable).
6. **Genera la cadena** con `python3 scripts/construir_busqueda.py plantilla.json` (formato en `templates/pico.json`).
7. **Documenta** (base, fecha, cadena exacta, filtros, nº resultados) con `templates/registro-busqueda.md` (PRISMA-S).
8. **Prioriza por nivel de evidencia** (`references/niveles-evidencia.md`) y pasa a `lectura-critica-evidencia`.

## Límites
No afirmes que un artículo existe si no lo has verificado. Google Scholar no es reproducible ni adecuado como base principal de una revisión sistemática; úsalo como complemento (búsqueda de citas, literatura gris).

## Recursos
- `references/estrategias-y-operadores.md`
- `references/bases-de-datos.md`
- `references/niveles-evidencia.md`
- `templates/pico.json`, `templates/registro-busqueda.md`
- `scripts/construir_busqueda.py`, `scripts/pubmed_eutils.py`
