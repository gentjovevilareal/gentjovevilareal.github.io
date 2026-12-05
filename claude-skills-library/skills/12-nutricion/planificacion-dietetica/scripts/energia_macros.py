#!/usr/bin/env python3
"""Estimación de gasto energético y reparto de macronutrientes.

Ejemplos:
  python3 energia_macros.py --sexo h --edad 22 --altura 178 --peso 74 --actividad 1.7 --objetivo mantener
  python3 energia_macros.py --sexo m --edad 25 --altura 165 --peso 60 --mlg 48 --actividad 1.6 --objetivo perder --proteina 2.0 --ejercicio 600

Resultados orientativos (error típico de las ecuaciones ~±10 %): valida con la evolución real.
"""
import argparse

AJUSTE = {"perder": -0.20, "mantener": 0.0, "ganar": 0.10}


def mifflin(sexo, edad, altura, peso):
    base = 10 * peso + 6.25 * altura - 5 * edad
    return base + 5 if sexo == "h" else base - 161


def harris_benedict(sexo, edad, altura, peso):
    if sexo == "h":
        return 88.362 + 13.397 * peso + 4.799 * altura - 5.677 * edad
    return 447.593 + 9.247 * peso + 3.098 * altura - 4.330 * edad


def cunningham(mlg):
    return 500 + 22 * mlg


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--sexo", choices=["h", "m"], required=True, help="h = hombre, m = mujer")
    p.add_argument("--edad", type=float, required=True)
    p.add_argument("--altura", type=float, required=True, help="cm")
    p.add_argument("--peso", type=float, required=True, help="kg")
    p.add_argument("--mlg", type=float, help="masa libre de grasa en kg (usa Cunningham si se da)")
    p.add_argument("--actividad", type=float, default=1.55, help="factor de actividad (1.2–1.9)")
    p.add_argument("--objetivo", choices=list(AJUSTE), default="mantener")
    p.add_argument("--ajuste", type=float, help="ajuste energético personalizado, p. ej. -0.15 o 0.08")
    p.add_argument("--proteina", type=float, help="g/kg de proteína (por defecto 1.8; 2.2 si se pierde grasa)")
    p.add_argument("--ejercicio", type=float, help="kcal/día gastadas en el entrenamiento (con --mlg calcula la disponibilidad energética)")
    p.add_argument("--grasa", type=float, default=0.28, help="fracción de la energía en grasa (0.20–0.35)")
    a = p.parse_args()

    if not 1.1 <= a.actividad <= 2.4:
        p.error("factor de actividad fuera de rango (1.1–2.4)")
    if not 0.15 <= a.grasa <= 0.45:
        p.error("fracción de grasa fuera de rango (0.15–0.45)")

    mb = {"Mifflin-St Jeor": mifflin(a.sexo, a.edad, a.altura, a.peso),
          "Harris-Benedict (rev.)": harris_benedict(a.sexo, a.edad, a.altura, a.peso)}
    if a.mlg:
        mb["Cunningham (MLG)"] = cunningham(a.mlg)
    principal = "Cunningham (MLG)" if a.mlg else "Mifflin-St Jeor"

    print("Metabolismo basal estimado (kcal/día):")
    for k, v in mb.items():
        marca = "  <- usada" if k == principal else ""
        print(f"  {k:24s} {v:7.0f}{marca}")

    get = mb[principal] * a.actividad
    ajuste = a.ajuste if a.ajuste is not None else AJUSTE[a.objetivo]
    energia = get * (1 + ajuste)
    prot_gkg = a.proteina if a.proteina else (2.2 if a.objetivo == "perder" else 1.8)

    prot_g = prot_gkg * a.peso
    grasa_g = energia * a.grasa / 9
    hc_g = (energia - prot_g * 4 - grasa_g * 9) / 4

    print(f"\nGasto total estimado: {get:.0f} kcal/día (factor {a.actividad})")
    print(f"Objetivo '{a.objetivo}' (ajuste {ajuste:+.0%}): {energia:.0f} kcal/día\n")
    print(f"{'Macro':12s}{'g/día':>8s}{'g/kg':>8s}{'kcal':>8s}{'%':>6s}")
    for nombre, g, kcal_g in (("Proteína", prot_g, 4), ("Grasa", grasa_g, 9), ("Hidratos", hc_g, 4)):
        print(f"{nombre:12s}{g:8.0f}{g / a.peso:8.1f}{g * kcal_g:8.0f}{g * kcal_g / energia * 100:6.0f}")

    avisos = []
    if hc_g / a.peso < 3:
        avisos.append("Hidratos < 3 g/kg: probablemente insuficientes para un deportista con carga moderada-alta.")
    if grasa_g / a.peso < 0.6:
        avisos.append("Grasa < 0.6 g/kg: demasiado baja para mantenerla de forma prolongada.")
    if a.mlg and a.ejercicio is not None:
        ae = (energia - a.ejercicio) / a.mlg
        print(f"\nDisponibilidad energética: {ae:.0f} kcal/kg MLG/día (ref. salud >= 45; riesgo < 30)")
        if ae < 30:
            avisos.append("Baja disponibilidad energética (riesgo de RED-S): reduce el déficit.")
    if avisos:
        print("\nAvisos:")
        for x in avisos:
            print("  - " + x)
    print("\nEstimación orientativa. Ajusta según la evolución del peso, el rendimiento y el hambre.")


if __name__ == "__main__":
    main()
