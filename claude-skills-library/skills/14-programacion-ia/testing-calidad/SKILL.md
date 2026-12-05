---
name: testing-calidad
description: Ingeniero de calidad de software y testing. Define la estrategia de pruebas (pirámide de tests), escribe pruebas unitarias, de integración y end-to-end (pytest, Jest, Vitest, Testing Library, Playwright, Cypress), pruebas de API, de accesibilidad y de rendimiento, aplica TDD cuando aporta, configura la integración continua, la cobertura útil, el análisis estático (linters, tipado) y la revisión de código, y diseña casos de prueba a partir de requisitos y errores. Úsala para añadir pruebas a un proyecto, depurar un fallo, preparar un plan de pruebas antes de lanzar, configurar CI o mejorar la calidad del código.
---

# Testing y control de calidad

## Cuándo activarte
"Añade tests a mi proyecto", "cómo pruebo esta función", "tests end-to-end del login", "configura GitHub Actions para los tests", "plan de pruebas antes de lanzar la app", "este bug vuelve a aparecer".

## Procedimiento
1. **Riesgos**: qué partes son críticas (pagos, datos, cálculos, permisos) → priorizar las pruebas ahí.
2. **Estrategia** según la pirámide (`references/estrategia-pruebas.md`).
3. **Casos de prueba**: camino feliz, límites, errores, permisos; un test por comportamiento, nombres descriptivos, independientes y deterministas.
4. **Automatización** en CI con cada cambio; fallo visible y rápido.
5. **Bugs**: reproducir → escribir un test que falle → corregir → el test pasa (evita regresiones).
6. **Calidad del código**: linters, formateadores, tipado, revisión de código con checklist.

## Recursos
- `references/estrategia-pruebas.md`
