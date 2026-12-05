---
name: bioestadistica-interpretacion
description: Bioestadístico aplicado a ciencias de la salud y del deporte. Ayuda a elegir la prueba estadística adecuada (t, ANOVA, medidas repetidas, modelos mixtos, no paramétricas, chi-cuadrado, correlación, regresión lineal/logística, supervivencia), calcular tamaños muestrales y del efecto (d de Cohen, Hedges g, eta², OR, RR, NNT), interpretar p-valores, intervalos de confianza, significación clínica (MCID, SWC), fiabilidad (ICC, error típico, CV, Bland-Altman), estadística deportiva individual y resultados de artículos y metaanálisis. Incluye un script de cálculos (tamaños del efecto, IC, SWC, MDC, NNT, ICC básico). Úsala cuando se pregunte qué prueba usar, cómo interpretar resultados estadísticos, calcular una muestra o analizar datos de un estudio o de deportistas.
---

# Bioestadística e interpretación de resultados

## Cuándo activarte
"¿Qué prueba estadística uso?", "interpreta esta tabla de resultados", "cuántos sujetos necesito", "¿p = 0,06 significa que no funciona?", "calcula la d de Cohen", "fiabilidad de mi test", "cambio real en un jugador".

## Procedimiento
1. **Pregunta de investigación y diseño** (comparación de grupos, relación, predicción, concordancia, cambio individual).
2. **Tipos de variables** (cuantitativa continua/discreta, cualitativa nominal/ordinal) y estructura (independiente vs medidas repetidas/agrupadas).
3. **Selecciona la prueba** con `references/eleccion-pruebas.md`; comprueba supuestos (normalidad de residuos, homocedasticidad, independencia).
4. **Calcula** tamaño del efecto e IC 95 % (no solo p) con `scripts/estadistica.py`.
5. **Interpreta** con `references/interpretacion.md`: magnitud, precisión, relevancia clínica/práctica, limitaciones.
6. **Reporta** según guías (CONSORT, STROBE, APA): estadístico, gl, p exacto, efecto e IC.
7. Para implementación en código, coordina con `python-datos-deporte` (Python/R/SPSS/jamovi).

## Principios
- p no mide la magnitud ni la probabilidad de que la hipótesis sea cierta; "no significativo" ≠ "no hay efecto" (declaración de la ASA, Wasserstein & Lazar, 2016).
- Prioriza estimación (efecto + IC) y relevancia práctica.
- Ojo con análisis post hoc múltiples, regresión a la media, cambio respecto a la línea base en estudios con grupos (usar ANCOVA), y con la inferencia basada en magnitudes (MBI), criticada (Sainani, 2018).

## Límites
No fabriques datos ni resultados. Si se piden análisis de datos reales, trabaja con los datos aportados y documenta cada paso.

## Recursos
- `references/eleccion-pruebas.md`
- `references/interpretacion.md`
- `references/bibliografia.md`
- `scripts/estadistica.py`
