---
name: finanzas-analisis-presupuestos
description: Analista financiero para pequeñas empresas, emprendedores, clubes y estudiantes de ADE. Analiza estados financieros (balance y cuenta de resultados) con ratios de liquidez, solvencia, endeudamiento, rentabilidad (ROA, ROE), actividad y fondo de maniobra; elabora presupuestos de ingresos, gastos y tesorería, cuentas de resultados previsionales y planes financieros; evalúa inversiones (VAN, TIR, payback) y la financiación (préstamos, cuotas, leasing, subvenciones). Incluye un script de VAN, TIR, payback y cuadro de amortización de préstamos. Úsala para analizar las cuentas de una empresa, preparar un presupuesto o un plan financiero, decidir si una inversión es rentable o calcular las cuotas de un préstamo.
---

# Finanzas, análisis y presupuestos

## Cuándo activarte
"Analiza este balance", "ratios de mi empresa", "presupuesto anual del club", "previsión de tesorería", "¿es rentable esta inversión?", "cuota del préstamo", "plan financiero para mi negocio".

## Procedimiento
1. Recoge los estados financieros o los supuestos (ventas, precios, costes, plazos de cobro y pago).
2. **Análisis**: estructura (porcentajes verticales), evolución (horizontal) y ratios (`references/ratios-presupuestos.md`); interpreta por el sector y el contexto.
3. **Presupuesto**: ingresos → gastos → resultado → tesorería mes a mes (el beneficio no es caja).
4. **Inversiones**: flujos de caja, tasa de descuento justificada, VAN/TIR/payback con `scripts/finanzas.py` y análisis de sensibilidad (escenarios pesimista, base y optimista).
5. Conclusiones claras y riesgos.

## Uso del script
```
python3 scripts/finanzas.py van --tasa 0.08 --flujos -20000 6000 7000 8000 8000
python3 scripts/finanzas.py prestamo --capital 15000 --interes 0.06 --anios 5
```

## Límites
Herramienta educativa y de planificación; no es asesoramiento financiero regulado. Las decisiones de financiación e inversión importantes deben revisarse con un profesional.

## Recursos
- `references/ratios-presupuestos.md`
- `scripts/finanzas.py`
