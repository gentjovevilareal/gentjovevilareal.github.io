# Estrategias de búsqueda y operadores

## 1. Formatos de pregunta
| Formato | Elementos | Uso |
|---|---|---|
| PICO(S) | Población, Intervención, Comparación, Outcome (Study design) | Intervenciones |
| PEO | Población, Exposición, Outcome | Etiología, factores de riesgo |
| PICo | Población, Interés, Contexto | Cualitativa |
| SPIDER | Sample, Phenomenon of Interest, Design, Evaluation, Research type | Cualitativa/mixta |
| PIRD | Población, Index test, Reference test, Diagnosis | Diagnóstico |

## 2. Operadores y sintaxis en PubMed
| Elemento | Sintaxis | Ejemplo |
|---|---|---|
| Booleanos | AND, OR, NOT (mayúsculas) | `soccer OR football` |
| Frase exacta | Comillas | `"anterior cruciate ligament"` |
| Truncamiento | `*` (mín. 4 caracteres) | `injur*` |
| MeSH | `[Mesh]`; sin explosión `[Mesh:NoExp]` | `"Hamstring Muscles"[Mesh]` |
| Subencabezado | `/` | `"Soccer/injuries"[Mesh]` |
| Título/resumen | `[tiab]` | `hamstring*[tiab]` |
| Título | `[ti]` | |
| Tipo de publicación | `[pt]` | `randomized controlled trial[pt]` |
| Proximidad | `"term1 term2"[tiab:~N]` | `"hamstring injury"[tiab:~3]` |
| Fecha | `("2015"[dp] : "3000"[dp])` | |
| Filtros clínicos | *Clinical Queries*, filtros de sistemáticas: `systematic[sb]` | |
**Consejo**: el *Automatic Term Mapping* de PubMed expande términos sin etiqueta; con etiquetas lo desactivas (control total). Revisa "Search details".

## 3. Cochrane Library (CENTRAL, CDSR)
- Búsqueda avanzada con constructor; MeSH descriptor con explosión; campos `:ti,ab,kw`; NEAR/n para proximidad; truncamiento `*`.
- Ejemplo: `(hamstring* NEAR/3 (injur* OR strain*)):ti,ab,kw AND (soccer OR football):ti,ab,kw`.

## 4. Otras bases
| Base | Particularidades |
|---|---|
| Embase (Ovid/Elsevier) | Emtree, `/exp`, `:ab,ti`, NEAR/n; fuerte en farmacología y Europa |
| SPORTDiscus (EBSCO) | Tesauro propio (*Subject Terms*), campos TI/AB/SU, `N3` proximidad; esencial en ciencias del deporte |
| Scopus | `TITLE-ABS-KEY()`, `W/n`, `PRE/n` |
| Web of Science | `TS=()`, `NEAR/n` |
| PEDro | Búsqueda simple/avanzada; ensayos en fisioterapia con puntuación PEDro |
| CINAHL | Enfermería y ciencias de la salud; *CINAHL Headings* |
| Google Scholar | Sin truncamiento real ni tesauro; `allintitle:`, `"frase"`, `author:`; resultados no reproducibles; usar para seguir citas |
| Dialnet, SciELO, IBECS, LILACS | Literatura en español/portugués; DeCS en IBECS/LILACS |

## 5. Ejemplo completo (PubMed)
Pregunta: en futbolistas, ¿el ejercicio nórdico reduce las lesiones de isquiotibiales?
```
#1 "Soccer"[Mesh] OR soccer[tiab] OR football*[tiab]
#2 "Hamstring Muscles"[Mesh] OR hamstring*[tiab] OR "biceps femoris"[tiab]
#3 "Wounds and Injuries"[Mesh] OR injur*[tiab] OR strain*[tiab] OR tear*[tiab]
#4 nordic*[tiab] OR eccentric*[tiab] OR "Resistance Training"[Mesh] OR "Exercise Therapy"[Mesh]
#5 #1 AND #2 AND #3 AND #4
```
Para una revisión de ECA, añadir un filtro de diseño validado (Cochrane Highly Sensitive Search Strategy) en lugar de `[pt]` aislado.
