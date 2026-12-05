# Estructura de datos y KPIs

## Tablas recomendadas (formato largo)
| Tabla | Columnas |
|---|---|
| Jugadores | id_jugador, nombre, posición, fecha_nacimiento, pierna, estado (disponible/lesionado/readaptación) |
| Sesiones | id_sesion, fecha, tipo (entreno/partido), día_MD, duración |
| Carga | id_sesion, id_jugador, minutos, rpe, srpe (=rpe×min), distancia, hsr, sprint, acc, dec |
| Bienestar | fecha, id_jugador, sueño, fatiga, dolor, estrés, ánimo (1–5 o 1–7) |
| Tests | fecha, id_jugador, test, valor, unidad |
| Lesiones | id_jugador, fecha_lesión, región, tipo, mecanismo, días de baja, fecha_alta |
Evita celdas combinadas, totales mezclados con datos y una pestaña por jugador; usa tablas con nombre y fechas reales.

## Cálculos frecuentes (Excel/Sheets)
- sRPE semanal por jugador: `SUMAR.SI.CONJUNTO(Carga[srpe]; Carga[id_jugador]; id; Carga[semana]; semana)`.
- Z-score individual: (valor − media individual) / DE individual de las últimas N semanas; `PROMEDIO.SI.CONJUNTO`, `DESVEST` con filtro.
- Variación respecto a la línea base: (valor − línea base) / línea base.
- Semáforo con formato condicional: verde |z| < 1; ámbar 1–2; rojo > 2 (punto de partida ajustable; explica el criterio).
- Cambio real frente a error: compara con el SWC (0,2 × DE entre sujetos) o el MDC del test (ver `bioestadistica-interpretacion`).

## KPIs habituales
Carga: sRPE semanal, distancia a alta velocidad, sprints, picos de demanda (ver `monitorizacion-cargas-gps`). Bienestar: suma de la escala y cambio frente a la línea base. Disponibilidad: % de la plantilla disponible, días de baja, incidencia lesional (lesiones por 1000 h). Tests: cambio frente a la evaluación previa y percentil en el equipo.
