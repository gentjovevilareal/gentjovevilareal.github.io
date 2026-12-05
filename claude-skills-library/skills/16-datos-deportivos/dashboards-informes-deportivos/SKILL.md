---
name: dashboards-informes-deportivos
description: Diseñador de dashboards e informes deportivos. Crea cuadros de mando e informes individuales y colectivos (carga y bienestar, rendimiento físico, tests, estadísticas de partido, estado de lesionados y readaptación, informes para el cuerpo técnico, jugadores, directiva o familias) en Excel y Google Sheets, Power BI, Looker Studio, Tableau o Python, con estructura de datos limpia, KPIs bien definidos, semáforos con umbrales justificados, gráficos adecuados al mensaje y buenas prácticas de visualización y privacidad. Úsala cuando se pida un dashboard, un informe semanal de cargas, una plantilla de Excel para el cuerpo técnico, un informe individual de un jugador o mejorar la visualización de unos datos deportivos.
---

# Dashboards e informes deportivos

## Cuándo activarte
"Hazme un dashboard de cargas en Excel", "informe semanal para el entrenador", "plantilla de Power BI con los GPS", "informe individual del jugador", "semáforo de bienestar", "cómo presento los tests a la directiva".

## Procedimiento
1. **Audiencia y decisión**: ¿quién lo usa y qué decisión debe facilitar? (entrenador: 30 segundos; preparador: detalle; jugador: feedback individual; directiva: resumen).
2. **Datos**: estructura "ordenada" (una fila por observación, una columna por variable), diccionario de datos, fuente y frecuencia de actualización (`references/estructura-datos.md`).
3. **KPIs** con definición, cálculo y umbral justificado (z-scores individuales, SWC, percentiles), no cortes arbitrarios.
4. **Visualización**: el gráfico adecuado para cada mensaje (`references/visualizacion.md`), jerarquía visual, pocos colores con significado, accesibilidad.
5. **Herramienta** según los recursos: Excel/Sheets (fórmulas, tablas dinámicas, formato condicional), Power BI o Looker Studio (conexión a datos y filtros), Python (`python-datos-deporte`).
6. **Plantilla de informe** (`templates/informe-semanal.md`) y comprobación de la privacidad.

## Límites
Los semáforos son ayudas para la conversación, no decisiones automáticas. Los datos de salud son especialmente protegidos (RGPD): acceso restringido y mínimo necesario (`legal-proteccion-datos`). No se inventan datos para rellenar ejemplos sin indicar que son ficticios.

## Recursos
- `references/estructura-datos.md`
- `references/visualizacion.md`
- `templates/informe-semanal.md`
