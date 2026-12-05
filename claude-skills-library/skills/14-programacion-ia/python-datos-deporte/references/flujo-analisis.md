# Flujo de análisis con Python

## Instalación
```
python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pandas numpy scipy statsmodels pingouin matplotlib seaborn openpyxl jupyter
pip install mplsoccer statsbombpy   # fútbol (opcional)
```

## Recetas
```python
import pandas as pd

df = pd.read_csv("cargas.csv", parse_dates=["fecha"])        # Excel: pd.read_excel("archivo.xlsx", sheet_name="Hoja1")
df.info(); df.describe()
df.isna().sum()                                              # valores perdidos
df = df.drop_duplicates()
df = df[df["rpe"].between(0, 10)]                            # rangos plausibles

df["srpe"] = df["rpe"] * df["minutos"]
semanal = (df.set_index("fecha").groupby("jugador")["srpe"]
             .resample("W-SUN").sum().reset_index())

# z-score individual frente a sus 4 semanas previas
semanal["media4"] = semanal.groupby("jugador")["srpe"].transform(lambda s: s.shift(1).rolling(4).mean())
semanal["de4"] = semanal.groupby("jugador")["srpe"].transform(lambda s: s.shift(1).rolling(4).std())
semanal["z"] = (semanal["srpe"] - semanal["media4"]) / semanal["de4"]

# Formato ancho -> largo
largo = df.melt(id_vars=["fecha", "jugador"], value_vars=["cmj", "sprint10"], var_name="test", value_name="valor")
```

## Estadística
```python
import pingouin as pg
pg.ttest(pre, post, paired=True)                             # t pareada con tamaño del efecto e IC
pg.rm_anova(data=largo, dv="valor", within="momento", subject="jugador")
pg.intraclass_corr(data=fiab, targets="jugador", raters="sesion", ratings="valor")   # ICC
import statsmodels.formula.api as smf
smf.mixedlm("valor ~ momento * grupo", data=largo, groups=largo["jugador"]).fit().summary()   # modelo mixto
```

## Visualización
```python
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4))
for j, g in semanal.groupby("jugador"):
    ax.plot(g["fecha"], g["srpe"], marker="o", label=j)
ax.set(title="Carga semanal (sRPE)", xlabel="Semana", ylabel="UA"); ax.legend(ncol=3, fontsize=8)
fig.tight_layout(); fig.savefig("carga.png", dpi=200)
```
Fútbol: `mplsoccer` (Pitch, mapas de tiros y pases, radares/pizzas); datos abiertos con `statsbombpy`.

## Reproducibilidad
Scripts o notebooks ordenados, semillas aleatorias fijas, `requirements.txt`, datos originales intactos (trabajar sobre copias), anonimizar datos personales.

## R (alternativa)
tidyverse, lme4, ggplot2, `worldfootballR`; útil si el grupo de investigación lo usa.
