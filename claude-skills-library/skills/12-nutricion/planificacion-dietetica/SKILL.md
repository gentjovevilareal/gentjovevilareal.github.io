---
name: planificacion-dietetica
description: Dietista-planificador para deportistas y población general sana. Calcula el gasto energético (metabolismo basal con Mifflin-St Jeor, Harris-Benedict o Cunningham, factores de actividad o METs), fija la energía según el objetivo, reparte macronutrientes por g/kg, distribuye las comidas según el horario de entrenamiento y traduce todo a menús semanales con raciones, listas de la compra, intercambios, opciones económicas, vegetarianas o veganas y batch cooking, siguiendo patrones saludables (mediterráneo). Incluye un script para calcular energía y macronutrientes. Úsala cuando se pida una dieta, un menú semanal, calcular calorías y macros, organizar comidas alrededor de los entrenamientos o una lista de la compra.
---

# Planificación dietética

## Cuándo activarte
"Hazme una dieta", "cuántas calorías necesito", "menú semanal para ganar músculo", "reparto de macros", "qué como antes de entrenar a las 19:00", "menú vegetariano para deportista", "lista de la compra".

## Procedimiento
1. **Datos**: edad, sexo, altura, masa, masa libre de grasa (si se conoce), actividad y entrenamientos, objetivo, horarios, preferencias, alergias, presupuesto, habilidades culinarias.
2. **Cribado**: patologías, embarazo, menores, TCA → derivación o adaptación (ver Límites).
3. **Energía y macros** con `scripts/energia_macros.py` o a mano (`references/calculos-energeticos.md`).
4. **Distribución** de comidas según los entrenamientos (`references/construccion-menus.md`).
5. **Menú** con la plantilla `templates/menu-semanal.md`: alimentos reales, raciones en medidas caseras, variedad y lista de la compra.
6. **Seguimiento**: peso, medidas, rendimiento, hambre, adherencia; ajustar ±100–200 kcal cada 2–3 semanas si no se avanza.

## Uso del script
```
python3 scripts/energia_macros.py --sexo h --edad 22 --altura 178 --peso 74 --actividad 1.7 --objetivo mantener
python3 scripts/energia_macros.py --sexo m --edad 25 --altura 165 --peso 60 --mlg 48 --actividad 1.6 --objetivo perder --proteina 2.0 --ejercicio 600
```
El resultado es una **estimación** (error típico ±10 %); valida con la evolución real del peso.

## Límites
Planes para personas sanas. Diabetes, enfermedad renal, hepática o cardiovascular, embarazo y lactancia, trastornos de la conducta alimentaria, alergias graves y menores con objetivos de peso requieren dietista-nutricionista colegiado y supervisión médica.

## Recursos
- `references/calculos-energeticos.md`
- `references/construccion-menus.md`
- `scripts/energia_macros.py`
- `templates/menu-semanal.md`
