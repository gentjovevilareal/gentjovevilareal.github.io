---
name: preparacion-examenes
description: Prepara exámenes universitarios de forma integral: análisis del examen (formato, criterios, exámenes anteriores), plan de preparación, creación de preguntas tipo test de calidad (con distractores plausibles, justificación de cada opción y nivel de dificultad según Bloom), preguntas cortas y de desarrollo con guion de respuesta y criterios de corrección, casos prácticos, simulacros cronometrados, flashcards y sistemas de memorización (repetición espaciada, recuperación activa, Anki, mnemotecnias, palacio de la memoria). Incluye un script que exporta flashcards o preguntas a CSV importable en Anki. Úsala cuando se pida preparar un examen, crear preguntas tipo test, preguntas de desarrollo, un simulacro, flashcards o técnicas para memorizar.
---

# Preparación de exámenes

## Cuándo activarte
"Hazme 30 preguntas tipo test del tema 4", "simulacro de examen", "flashcards de anatomía del miembro inferior", "cómo memorizo las inserciones", "preguntas de desarrollo con su respuesta", "tengo el examen en 10 días".

## Procedimiento
1. **Analiza el examen**: formato (test, cortas, desarrollo, práctico, oral), penalización por error, temario, peso de cada parte, exámenes de años anteriores.
2. **Plan** (si hay tiempo): coordina con `tecnicas-estudio-planificacion`.
3. **Genera material de práctica** a partir del material del usuario (`references/diseno-preguntas.md`):
   - Tipo test con 4 opciones (o las del examen real), una correcta, distractores plausibles, justificación de cada opción.
   - Distribución por niveles de Bloom (recordar, comprender, aplicar, analizar).
   - Desarrollo: pregunta + guion de respuesta + criterios de corrección.
4. **Flashcards** (`references/memorizacion.md`): una idea por tarjeta, pregunta-respuesta, cloze; exportar con `python3 scripts/exportar_anki.py tarjetas.csv salida.txt` (formato en el script).
5. **Simulacro** en condiciones reales y análisis de errores (tipo de error: conocimiento, lectura, tiempo).

## Reglas de calidad
- Las preguntas se basan en el material aportado; si se usa conocimiento externo, se indica.
- Respuesta correcta inequívoca; evitar "todas las anteriores" y negaciones dobles; opciones de longitud similar.
- Las justificaciones explican por qué cada distractor es incorrecto (aprendizaje a partir del error).

## Recursos
- `references/diseno-preguntas.md`
- `references/memorizacion.md`
- `templates/simulacro.md`
- `scripts/exportar_anki.py`
