#!/usr/bin/env python3
"""Genera un informe Markdown de criterios de Return to Play.

Entrada: JSON con la estructura mostrada por --ejemplo.
- tests: lista de pruebas cuantitativas. Para cada una: nombre, afectado, sano,
  umbral_lsi (%) y opcional mayor_es_mejor (True por defecto; False para tiempos).
- criterios: lista de criterios cualitativos {nombre, cumple: true/false, nota}.

Uso:
  python3 rtp_report.py datos.json > informe.md
  python3 rtp_report.py --ejemplo
"""
import json
import sys

EJEMPLO = {
    "jugador": "Jugador A",
    "lesion": "Lesión BAMIC 2b bíceps femoral derecho",
    "dias_desde_lesion": 26,
    "tests": [
        {"nombre": "Isométrico flexión rodilla 90° (N)", "afectado": 285, "sano": 300, "umbral_lsi": 90},
        {"nombre": "Nordic excéntrico (N)", "afectado": 330, "sano": 360, "umbral_lsi": 90},
        {"nombre": "Single leg bridge (reps)", "afectado": 24, "sano": 27, "umbral_lsi": 90},
        {"nombre": "Sprint 30 m (s)", "afectado": 4.21, "sano": 4.10, "umbral_lsi": 95, "mayor_es_mejor": False},
    ],
    "criterios": [
        {"nombre": "Sin dolor en palpación, contracción y estiramiento", "cumple": True},
        {"nombre": "Vmax >= 95 % en 2 sesiones", "cumple": False, "nota": "93 % alcanzado"},
        {"nombre": "Confianza del jugador >= 8/10", "cumple": True},
    ],
}


def lsi(t):
    a, s = float(t["afectado"]), float(t["sano"])
    if t.get("mayor_es_mejor", True):
        return 100.0 * a / s if s else float("nan")
    return 100.0 * s / a if a else float("nan")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) >= 2 else 1)
    if sys.argv[1] == "--ejemplo":
        print(json.dumps(EJEMPLO, ensure_ascii=False, indent=2))
        return
    with open(sys.argv[1], encoding="utf-8") as f:
        d = json.load(f)
    out = [f"# Informe RTP — {d.get('jugador', '')}", "",
           f"**Lesión:** {d.get('lesion', '')} · **Días desde la lesión:** {d.get('dias_desde_lesion', '')}", "",
           "## Pruebas cuantitativas", "",
           "| Prueba | Afectado | Sano/previo | LSI (%) | Umbral (%) | Cumple |",
           "|---|---|---|---|---|---|"]
    total = ok = 0
    for t in d.get("tests", []):
        v = lsi(t)
        c = v >= float(t.get("umbral_lsi", 90))
        total += 1
        ok += c
        out.append(f"| {t['nombre']} | {t['afectado']} | {t['sano']} | {v:.1f} | {t.get('umbral_lsi', 90)} | {'✔' if c else '✘'} |")
    out += ["", "## Criterios cualitativos", "", "| Criterio | Cumple | Nota |", "|---|---|---|"]
    for c in d.get("criterios", []):
        total += 1
        ok += bool(c["cumple"])
        out.append(f"| {c['nombre']} | {'✔' if c['cumple'] else '✘'} | {c.get('nota', '')} |")
    out += ["", f"**Criterios cumplidos:** {ok}/{total}", "",
            "**Interpretación:** " + ("todos los criterios cumplidos; decisión final del equipo multidisciplinar." if ok == total
                                       else "hay criterios pendientes; no se recomienda el alta sin restricciones hasta cumplirlos o justificar la excepción por escrito."),
            "", "> Nota: el LSI puede sobrestimar la recuperación si el lado sano se ha desacondicionado. Compara con valores previos a la lesión cuando existan."]
    print("\n".join(out))


if __name__ == "__main__":
    main()
