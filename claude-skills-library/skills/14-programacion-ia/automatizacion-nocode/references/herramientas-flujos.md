# Herramientas y flujos tipo

## Herramientas (comprueba precios y límites actuales)
| Herramienta | Fuerte en | Notas |
|---|---|---|
| Zapier | Facilidad, miles de integraciones | Coste por tarea |
| Make (antes Integromat) | Flujos visuales complejos, buen precio | Curva algo mayor |
| n8n | Código abierto, autoalojable, control de datos | Requiere mantenimiento si se autoaloja |
| Power Automate | Ecosistema Microsoft 365 | — |
| Google Apps Script | Automatizar Sheets, Forms, Gmail, Calendar gratis con JavaScript | Cuotas diarias |
| Airtable / Notion / Baserow | Bases de datos con interfaz | Automatizaciones internas |
| Tally / Google Forms / Typeform | Formularios | Disparadores de flujos |

## Flujos tipo para deporte
1. **RPE y bienestar diario**: formulario en el móvil (Google Forms/Tally) → Google Sheets → fórmulas de sRPE y z-scores → panel (Looker Studio) → aviso por email o Telegram si un jugador supera el umbral (ver `monitorizacion-cargas-gps`, `dashboards-informes-deportivos`).
2. **Inscripciones de un campus**: formulario → hoja → email de confirmación con instrucciones → enlace de pago → actualización del estado al recibir el pago (webhook de Stripe) → listas por grupo.
3. **Cobro de cuotas**: hoja de socios → recordatorio automático antes del vencimiento → marca de pagado.
4. **Informe semanal**: cada lunes, Apps Script genera un PDF con el resumen de cargas y lo envía al cuerpo técnico.
5. **Contenido**: publicar en varias redes desde un calendario (Metricool, Buffer) o Make.

## Ejemplo de Apps Script (sRPE en una hoja)
```javascript
// Añade la columna sRPE (= RPE × minutos) a cada fila nueva de la hoja "Respuestas".
function calcularSRPE() {
  const hoja = SpreadsheetApp.getActive().getSheetByName('Respuestas');
  const datos = hoja.getDataRange().getValues();      // fila 1 = cabeceras
  const cab = datos[0];
  const iRPE = cab.indexOf('RPE'), iMin = cab.indexOf('Minutos');
  let iS = cab.indexOf('sRPE');
  if (iRPE < 0 || iMin < 0) throw new Error('Faltan las columnas RPE o Minutos');
  if (iS < 0) { iS = cab.length; hoja.getRange(1, iS + 1).setValue('sRPE'); }
  for (let f = 1; f < datos.length; f++) {
    const rpe = Number(datos[f][iRPE]), min = Number(datos[f][iMin]);
    if (!isNaN(rpe) && !isNaN(min)) hoja.getRange(f + 1, iS + 1).setValue(rpe * min);
  }
}
```
Se puede programar con un activador "al enviar el formulario" o diario.

## Buenas prácticas
Nombres claros de los flujos, un responsable, alertas de error, registro de ejecuciones, pruebas antes de activar, revisar los permisos concedidos, evitar bucles, controlar el coste por operaciones.
