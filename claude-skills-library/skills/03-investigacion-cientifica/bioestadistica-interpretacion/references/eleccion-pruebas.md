# Elección de pruebas estadísticas

| Objetivo | Variables | Paramétrica | No paramétrica / alternativa |
|---|---|---|---|
| Comparar 2 grupos independientes | Cuantitativa | t de Student (Welch si varianzas distintas) | U de Mann-Whitney |
| Comparar 2 medidas relacionadas | Cuantitativa | t pareada | Wilcoxon |
| Comparar ≥ 3 grupos independientes | Cuantitativa | ANOVA de un factor (+ post hoc) | Kruskal-Wallis |
| ≥ 3 medidas repetidas | Cuantitativa | ANOVA de medidas repetidas / modelos mixtos | Friedman |
| Grupo × tiempo (ensayo pre-post) | Cuantitativa | ANCOVA (post ajustado por pre) o modelo mixto | — |
| Asociación entre 2 cualitativas | Nominal | Chi-cuadrado (Fisher si frecuencias esperadas < 5) | — |
| Relación entre 2 cuantitativas | Continuas | Pearson | Spearman |
| Predicción de una cuantitativa | Mixtas | Regresión lineal (múltiple) | — |
| Predicción de una binaria | Mixtas | Regresión logística (OR) | — |
| Tiempo hasta evento (lesión) | Tiempo + evento | Kaplan-Meier, Cox | — |
| Recuentos / tasas (lesiones por exposición) | Recuentos | Poisson / binomial negativa con offset de exposición | — |
| Datos con jugadores repetidos (varias sesiones) | Agrupados | Modelos lineales mixtos | — |
| Concordancia entre métodos | Continuas | Bland-Altman, ICC | Kappa (categóricas) |
| Fiabilidad test-retest | Continuas | ICC (2,1/3,1), error típico, CV | — |
| Precisión diagnóstica | Binarias | Sensibilidad, especificidad, LR+, LR−, curva ROC | — |

## Tamaño muestral (ideas clave)
Necesitas: efecto mínimo relevante, variabilidad, α (0,05), potencia (0,80–0,90), diseño. Herramientas: G*Power, paquete `pwr` (R), `statsmodels.stats.power` (Python). El script incluye una aproximación para dos medias independientes.
