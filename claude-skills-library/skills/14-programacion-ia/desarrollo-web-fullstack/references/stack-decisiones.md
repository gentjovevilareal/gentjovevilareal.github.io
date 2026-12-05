# Decisiones de stack y buenas prácticas

## Según el proyecto
| Proyecto | Opción recomendada | Por qué |
|---|---|---|
| Web informativa (club, servicios) | HTML/CSS estático, Astro o un constructor (Wix, Framer, WordPress) | Rápida, barata, fácil de mantener |
| Blog o contenido con SEO | Astro, Next.js (SSG), WordPress | Renderizado en servidor/estático |
| App con usuarios y datos | Next.js + base de datos gestionada (Supabase, Neon/Postgres) o FastAPI + React | Autenticación y API integradas |
| Panel interno / dashboard | React + librería de componentes; o herramientas low-code (Retool, Appsmith) | Velocidad |
| API para app móvil | FastAPI, Express/Fastify, o backend como servicio (Supabase, Firebase) | — |

## Frontend
- Componentes reutilizables, estado local antes que global, gestión de datos remotos con React Query/SWR o capacidades del framework.
- Diseño responsive móvil primero; CSS moderno (flexbox, grid, variables) o Tailwind.
- Accesibilidad: HTML semántico, textos alternativos, contraste, navegación con teclado, etiquetas en formularios.
- Rendimiento: imágenes optimizadas (formatos modernos, tamaños adecuados, carga diferida), poco JavaScript, fuentes ligeras.

## Backend y APIs
- REST: recursos con sustantivos (`/jugadores/{id}/sesiones`), verbos HTTP, códigos de estado correctos, validación de entrada (Zod, Pydantic), paginación, errores consistentes.
- Autenticación: soluciones probadas (Auth.js, Supabase Auth, Clerk, Firebase Auth); contraseñas con hash (bcrypt/argon2); sesiones o JWT con caducidad.
- Autorización por recurso (que un usuario solo vea sus datos).

## Despliegue
- Frontend/estático: Vercel, Netlify, Cloudflare Pages, GitHub Pages.
- Backend: Render, Railway, Fly.io, VPS con Docker.
- Variables de entorno en la plataforma; HTTPS; dominio propio; copias de seguridad de la base de datos; monitorización de errores (Sentry).

## Control de versiones
Git con commits pequeños y mensajes claros, ramas para funcionalidades, README con instrucciones, `.gitignore` (sin secretos ni `node_modules`).
