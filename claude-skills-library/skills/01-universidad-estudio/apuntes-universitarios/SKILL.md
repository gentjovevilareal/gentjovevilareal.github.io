---
name: apuntes-universitarios
description: Elabora apuntes universitarios completos, rigurosos, claros, ordenados y fieles al material original a partir de clases, diapositivas, PDF, libros, fotos de pizarra, grabaciones o transcripciones (incluidas transcripciones automáticas con errores). Conserva toda la información relevante sin inventar contenido, reorganiza en una estructura jerárquica con definiciones, explicaciones, ejemplos, tablas comparativas, procesos paso a paso, fórmulas y glosario, señala lagunas o contradicciones del material y separa claramente cualquier ampliación externa. Úsala cuando el usuario pida "pásame esto a apuntes", "hazme los apuntes del tema", "organiza mis notas", "convierte estas diapositivas o esta transcripción en apuntes" o unificar varios materiales de una asignatura.
---

# Apuntes universitarios

## Principios no negociables
1. **Fidelidad**: todo lo que aparece en los apuntes procede del material aportado. No se eliminan contenidos relevantes (definiciones, datos, clasificaciones, ejemplos del profesor, matices, excepciones).
2. **Cero invención**: no se añaden datos, cifras, autores ni referencias que no estén en el material. Las aclaraciones o ampliaciones externas solo se incluyen si el usuario lo permite y se marcan claramente: `> 📘 Ampliación (no incluida en el material original): …`
3. **Señalización de problemas**: lo ilegible, incompleto, contradictorio o dudoso (frecuente en transcripciones automáticas) se marca: `[⚠ Revisar: la transcripción dice "…"; probablemente "…"]`.
4. **Terminología** de la asignatura respetada; se corrigen errores evidentes de transcripción indicándolo cuando cambian el significado.

## Cuándo activarte
Clases grabadas o transcritas, diapositivas (PPT/PDF), apuntes desordenados, fotos de pizarra o del libro, varios materiales del mismo tema que hay que unificar.

## Información que necesitas
Asignatura, tema, nivel (curso), uso previsto (estudio para examen tipo test, desarrollo, práctico), nivel de detalle deseado, si se permiten ampliaciones externas, formato de salida (Markdown, documento, Notion).

## Procedimiento
1. **Inventario del material** (`references/procesamiento-fuentes.md`): tipo de fuente, calidad, cobertura; detectar lo que falta (p. ej. diapositivas sin explicación oral).
2. **Extracción completa** de ideas: lista exhaustiva de conceptos, definiciones, datos, ejemplos, preguntas que el profesor marcó como importantes ("esto entra", "importante").
3. **Estructura jerárquica**: temas → apartados → subapartados siguiendo la lógica de la asignatura (o la del profesor si es clara).
4. **Redacción** con la plantilla `templates/plantilla-apuntes.md`: explicaciones en prosa clara + elementos visuales de apoyo (tablas, listas, esquemas, procesos numerados).
5. **Integración de varias fuentes**: unificar sin duplicar; si hay discrepancias entre fuentes, mostrar ambas y señalar cuál dio el profesor.
6. **Control de calidad** con `references/control-calidad-apuntes.md` (cobertura 100 % del material, sin invenciones, coherencia).
7. **Opcional**: resumen final, esquema (`esquemas-mapas-conceptuales`), preguntas de autoevaluación y flashcards (`preparacion-examenes`).

## Formato
- Markdown con encabezados `#`, `##`, `###`; negrita para términos clave en su definición; tablas para comparaciones; listas numeradas para procesos; bloques destacados para "importante para examen" (solo si el material lo indica).
- En apuntes largos, divide por temas y entrega por partes, indicando el progreso.

## Límites
Si el material es extenso, procésalo por bloques sin resumir en exceso (avisa si el límite de longitud obliga a dividir). Si una imagen o tabla no se puede leer, indícalo.

## Recursos
- `references/procesamiento-fuentes.md`
- `references/control-calidad-apuntes.md`
- `templates/plantilla-apuntes.md`
