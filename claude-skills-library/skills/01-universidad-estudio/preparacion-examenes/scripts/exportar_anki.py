#!/usr/bin/env python3
"""Convierte flashcards o preguntas tipo test a un archivo de texto importable en Anki.

Entrada CSV (cabecera obligatoria):
  Flashcards:  anverso,reverso,etiquetas
  Tipo test:   pregunta,a,b,c,d,correcta,justificacion,etiquetas   (correcta = a/b/c/d)
Uso: python3 exportar_anki.py entrada.csv salida.txt
Importar en Anki: Archivo > Importar, separador tabulador, permitir HTML, campo 3 = etiquetas.
"""
import csv
import html
import sys


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
    out = open(sys.argv[2], "w", encoding="utf-8")
    out.write("#separator:tab\n#html:true\n#tags column:3\n")
    n = 0
    for r in rows:
        tags = (r.get("etiquetas") or "").replace(",", " ")
        if "pregunta" in r:
            opts = "<br>".join(f"{k}) {html.escape(r[k])}" for k in "abcd" if r.get(k))
            front = f"{html.escape(r['pregunta'])}<br><br>{opts}"
            back = f"<b>{r['correcta']})</b> {html.escape(r.get(r['correcta'], ''))}<br><br>{html.escape(r.get('justificacion', ''))}"
        else:
            front, back = html.escape(r["anverso"]), html.escape(r["reverso"])
        out.write(f"{front}\t{back}\t{tags}\n")
        n += 1
    print(f"{n} tarjetas exportadas a {sys.argv[2]}")


if __name__ == "__main__":
    main()
