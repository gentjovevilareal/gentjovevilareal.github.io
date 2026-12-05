# Catálogo definitivo de la biblioteca

> Documento de diseño (fase 0). Recoge el mapa de consolidación de las ~300 funciones solicitadas, las duplicidades detectadas, las prioridades y el estado de construcción de cada Skill.

## 1. Criterios de diseño

1. **Una Skill = una función profesional claramente distinta.** Si dos peticiones comparten procedimiento, conocimiento y tipo de entregable, se fusionan; si difieren en el método de trabajo, se separan.
2. **Profundidad regional en `references/`.** Las subespecialidades (p. ej. cada lesión muscular o cada región anatómica) se resuelven con ficheros de referencia cargados bajo demanda (*progressive disclosure*), no con Skills casi idénticas que competirían entre sí al activarse.
3. **Skills autocontenidas.** Cada carpeta funciona por sí sola (requisito para subirla a Claude.ai como ZIP individual). La colaboración se hace por nombre de Skill, nunca por rutas entre carpetas.
4. **Número controlado de Skills.** Demasiadas Skills con descripciones solapadas empeoran la activación automática. ~95 Skills bien delimitadas cubren las ~300 funciones pedidas.
5. **Integridad.** Ninguna Skill inventa referencias, datos, resultados, vídeos o imágenes. Las áreas sanitarias incluyen banderas rojas, límites profesionales y derivación.

## 2. Duplicidades detectadas y resolución

| Funciones solicitadas (categoría.nº) | Resolución |
|---|---|
| 1.11 Redacción académica · 1.12 Corrección de trabajos · 2.16 Redacción científica | `redaccion-academica-cientifica` |
| 1.13 Búsqueda bibliográfica · 3.1 PubMed · 3.2 Google Scholar · 3.3 Cochrane | `busqueda-bibliografica-cientifica` |
| 1.14 Metodología · 2.6–2.9 Diseño metodológico, experimentales/observacionales, transversales/longitudinales, ensayos clínicos | `metodologia-diseno-investigacion` |
| 1.15 Presentaciones y defensas · 2.19 Defensa TFG/TFM | `presentaciones-defensas-academicas` (contenido y discurso) + `diseno-presentaciones` (diseño visual) |
| 1.4 Esquemas y mapas · 15.4 Mapas conceptuales · 15.5 Esquemas visuales | `esquemas-mapas-conceptuales` |
| 1.5–1.7 Exámenes, preguntas, flashcards | `preparacion-examenes` |
| 1.8 Técnicas de estudio · 1.10 Planificación | `tecnicas-estudio-planificacion` |
| 2.10–2.13 Revisión bibliográfica, sistemática, metaanálisis, PRISMA | `revisiones-sistematicas-metaanalisis` |
| 2.14 Riesgo de sesgo · 2.15 Lectura crítica · 2.20 Calidad científica · 3.13 Evaluación de evidencia | `lectura-critica-evidencia` |
| 2.17 APA 7 · 2.18 Gestión de referencias | `citacion-apa7-referencias` |
| 2.1–2.5 TFG, TFM, tema, pregunta, objetivos/hipótesis | `tfg-tfm-integral` |
| 3.14 Estadística · 3.15 Interpretación · 16.1 Estadística deportiva | `bioestadistica-interpretacion` |
| 3.4–3.12 Investigación por dominios (salud, fisio, deporte, fuerza, fútbol, lesiones, fisiología, anatomía, nutrición) | `investigacion-salud-deporte` (un fichero de referencia por dominio) |
| 4.2 · 4.13 · 4.16 · 4.17 · 4.1 · 4.18 | `anatomia-general-histologia` |
| 4.3 · 4.10 · 4.11 | `anatomia-miembro-superior` |
| 4.4 · 4.7 · 4.8 · 4.9 | `anatomia-miembro-inferior` |
| 4.5 · 4.6 | `anatomia-columna-pelvis` |
| 4.14 · 4.15 | `anatomia-neurovascular` |
| 4.12 · 11.7 Anatomía palpatoria | `anatomia-palpatoria` |
| 5.1 · 5.4 · 5.5 · 5.6 · 5.7 | `fisiologia-humana-sistemas` |
| 5.2 · 5.3 · 5.11 · 5.15 | `fisiologia-ejercicio` |
| 5.8 · 5.9 · 5.10 · 12.12 | `bioenergetica-metabolismo` |
| 5.12 · 5.13 · 5.14 | `fatiga-recuperacion-hormonas-termorregulacion` |
| 6.1 · 6.2 · 6.7 · 6.11 · 6.15 | `biomecanica-humana-deportiva` |
| 6.3–6.6 Carrera, marcha, salto, sprint | `biomecanica-locomocion-salto-sprint` |
| 6.8 · 6.12 · 6.13 · 6.14 | `analisis-movimiento-tecnica` |
| 6.9 · 6.10 | `control-aprendizaje-motor` |
| 7.1–7.4 Entrenador profesional/base/juvenil/amateur | `entrenador-futbol` (adaptación por contexto en `references/`) |
| 7.5 · 7.6 | `direccion-deportiva-cantera` |
| 7.8–7.11 · 7.13 | `modelo-juego-tactica` |
| 7.14 · 7.15 | `analisis-tactico-rivales` |
| 7.17 · 7.18 | `desarrollo-jugador-tecnico-tactico` |
| 7.21 · 7.22 | `planificacion-futbol` |
| 7.23 · 16.2 | `analisis-rendimiento-futbol` |
| 7.24 · 7.25 | `liderazgo-psicologia-futbol` |
| 8.1 · 8.2 · 8.23 · 8.24 · 8.25 | `preparador-fisico-futbol` |
| 8.3 · 8.4 · 8.13 | `fuerza-hipertrofia` |
| 8.5 · 8.6 · 8.11 | `potencia-pliometria` |
| 8.7 · 8.8 · 8.12 | `velocidad-agilidad-cod` |
| 8.9 · 8.10 · 8.15 | `resistencia-concurrente` |
| 8.16–8.18 | `periodizacion-entrenamiento` |
| 8.19 · 16.3 · 16.4 · 9.26 (parte de monitorización) | `monitorizacion-cargas-gps` |
| 8.20–8.22 · 16.5–16.7 | `evaluacion-rendimiento-fisico` |
| 9.1 · 9.2 · 9.28 | `readaptacion-fisico-deportiva` |
| 9.3 · 9.27 | `prevencion-lesiones` |
| 9.4 · 11.8 | `valoracion-musculoesqueletica-funcional` |
| 9.5 · 9.14–9.17 | `lesiones-musculares` |
| 9.6 · 9.18 | `lesiones-tendinosas` |
| 9.7 · 9.8 | Principios generales en `readaptacion-fisico-deportiva` + Skills regionales |
| 9.9 · 9.19 · 9.20 | `lesiones-rodilla-lca-menisco` |
| 9.11 · 9.21 | `lesiones-cadera-pelvis-ingle` |
| 9.24 · 9.25 · 9.26 | `return-to-play-performance` |
| 10 · 11.11 Ejercicio terapéutico | `diseno-ejercicio-terapeutico` |
| 11.1 · 11.2 · 11.12 · 11.13 · 11.15 | `fisioterapia-musculoesqueletica-deportiva` |
| 11.3–11.6 | `terapia-manual-osteopatia` |
| 11.9 · 11.10 · 11.14 | `razonamiento-clinico-dolor` |
| 12.1 · 12.2 · 12.5 · 12.8 · 12.10 · 12.13 | `nutricion-deportiva-futbol` |
| 12.3 · 12.4 · 12.11 | `nutricion-composicion-corporal` |
| 12.6 · 12.7 | `planificacion-dietetica` |
| 13.1–13.3 | `contabilidad-pgc` |
| 13.4–13.6 | `finanzas-analisis-presupuestos` |
| 13.7 · 13.8 | `fiscalidad-gestion-administrativa` |
| 13.9–13.11 · 13.18 | `emprendimiento-modelos-negocio` |
| 13.12 · 13.13 · 13.17 | `marketing-digital-branding` |
| 13.14–13.16 | `copywriting-ventas-crm` |
| 13.19 · 15.10 | `gestion-proyectos` |
| 14.1–14.3 · 14.7 | `desarrollo-web-fullstack` |
| 14.8 · 14.11 | `arquitectura-software-saas` |
| 14.9 · 14.10 | `automatizacion-nocode` |
| 14.14–14.16 | `ia-aplicada-agentes` |
| 14.17 · 14.18 · 16.11 · 16.12 (código) | `python-datos-deporte` |
| 15.1 · 15.2 · 15.6 | `diseno-grafico-infografias` |
| 15.7–15.9 | `recursos-entrenadores-fichas` |
| 15.11 · 15.12 | `notion-gestion-conocimiento` |
| 16.8–16.10 · 16.12 · 16.13 | `dashboards-informes-deportivos` |

**Excluido por petición expresa:** Skill independiente para documentos de Office.

## 3. Prioridades de construcción

| Prioridad | Bloque | Motivo |
|---|---|---|
| P0 | 09 Lesiones y readaptación · 10 Diseño de ejercicios | Prioridad declarada; mayor riesgo clínico → máximo rigor |
| P0 | 00 Skill maestra coordinadora | Necesaria para combinar especialidades |
| P1 | 07 Fútbol · 08 Preparación física | Profundidad especial solicitada |
| P1 | 01–03 Universidad, TFG/TFM, investigación | Base académica y de búsqueda de evidencia |
| P2 | 04 Anatomía · 05 Fisiología · 06 Biomecánica · 11 Fisioterapia · 12 Nutrición · 16 Datos deportivos | Conocimiento de soporte |
| P3 | 13 Negocios · 14 Programación e IA · 15 Diseño y productividad | Áreas transversales |

## 4. Catálogo final (114 Skills; ampliado con 12 Skills de negocio digital, creación y carrera profesional y 5 de pesca)

Ver `INDICE.md` para la descripción de cada una. Estado: ✅ construida y validada.
