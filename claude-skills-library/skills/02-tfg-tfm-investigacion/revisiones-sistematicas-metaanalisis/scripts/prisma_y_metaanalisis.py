#!/usr/bin/env python3
"""Utilidades para revisiones sistemáticas.

1) Diagrama PRISMA 2020 en Mermaid a partir de recuentos REALES:
   python3 prisma_y_metaanalisis.py prisma conteos.json
   JSON: {"bases": 812, "registros": 35, "duplicados": 240, "otros_eliminados": 0,
          "excluidos_cribado": 520, "no_recuperados": 3,
          "excluidos_texto_completo": {"población": 40, "intervención": 20, "diseño": 12},
          "incluidos": 12}

2) Metaanálisis de diferencias de medias estandarizadas (g de Hedges) con efectos aleatorios DerSimonian-Laird:
   python3 prisma_y_metaanalisis.py ma estudios.csv
   CSV con cabecera: estudio,m1,de1,n1,m2,de2,n2   (grupo 1 = intervención)

No inventes recuentos ni datos: el script solo procesa lo que se le proporciona.
"""
import csv
import json
import math
import sys


def prisma(path):
    c = json.load(open(path, encoding="utf-8"))
    ident = c["bases"] + c.get("registros", 0)
    cribados = ident - c["duplicados"] - c.get("otros_eliminados", 0)
    buscados = cribados - c["excluidos_cribado"]
    evaluados = buscados - c.get("no_recuperados", 0)
    exc = c["excluidos_texto_completo"]
    motivos = "<br/>".join(f"{k}: {v}" for k, v in exc.items())
    incl_calc = evaluados - sum(exc.values())
    if incl_calc != c["incluidos"]:
        print(f"%% AVISO: los recuentos no cuadran (calculado {incl_calc}, declarado {c['incluidos']})")
    print(f"""flowchart TD
  A["Registros identificados<br/>Bases de datos: {c['bases']}<br/>Registros: {c.get('registros', 0)}"] --> B["Registros eliminados antes del cribado<br/>Duplicados: {c['duplicados']}<br/>Otros: {c.get('otros_eliminados', 0)}"]
  A --> C["Registros cribados: {cribados}"]
  C --> D["Registros excluidos: {c['excluidos_cribado']}"]
  C --> E["Informes buscados para recuperación: {buscados}"]
  E --> F["Informes no recuperados: {c.get('no_recuperados', 0)}"]
  E --> G["Informes evaluados para elegibilidad: {evaluados}"]
  G --> H["Informes excluidos:<br/>{motivos}"]
  G --> I["Estudios incluidos en la revisión: {c['incluidos']}"]""")


def ma(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    ys, vs, names = [], [], []
    for r in rows:
        m1, s1, n1, m2, s2, n2 = (float(r[k]) for k in ("m1", "de1", "n1", "m2", "de2", "n2"))
        sp = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
        d = (m1 - m2) / sp
        j = 1 - 3 / (4 * (n1 + n2) - 9)
        g = d * j
        v = (n1 + n2) / (n1 * n2) + g ** 2 / (2 * (n1 + n2))
        ys.append(g)
        vs.append(v)
        names.append(r["estudio"])
    w = [1 / v for v in vs]
    fe = sum(wi * yi for wi, yi in zip(w, ys)) / sum(w)
    q = sum(wi * (yi - fe) ** 2 for wi, yi in zip(w, ys))
    k = len(ys)
    c = sum(w) - sum(wi ** 2 for wi in w) / sum(w)
    tau2 = max(0.0, (q - (k - 1)) / c) if c > 0 else 0.0
    wr = [1 / (v + tau2) for v in vs]
    re = sum(wi * yi for wi, yi in zip(wr, ys)) / sum(wr)
    se = math.sqrt(1 / sum(wr))
    i2 = max(0.0, (q - (k - 1)) / q) * 100 if q > 0 else 0.0
    print("estudio,g,IC95_inf,IC95_sup,peso_%")
    for n_, y, v, wi in zip(names, ys, vs, wr):
        print(f"{n_},{y:.3f},{y - 1.96 * math.sqrt(v):.3f},{y + 1.96 * math.sqrt(v):.3f},{100 * wi / sum(wr):.1f}")
    print(f"\nEfecto combinado (aleatorios DL): g = {re:.3f} [{re - 1.96 * se:.3f}, {re + 1.96 * se:.3f}]")
    print(f"Q = {q:.2f} (gl={k - 1}) · I² = {i2:.1f} % · tau² = {tau2:.4f}")
    if k < 5:
        print("Aviso: con pocos estudios, la estimación de tau² es imprecisa; considera Hartung-Knapp en software especializado (R metafor/meta).")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    {"prisma": prisma, "ma": ma}.get(sys.argv[1], lambda p: print(__doc__))(sys.argv[2])
