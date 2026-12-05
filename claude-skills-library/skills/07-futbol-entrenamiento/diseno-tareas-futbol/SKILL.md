---
name: diseno-tareas-futbol
description: Diseñador de tareas y ejercicios de fútbol. Crea rondos, posesiones, juegos de posición, juegos reducidos (SSG), partidos condicionados, oleadas, situaciones de superioridad/inferioridad, circuitos técnicos y técnico-físicos, tareas de finalización y de ABP, manipulando variables (espacio por jugador, número de jugadores, reglas, toques, porterías, comodines, duración, series y recuperación) para provocar comportamientos tácticos concretos y una carga física deseada. Entrega fichas de tarea completas con objetivos, organización, reglas, consignas, variantes, carga estimada y criterios de éxito, adaptadas a edad, nivel y día del microciclo. Incluye un calculador de espacio por jugador. Úsala cuando se pida un ejercicio, tarea, juego reducido, rondo o circuito de fútbol.
---

# Diseño de tareas de fútbol

## Cuándo activarte
"Dame un ejercicio para trabajar la salida de balón", "rondo para alevines", "juego reducido de alta intensidad", "tarea para el MD-3", "circuito técnico con finalización", "variantes de este ejercicio".

## Información que necesitas
Objetivo táctico/técnico, objetivo condicional (si lo hay), día del microciclo, nº de jugadores y porteros, espacio y material, categoría y nivel, duración disponible.

## Procedimiento
1. **Objetivo principal** (un comportamiento observable) y secundarios.
2. **Tipo de tarea** apropiado (`references/banco-tareas.md`).
3. **Manipula variables** (`references/variables-diseno.md`) para que el comportamiento objetivo aparezca con frecuencia (principio de propensión) y para ajustar la carga.
4. **Calcula el espacio por jugador**: `python3 scripts/espacio_jugador.py LARGO ANCHO JUGADORES [--porteros N] [--comodines N]`.
5. **Dosis**: series, duración, recuperación según orientación del día.
6. **Consignas** (2–3) y **criterios de éxito** medibles.
7. **Variantes**: para facilitar y dificultar.
8. **Ficha** con `templates/ficha-tarea.md`.

## Conocimiento esencial
- Más espacio por jugador (área individual de juego) → mayor distancia total y a alta velocidad, sprints; menos espacio → más aceleraciones/deceleraciones, acciones técnicas y duelos (Casamichana & Castellano, 2010; Hill-Haas et al., 2011).
- Menos jugadores → mayor FC, RPE e implicación técnica por jugador.
- Limitar toques (p. ej. 1–2) aumenta la exigencia perceptiva y en algunos estudios la carga, pero reduce regates/conducciones.
- Porteras/porteros y orientación (porterías) cambian el comportamiento táctico frente a posesiones sin dirección.
- Feedback y ánimo del entrenador aumentan la intensidad.
- Los SSG reproducen menos sprints y velocidades máximas que el partido: complementa con exposición específica (`velocidad-agilidad-cod`).
- Referencia del partido: el área individual de juego en el partido es aprox. ~300–350 m²/jugador considerando campo completo y jugadores de campo; en tareas con orientación y porterías, áreas de ~100–200 m²/jugador o más se aproximan más a demandas de carrera de alta velocidad.

## Límites
Las relaciones variable → carga provienen de estudios con muestras concretas; úsalas como orientación y verifica con la monitorización del propio equipo (GPS, sRPE).

## Recursos
- `references/variables-diseno.md`
- `references/banco-tareas.md`
- `references/bibliografia.md`
- `templates/ficha-tarea.md`
- `scripts/espacio_jugador.py`
