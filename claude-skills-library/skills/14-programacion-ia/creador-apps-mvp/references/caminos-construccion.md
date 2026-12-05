# Caminos para construir la app

| Camino | Ejemplos (verifica precios actuales) | Para quién | Límites |
|---|---|---|---|
| Hoja de cálculo + formulario + panel | Google Sheets + Forms + Looker Studio | Validar la idea en días | No es una "app" completa |
| No-code sobre datos | Glide, Softr, AppSheet | Apps internas (equipo, club) con listas, formularios y usuarios | Diseño y lógica limitados |
| No-code web avanzado | Bubble, WeWeb + Xano | Apps web con lógica compleja | Curva de aprendizaje, dependencia del proveedor |
| No-code/low-code móvil | FlutterFlow, Adalo, Thunkable | Apps en las tiendas sin programar mucho | Costes de suscripción |
| Generadores con IA | Herramientas que crean apps a partir de descripciones | Prototipos rápidos | Revisar calidad, seguridad y mantenimiento |
| Código asistido por IA | Claude Code + Next.js/React Native/Expo + Supabase | Quien quiere aprender o necesita flexibilidad | Requiere paciencia y método |
| Contratar a un desarrollador o agencia | Freelance, estudio | Presupuesto disponible | Especificar bien el MVP y la propiedad del código |

## Ejemplo: app de control de carga y bienestar para un equipo
- MVP: los jugadores registran RPE, minutos y bienestar en 20 segundos desde el móvil; el entrenador ve una tabla semanal con alertas.
- Camino rápido: Glide o AppSheet sobre Google Sheets (1–2 fines de semana).
- Camino con código: Next.js (web instalable/PWA) + Supabase (autenticación y base de datos con seguridad por filas) + despliegue en Vercel, construido con Claude Code paso a paso.

## Trabajar con Claude Code (si se elige el código)
1. Crear una carpeta del proyecto y un archivo `CLAUDE.md` con la descripción del producto, las decisiones técnicas y las normas.
2. Pedir primero un plan y la estructura; luego construir funcionalidad a funcionalidad.
3. Ejecutar la app en local y probar cada cambio; pedir pruebas automáticas para la lógica importante (`testing-calidad`).
4. Usar Git (commits frecuentes) y un repositorio privado en GitHub.
5. Antes de publicar: revisión de seguridad (`ciberseguridad`), variables de entorno, copias de seguridad.

## Métricas del MVP
Usuarios activados (completan la tarea principal), uso semanal, retención a 4 semanas, tiempo para completar la tarea, opiniones cualitativas.
