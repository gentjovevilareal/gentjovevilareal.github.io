# Patrones de arquitectura y SaaS

## Estilos
| Estilo | Cuándo | Riesgos |
|---|---|---|
| Monolito modular | Equipos pequeños, producto en validación | Acoplamiento si no se modulariza |
| Microservicios | Equipos grandes e independientes, partes con necesidades de escala distintas | Complejidad operativa, consistencia distribuida |
| Serverless (funciones) | Cargas variables, eventos, tareas programadas | Arranques en frío, límites, dependencia del proveedor |
| Hexagonal/limpia | Dominio complejo que debe aislarse de la infraestructura | Más código inicial |

## Multi-tenencia
- Base de datos compartida con `tenant_id` en cada tabla + Row Level Security (más simple y barata).
- Esquema por tenant o base de datos por tenant (más aislamiento, más coste operativo).
- Siempre: comprobar el tenant en cada consulta y en la autorización; pruebas específicas de aislamiento.

## Autenticación y autorización
Proveedores gestionados (Auth0, Clerk, Supabase Auth, Firebase Auth, Cognito); roles por tenant (administrador del club, entrenador, jugador, familia); principio de mínimo privilegio; SSO para clientes grandes.

## Pagos y suscripciones
Stripe Billing (planes, prueba gratuita, prorrateo, facturas, webhooks para activar o desactivar el acceso), Paddle o Lemon Squeezy como "merchant of record" (gestionan el IVA internacional). Guardar el estado de la suscripción en tu base de datos sincronizado por webhooks idempotentes.

## Operación
- CI/CD: GitHub Actions o GitLab CI (pruebas, análisis, despliegue automático a staging y manual a producción).
- Observabilidad: logs estructurados, métricas (latencia, errores, uso), trazas; alertas; Sentry para errores.
- Disponibilidad: copias de seguridad automáticas y probadas, RPO/RTO definidos.
- Costes: empezar con servicios gestionados; vigilar el coste por cliente.

## Métricas SaaS
MRR/ARR, churn, expansión, CAC, LTV, activación (llegar al momento de valor), retención por cohortes.

## Plantilla ADR
Título · Contexto · Decisión · Alternativas consideradas · Consecuencias · Estado · Fecha.
