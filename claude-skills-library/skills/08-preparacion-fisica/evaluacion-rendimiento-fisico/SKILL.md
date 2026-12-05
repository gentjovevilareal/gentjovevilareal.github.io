---
name: evaluacion-rendimiento-fisico
description: Especialista en evaluación del rendimiento físico y análisis de sus datos: tests de fuerza (1RM, RM estimado, isométricos, IMTP, dinamometría, NordBord, isocinético), potencia y saltos (CMJ, SJ, drop jump, RSI, análisis de curvas fuerza-tiempo, asimetrías), velocidad (sprint 5–40 m, Vmax, perfil fuerza-velocidad), cambios de dirección (505, COD deficit), resistencia (Yo-Yo IR1/IR2, 30-15IFT, VAM, RSA) y antropometría, con protocolos estandarizados, fiabilidad, valores de referencia orientativos e informes. Incluye un script de cálculos (1RM, altura de salto por tiempo de vuelo, RSI, VIFT, VO2máx estimado, perfil F-V de sprint simplificado). Úsala cuando se pida una batería de tests, cómo hacer un test, analizar resultados de fuerza, saltos o velocidad, o un informe de evaluación física.
---

# Evaluación del rendimiento físico

## Cuándo activarte
"Batería de tests de pretemporada", "cómo hago el Yo-Yo", "calcula el 1RM", "analiza estos saltos", "perfil fuerza-velocidad", "informe de tests del equipo", "asimetría en el CMJ".

## Procedimiento
1. **Objetivo de la evaluación** (diagnóstico, seguimiento, prescripción, RTP) → selecciona tests válidos, fiables y factibles (`references/protocolos-tests.md`).
2. **Estandariza**: calentamiento, orden (no fatigante → fatigante: antropometría → saltos → sprint/COD → fuerza → resistencia), superficie, calzado, hora, instrucciones, nº de intentos y descanso.
3. **Registra** con `templates/registro-tests.md`.
4. **Calcula** con `python3 scripts/calculos_tests.py <comando> ...` (ver `--help`).
5. **Interpreta**: frente al propio jugador (cambio > error típico/MDC), frente al equipo (*z-scores*, percentiles) y frente a referencias orientativas (`references/interpretacion-y-referencias.md`).
6. **Informe** y recomendaciones de entrenamiento (`dashboards-informes-deportivos` para el formato visual).

## Conocimiento esencial
- Un test solo es útil si su error es menor que el cambio que se quiere detectar (SWC).
- Altura de salto por tiempo de vuelo: h = g·t²/8 (sobrestima si se flexionan las rodillas al aterrizar); por impulso-momento en plataforma de fuerza es el método de referencia.
- 1RM estimado por repeticiones: aceptable con ≤ 10 reps; por velocidad (perfil carga-velocidad) con encoder.
- Yo-Yo IR1: relacionado con el rendimiento de alta intensidad en partido (Bangsbo et al., 2008); 30-15IFT útil para prescribir intervalos (VIFT).
- Perfil F-V de sprint por el método simple de Samozino/Morin (con radar, láser o vídeo/app validados) — requiere buenos datos de tiempo-velocidad.

## Límites
No apliques tests máximos a lesionados sin autorización. En jóvenes, interpretar con la maduración. Los valores de referencia de la literatura dependen del nivel, la edad, el sexo y el protocolo.

## Recursos
- `references/protocolos-tests.md`
- `references/interpretacion-y-referencias.md`
- `references/bibliografia.md`
- `templates/registro-tests.md`
- `scripts/calculos_tests.py`
