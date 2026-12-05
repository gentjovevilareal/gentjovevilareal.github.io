# Modelado y SQL

## Normalización
1FN: valores atómicos, sin grupos repetidos. 2FN: sin dependencias parciales de la clave. 3FN: sin dependencias transitivas. Desnormalizar solo por rendimiento medido o necesidades analíticas.

## Esquema de ejemplo (PostgreSQL): datos de entrenamiento
```sql
CREATE TABLE jugadores (
  id BIGSERIAL PRIMARY KEY,
  nombre TEXT NOT NULL,
  posicion TEXT,
  fecha_nacimiento DATE
);

CREATE TABLE sesiones (
  id BIGSERIAL PRIMARY KEY,
  fecha DATE NOT NULL,
  tipo TEXT NOT NULL CHECK (tipo IN ('entreno', 'partido')),
  md SMALLINT  -- día relativo al partido: -4..+2
);

CREATE TABLE cargas (
  sesion_id BIGINT REFERENCES sesiones(id) ON DELETE CASCADE,
  jugador_id BIGINT REFERENCES jugadores(id) ON DELETE CASCADE,
  minutos SMALLINT NOT NULL CHECK (minutos >= 0),
  rpe SMALLINT CHECK (rpe BETWEEN 0 AND 10),
  distancia_m INTEGER,
  hsr_m INTEGER,
  PRIMARY KEY (sesion_id, jugador_id)
);
CREATE INDEX idx_cargas_jugador ON cargas (jugador_id);
```

## Consultas útiles
```sql
-- Carga sRPE semanal por jugador
SELECT j.nombre, date_trunc('week', s.fecha) AS semana, SUM(c.rpe * c.minutos) AS srpe
FROM cargas c
JOIN sesiones s ON s.id = c.sesion_id
JOIN jugadores j ON j.id = c.jugador_id
GROUP BY j.nombre, semana
ORDER BY j.nombre, semana;

-- Media móvil de 4 semanas (función de ventana)
WITH semanal AS (
  SELECT c.jugador_id, date_trunc('week', s.fecha) AS semana, SUM(c.rpe * c.minutos) AS srpe
  FROM cargas c JOIN sesiones s ON s.id = c.sesion_id
  GROUP BY c.jugador_id, semana
)
SELECT jugador_id, semana, srpe,
       AVG(srpe) OVER (PARTITION BY jugador_id ORDER BY semana
                       ROWS BETWEEN 3 PRECEDING AND CURRENT ROW) AS media_4s
FROM semanal;
```

## Rendimiento
- Índices en columnas de JOIN, WHERE y ORDER BY frecuentes; índices compuestos en el orden de uso; no indexar todo (penaliza las escrituras).
- `EXPLAIN ANALYZE` para ver el plan; evitar `SELECT *` en tablas grandes; paginar con keyset en lugar de OFFSET grandes.

## Transacciones e integridad
ACID; claves foráneas, CHECK y UNIQUE para que la base de datos proteja la calidad de los datos; transacciones para operaciones que deben ocurrir juntas.

## Seguridad
Usuarios con privilegios mínimos; consultas parametrizadas; Row Level Security (p. ej., en Supabase: cada usuario solo ve sus filas); cifrado en tránsito y en reposo; copias de seguridad y prueba de restauración; datos de salud con acceso restringido y registro de accesos.

## NoSQL (cuándo)
Documentos (MongoDB, Firestore): esquemas flexibles y lectura por documento; clave-valor (Redis): caché y sesiones; series temporales (TimescaleDB, InfluxDB): datos de sensores a alta frecuencia (GPS a 10 Hz).
