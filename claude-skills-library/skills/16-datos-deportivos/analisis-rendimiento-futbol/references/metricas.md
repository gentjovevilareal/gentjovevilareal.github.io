# Métricas de rendimiento

## Ataque
| Métrica | Definición | Notas |
|---|---|---|
| xG (goles esperados) | Probabilidad de gol de un tiro según sus características (distancia, ángulo, parte del cuerpo, tipo de asistencia, presión…) | Modelos distintos por proveedor; npxG excluye penaltis (~0,76–0,79 xG por penalti según el modelo) |
| xGOT / PSxG | xG tras el tiro (según dónde va a portería) | Evalúa la definición y a los porteros (PSxG − goles encajados) |
| xA | xG de los tiros generados por los pases de un jugador | Mide la calidad de las ocasiones creadas |
| Pases y conducciones progresivas | Avanzan el balón una distancia significativa hacia la portería rival (definiciones varían por proveedor) | Progresión |
| Pases al último tercio / al área | Entradas en zonas de peligro | — |
| xT (expected threat) | Valor de mover el balón entre zonas según la probabilidad de marcar en las siguientes acciones (Karun Singh) | Valora acciones sin tiro |
| Modelos de valor de acción (VAEP, OBV) | Cambio en la probabilidad de marcar/encajar por cada acción | Dependientes del proveedor |

## Defensa y presión
| Métrica | Definición |
|---|---|
| PPDA | Pases del rival en su zona (≈ 60 % de su campo) / acciones defensivas propias en esa zona; menor = presión más intensa |
| Field tilt | % de toques en el último tercio de ambos equipos que son propios |
| Recuperaciones altas | Recuperaciones en el tercio ofensivo |
| Entradas e intercepciones ajustadas por posesión | Normalizan según la posesión rival |
| Duelos ganados (%) | Aéreos y en el suelo |
| xG en contra / tiros en contra | Calidad defensiva colectiva |

## Equipo
Posesión, xG a favor y en contra (y diferencia), secuencias de posesión, pases por secuencia, velocidad de ataque, tiros tras contraataque, rendimiento a balón parado (xG de ABP).

## Físicas (tracking/GPS)
Distancia total, distancia a alta velocidad y sprint, aceleraciones, picos de demanda; ver `monitorizacion-cargas-gps`. Interpretar según rol táctico y estilo (el equipo que no presiona corre distinto).

## Principios de interpretación
- Per 90 con un mínimo de minutos; la estabilidad de una métrica aumenta con la muestra.
- Goles − xG en una temporada: gran parte es varianza; la finalización sostenida por encima del xG es rara.
- Percentiles dentro de la misma posición y liga; ajustar por la calidad de la liga con cautela.
- Correlación ≠ causalidad; el contexto táctico condiciona las cifras.
