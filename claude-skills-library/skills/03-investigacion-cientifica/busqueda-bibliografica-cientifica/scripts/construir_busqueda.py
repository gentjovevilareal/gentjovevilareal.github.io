#!/usr/bin/env python3
"""Construye cadenas de búsqueda para PubMed, Cochrane y Scopus desde un JSON tipo PICO.

Formato: ver templates/pico.json. Cada concepto: {"mesh": [...], "texto": [...]}.
Uso: python3 construir_busqueda.py pico.json
"""
import json
import sys


def bloque_pubmed(c):
    t = [f'"{m}"[Mesh]' for m in c.get("mesh", [])]
    t += [f"{x}[tiab]" for x in c.get("texto", [])]
    return "(" + " OR ".join(t) + ")"


def bloque_cochrane(c):
    t = [f"[mh \"{m}\"]" for m in c.get("mesh", [])]
    t += [f"{x}:ti,ab,kw" for x in c.get("texto", [])]
    return "(" + " OR ".join(t) + ")"


def bloque_scopus(c):
    terms = c.get("texto", []) + [f'"{m}"' for m in c.get("mesh", [])]
    return "TITLE-ABS-KEY(" + " OR ".join(terms) + ")"


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0 if len(sys.argv) >= 2 else 1)
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    conc = d["conceptos"]
    pub = " AND ".join(bloque_pubmed(c) for c in conc.values())
    if d.get("filtro_fecha"):
        a, b = d["filtro_fecha"].split(":")
        pub += f' AND ("{a}"[dp] : "{b}"[dp])'
    print("# Pregunta:", d.get("pregunta", ""))
    print("\n## PubMed\n" + pub)
    print("\n## Cochrane Library (búsqueda avanzada)\n" + " AND ".join(bloque_cochrane(c) for c in conc.values()))
    print("\n## Scopus\n" + " AND ".join(bloque_scopus(c) for c in conc.values()))
    print("\nRevisa los términos MeSH en https://www.ncbi.nlm.nih.gov/mesh y adapta la sintaxis a cada plataforma.")


if __name__ == "__main__":
    main()
