# Tecnología y publicación

## Opciones
| Opción | Ventajas | Inconvenientes | Cuándo |
|---|---|---|---|
| PWA (web instalable) | Un código, sin tiendas, rápida de lanzar | Acceso limitado a algunas funciones del sistema (sobre todo en iOS) | MVP, herramientas internas |
| React Native + Expo | JavaScript/TypeScript, un código para iOS y Android, actualizaciones OTA, gran ecosistema | Funciones nativas avanzadas requieren módulos | Equipos web, la mayoría de apps |
| Flutter (Dart) | Interfaz muy consistente y rendimiento alto | Otro lenguaje | Apps con interfaz muy personalizada |
| Nativo (Swift / Kotlin) | Máximo rendimiento y acceso al sistema | Dos códigos | Apps exigentes o muy integradas |
| No-code (FlutterFlow, Adalo, Glide, Thunkable) | Rápido sin programar | Límites y dependencia del proveedor | Prototipos y MVP (ver `creador-apps-mvp`) |

## Componentes habituales
Navegación (pestañas, pilas), almacenamiento local (SQLite, MMKV, AsyncStorage), sincronización con backend (Supabase, Firebase), notificaciones (Expo Notifications, FCM, APNs), autenticación, analítica respetuosa con la privacidad, gestión de errores (Sentry).

## Salud y wearables
- iOS: HealthKit (permisos granulares, justificación en la ficha y en la app).
- Android: Health Connect.
- Relojes y sensores deportivos: APIs de los fabricantes (Garmin, Polar, Strava) con sus condiciones de uso.

## Publicación
- **Apple App Store**: programa de desarrolladores de Apple (cuota anual), revisión según las App Store Review Guidelines, etiquetas de privacidad ("nutrition labels"), compras dentro de la app con el sistema de Apple para bienes digitales (salvo excepciones vigentes por región), TestFlight para pruebas.
- **Google Play**: cuenta de desarrollador (pago único), sección de seguridad de los datos, pruebas cerradas obligatorias para cuentas nuevas personales antes de producción (verifica los requisitos actuales), Google Play Billing para bienes digitales.
- Política de privacidad pública, capturas de pantalla, descripción, icono, clasificación por edades.
- Las normas de las tiendas cambian con frecuencia: consulta las guías oficiales antes de publicar.
