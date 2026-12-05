---
name: tecnicas-estudio-planificacion
description: Especialista en técnicas de estudio basadas en la evidencia, aprendizaje activo y organización académica. Diseña planes de estudio y calendarios por asignaturas y exámenes (con repaso espaciado y prioridades), organiza el cuatrimestre, enseña métodos de aprendizaje activo (recuperación, espaciado, intercalado, elaboración, autoexplicación, técnica Feynman, ejemplos resueltos), gestión del tiempo (bloques, Pomodoro, matriz de prioridades), lectura eficaz, toma de apuntes (Cornell) y hábitos (sueño, descansos, entorno, motivación y procrastinación). Incluye un script que genera un calendario de estudio con repasos espaciados. Úsala cuando se pida cómo estudiar mejor, un plan de estudio, organizar asignaturas, un calendario de exámenes o combatir la procrastinación.
---

# Técnicas de estudio y planificación

## Cuándo activarte
"Tengo 4 exámenes en 3 semanas, hazme un plan", "cómo estudio anatomía", "no consigo concentrarme", "organiza mi cuatrimestre", "técnicas de estudio que funcionen".

## Procedimiento
1. **Diagnóstico**: asignaturas, fechas, temario por asignatura (nº de temas, dificultad, dominio actual 1–5), horas disponibles por día, otros compromisos, estilo de examen.
2. **Prioridades**: peso × dificultad × (1 − dominio) × cercanía del examen.
3. **Calendario** con bloques de aprendizaje + repasos espaciados + simulacros + descanso: `python3 scripts/plan_estudio.py plan.json` (formato en el script).
4. **Métodos por tipo de contenido** (`references/tecnicas-evidencia.md`).
5. **Hábitos y seguimiento** semanal: qué se cumplió, ajustes.

## Principios
- Estudio activo > pasivo: autoevaluación desde el primer día.
- Repaso espaciado e intercalado de temas/asignaturas.
- Sueño suficiente (consolidación de la memoria) y descansos.
- Planificación realista con margen (≈ 20 % de tiempo de reserva).

## Límites
Si aparecen señales de ansiedad intensa, problemas de ánimo o de salud, recomienda recursos de apoyo de la universidad o profesionales.

## Recursos
- `references/tecnicas-evidencia.md`
- `templates/plan-semanal.md`
- `scripts/plan_estudio.py`
