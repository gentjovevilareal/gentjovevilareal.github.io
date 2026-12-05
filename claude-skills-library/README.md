# Biblioteca de Agent Skills en español

**114 Skills** profesionales para Claude, agrupadas en 19 bloques:
- Estudio universitario, TFG/TFM e investigación científica.
- Anatomía, fisiología y biomecánica.
- Fútbol, preparación física, lesiones y readaptación, ejercicio terapéutico y fisioterapia.
- Nutrición y datos deportivos.
- Negocios, marketing, redes sociales, legal, programación e IA, diseño y carrera profesional.
- Pesca desde costa (surfcasting): meteorología marina, especies, cebos y normativa.

Una Skill maestra, `director-multidisciplinar`, coordina las demás cuando una petición mezcla varias áreas.

- **Índice completo:** [INDICE.md](INDICE.md)
- **Diseño, duplicidades y prioridades:** [CATALOGO.md](CATALOGO.md)

## Cómo funciona una Skill

Cada Skill es una carpeta con:
- `SKILL.md`: nombre, descripción de cuándo se activa e instrucciones paso a paso.
- `references/`: conocimiento detallado, clasificaciones y bibliografía. Se carga solo cuando hace falta.
- `templates/`: plantillas para rellenar, en las Skills que las incluyen.
- `scripts/`: herramientas en Python, en las Skills que las incluyen.

Claude lee la descripción de todas las Skills instaladas y **activa automáticamente** la que encaja con tu petición. No hace falta nombrarla.

## Instalación

### Claude Code en Mac o Linux (recomendado)

Pega esto en la Terminal. Descarga el ZIP, lo descomprime en tu carpeta de Skills y cuenta las Skills instaladas:

```bash
mkdir -p ~/.claude/skills && curl -L -o /tmp/skills.zip "https://github.com/gentjovevilareal/gentjovevilareal.github.io/raw/claude/claude-agent-skills-library-ro398q/claude-skills-library/descargas/skills-claude-code.zip" && unzip -o /tmp/skills.zip -d ~/.claude/skills && ls ~/.claude/skills | wc -l
```

Después cierra y vuelve a abrir Claude: en la app de escritorio, Cmd + Q y abrir de nuevo; en la Terminal, salir de `claude` y volver a entrar. Escribe `/skills` para verlas.

Para **actualizar**, ejecuta el mismo comando: sobrescribe las Skills con la versión nueva.

### Claude Code en Windows

1. Descarga `descargas/skills-claude-code.zip`.
2. En el Explorador de archivos escribe `%USERPROFILE%\.claude` en la barra de direcciones y crea dentro la carpeta `skills` si no existe.
3. Haz clic derecho en el ZIP, elige **Extraer todo…** y pon como destino `C:\Users\TuUsuario\.claude\skills`.

Dentro de `skills` deben quedar las carpetas de cada Skill directamente, sin una carpeta intermedia.

### Solo para un proyecto

Si quieres que las Skills solo estén disponibles en una carpeta de trabajo, descomprímelas en `.claude/skills/` dentro de esa carpeta.

### Claude.ai (chat web o app)

Las Skills se suben una a una en **Ajustes → Capacidades → Skills**, cada una como un ZIP independiente. Para generar los 114 ZIP desde este repositorio:

```bash
claude-skills-library/tools/build_download.sh --claude-ai   # deja los ZIP en claude-skills-library/dist/claude-ai/
```

### API de Claude

Las Skills también se pueden subir con la API de Skills y usarse con la herramienta de ejecución de código. Consulta la documentación oficial de Anthropic para el procedimiento vigente.

## Scripts incluidos

Solo necesitan Python 3. Dos scripts usan librerías adicionales y se indica cuáles.

| Skill | Script | Qué hace |
|---|---|---|
| `preparacion-examenes` | `exportar_anki.py` | Exporta preguntas y flashcards a CSV importable en Anki |
| `tecnicas-estudio-planificacion` | `plan_estudio.py` | Calendario de estudio con repasos espaciados |
| `revisiones-sistematicas-metaanalisis` | `prisma_y_metaanalisis.py` | Diagrama PRISMA (Mermaid) y metaanálisis de efectos aleatorios |
| `citacion-apa7-referencias` | `apa7.py` | Referencias APA 7 desde un DOI (Crossref) o desde JSON |
| `busqueda-bibliografica-cientifica` | `construir_busqueda.py`, `pubmed_eutils.py` | Cadenas de búsqueda desde PICO y consulta a PubMed |
| `bioestadistica-interpretacion` | `estadistica.py` | Tamaños del efecto, IC, SWC, MDC, tamaño muestral, ICC |
| `diseno-tareas-futbol` | `espacio_jugador.py` | m² por jugador en juegos reducidos |
| `monitorizacion-cargas-gps` | `carga_entrenamiento.py` | sRPE, monotonía, strain, ACWR y EWMA desde CSV |
| `evaluacion-rendimiento-fisico` | `calculos_tests.py` | 1RM, salto, RSI, Yo-Yo, VIFT, asimetrías, perfil F-V |
| `return-to-play-performance` | `rtp_report.py` | Informe de criterios de vuelta a la competición (LSI) |
| `planificacion-dietetica` | `energia_macros.py` | Gasto energético, macronutrientes y disponibilidad energética |
| `analisis-rendimiento-futbol` | `per90_percentiles.py` | Métricas por 90 minutos y percentiles por posición |
| `python-datos-deporte` | `resumen_cargas.py` | Resumen semanal de cargas y gráfico (requiere pandas; matplotlib para el gráfico) |
| `finanzas-analisis-presupuestos` | `finanzas.py` | VAN, TIR, payback y cuadro de préstamo |
| `finanzas-personales` | `interes_compuesto.py` | Interés compuesto y aportación para un objetivo |
| `meteorologia-marina-pesca` | `condiciones_mar.py` | Beaufort, Douglas, energía del oleaje y altura de marea a una hora |

## Dependencias externas y alternativas

| Recurso | Para qué | Si no está disponible |
|---|---|---|
| PubMed (E-utilities) y Crossref | Búsquedas y referencias desde un DOI | Los scripts avisan y no inventan resultados. Usa el conector de PubMed si lo tienes o busca a mano con la estrategia generada |
| Canva, Figma, Notion, Power BI | Diseño, organización y dashboards | Las Skills entregan especificaciones y plantillas para hacerlo a mano o en alternativas gratuitas |
| Software de vídeo y de datos deportivos | Análisis de vídeo, GPS, eventos | Alternativas gratuitas indicadas en cada Skill (Kinovea, Google Sheets, StatsBomb Open Data) |

## Rigor y límites

- No se inventan datos, referencias, enlaces, vídeos ni imágenes. Lo que falta se marca como pendiente.
- Se distingue entre evidencia, hipótesis y opinión. Se priorizan guías, revisiones sistemáticas y ensayos aleatorizados.
- Se respetan los límites profesionales. Las Skills de salud no diagnostican ni sustituyen al médico, fisioterapeuta o dietista-nutricionista, e indican cuándo derivar.
- La normativa española (fiscal, laboral, protección de datos) se cita a la fecha de redacción y siempre se marca para verificar en fuentes oficiales.

## Mantenimiento

```bash
python3 claude-skills-library/tools/validate_skills.py     # valida formato, rutas, scripts y referencias cruzadas
python3 claude-skills-library/tools/generar_indice.py      # regenera INDICE.md
claude-skills-library/tools/build_download.sh              # regenera descargas/skills-claude-code.zip
```
