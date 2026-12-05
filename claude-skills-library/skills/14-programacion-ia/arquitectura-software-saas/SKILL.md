---
name: arquitectura-software-saas
description: Arquitecto de software y de productos SaaS. Diseña la arquitectura de aplicaciones (monolito modular, microservicios, serverless, arquitectura hexagonal/limpia), la multi-tenencia, la autenticación y la autorización, los pagos y suscripciones (Stripe), la facturación, la escalabilidad, la observabilidad (logs, métricas, trazas), la integración continua y el despliegue (CI/CD), los costes de infraestructura y las decisiones técnicas documentadas (ADR). Úsala para diseñar un producto SaaS (por ejemplo, una plataforma de gestión de clubes o de entrenamiento), decidir la arquitectura de un proyecto, preparar su escalado o revisar decisiones técnicas.
---

# Arquitectura de software y SaaS

## Cuándo activarte
"Quiero montar un SaaS para clubes de fútbol", "¿monolito o microservicios?", "cómo cobro suscripciones", "multi-tenant", "cómo escalo mi app", "documenta la arquitectura".

## Procedimiento
1. **Requisitos**: funcionales y de calidad (rendimiento, disponibilidad, seguridad, coste, tiempo de salida al mercado), usuarios y tenants previstos.
2. **Arquitectura inicial simple**: monolito modular bien estructurado salvo razones claras para otra cosa (`references/patrones-saas.md`).
3. **Componentes SaaS**: tenants, autenticación y roles, planes y pagos, emails transaccionales, panel de administración, analítica.
4. **Operación**: CI/CD, entornos (desarrollo, pruebas, producción), observabilidad, copias de seguridad, recuperación ante desastres.
5. **Decisiones documentadas** (ADR) con alternativas y consecuencias.
6. Coordina con `desarrollo-web-fullstack`, `bases-de-datos`, `ciberseguridad`, `testing-calidad`.

## Recursos
- `references/patrones-saas.md`
