#!/usr/bin/env python3
"""Cálculos financieros básicos: VAN, TIR, payback y cuadro de amortización (sistema francés).

Ejemplos:
  python3 finanzas.py van --tasa 0.08 --flujos -20000 6000 7000 8000 8000
  python3 finanzas.py prestamo --capital 15000 --interes 0.06 --anios 5 [--pagos-anio 12] [--cuadro]
"""
import argparse


def van(tasa, flujos):
    return sum(f / (1 + tasa) ** t for t, f in enumerate(flujos))


def tir(flujos, lo=-0.99, hi=10.0, tol=1e-7):
    f_lo, f_hi = van(lo, flujos), van(hi, flujos)
    if f_lo * f_hi > 0:
        return None
    for _ in range(300):
        mid = (lo + hi) / 2
        f_mid = van(mid, flujos)
        if abs(f_mid) < tol:
            return mid
        if f_lo * f_mid < 0:
            hi, f_hi = mid, f_mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def payback(flujos):
    acum = 0.0
    for t, f in enumerate(flujos):
        prev = acum
        acum += f
        if t > 0 and prev < 0 <= acum:
            return t - 1 + (-prev / f)
    return None


def cmd_van(a):
    v = van(a.tasa, a.flujos)
    r = tir(a.flujos)
    p = payback(a.flujos)
    print(f"VAN al {a.tasa:.2%}: {v:,.2f}")
    print(f"TIR: {r:.2%}" if r is not None else "TIR: no existe una única TIR en el rango (revisa los signos de los flujos)")
    print(f"Payback: {p:.2f} periodos" if p is not None else "Payback: no se recupera la inversión")
    print("Decisión orientativa: " + ("VAN > 0, la inversión crea valor a esa tasa." if v > 0 else "VAN <= 0, no crea valor a esa tasa."))


def cmd_prestamo(a):
    n = int(a.anios * a.pagos_anio)
    i = a.interes / a.pagos_anio
    cuota = a.capital / n if i == 0 else a.capital * i / (1 - (1 + i) ** -n)
    print(f"Cuota: {cuota:,.2f} por periodo ({n} pagos) · Total pagado: {cuota * n:,.2f} · Intereses: {cuota * n - a.capital:,.2f}")
    if a.cuadro:
        saldo = a.capital
        print(f"{'Periodo':>7} {'Cuota':>11} {'Interés':>11} {'Amortiz.':>11} {'Pendiente':>12}")
        for k in range(1, n + 1):
            inte = saldo * i
            amort = cuota - inte
            saldo -= amort
            print(f"{k:7d} {cuota:11,.2f} {inte:11,.2f} {amort:11,.2f} {max(saldo, 0):12,.2f}")
    print("TIN usado; la TAE real incluye comisiones y gastos.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("van", help="VAN, TIR y payback")
    v.add_argument("--tasa", type=float, required=True, help="tasa de descuento por periodo, p. ej. 0.08")
    v.add_argument("--flujos", type=float, nargs="+", required=True, help="flujo inicial (negativo) y siguientes")
    v.set_defaults(f=cmd_van)
    pr = sub.add_parser("prestamo", help="cuota y cuadro de amortización (francés)")
    pr.add_argument("--capital", type=float, required=True)
    pr.add_argument("--interes", type=float, required=True, help="TIN anual, p. ej. 0.06")
    pr.add_argument("--anios", type=float, required=True)
    pr.add_argument("--pagos-anio", type=int, default=12)
    pr.add_argument("--cuadro", action="store_true")
    pr.set_defaults(f=cmd_prestamo)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
