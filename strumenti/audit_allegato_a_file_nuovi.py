#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit dei file Allegato A (PFP) nuovi della scuola contro il riferimento del 02/11, versione 1.0 (30/11/2026, sera, ordine del docente).

Solo lettura (python-docx). Non scrive nei Word, non tocca Drive, non legge i nomi degli allievi. Scrive solo il JSON indicato con --json.
Regole del docente del 30/11/2026: qualunque evidenziazione (giallo, verde, altro) vale come «evidenziata»; l'evidenziazione BIANCA esplicita
(highlight white) vale come «non evidenziata» (e viene contata a parte come «bianco»); le righe degli altri docenti non si toccano.

Che cosa produce, per ciascuna delle quattro classi (1INF, 2INF, 3INF, 4TI):
  file      percorso, sha256, md5, byte, data di creazione scritta nel docx (docProps), tabella «Annualità» (annualita_pfp.py)
  diff      differenze RIFERIMENTO -> NUOVO per gruppo: tipo (aggiunto, tolto, cambiato, colore), competenza, annualità, docente (etichetta o «senza etichetta»), righe
  regge     per ogni blocco «Regge»: competenza, annualità, anno corrente si/no, colore dell'etichetta, voci, evidenziate, non evidenziate (testi), righe estranee
  vecchie   per le annualità precedenti: blocchi di Regge ancora evidenziati e righe di altri docenti ancora evidenziate, per competenza
Uso: python3 strumenti/audit_allegato_a_file_nuovi.py --json OUT.json [--rif DIR] [--nuovi DIR]
     (default: programmi-ufficiali/2026-27/ per i 20261102_*.docx e programmi-ufficiali/2026-27/nuovi-20261130-sera/ per i 20261130_sera_*.docx)
"""
import collections, difflib, hashlib, json, os, re, sys
import docx
from docx.enum.text import WD_COLOR_INDEX as W
from docx.oxml.ns import qn

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import confronto_allegato_a as C
import annualita_pfp as A

BASE = os.path.join(os.path.dirname(QUI), "programmi-ufficiali", "2026-27")
CLASSI = [("1INF", "1_Operatore", "I"), ("2INF", "2_Operatore", "II"), ("3INF", "3_Operatore", "III"), ("4TI", "4_Tecnico", "IV")]
REG = json.load(open(os.path.join(BASE, "registro-allegati.json"), encoding="utf-8"))


def colore(p):
    """giallo, verde, bianco (highlight white), altro (altro highlight), shd (sfondo), nessuno, vuoto, misto:..."""
    cs = set()
    for r in p.runs:
        if not r.text.strip():
            continue
        c = r.font.highlight_color
        if c is None:
            shd = r._r.rPr.find(qn("w:shd")) if r._r.rPr is not None else None
            fill = (shd.get(qn("w:fill")) or "").upper() if shd is not None else ""
            cs.add("shd" if fill and fill not in ("AUTO", "FFFFFF") else "nessuno")
            continue
        cs.add({W.YELLOW: "giallo", W.BRIGHT_GREEN: "verde", W.GREEN: "verde", W.WHITE: "bianco"}.get(c, "altro"))
    if not cs:
        return "vuoto"
    return next(iter(cs)) if len(cs) == 1 else "misto:" + "+".join(sorted(cs))


def evidenziata(c):
    """qualunque evidenziazione tranne il bianco esplicito"""
    return c in ("giallo", "verde", "altro", "shd") or c.startswith("misto")


def leggi(path):
    d = docx.Document(path)
    out, cella, nostra, comp, anno, altro = [], None, False, None, None, None
    for pel in d.element.body.iter(qn("w:p")):
        tc = next((a for a in pel.iterancestors() if a.tag == qn("w:tc")), None)
        p = docx.text.paragraph.Paragraph(pel, None)
        t, c = p.text.strip(), colore(p)
        if tc is not cella:
            cella, nostra, anno, altro = tc, False, None, None
        if tc is not None and c in ("nessuno", "vuoto"):
            m = C.RX_COMP.match(t)
            if m:
                comp = int(m.group(1))
        if tc is not None and anno is None and t:
            m = C.RX_ANNO.match(t)
            if m:
                anno = m.group(1).upper()
        et = None
        if t == C.NOSTRA:
            nostra, altro, et = True, None, "Regge"
        elif t in C.ETICHETTE_ALTRI:
            nostra, altro, et = False, t, t
        out.append(dict(n=len(out) + 1, t=t, c=c, nostra=nostra and tc is not None, comp=comp, anno=anno, et=et,
                        altro=altro if tc is not None else None, incell=tc is not None))
    return out


def blocchi(cl, righe, corrente):
    """blocchi «Regge»: dall'etichetta fino alla fine della casella o a un'altra etichetta; per l'anno corrente di 1INF-3INF si tagliano le righe
    senza etichetta che seguono il blocco (competenza 8) usando il numero di voci di registro-allegati.json"""
    out, cur = [], None
    for r in righe:
        if r["et"] == "Regge" and r["incell"]:
            cur = dict(comp=r["comp"], anno=r["anno"] or corrente, label=r, voci=[], estranee=[])
            out.append(cur)
            continue
        if cur is None:
            continue
        if not r["nostra"] or r["comp"] != cur["comp"] or not r["incell"]:
            cur = None
            continue
        if r["t"]:
            cur["voci"].append(r)
    for b in out:
        b["corrente"] = b["anno"] == corrente
        if b["corrente"] and cl != "4TI":
            lst = REG[cl]["blocchi"].get(str(b["comp"]))
            if lst is not None and len(b["voci"]) > len(lst) - 1:
                b["estranee"] = b["voci"][len(lst) - 1:]
                b["voci"] = b["voci"][:len(lst) - 1]
    return out


def hashes(p):
    b = open(p, "rb").read()
    return hashlib.sha256(b).hexdigest(), hashlib.md5(b).hexdigest(), len(b)


def creato(p):
    import zipfile
    x = zipfile.ZipFile(p).read("docProps/core.xml").decode("utf-8", "replace")
    m = re.search(r"<dcterms:created[^>]*>([^<]+)<", x)
    mm = re.search(r"<dcterms:modified[^>]*>([^<]+)<", x)
    return (m.group(1) if m else None), (mm.group(1) if mm else None)


def diff(a, b):
    ta, tb = [x["t"] for x in a], [x["t"] for x in b]
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    gruppi = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                x, y = a[i1 + k], b[j1 + k]
                if x["c"] != y["c"]:
                    gruppi.append(dict(tipo="colore", comp=y["comp"], anno=y["anno"], docente="Regge" if y["nostra"] else (y["altro"] or "senza etichetta"),
                                       righe=[dict(t=y["t"][:110], prima=x["c"], dopo=y["c"], par_nuovo=y["n"])]))
            continue
        ref = (b[j1] if j1 < len(b) and j2 > j1 else a[i1] if i1 < len(a) else None)
        doc = None
        for x in a[i1:i2] + b[j1:j2]:
            if x["et"] and x["et"] != "Regge":
                doc = x["et"]
        if doc is None and ref:
            doc = "Regge" if ref["nostra"] else (ref["altro"] or "senza etichetta")
        gruppi.append(dict(tipo={"replace": "cambiato", "delete": "tolto", "insert": "aggiunto"}[tag], comp=ref["comp"] if ref else None,
                           anno=ref["anno"] if ref else None, docente=doc,
                           prima=[dict(t=x["t"][:110], c=x["c"]) for x in a[i1:i2]], dopo=[dict(t=x["t"][:110], c=x["c"], par_nuovo=x["n"]) for x in b[j1:j2]]))
    return gruppi


def main(argv):
    if "--json" not in argv:
        print(__doc__)
        return 2
    out = argv[argv.index("--json") + 1]
    rif = argv[argv.index("--rif") + 1] if "--rif" in argv else BASE
    nuovi = argv[argv.index("--nuovi") + 1] if "--nuovi" in argv else os.path.join(BASE, "nuovi-20261130-sera")
    ris = {}
    for cl, k, corr in CLASSI:
        pr = os.path.join(rif, "20261102_ALLEGATO_A__PFP_%s_Informatico_2026-2027.docx" % k)
        pn = os.path.join(nuovi, "20261130_sera_ALLEGATO_A__PFP_%s_Informatico_2026-2027.docx" % k)
        a, b = leggi(pr), leggi(pn)
        r = {"corrente": corr}
        for tag, p in (("rif", pr), ("nuovo", pn)):
            sha, md5, n = hashes(p)
            cr, mo = creato(p)
            r["file_" + tag] = dict(percorso=os.path.relpath(p, os.path.dirname(BASE)), sha256=sha, md5=md5, byte=n, creato=cr, modificato=mo,
                                    annualita=A.leggi(p))
        r["paragrafi"] = dict(rif=len(a), nuovo=len(b))
        r["conteggio_colori"] = dict(rif=dict(collections.Counter(x["c"] for x in a if x["t"])), nuovo=dict(collections.Counter(x["c"] for x in b if x["t"])))
        r["diff"] = diff(a, b)
        for tag, righe in (("rif", a), ("nuovo", b)):
            bl = blocchi(cl, righe, corr)
            r["regge_" + tag] = [dict(comp=x["comp"], anno=x["anno"], corrente=x["corrente"], etichetta_colore=x["label"]["c"], par_etichetta=x["label"]["n"],
                                      voci=len(x["voci"]), evidenziate=sum(evidenziata(v["c"]) for v in x["voci"]),
                                      colori=dict(collections.Counter(v["c"] for v in x["voci"])),
                                      non_evidenziate=[dict(t=v["t"][:110], c=v["c"], par=v["n"]) for v in x["voci"] if not evidenziata(v["c"])],
                                      evidenziate_righe=[dict(t=v["t"][:110], c=v["c"], par=v["n"]) for v in x["voci"] if evidenziata(v["c"])],
                                      estranee=len(x["estranee"]), estranee_evidenziate=sum(evidenziata(v["c"]) for v in x["estranee"])) for x in bl]
        # annualita precedenti: righe evidenziate di altri docenti, per competenza e annualita
        vec = collections.Counter()
        for x in b:
            if x["incell"] and x["t"] and x["anno"] and x["anno"] != corr and not C.RX_ANNO.match(x["t"]) and not x["nostra"] and evidenziata(x["c"]):
                vec[(x["comp"], x["anno"], x["altro"] or "senza etichetta", x["c"])] += 1
        r["vecchie_altri_evidenziati"] = [dict(comp=k1[0], anno=k1[1], docente=k1[2], colore=k1[3], righe=v) for k1, v in sorted(vec.items(), key=lambda z: (z[0][1], z[0][0] or 0))]
        ris[cl] = r
    json.dump(ris, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("scritto " + out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
