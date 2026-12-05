#!/usr/bin/env python3
"""Interés compuesto con aportaciones mensuales y cálculo de aportación para un objetivo.

Ejemplos:
  python3 interes_compuesto.py --inicial 1000 --mensual 100 --rentabilidad 0.05 --anios 20 --inflacion 0.02
  python3 interes_compuesto.py --objetivo 10000 --anios 3 --rentabilidad 0.02

Uso educativo: las rentabilidades no están garantizadas y no se descuentan impuestos ni comisiones
salvo que reduzcas la rentabilidad para reflejarlas.
"""
import argparse


def proyeccion(inicial, mensual, r_anual, anios):
    r = (1 + r_anual) ** (1 / 12) - 1
    saldo, aportado, filas = inicial, inicial, []
    for mes in range(1, int(round(anios * 12)) + 1):
        saldo = saldo * (1 + r) + mensual
        aportado += mensual
        if mes % 12 == 0:
            filas.append((mes // 12, aportado, saldo))
    return filas, saldo, aportado


def aportacion_objetivo(objetivo, inicial, r_anual, anios):
    n = int(round(anios * 12))
    r = (1 + r_anual) ** (1 / 12) - 1
    futuro_inicial = inicial * (1 + r) ** n
    falta = objetivo - futuro_inicial
    if falta <= 0:
        return 0.0
    return falta / n if r == 0 else falta * r / ((1 + r) ** n - 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--inicial", type=float, default=0)
    p.add_argument("--mensual", type=float, default=0)
    p.add_argument("--rentabilidad", type=float, required=True, help="anual, p. ej. 0.05")
    p.add_argument("--anios", type=float, required=True)
    p.add_argument("--inflacion", type=float, default=0, help="anual, p. ej. 0.02, para expresar en euros de hoy")
    p.add_argument("--objetivo", type=float, help="calcula la aportación mensual necesaria para llegar a esta cifra")
    a = p.parse_args()

    if a.objetivo is not None:
        m = aportacion_objetivo(a.objetivo, a.inicial, a.rentabilidad, a.anios)
        print(f"Para reunir {a.objetivo:,.0f} € en {a.anios:g} años con {a.rentabilidad:.1%} anual "
              f"(capital inicial {a.inicial:,.0f} €): aportación mensual ≈ {m:,.2f} €")
        return

    filas, saldo, aportado = proyeccion(a.inicial, a.mensual, a.rentabilidad, a.anios)
    print(f"{'Año':>4} {'Aportado':>12} {'Saldo':>12} {'Rendimiento':>12}" + (f" {'Saldo real':>12}" if a.inflacion else ""))
    for anio, ap, s in filas:
        linea = f"{anio:4d} {ap:12,.0f} {s:12,.0f} {s - ap:12,.0f}"
        if a.inflacion:
            linea += f" {s / (1 + a.inflacion) ** anio:12,.0f}"
        print(linea)
    print(f"\nTotal aportado: {aportado:,.0f} € · Saldo final: {saldo:,.0f} € · Rendimiento: {saldo - aportado:,.0f} €")
    if a.inflacion:
        print(f"En euros de hoy (inflación {a.inflacion:.1%}): {saldo / (1 + a.inflacion) ** a.anios:,.0f} €")
    print("Escenario teórico: la rentabilidad real varía cada año y puede ser negativa.")


if __name__ == "__main__":
    main()
