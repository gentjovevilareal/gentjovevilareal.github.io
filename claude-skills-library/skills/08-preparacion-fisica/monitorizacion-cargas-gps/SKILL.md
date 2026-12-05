---
name: monitorizacion-cargas-gps
description: Especialista en monitorización de la carga de entrenamiento y competición: carga externa (GPS/GNSS, LPS, acelerometría — distancia total, por umbrales de velocidad, HSR, sprint, aceleraciones/desaceleraciones, Player Load, metabolic power, picos de demanda/worst case scenarios) y carga interna (sRPE, FC, TRIMP), bienestar y fatiga (cuestionarios, CMJ), con interpretación crítica de ratios (ACWR, EWMA, monotonía, strain), umbrales absolutos vs individualizados, fiabilidad de los dispositivos y toma de decisiones. Incluye un script para calcular sRPE, monotonía, strain, ACWR y EWMA a partir de un CSV. Úsala cuando se pida interpretar datos GPS, controlar cargas, calcular la carga semanal, detectar fatiga o definir umbrales.
---

# Monitorización de cargas y GPS

## Cuándo activarte
"Interpreta estos datos GPS", "cómo controlo la carga de mi equipo", "calcula la carga semanal con sRPE", "¿el ACWR sirve?", "umbrales de velocidad", "jugador fatigado según el CMJ".

## Procedimiento
1. **Pregunta**: ¿qué decisión se quiere tomar con los datos? (monitorizar no es acumular métricas).
2. **Selecciona pocas métricas útiles** (`references/metricas-e-interpretacion.md`): externa (distancia, HSR, sprint, acc/dec, Vmax) + interna (sRPE) + respuesta (bienestar, CMJ).
3. **Calidad de datos**: nº de satélites/HDOP, misma unidad por jugador, frecuencia de muestreo (10 Hz para velocidad; acc/dec menos fiables), sesiones incompletas.
4. **Referencia individual**: comparar con el perfil del jugador (media y DE, *z-scores*) y con el partido.
5. **Cálculos**: `python3 scripts/carga_entrenamiento.py datos.csv` (formato en el script).
6. **Interpretación** prudente; combinar con la observación del staff y el diálogo con el jugador.
7. **Comunicación** con informes claros (`dashboards-informes-deportivos`).

## Conocimiento esencial
- Marco de carga: externa (lo que se hace) e interna (respuesta psicofisiológica); la carga interna determina el estímulo de adaptación (Impellizzeri et al., 2019).
- sRPE (Foster et al., 2001): RPE (CR-10) × duración (min) = UA; válido y económico; preguntar ~10–30 min tras la sesión.
- **Monotonía** = media diaria semanal / DE; **strain** = carga semanal × monotonía (Foster, 1998).
- **ACWR**: múltiples problemas metodológicos (acoplamiento matemático, ratios, sesgos) y escaso valor predictivo individual (Impellizzeri et al., 2020). Si se usa, preferir EWMA y como descriptor de cambios de carga, no como predictor de lesiones.
- Umbrales de velocidad: absolutos (p. ej. HSR > 19,8 km/h, sprint > 25 km/h son convenciones habituales; varían entre proveedores) vs individualizados (% Vmax, VIFT). Documenta siempre los umbrales.

## Límites
No presentes ninguna métrica como predictor de lesión individual. Datos de jugadores = datos personales (RGPD); en menores, mayor protección.

## Recursos
- `references/metricas-e-interpretacion.md`
- `references/bibliografia.md`
- `scripts/carga_entrenamiento.py`
