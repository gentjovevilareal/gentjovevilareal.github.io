#!/usr/bin/env python3
"""Cálculos frecuentes de evaluación física.

Comandos:
  rm CARGA REPS                 -> 1RM estimado (Epley, Brzycki, media)
  salto TIEMPO_VUELO_S          -> altura de salto por tiempo de vuelo (cm)
  rsi ALTURA_CM CONTACTO_S      -> índice de fuerza reactiva
  yoyo1 DISTANCIA_M             -> VO2máx estimado (Bangsbo et al., 2008)
  vift VIFT_KMH PCT SEG         -> distancia para un intervalo al PCT % de la VIFT durante SEG segundos
  asimetria A B                 -> % asimetría y LSI
  fv_sprint MASA_KG T1 X1 T2 X2 ... (pares tiempo(s)-distancia(m) acumulados, >=3)
                                -> ajuste Vmax y tau por mínimos cuadrados (búsqueda) y F0, V0, Pmax (sin resistencia aerodinámica)
Ejemplo: python3 calculos_tests.py fv_sprint 75 1.80 10 2.95 20 4.00 30 5.05 40
"""
import math
import sys


def rm(c, r):
    e = c * (1 + r / 30)
    b = c * 36 / (37 - r)
    print(f"Epley: {e:.1f} · Brzycki: {b:.1f} · media: {(e + b) / 2:.1f}")
    if r > 10:
        print("Aviso: estimación poco fiable con >10 repeticiones.")


def salto(t):
    print(f"Altura: {9.81 * t * t / 8 * 100:.1f} cm")


def rsi(h, tc):
    print(f"RSI: {h / 100 / tc:.2f}")


def yoyo1(d):
    print(f"VO2máx estimado: {d * 0.0084 + 36.4:.1f} ml/kg/min (ecuación poblacional; error individual considerable)")


def vift(v, pct, s):
    ms = v / 3.6 * pct / 100
    print(f"Velocidad: {ms * 3.6:.2f} km/h → distancia en {s:.0f} s: {ms * s:.1f} m")


def asim(a, b):
    hi, lo = max(a, b), min(a, b)
    print(f"Asimetría: {(hi - lo) / hi * 100:.1f} % · LSI (A/B): {a / b * 100:.1f} %")


def pos(t, vmax, tau):
    return vmax * (t + tau * math.exp(-t / tau) - tau)


def fv_sprint(masa, pares):
    datos = [(pares[i], pares[i + 1]) for i in range(0, len(pares), 2)]
    best = None
    for vm in [x / 100 for x in range(500, 1200, 2)]:
        for tau in [x / 1000 for x in range(400, 2000, 5)]:
            err = sum((pos(t, vm, tau) - x) ** 2 for t, x in datos)
            if best is None or err < best[0]:
                best = (err, vm, tau)
    _, vm, tau = best
    f0 = vm / tau
    print(f"Vmax ajustada: {vm:.2f} m/s ({vm * 3.6:.1f} km/h) · tau: {tau:.3f} s")
    print(f"F0: {f0:.2f} N/kg ({f0 * masa:.0f} N) · V0: {vm:.2f} m/s · Pmax: {f0 * vm / 4:.2f} W/kg")
    print("Nota: modelo simplificado sin resistencia del aire; usar datos de radar/láser o splits fiables.")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, v = a[0], [float(x) for x in a[1:]]
    {"rm": lambda: rm(*v), "salto": lambda: salto(*v), "rsi": lambda: rsi(*v), "yoyo1": lambda: yoyo1(*v),
     "vift": lambda: vift(*v), "asimetria": lambda: asim(*v),
     "fv_sprint": lambda: fv_sprint(v[0], v[1:])}.get(cmd, lambda: print(__doc__))()


if __name__ == "__main__":
    main()
