#!/usr/bin/env python3
"""Resumen semanal de cargas por jugador a partir de un CSV.

Uso:
  python3 resumen_cargas.py cargas.csv [--salida resumen.csv] [--grafico cargas.png]

CSV: columnas obligatorias fecha (AAAA-MM-DD), jugador, rpe, minutos.
Otras columnas numéricas (p. ej. hsr, distancia) se suman por semana.
Calcula sRPE semanal, media de las 4 semanas previas y variación (%) respecto a ella.
"""
import argparse
import sys

try:
    import pandas as pd
except ImportError:
    sys.exit("Necesitas pandas: pip install pandas")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--salida")
    p.add_argument("--grafico")
    a = p.parse_args()

    df = pd.read_csv(a.csv)
    faltan = {"fecha", "jugador", "rpe", "minutos"} - set(df.columns)
    if faltan:
        sys.exit(f"Faltan columnas: {', '.join(sorted(faltan))}")
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    n0 = len(df)
    df = df.dropna(subset=["fecha"])
    df = df[df["rpe"].between(0, 10) & (df["minutos"] >= 0)]
    if len(df) < n0:
        print(f"Aviso: {n0 - len(df)} filas descartadas (fecha inválida o valores fuera de rango)", file=sys.stderr)

    df["srpe"] = df["rpe"] * df["minutos"]
    extra = [c for c in df.select_dtypes("number").columns if c not in ("rpe", "minutos", "srpe")]
    df["semana"] = df["fecha"].dt.to_period("W-SUN").dt.start_time
    res = df.groupby(["jugador", "semana"])[["srpe", "minutos"] + extra].sum().reset_index()
    res["media_4s_previas"] = res.groupby("jugador")["srpe"].transform(lambda s: s.shift(1).rolling(4, min_periods=2).mean())
    res["variacion_pct"] = (res["srpe"] / res["media_4s_previas"] - 1) * 100
    num = res.select_dtypes("number").columns
    res[num] = res[num].round(1)

    if a.salida:
        res.to_csv(a.salida, index=False)
        print(f"Resumen guardado en {a.salida}")
    else:
        print(res.to_string(index=False))

    if a.grafico:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError:
            sys.exit("Para el gráfico necesitas matplotlib: pip install matplotlib")
        fig, ax = plt.subplots(figsize=(9, 4.5))
        for j, g in res.groupby("jugador"):
            ax.plot(g["semana"], g["srpe"], marker="o", label=str(j))
        ax.set(title="Carga semanal (sRPE)", xlabel="Semana", ylabel="UA")
        ax.legend(fontsize=8, ncol=3)
        fig.autofmt_xdate()
        fig.tight_layout()
        fig.savefig(a.grafico, dpi=200)
        print(f"Gráfico guardado en {a.grafico}")


if __name__ == "__main__":
    main()
