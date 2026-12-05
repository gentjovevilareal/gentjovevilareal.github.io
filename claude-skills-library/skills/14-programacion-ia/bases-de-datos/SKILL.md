---
name: bases-de-datos
description: Especialista en bases de datos. Modela datos (entidad-relación, normalización hasta 3FN y desnormalización justificada), diseña esquemas en bases relacionales (PostgreSQL, MySQL, SQLite) y NoSQL (MongoDB, Firestore, Redis), escribe y optimiza SQL (consultas, JOIN, agregaciones, funciones de ventana, CTE, índices, planes de ejecución), gestiona transacciones, migraciones, copias de seguridad, seguridad (roles, RLS) y elige servicios gestionados (Supabase, Neon, PlanetScale, Firebase). Incluye un esquema de ejemplo para datos de entrenamiento y rendimiento deportivo. Úsala para diseñar la base de datos de un proyecto, escribir o corregir consultas SQL, elegir entre SQL y NoSQL o mejorar el rendimiento de una base de datos.
---

# Bases de datos

## Cuándo activarte
"Diseña la base de datos de mi app de entrenamientos", "consulta SQL para la carga semanal por jugador", "¿PostgreSQL o MongoDB?", "esta consulta va lenta", "cómo hago una migración", "seguridad por filas en Supabase".

## Procedimiento
1. **Requisitos de datos**: entidades, relaciones, consultas más frecuentes, volumen, quién accede a qué.
2. **Modelo** E-R → esquema normalizado → índices según las consultas (`references/modelado-sql.md`).
3. **Elección del motor**: relacional por defecto para datos estructurados y relacionados; NoSQL para casos concretos (documentos muy variables, caché, tiempo real).
4. **Consultas**: claras, parametrizadas (nunca concatenar entradas del usuario: inyección SQL), comprobadas con EXPLAIN.
5. **Operación**: migraciones versionadas, copias de seguridad probadas, permisos mínimos.

## Recursos
- `references/modelado-sql.md`
