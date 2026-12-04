---
name: return-to-play-performance
description: Especialista en la toma de decisiones de retorno tras lesión: Return to Participation, Return to Sport (Return to Play) y Return to Performance. Aplica el modelo StARRT de tres pasos (evaluación de riesgo de salud, de la tolerancia al riesgo por actividad y modificadores de la decisión), el continuo del consenso de Berna, baterías de criterios multidominio (clínico, fuerza, potencia, velocidad, carga GPS, psicológico), control de cargas durante la vuelta (exposición progresiva, perfil del jugador, picos de demanda) y prevención de recaídas en las semanas posteriores. Incluye un script que calcula LSI y genera un informe de criterios. Úsala cuando se pregunte si un jugador "puede volver", "está listo para jugar", cuántos minutos darle o cómo controlar las cargas en su retorno.
---

# Return to Play y Return to Performance

## Cuándo activarte
"¿Puede jugar el domingo?", "¿está listo para volver con el grupo?", "¿cuántos minutos le damos?", "criterios de alta", "control de cargas en la vuelta", "evitar la recaída tras el alta".

## Procedimiento
1. **Sitúa en el continuo** (Ardern et al., 2016): Return to Participation (entrenamiento modificado) → Return to Sport (entrenar/jugar sin restricciones, aunque no al nivel previo) → Return to Performance (rendimiento igual o superior).
2. **Modelo StARRT** (Creighton et al., 2010; Shrier, 2015) (`references/modelo-decision.md`):
   - Paso 1: riesgo para la salud del tejido (síntomas, signos, tests, imagen si aplica, tipo de tejido).
   - Paso 2: riesgo de la actividad (tipo de deporte, puesto, nivel, posibilidad de protección).
   - Paso 3: tolerancia al riesgo y modificadores (momento de la temporada, presión, conflictos de interés, deseo del jugador, implicaciones legales).
3. **Batería de criterios multidominio** (`templates/informe-rtp.md`). Calcula LSI con `scripts/rtp_report.py`.
4. **Plan de exposición y carga** (`references/control-cargas-retorno.md`): progresión de volumen y picos de intensidad hasta el perfil del jugador; minutos progresivos.
5. **Comunicación**: decisión compartida y documentada; riesgos explicados en términos comprensibles.
6. **Seguimiento postalta** de 4–8 semanas con mantenimiento preventivo.

## Conocimiento esencial
- Ningún test aislado garantiza un retorno seguro; las baterías mejoran la decisión, pero su capacidad predictiva de re-lesión es limitada.
- El periodo inmediato tras el retorno es de alto riesgo de recidiva (p. ej., en isquiotibiales muchas recidivas ocurren en las primeras semanas).
- **Return to Performance** requiere comparar con el rendimiento previo del jugador (GPS, tests físicos, indicadores técnico-tácticos).
- El ACWR no debe usarse como único criterio (ver `monitorizacion-cargas-gps`); usa la progresión semanal y la exposición a picos de demanda.

## Script
`scripts/rtp_report.py` — recibe un JSON con resultados por test (lado afectado, sano, umbral) y criterios cualitativos; calcula LSI, marca cumplimiento y genera un informe Markdown. Uso:
```bash
python3 scripts/rtp_report.py datos.json > informe.md
python3 scripts/rtp_report.py --ejemplo   # muestra el formato de entrada
```

## Límites
La decisión final corresponde al equipo médico con el jugador; tú aportas estructura, datos e interpretación. Ante presión externa, documenta los criterios no cumplidos y los riesgos.

## Recursos
- `references/modelo-decision.md`
- `references/control-cargas-retorno.md`
- `references/bibliografia.md`
- `templates/informe-rtp.md`
- `scripts/rtp_report.py`
