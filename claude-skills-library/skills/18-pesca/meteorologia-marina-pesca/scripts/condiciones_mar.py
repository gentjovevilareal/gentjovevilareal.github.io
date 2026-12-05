#!/usr/bin/env python3
"""Clasifica viento y oleaje y estima la altura de marea a una hora concreta.

Ejemplos:
  python3 condiciones_mar.py viento --kmh 28          (o --nudos 15)
  python3 condiciones_mar.py oleaje --hs 1.6 --periodo 11
  python3 condiciones_mar.py marea --bajamar 06:10 1.0 --pleamar 12:25 3.4 --hora 10:00

Orientativo: no sustituye el parte oficial ni la observación del mar.
"""
import argparse
import math

BEAUFORT = [(1, 0, "Calma"), (6, 1, "Ventolina"), (12, 2, "Flojito"), (20, 3, "Flojo"),
            (29, 4, "Bonancible"), (39, 5, "Fresquito"), (50, 6, "Fresco"), (62, 7, "Frescachón"),
            (75, 8, "Temporal"), (89, 9, "Temporal fuerte"), (103, 10, "Temporal duro"),
            (118, 11, "Temporal muy duro"), (float("inf"), 12, "Temporal huracanado")]
DOUGLAS = [(0.0001, 0, "Calma"), (0.1, 1, "Rizada"), (0.5, 2, "Marejadilla"), (1.25, 3, "Marejada"),
           (2.5, 4, "Fuerte marejada"), (4, 5, "Gruesa"), (6, 6, "Muy gruesa"), (9, 7, "Arbolada"),
           (14, 8, "Montañosa"), (float("inf"), 9, "Enorme")]


def minutos(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def cmd_viento(a):
    kmh = a.kmh if a.kmh is not None else a.nudos * 1.852
    for lim, f, nombre in BEAUFORT:
        if kmh < lim:
            break
    print(f"{kmh:.0f} km/h = {kmh / 1.852:.0f} nudos → Beaufort {f} ({nombre})")
    if f >= 6:
        print("Viento fuerte: lances muy difíciles; precaución en espigones y roca.")
    elif f >= 4:
        print("Viento apreciable: fíjate en si es de mar, terral o lateral respecto a la playa.")


def cmd_oleaje(a):
    for lim, g, nombre in DOUGLAS:
        if a.hs < lim:
            break
    print(f"Hs {a.hs:.2f} m → Douglas {g} ({nombre})")
    if a.periodo:
        p = 0.49 * a.hs ** 2 * a.periodo
        tipo = "mar de viento (periodo corto)" if a.periodo < 8 else ("mixta" if a.periodo < 11 else "mar de fondo (periodo largo)")
        print(f"Periodo {a.periodo:.0f} s → {tipo}; energía aprox. {p:.1f} kW/m")
        print(f"Olas sueltas mayores posibles: hasta ~{1.8 * a.hs:.1f} m en un rato largo de observación.")
        if a.periodo >= 11 and a.hs >= 1.0:
            print("AVISO: mar de fondo con energía: riesgo de golpes de mar en roca y espigones.")


def cmd_marea(a):
    t_baj, h_baj = minutos(a.bajamar[0]), float(a.bajamar[1])
    t_ple, h_ple = minutos(a.pleamar[0]), float(a.pleamar[1])
    t = minutos(a.hora)
    t0, h0, t1, h1 = (t_baj, h_baj, t_ple, h_ple) if t_baj < t_ple else (t_ple, h_ple, t_baj, h_baj)
    if not t0 <= t <= t1:
        raise SystemExit("La hora debe estar entre la bajamar y la pleamar indicadas (mismo día).")
    frac = (t - t0) / (t1 - t0)
    h = h0 + (h1 - h0) * (1 - math.cos(math.pi * frac)) / 2
    estado = "subiendo" if h1 > h0 else "bajando"
    print(f"Marea {estado}: altura estimada a las {a.hora} ≈ {h:.2f} m "
          f"({frac:.0%} del intervalo; rango {abs(h1 - h0):.2f} m)")
    print("Hora a hora (regla de los doceavos aproximada por coseno):")
    dur = t1 - t0
    for k in range(7):
        tk = t0 + dur * k / 6
        hk = h0 + (h1 - h0) * (1 - math.cos(math.pi * k / 6)) / 2
        print(f"  {int(tk // 60):02d}:{int(tk % 60):02d}  {hk:.2f} m")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("viento")
    g = v.add_mutually_exclusive_group(required=True)
    g.add_argument("--kmh", type=float)
    g.add_argument("--nudos", type=float)
    v.set_defaults(f=cmd_viento)
    o = sub.add_parser("oleaje")
    o.add_argument("--hs", type=float, required=True, help="altura significativa en metros")
    o.add_argument("--periodo", type=float, help="periodo en segundos")
    o.set_defaults(f=cmd_oleaje)
    m = sub.add_parser("marea")
    m.add_argument("--bajamar", nargs=2, required=True, metavar=("HH:MM", "ALTURA"))
    m.add_argument("--pleamar", nargs=2, required=True, metavar=("HH:MM", "ALTURA"))
    m.add_argument("--hora", required=True, metavar="HH:MM")
    m.set_defaults(f=cmd_marea)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
