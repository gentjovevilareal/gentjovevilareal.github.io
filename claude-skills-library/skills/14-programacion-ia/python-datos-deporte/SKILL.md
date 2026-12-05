---
name: python-datos-deporte
description: Programador de Python para análisis de datos en investigación y deporte. Enseña y escribe código con pandas, NumPy, SciPy, statsmodels, pingouin, matplotlib, seaborn, plotly y mplsoccer para importar y limpiar datos (CSV, Excel, exportaciones de GPS, plataformas de fuerza, cuestionarios), calcular cargas y métricas, estadística descriptiva e inferencial, fiabilidad, modelos mixtos, visualizaciones científicas y deportivas y análisis reproducibles en Jupyter o scripts; también R cuando se pida. Incluye un script de plantilla para resumir y graficar cargas semanales. Úsala para analizar datos de un TFG, de un equipo o de unos tests con Python, aprender Python aplicado al deporte o automatizar informes.
---

# Python para datos en investigación y deporte

## Cuándo activarte
"Analiza este Excel de GPS con Python", "gráfico de la evolución del CMJ", "hago la estadística del TFG en Python", "limpia estos datos", "mapa de tiros con mplsoccer", "aprender pandas".

## Procedimiento
1. **Entorno**: Python 3.10+, entorno virtual (`venv` o conda), Jupyter o VS Code; instalación de librerías (`references/flujo-analisis.md`).
2. **Importar y explorar**: tipos, valores perdidos, duplicados, rangos imposibles.
3. **Limpiar y transformar** a formato largo; documentar cada decisión.
4. **Analizar**: descriptivos → visualización → inferencia adecuada (con `bioestadistica-interpretacion`).
5. **Comunicar**: gráficos claros, tablas, informe reproducible.
6. Explica el código línea a línea si quien lo pide está aprendiendo.

## Uso del script
```
python3 scripts/resumen_cargas.py cargas.csv --salida resumen.csv --grafico cargas.png
```
CSV con `fecha,jugador,rpe,minutos` (y opcionalmente otras columnas numéricas como `hsr`). Requiere pandas; matplotlib para el gráfico.

## Recursos
- `references/flujo-analisis.md`
- `scripts/resumen_cargas.py`
