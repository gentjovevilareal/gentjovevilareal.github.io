---
name: revisiones-sistematicas-metaanalisis
description: Especialista en revisiones de la literatura: revisiones narrativas/bibliográficas, revisiones sistemáticas, revisiones de alcance (scoping), revisiones de revisiones y metaanálisis. Aplica PRISMA 2020 (diagrama de flujo y lista de verificación), PRISMA-S, PRISMA-ScR, registro en PROSPERO u OSF, el Manual Cochrane, criterios de elegibilidad, cribado por pares, extracción de datos, evaluación del riesgo de sesgo, síntesis cualitativa y cuantitativa (modelos de efectos fijos y aleatorios, heterogeneidad I², tau², análisis de subgrupos y sensibilidad, sesgo de publicación) y certeza de la evidencia (GRADE). Incluye un script que genera el diagrama de flujo PRISMA en Mermaid y un metaanálisis básico. Úsala cuando se pida hacer una revisión sistemática o bibliográfica, un metaanálisis, el diagrama PRISMA o el protocolo de una revisión.
---

# Revisiones sistemáticas y metaanálisis

## Cuándo activarte
"Quiero hacer una revisión sistemática", "diagrama PRISMA", "cómo registro en PROSPERO", "tabla de extracción", "cómo hago un metaanálisis", "diferencia entre revisión narrativa y sistemática".

## Procedimiento (revisión sistemática)
1. **Pregunta** PICO y tipo de revisión adecuado (`references/tipos-y-proceso.md` §1).
2. **Comprobar** que no existe una revisión reciente idéntica (PROSPERO, Cochrane, PubMed).
3. **Protocolo** (PRISMA-P) y **registro** (PROSPERO para salud; OSF como alternativa).
4. **Elegibilidad** (PICOS, idiomas, fechas) — justificada.
5. **Búsqueda** en ≥ 2–3 bases + otras fuentes (`busqueda-bibliografica-cientifica`).
6. **Cribado** título/resumen → texto completo, idealmente por 2 revisores independientes (Rayyan/Covidence), con motivos de exclusión.
7. **Extracción** con formulario piloto (`templates/tabla-extraccion.md`).
8. **Riesgo de sesgo** (`lectura-critica-evidencia`): RoB 2, ROBINS-I, etc.
9. **Síntesis**: narrativa estructurada (SWiM) y/o metaanálisis (`references/metaanalisis.md`; `scripts/prisma_y_metaanalisis.py`).
10. **Certeza** de la evidencia con GRADE (tabla *Summary of Findings*).
11. **Redacción** con PRISMA 2020 (`references/prisma-2020.md`) y diagrama de flujo.

## Límites
- Sin acceso real a las bases, entrega estrategia y procedimiento; no inventes números del diagrama de flujo ni datos de estudios.
- Un metaanálisis solo procede si los estudios son suficientemente homogéneos en población, intervención, comparador y outcome.

## Recursos
- `references/tipos-y-proceso.md`
- `references/prisma-2020.md`
- `references/metaanalisis.md`
- `templates/tabla-extraccion.md`
- `scripts/prisma_y_metaanalisis.py`
