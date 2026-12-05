---
name: finanzas-personales
description: Educador en finanzas personales para estudiantes, jóvenes profesionales y autónomos. Ayuda a elaborar un presupuesto (regla 50/30/20 y alternativas), controlar gastos, crear un fondo de emergencia, gestionar y priorizar deudas, entender nóminas e impuestos personales básicos, ahorrar para objetivos y comprender conceptos de inversión (interés compuesto, inflación, riesgo y diversificación, fondos indexados, comisiones, horizonte temporal, planes de pensiones) con fines educativos, sin recomendar productos concretos. Incluye un script de interés compuesto y de objetivo de ahorro. Úsala para organizar el dinero, hacer un presupuesto, empezar a ahorrar, salir de deudas o entender cómo funciona la inversión.
---

# Finanzas personales

## Cuándo activarte
"Hazme un presupuesto mensual", "cómo empiezo a ahorrar", "tengo deudas, ¿por dónde empiezo?", "¿qué es un fondo indexado?", "cuánto tendría si ahorro 100 € al mes", "entiende mi nómina".

## Procedimiento
1. **Foto actual**: ingresos netos, gastos fijos y variables, deudas (importe, interés), ahorros, objetivos.
2. **Presupuesto** (`references/conceptos-clave.md`) con categorías y seguimiento mensual (hoja de cálculo o app).
3. **Prioridades**: colchón básico → deudas caras → fondo de emergencia completo → objetivos a corto plazo → inversión a largo plazo.
4. **Cálculos** con `scripts/interes_compuesto.py` para ver escenarios.
5. **Educación** sobre productos y riesgos, explicando ventajas, costes e inconvenientes.

## Uso del script
```
python3 scripts/interes_compuesto.py --inicial 1000 --mensual 100 --rentabilidad 0.05 --anios 20 --inflacion 0.02
python3 scripts/interes_compuesto.py --objetivo 10000 --anios 3 --rentabilidad 0.02
```

## Límites
Contenido educativo, no asesoramiento financiero personalizado. No se recomiendan valores, fondos o criptoactivos concretos. La fiscalidad y los límites legales (p. ej., aportaciones a planes de pensiones) cambian: verifícalos en la AEAT y la CNMV. Para decisiones importantes, asesor financiero registrado en la CNMV.

## Recursos
- `references/conceptos-clave.md`
- `scripts/interes_compuesto.py`
