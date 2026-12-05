#!/usr/bin/env python3
"""Consulta PubMed mediante la API pública E-utilities de NCBI (sin dependencias externas).

Uso:
  python3 pubmed_eutils.py "CADENA DE BÚSQUEDA" [--max 20] [--formato md|ris]
Salida: número total de resultados y metadatos reales (PMID, autores, año, título, revista, DOI).
Requiere acceso a eutils.ncbi.nlm.nih.gov. Respeta los límites de NCBI (≤ 3 peticiones/s sin API key).
Si no hay red, el script lo indica: NO se generan resultados ficticios.
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(endpoint, params):
    url = BASE + endpoint + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "skills-library-pubmed-helper"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument("--max", type=int, default=20)
    ap.add_argument("--formato", choices=["md", "ris"], default="md")
    a = ap.parse_args()
    try:
        s = get("esearch.fcgi", {"db": "pubmed", "term": a.query, "retmax": a.max, "retmode": "json", "sort": "relevance"})
    except Exception as e:  # noqa: BLE001
        print(f"No se pudo conectar con PubMed ({e}). Ejecuta la búsqueda manualmente en https://pubmed.ncbi.nlm.nih.gov/")
        sys.exit(2)
    ids = s["esearchresult"]["idlist"]
    print(f"Resultados totales: {s['esearchresult']['count']} · mostrados: {len(ids)}\n")
    if not ids:
        return
    time.sleep(0.4)
    summ = get("esummary.fcgi", {"db": "pubmed", "id": ",".join(ids), "retmode": "json"})["result"]
    for pmid in ids:
        it = summ[pmid]
        autores = [x["name"] for x in it.get("authors", [])]
        year = it.get("pubdate", "")[:4]
        doi = next((x["value"] for x in it.get("articleids", []) if x["idtype"] == "doi"), "")
        if a.formato == "md":
            aut = ", ".join(autores[:3]) + (" et al." if len(autores) > 3 else "")
            print(f"- **{it.get('title', '')}** — {aut} ({year}). *{it.get('fulljournalname', '')}*. PMID {pmid}" + (f" · doi:{doi}" if doi else ""))
        else:
            print("TY  - JOUR")
            for au in autores:
                print(f"AU  - {au}")
            print(f"TI  - {it.get('title', '')}\nJO  - {it.get('fulljournalname', '')}\nPY  - {year}")
            print(f"VL  - {it.get('volume', '')}\nIS  - {it.get('issue', '')}\nSP  - {it.get('pages', '')}")
            if doi:
                print(f"DO  - {doi}")
            print(f"AN  - PMID:{pmid}\nER  - \n")


if __name__ == "__main__":
    main()
