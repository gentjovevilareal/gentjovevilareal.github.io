#!/usr/bin/env python3
"""Cálculos estadísticos rápidos (solo biblioteca estándar).

Comandos:
  d M1 DE1 N1 M2 DE2 N2           d de Cohen, g de Hedges e IC 95 % aproximado
  ic_media MEDIA DE N             IC 95 % de una media (aprox. normal; t para n pequeño)
  riesgos A B C D                 tabla 2x2: A=expuestos con evento, B=expuestos sin, C=no expuestos con, D=no expuestos sin -> RR, OR, RAR, NNT
  swc DE_ENTRE_SUJETOS            cambio mínimo relevante (0,2·DE)
  mdc SEM                         MDC95 = 1,96·√2·SEM
  sem DE ICC                      error estándar de medida
  n_dos_medias DIF DE [alfa] [potencia]   tamaño muestral por grupo (aprox. normal)
  icc archivo.csv                 ICC(3,1) y ICC(2,1) con filas = sujetos, columnas = medidas
"""
import csv
import math
import statistics as st
import sys
from statistics import NormalDist

Z = NormalDist().inv_cdf


def t_crit(df):
    # Aproximación de la t de Student al 97,5 % (Cornish-Fisher simple)
    z = 1.959964
    return z + (z ** 3 + z) / (4 * df) + (5 * z ** 5 + 16 * z ** 3 + 3 * z) / (96 * df ** 2)


def cohen(m1, s1, n1, m2, s2, n2):
    sp = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2))
    d = (m1 - m2) / sp
    j = 1 - 3 / (4 * (n1 + n2) - 9)
    g = d * j
    se = math.sqrt((n1 + n2) / (n1 * n2) + d ** 2 / (2 * (n1 + n2)))
    print(f"DE combinada: {sp:.3f}\nd de Cohen: {d:.3f}\ng de Hedges: {g:.3f}\nIC 95 % de d: [{d - 1.96 * se:.3f}, {d + 1.96 * se:.3f}]")


def ic_media(m, s, n):
    t = t_crit(n - 1) if n < 120 else 1.96
    e = t * s / math.sqrt(n)
    print(f"IC 95 %: [{m - e:.3f}, {m + e:.3f}] (t≈{t:.3f})")


def riesgos(a, b, c, d):
    r1, r0 = a / (a + b), c / (c + d)
    rr = r1 / r0
    orr = (a * d) / (b * c)
    se_lrr = math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + d))
    se_lor = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    rar = r0 - r1
    print(f"Riesgo expuestos: {r1:.3f} · no expuestos: {r0:.3f}")
    print(f"RR: {rr:.3f} [{math.exp(math.log(rr) - 1.96 * se_lrr):.3f}, {math.exp(math.log(rr) + 1.96 * se_lrr):.3f}]")
    print(f"OR: {orr:.3f} [{math.exp(math.log(orr) - 1.96 * se_lor):.3f}, {math.exp(math.log(orr) + 1.96 * se_lor):.3f}]")
    print(f"Diferencia de riesgos (no expuestos − expuestos): {rar:.3f}" + (f" · NNT: {1 / abs(rar):.1f}" if rar else ""))


def n_dos_medias(dif, s, alfa=0.05, pot=0.8):
    n = 2 * ((Z(1 - alfa / 2) + Z(pot)) * s / dif) ** 2
    print(f"n por grupo ≈ {math.ceil(n)} (sin contar pérdidas; añade un 10–20 %)")


def icc(path):
    rows = [[float(x) for x in r] for r in csv.reader(open(path)) if r and r[0].replace('.', '', 1).replace('-', '', 1).isdigit()]
    n, k = len(rows), len(rows[0])
    gm = st.mean(x for r in rows for x in r)
    ssr = k * sum((st.mean(r) - gm) ** 2 for r in rows)
    ssc = n * sum((st.mean(r[j] for r in rows) - gm) ** 2 for j in range(k))
    sst = sum((x - gm) ** 2 for r in rows for x in r)
    sse = sst - ssr - ssc
    msr, msc, mse = ssr / (n - 1), ssc / (k - 1), sse / ((n - 1) * (k - 1))
    icc31 = (msr - mse) / (msr + (k - 1) * mse)
    icc21 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    sd = st.stdev([x for r in rows for x in r])
    print(f"n={n}, k={k}\nICC(3,1) consistencia: {icc31:.3f}\nICC(2,1) acuerdo absoluto: {icc21:.3f}")
    print(f"SEM (con ICC 2,1 y DE total): {sd * math.sqrt(1 - icc21):.3f}")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    c, v = a[0], a[1:]
    f = [float(x) for x in v] if c != "icc" else v
    if c == "d":
        cohen(*f)
    elif c == "ic_media":
        ic_media(*f)
    elif c == "riesgos":
        riesgos(*f)
    elif c == "swc":
        print(f"SWC = {0.2 * f[0]:.3f}")
    elif c == "mdc":
        print(f"MDC95 = {1.96 * math.sqrt(2) * f[0]:.3f}")
    elif c == "sem":
        print(f"SEM = {f[0] * math.sqrt(1 - f[1]):.3f}")
    elif c == "n_dos_medias":
        n_dos_medias(*f)
    elif c == "icc":
        icc(v[0])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
