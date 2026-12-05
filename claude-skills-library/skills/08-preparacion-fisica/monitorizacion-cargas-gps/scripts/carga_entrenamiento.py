#!/usr/bin/env python3
"""Calcula indicadores de carga a partir de un CSV diario por jugador.

Formato de entrada (cabecera obligatoria, separador coma):
    fecha,jugador,rpe,minutos
    2026-09-01,Jugador A,6,75
Días sin sesión pueden omitirse (se rellenan con carga 0).

Salida (stdout, CSV): por jugador y semana ISO -> carga semanal (UA), monotonía,
strain; por día -> ACWR acoplado 7:28 (media móvil) y ACWR EWMA (Williams et al., 2017).

ADVERTENCIA: el ACWR tiene limitaciones metodológicas importantes y no debe usarse
como predictor de lesiones individuales (Impellizzeri et al., 2020). Úsese como
descriptor de cambios de carga.

Uso: python3 carga_entrenamiento.py datos.csv [--diario]
"""
import csv
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta


def leer(path):
    datos = defaultdict(dict)
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = date.fromisoformat(r["fecha"])
            carga = float(r["rpe"]) * float(r["minutos"])
            datos[r["jugador"]][d] = datos[r["jugador"]].get(d, 0.0) + carga
    return datos


def serie_completa(dias):
    ini, fin = min(dias), max(dias)
    out, d = [], ini
    while d <= fin:
        out.append((d, dias.get(d, 0.0)))
        d += timedelta(days=1)
    return out


def ewma(valores, n):
    lam = 2 / (n + 1)
    res, prev = [], valores[0]
    for v in valores:
        prev = v * lam + (1 - lam) * prev
        res.append(prev)
    return res


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) >= 2 else 1)
    diario = "--diario" in sys.argv
    datos = leer(sys.argv[1])
    w = csv.writer(sys.stdout)
    if not diario:
        w.writerow(["jugador", "semana_iso", "carga_semanal_UA", "monotonia", "strain"])
    else:
        w.writerow(["jugador", "fecha", "carga_UA", "aguda_7d", "cronica_28d", "ACWR_acoplado", "ACWR_EWMA"])
    for jug, dias in sorted(datos.items()):
        serie = serie_completa(dias)
        if not diario:
            semanas = defaultdict(list)
            for d, c in serie:
                semanas[d.isocalendar()[:2]].append(c)
            for (y, wk), cargas in sorted(semanas.items()):
                tot = sum(cargas)
                media = tot / 7
                sd = statistics.pstdev(cargas + [0.0] * (7 - len(cargas)))
                mono = media / sd if sd > 0 else float("nan")
                strain = tot * mono if sd > 0 else float("nan")
                w.writerow([jug, f"{y}-W{wk:02d}", round(tot), round(mono, 2), round(strain)])
        else:
            vals = [c for _, c in serie]
            ea, ec = ewma(vals, 7), ewma(vals, 28)
            for i, (d, c) in enumerate(serie):
                ag = sum(vals[max(0, i - 6): i + 1]) / 7
                cr = sum(vals[max(0, i - 27): i + 1]) / 28
                acwr = round(ag / cr, 2) if i >= 27 and cr > 0 else ""
                acwr_e = round(ea[i] / ec[i], 2) if i >= 27 and ec[i] > 0 else ""
                w.writerow([jug, d.isoformat(), round(c), round(ag), round(cr), acwr, acwr_e])


if __name__ == "__main__":
    main()
