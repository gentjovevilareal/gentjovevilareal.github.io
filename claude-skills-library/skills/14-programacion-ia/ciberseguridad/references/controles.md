# Controles de seguridad

## Personas y cuentas
- Gestor de contraseñas (Bitwarden, 1Password, el del navegador o sistema) y contraseñas únicas y largas (frases de contraseña).
- Doble factor en todo lo importante (email, redes sociales, banca, nube); mejor app de autenticación o llaves de seguridad/passkeys que SMS.
- Phishing: desconfiar de la urgencia, comprobar el remitente y el dominio real del enlace, no introducir credenciales desde un enlace recibido; verificar por otro canal.
- Cuentas compartidas del club: usar roles y accesos individuales (Meta Business Suite, Google Workspace) en lugar de compartir la contraseña.
- Cuenta robada: recuperar desde el proceso oficial, cambiar contraseñas, revisar sesiones abiertas y aplicaciones conectadas, activar el doble factor, avisar a los contactos.

## Dispositivos y datos
- Actualizaciones automáticas; cifrado del disco (FileVault, BitLocker), bloqueo de pantalla; antivirus integrado del sistema.
- Copias de seguridad 3-2-1: 3 copias, 2 soportes distintos, 1 fuera del lugar (y probar la restauración); protege frente al ransomware.
- Datos de salud: almacenamiento con control de accesos, sin USB sin cifrar ni hojas compartidas "con cualquiera con el enlace".

## Desarrollo seguro (OWASP Top 10, resumen)
| Riesgo | Control |
|---|---|
| Control de acceso roto | Comprobar permisos en el servidor en cada recurso; denegar por defecto |
| Fallos criptográficos | HTTPS siempre; contraseñas con argon2/bcrypt; no inventar cifrados |
| Inyección (SQL, comandos) | Consultas parametrizadas, ORM, validación estricta |
| Diseño inseguro | Modelado de amenazas desde el diseño |
| Configuración incorrecta | Sin credenciales por defecto, sin modo debug en producción, cabeceras de seguridad (CSP, HSTS) |
| Componentes vulnerables | Actualizar dependencias; Dependabot, npm audit, pip-audit |
| Fallos de autenticación | Proveedores probados, límites de intentos, sesiones con caducidad, MFA |
| Integridad de software y datos | Firmas, CI protegido, revisar dependencias |
| Registro y monitorización insuficientes | Logs de eventos de seguridad, alertas |
| SSRF | Validar y restringir las URL que el servidor solicita |
- Secretos: variables de entorno o gestores de secretos; nunca en el repositorio (si se suben por error, revocarlos y rotarlos, no basta con borrarlos).
- XSS: escapar la salida, usar las protecciones del framework, CSP.
- Subida de archivos: validar el tipo y el tamaño, almacenar fuera del servidor web.

## Respuesta a incidentes (pasos)
1. Contener (aislar el equipo, cambiar credenciales, revocar tokens).
2. Evaluar el alcance (qué datos, cuántas personas, desde cuándo).
3. Erradicar y recuperar (limpiar, restaurar desde copias).
4. Notificar: AEPD en 72 h si es una brecha de datos personales con riesgo; a los afectados si el riesgo es alto; a la policía si hay delito.
5. Revisar y mejorar.
