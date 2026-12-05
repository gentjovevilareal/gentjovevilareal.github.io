#!/usr/bin/env python3
"""Normaliza métricas por 90 minutos y calcula percentiles por grupo.

Uso:
  python3 per90_percentiles.py datos.csv [--minutos-min 900] [--grupo posicion] [--salida salida.csv]

CSV de entrada: columnas obligatorias 'jugador' y 'minutos'; opcional la columna de grupo
(p. ej. 'posicion'). El resto de columnas numéricas se tratan como totales de temporada.
Columnas cuyo nombre empieza por 'pct_' o termina en '_pct' se consideran porcentajes y no se normalizan.
"""
import argparse
import csv
import sys


def es_numero(v):
    try:
        float(v)
        return True
    except (TypeError, ValueError):
        return False


def percentil(valor, valores):
    """Percentil (0-100) de 'valor' dentro de 'valores' (método de rango medio)."""
    n = len(valores)
    if n == 0:
        return None
    menores = sum(1 for v in valores if v < valor)
    iguales = sum(1 for v in valores if v == valor)
    return 100.0 * (menores + 0.5 * iguales) / n


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--minutos-min", type=float, default=900)
    p.add_argument("--grupo", default=None, help="columna para agrupar (p. ej. posicion)")
    p.add_argument("--salida", default=None)
    a = p.parse_args()

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        filas = list(csv.DictReader(f))
    if not filas:
        sys.exit("CSV vacío")
    for col in ("jugador", "minutos"):
        if col not in filas[0]:
            sys.exit(f"Falta la columna obligatoria '{col}'")
    if a.grupo and a.grupo not in filas[0]:
        sys.exit(f"No existe la columna de grupo '{a.grupo}'")

    excluidas = {"jugador", "minutos", a.grupo}
    metricas = [c for c in filas[0] if c not in excluidas and all(es_numero(r[c]) for r in filas if r[c] != "")]
    es_pct = {m: m.startswith("pct_") or m.endswith("_pct") for m in metricas}

    validas = [r for r in filas if es_numero(r["minutos"]) and float(r["minutos"]) >= a.minutos_min]
    descartadas = len(filas) - len(validas)
    for r in validas:
        mins = float(r["minutos"])
        for m in metricas:
            v = float(r[m]) if r[m] != "" else None
            r[m + ("" if es_pct[m] else "_p90")] = None if v is None else (v if es_pct[m] else v / mins * 90)

    cols = [m + ("" if es_pct[m] else "_p90") for m in metricas]
    grupos = {}
    for r in validas:
        grupos.setdefault(r[a.grupo] if a.grupo else "todos", []).append(r)
    for g, rs in grupos.items():
        for c in cols:
            vals = [r[c] for r in rs if r[c] is not None]
            for r in rs:
                r["pctl_" + c] = None if r[c] is None else round(percentil(r[c], vals))

    cab = ["jugador"] + ([a.grupo] if a.grupo else []) + ["minutos"]
    for c in cols:
        cab += [c, "pctl_" + c]
    salida = open(a.salida, "w", newline="", encoding="utf-8") if a.salida else sys.stdout
    w = csv.writer(salida)
    w.writerow(cab)
    for r in validas:
        fila = [r["jugador"]] + ([r[a.grupo]] if a.grupo else []) + [r["minutos"]]
        for c in cols:
            v = r[c]
            fila += ["" if v is None else f"{v:.2f}", "" if r["pctl_" + c] is None else r["pctl_" + c]]
        w.writerow(fila)
    if a.salida:
        salida.close()
    print(f"\n# {len(validas)} jugadores incluidos; {descartadas} descartados por < {a.minutos_min:.0f} min. "
          f"Percentiles calculados dentro de cada grupo ({len(grupos)} grupos).", file=sys.stderr)


if __name__ == "__main__":
    main()
