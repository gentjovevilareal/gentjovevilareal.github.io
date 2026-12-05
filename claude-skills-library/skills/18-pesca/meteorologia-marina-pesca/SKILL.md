---
name: meteorologia-marina-pesca
description: Intérprete de meteorología marina para la pesca desde costa y embarcación en España. Lee e interpreta partes y modelos (AEMET predicción marítima y avisos costeros, Puertos del Estado, Windy, Windguru, tablas de mareas): viento (dirección, intensidad, rachas, terral o de mar, Levante y Poniente), oleaje (altura significativa, periodo, dirección, mar de viento frente a mar de fondo, escalas Douglas y Beaufort), mareas (pleamar, bajamar, coeficientes, mareas vivas y muertas), presión y frentes, luna, temperatura del agua y turbidez; decide primero si es seguro y después si es favorable para pescar. Incluye un script que clasifica viento y oleaje y estima la altura de marea a una hora. Úsala para saber si salir a pescar, interpretar un parte o un mapa de Windy, o elegir la mejor hora y playa según el mar.
---

# Meteorología marina para la pesca

## Cuándo activarte
"¿Cómo está el mar mañana para pescar?", "qué significa marejada con mar de fondo del noroeste de 2 m", "interpreta esta captura de Windy", "¿a qué hora es buena la marea?", "¿con Levante se pesca bien aquí?", "coeficiente de marea 95".

## Procedimiento
1. **Datos**: lugar exacto (playa y su orientación), fecha y horas. Pide o consulta el parte de **fuentes oficiales** (`references/fuentes-interpretacion.md`); si no hay acceso a datos actuales, explica cómo consultarlos y no inventes previsiones.
2. **Seguridad primero**: avisos de AEMET (amarillo/naranja/rojo), oleaje y mar de fondo frente al tipo de pesquero (playa, roca, espigón), tormentas, accesos con marea.
3. **Interpretación** de cada variable y de cómo afecta a esa playa (viento de mar o terral según la orientación, oleaje que entra de frente o de lado, periodo).
4. **Marea**: horas y coeficiente; estimación de altura con `scripts/condiciones_mar.py`.
5. **Valoración**: condiciones favorables o no para la especie objetivo (con `especies-temporada-costa` y `surfcasting-experto`), separando la física del mar de la experiencia de pescadores.

## Uso del script
```
python3 scripts/condiciones_mar.py viento --kmh 28
python3 scripts/condiciones_mar.py oleaje --hs 1.6 --periodo 11
python3 scripts/condiciones_mar.py marea --bajamar 06:10 1.0 --pleamar 12:25 3.4 --hora 10:00   # costa atlántica
python3 scripts/condiciones_mar.py marea --bajamar 05:40 0.10 --pleamar 11:55 0.35 --hora 09:00 # Mediterráneo
```
En el Mediterráneo (p. ej., Castellón) la marea es de centímetros: allí pesan mucho más el viento, el oleaje y la presión.

## Límites
La previsión no es certeza: comprueba el parte más reciente antes de salir y observa el mar al llegar. Ante cualquier duda de seguridad, no salir. Emergencias: 112; en el mar, Salvamento Marítimo (900 202 202, canal 16 de VHF).

## Recursos
- `references/fuentes-interpretacion.md`
- `references/mareas-luna-presion.md`
- `scripts/condiciones_mar.py`
