#!/usr/bin/env python3
"""Genera referencias APA 7 de artículos.

Uso:
  python3 apa7.py doi 10.1136/bjsports-2015-095061   (consulta Crossref; requiere red)
  python3 apa7.py json referencia.json               (sin red; datos aportados por el usuario)
JSON: {"autores": [["Petersen", "Jesper"], ["Thorborg", "Kristian"]], "anio": 2011,
       "titulo": "...", "revista": "...", "volumen": "39", "numero": "11", "paginas": "2296-2303", "doi": "10.xxxx"}
El script no completa datos faltantes: los marca como [falta dato].
"""
import json
import sys
import urllib.request


def iniciales(nombre):
    partes = nombre.replace("-", " - ").split()
    out = []
    for p in partes:
        out.append("-" if p == "-" else p[0].upper() + ".")
    return " ".join(out).replace(" - ", "-")


def autores_apa(aut):
    fmt = [f"{a[0]}, {iniciales(a[1])}" if len(a) > 1 and a[1] else a[0] for a in aut]
    if not fmt:
        return "[falta dato]"
    if len(fmt) == 1:
        return fmt[0]
    if len(fmt) <= 20:
        return ", ".join(fmt[:-1]) + ", & " + fmt[-1]
    return ", ".join(fmt[:19]) + ", . . . " + fmt[-1]


def apa(d):
    a = autores_apa(d.get("autores", []))
    anio = d.get("anio") or "s. f."
    t = d.get("titulo") or "[falta dato]"
    rev = d.get("revista") or "[falta dato]"
    vol = d.get("volumen") or ""
    num = f"({d['numero']})" if d.get("numero") else ""
    pag = (d.get("paginas") or "").replace("-", "–")
    doi = f" https://doi.org/{d['doi']}" if d.get("doi") else ""
    partes = f"*{rev}, {vol}*{num}" if vol else f"*{rev}*"
    return f"{a} ({anio}). {t}. {partes}{', ' + pag if pag else ''}.{doi}"


def crossref(doi):
    req = urllib.request.Request(f"https://api.crossref.org/works/{doi}", headers={"User-Agent": "skills-library-apa7"})
    with urllib.request.urlopen(req, timeout=20) as r:
        m = json.loads(r.read().decode())["message"]
    anio = (m.get("published-print") or m.get("published-online") or m.get("issued", {})).get("date-parts", [[None]])[0][0]
    return {"autores": [[x.get("family", ""), x.get("given", "")] for x in m.get("author", [])],
            "anio": anio, "titulo": (m.get("title") or [""])[0],
            "revista": (m.get("container-title") or [""])[0], "volumen": m.get("volume", ""),
            "numero": m.get("issue", ""), "paginas": m.get("page", ""), "doi": doi}


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    if sys.argv[1] == "doi":
        try:
            d = crossref(sys.argv[2])
        except Exception as e:  # noqa: BLE001
            print(f"No se pudo consultar Crossref ({e}). Verifica el DOI manualmente en https://doi.org/{sys.argv[2]}")
            sys.exit(2)
    else:
        d = json.load(open(sys.argv[2], encoding="utf-8"))
    print(apa(d))
    print("\nRevisa: mayúsculas del título (tipo oración en APA), nombre de la revista y caracteres especiales.")


if __name__ == "__main__":
    main()
