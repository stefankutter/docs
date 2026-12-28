#!/usr/bin/env python3
"""Baut aus einem Protokoll-Text (Markdown mit Ankern) HTML und PDF.

Aufruf:  python3 protokolle/_bau/bau.py protokolle/p4-junk-ueberwinden.md [pool.jsonl]

- Kopf-Daten stehen im YAML-Kopf der Datei.
- {{QUELLEN}} wird durch die Liste aller im Text genannten PMIDs ersetzt.
  Titel, Zeitschrift und Jahr kommen aus quellen.json neben diesem Skript
  (wird aus dem Quellen-Pool gefuellt, wenn er als zweites Argument kommt).
- <!-- kb: ... --> sind unsichtbare Anker auf die Wissensbasis.
Dazu entsteht eine .odt-Datei fuer LibreOffice (Vorlage: vorlage.odt, Kaesten: kasten.lua).
Braucht pandoc und node mit playwright.
"""
import json, os, re, subprocess, sys, html

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))


def kopf_und_text(pfad):
    s = open(pfad, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", s, re.S)
    kopf = {}
    for z in m.group(1).splitlines():
        k, v = z.split(":", 1)
        kopf[k.strip()] = v.strip().strip('"')
    return kopf, m.group(2)


def pmids(text):
    out = []
    for block in re.findall(r"PMID ([\d, ]+)", text):
        for p in re.findall(r"\d{6,9}", block):
            if p not in out:
                out.append(p)
    return out


def quellen(text, pool):
    qpfad = os.path.join(HIER, "quellen.json")
    q = json.load(open(qpfad, encoding="utf-8")) if os.path.exists(qpfad) else {}
    if pool:
        for z in open(pool, encoding="utf-8"):
            z = z.strip()
            if z:
                d = json.loads(z)
                if d.get("pmid"):
                    q[str(d["pmid"])] = {"titel": d.get("titel") or "", "journal": d.get("journal") or "", "jahr": d.get("jahr") or ""}
    ids = pmids(text)
    fehlt = [p for p in ids if p not in q]
    zeilen = []
    for p in sorted(ids, key=int):
        e = q.get(p)
        if e:
            zeilen.append(f"- {e['titel'].rstrip('.')}. *{e['journal']}*, {e['jahr']}. PMID [{p}](https://pubmed.ncbi.nlm.nih.gov/{p}/)")
        else:
            zeilen.append(f"- PMID [{p}](https://pubmed.ncbi.nlm.nih.gov/{p}/)")
    # nur die gebrauchten Eintraege ablegen, damit der Bau ohne Pool wiederholbar ist
    alt = json.load(open(qpfad, encoding="utf-8")) if os.path.exists(qpfad) else {}
    alt.update({p: q[p] for p in ids if p in q})
    json.dump(dict(sorted(alt.items(), key=lambda kv: int(kv[0]))), open(qpfad, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return "\n".join(zeilen), fehlt


def tabellen_rahmen(odt):
    """Gibt allen Tabellen-Zellen der .odt-Datei duenne Linien, damit man Listen zum Abhaken drucken kann."""
    import zipfile, shutil
    tmp = odt + ".tmp"
    rahmen = '<style:table-cell-properties fo:border="0.5pt solid #808080" fo:padding="0.2cm"/>'
    with zipfile.ZipFile(odt) as ein, zipfile.ZipFile(tmp, "w") as aus:
        for info in ein.infolist():
            daten = ein.read(info.filename)
            if info.filename == "content.xml":
                x = daten.decode("utf-8")
                x = re.sub(r'(<style:style style:name="Table(?:HeaderRowCell|RowCell)" style:family="table-cell">).*?(</style:style>)',
                           lambda m: m.group(1) + rahmen + m.group(2), x, flags=re.S)
                daten = x.encode("utf-8")
            art = zipfile.ZIP_STORED if info.filename == "mimetype" else zipfile.ZIP_DEFLATED
            aus.writestr(info, daten, compress_type=art)
    shutil.move(tmp, odt)


def main():
    pfad = sys.argv[1]
    pool = sys.argv[2] if len(sys.argv) > 2 else None
    kopf, text = kopf_und_text(pfad)
    liste, fehlt = quellen(text, pool)
    text = text.replace("{{QUELLEN}}", liste)
    # Seitenumbrueche gelten fuer beide Ausgaben: in der .odt als Absatz-Stil, im HTML/PDF als Klasse
    text_html = text.replace('```{=opendocument}\n<text:p text:style-name="Seitenumbruch"/>\n```', '<div class="umbruch"></div>')
    rumpf = subprocess.run(["pandoc", "-f", "markdown+fenced_divs-smart", "-t", "html5"], input=text_html, capture_output=True, text=True, check=True).stdout
    css = open(os.path.join(HIER, "stil.css"), encoding="utf-8").read()
    e = html.escape
    seite = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>{e(kopf['titel'])} · Praxisprotokoll {e(kopf['kennung'])}</title>
<style>{css}</style></head><body>
<header class="titel">
<div class="reihe">Praxisprotokoll Nr. {e(kopf['kennung'][1:])} ({e(kopf['kennung'])})</div>
<h1 class="haupt">{e(kopf['titel'])}</h1>
<div class="unter">{e(kopf['untertitel'])}</div>
<div class="stand">Version {e(kopf['version'])} · {e(kopf['datum'])} · Stefan Kutter</div>
</header>
{rumpf}
<footer class="lizenz">Stefan Kutter, stefankutter.de · Lizenz CC BY-NC-ND 4.0</footer>
</body></html>"""
    name = os.path.splitext(os.path.basename(pfad))[0]
    hpfad = os.path.join(os.path.dirname(os.path.abspath(pfad)), name + ".html")
    open(hpfad, "w", encoding="utf-8").write(seite)
    pdf = os.path.join(WURZEL, kopf["datei"])
    fuss = f"Stefan Kutter · {kopf['titel']} v{kopf['version'].split()[0]}"
    subprocess.run(["node", os.path.join(HIER, "pdf.js"), hpfad, pdf, fuss], check=True)
    # LibreOffice-Fassung zum Bearbeiten (gleicher Text, Kaesten als Absatz-Stile aus vorlage.odt)
    odt = os.path.join(os.path.dirname(os.path.abspath(pfad)), name + ".odt")
    titel = (kopf.get("nutzen", "") + ": " if kopf.get("nutzen") else "") + kopf["titel"]
    subprocess.run(["pandoc", "-f", "markdown+fenced_divs-smart", "-t", "odt", "-o", odt,
                    "--reference-doc", os.path.join(HIER, "vorlage.odt"),
                    "--lua-filter", os.path.join(HIER, "kasten.lua"), "--toc", "--toc-depth=2",
                    "-M", "title=" + titel,
                    "-M", f"subtitle=Praxisprotokoll Nr. {kopf['kennung'][1:]} ({kopf['kennung']}) · {kopf['untertitel']}",
                    "-M", "author=Stefan Kutter",
                    "-M", f"date=Version {kopf['version']} · {kopf['datum']}",
                    "-M", "toc-title=Inhalt", "-M", "lang=de-DE"],
                   input=text, text=True, check=True)
    tabellen_rahmen(odt)
    print("ODT: ", odt)
    print("HTML:", hpfad)
    print("PDF: ", pdf)
    print("PMIDs im Text:", len(pmids(text)), "| ohne Titel im Pool:", fehlt)


if __name__ == "__main__":
    main()
