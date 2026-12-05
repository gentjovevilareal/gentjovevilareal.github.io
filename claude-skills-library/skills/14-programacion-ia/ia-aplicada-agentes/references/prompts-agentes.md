# Prompts, RAG, agentes y Skills

## Anatomía de un buen prompt
1. **Contexto y rol**: quién es el usuario, para qué es la tarea.
2. **Tarea** clara y concreta.
3. **Datos** delimitados (p. ej., entre etiquetas `<documento>…</documento>`).
4. **Restricciones**: qué no hacer, nivel, longitud, idioma, qué hacer si falta información ("si no aparece en el documento, dilo").
5. **Formato de salida** (tabla, JSON con esquema, secciones).
6. **Ejemplos** (few-shot) representativos y variados.
7. Para tareas complejas: pedir que razone por pasos antes de la respuesta final o dividir en varias llamadas encadenadas.

## Patrones
- Extracción estructurada: salida JSON validada con un esquema.
- Clasificación: categorías definidas con ejemplos y una categoría "otro/no seguro".
- Resumen: público, longitud, qué priorizar, citar el texto.
- Revisión: rúbrica explícita.

## RAG (generación aumentada por recuperación)
Documentos → trocear (por secciones, 300–1000 tokens con solapamiento) → embeddings → base vectorial (pgvector, Chroma, Qdrant, Pinecone) → recuperar los fragmentos relevantes (búsqueda híbrida: semántica + palabras clave) → responder citando los fragmentos → evaluar la calidad de la recuperación y de la respuesta.

## Herramientas y agentes
- Uso de herramientas (tool use/function calling): el modelo decide llamar a funciones que tú defines (consultar una base de datos, calcular cargas, buscar en PubMed).
- Agente: bucle en el que el modelo planifica, usa herramientas, observa y continúa hasta terminar; límites de pasos, permisos mínimos, confirmación humana para acciones con consecuencias.
- **MCP (Model Context Protocol)**: estándar abierto para conectar modelos con herramientas y datos mediante servidores.
- SDKs: SDK oficiales de cada proveedor (Python, TypeScript) y el Claude Agent SDK para construir agentes.

## Agent Skills
Carpeta con `SKILL.md` (frontmatter YAML con `name` y `description`, que indica qué hace y cuándo usarla) + instrucciones + archivos de referencia, plantillas y scripts que se cargan bajo demanda (divulgación progresiva). Buenas prácticas: descripción específica con señales de activación, cuerpo conciso (< 500 líneas), detalles en archivos de referencia, scripts para operaciones deterministas. Instalación en Claude Code: carpeta en `~/.claude/skills/<nombre>/` (personal) o `.claude/skills/` del proyecto.

## Evaluación
- Conjunto de prueba con entradas reales y salidas esperadas o rúbricas.
- Métricas: exactitud, cobertura, fidelidad a las fuentes, formato correcto, coste y latencia.
- Evaluación por modelo (LLM-as-judge) con rúbrica + revisión humana de una muestra.
- Registrar los fallos y convertirlos en casos de prueba.

## Riesgos
Alucinaciones (verificar), sesgos, inyección de prompts desde contenido externo, fuga de datos, dependencia de un proveedor, uso académico (normas de cada universidad sobre IA; declarar el uso cuando sea necesario).
