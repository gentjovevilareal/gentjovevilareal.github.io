---
name: analisis-rendimiento-futbol
description: Analista de datos de rendimiento en fútbol. Trabaja con datos de eventos (StatsBomb, Opta/Stats Perform, Wyscout, InStat), tracking y físicos, define y calcula métricas (xG, xA, xT, PPDA, field tilt, progresiones, acciones defensivas, métricas por 90 minutos y ajustadas por posesión), construye perfiles y comparativas de jugadores por percentiles, evalúa equipos por fases de juego, conoce las fuentes de datos abiertas (StatsBomb Open Data, FBref) y las limitaciones (tamaño de muestra, contexto, fiabilidad de los proveedores). Incluye un script que normaliza estadísticas por 90 minutos y calcula percentiles desde un CSV. Úsala para analizar estadísticas de jugadores o equipos, comparar jugadores con datos, entender métricas avanzadas o preparar un informe basado en datos.
---

# Análisis de rendimiento con datos en fútbol

## Cuándo activarte
"Qué es el xG", "compara a estos dos delanteros con datos", "PPDA de mi equipo", "radar de un jugador", "datos abiertos de fútbol", "normaliza estas estadísticas por 90".

## Procedimiento
1. Define la **pregunta** (fichaje, rendimiento del equipo, rival, desarrollo) y el **contexto** (liga, rol, estilo del equipo).
2. Selecciona métricas pertinentes por posición y fase (`references/metricas.md`).
3. Normaliza: por 90 minutos (mínimo de minutos, p. ej. ≥ 900), ajuste por posesión en las acciones defensivas, percentiles frente a jugadores de la misma posición y liga (`scripts/per90_percentiles.py`).
4. Interpreta con **cautela**: muestra, varianza (los goles frente al xG fluctúan), contexto táctico; combina con el vídeo (`analisis-video-deportivo`, `scouting-jugadores`).
5. Comunica: visualizaciones claras (`dashboards-informes-deportivos`), conclusiones y nivel de confianza.

## Uso del script
```
python3 scripts/per90_percentiles.py datos.csv --minutos-min 900 --grupo posicion
```
CSV con columnas `jugador,posicion,minutos` y las métricas en totales; devuelve valores por 90 y percentiles dentro de cada grupo.

## Límites
No inventes estadísticas de jugadores reales: usa datos aportados por el usuario o fuentes citables. Las métricas de proveedores distintos no son siempre comparables (definiciones y modelos de xG diferentes).

## Recursos
- `references/metricas.md`
- `references/fuentes-datos.md`
- `scripts/per90_percentiles.py`
