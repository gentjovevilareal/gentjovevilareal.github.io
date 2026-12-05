#!/usr/bin/env python3
"""Genera un calendario de estudio con aprendizaje y repasos espaciados (1, 3, 7 y 14 días).

Entrada JSON:
{"inicio": "2027-01-07", "horas_por_dia": 5, "bloque_horas": 1.5,
 "asignaturas": [
   {"nombre": "Fisiología", "examen": "2027-01-25", "temas": 8, "dificultad": 3, "dominio": 2},
   {"nombre": "Anatomía",   "examen": "2027-01-30", "temas": 10, "dificultad": 4, "dominio": 1}]}
dificultad y dominio en escala 1–5. Cada tema nuevo ocupa un bloque; cada repaso ocupa medio bloque.
Uso: python3 plan_estudio.py plan.json > calendario.md
"""
import json
import sys
from collections import defaultdict
from datetime import date, timedelta

REPASOS = (1, 3, 7, 14)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) >= 2 else 1)
    p = json.load(open(sys.argv[1], encoding="utf-8"))
    ini = date.fromisoformat(p["inicio"])
    cap = p["horas_por_dia"]
    bloque = p.get("bloque_horas", 1.5)
    agenda = defaultdict(list)
    carga = defaultdict(float)
    asigs = sorted(p["asignaturas"], key=lambda a: a["examen"])
    for a in asigs:
        a["prioridad"] = a["dificultad"] * (6 - a["dominio"])
    for a in asigs:
        examen = date.fromisoformat(a["examen"])
        dia = ini
        for t in range(1, a["temas"] + 1):
            while carga[dia] + bloque > cap and dia < examen - timedelta(days=2):
                dia += timedelta(days=1)
            if dia >= examen - timedelta(days=1):
                agenda[examen - timedelta(days=2)].append(f"⚠ {a['nombre']}: tema {t} sin hueco — aumenta horas o empieza antes")
                continue
            agenda[dia].append(f"{a['nombre']}: aprender tema {t}")
            carga[dia] += bloque
            for r in REPASOS:
                d = dia + timedelta(days=r)
                if d < examen:
                    agenda[d].append(f"{a['nombre']}: repaso tema {t} (recuperación activa)")
                    carga[d] += bloque / 2
        agenda[examen - timedelta(days=2)].append(f"{a['nombre']}: SIMULACRO completo")
        agenda[examen - timedelta(days=1)].append(f"{a['nombre']}: repaso de errores y descanso")
        agenda[examen].append(f"📝 EXAMEN {a['nombre']}")
    print("# Calendario de estudio\n")
    for d in sorted(agenda):
        aviso = " ⚠ sobrecarga" if carga[d] > cap else ""
        print(f"## {d.strftime('%a %d/%m/%Y')} — {carga[d]:.1f} h{aviso}")
        for x in agenda[d]:
            print(f"- {x}")
        print()


if __name__ == "__main__":
    main()
