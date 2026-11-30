#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prova automatica di `togli_evidenziatura_allegato_a.py` e di `confronto_allegato_a.py --attese`, versione 1.0 (30/11/2026).

Genera con python-docx una COPIA DI PROVA (non è un file della scuola, nessun nome di allievo) che imita l'Allegato A: una tabella per competenza, caselle
«I Anno» (anno scorso, righe verdi di Regge), «II Anno» (anno in corso, righe gialle di Regge, righe bianche, un'etichetta «Meles» con righe gialle e verdi
di un altro docente). Poi controlla 9 casi:
  1 togliere le righe attese: esito OK, solo quelle righe cambiate (verde e giallo equivalenti);
  2 il verde dell'anno scorso e le righe dell'altro docente restano com'erano;
  3 una riga attesa dell'altro docente: lo strumento si ferma (nessun file);
  4 una riga attesa dell'anno scorso: lo strumento si ferma (nessun file);
  5 una riga attesa inesistente: lo strumento si ferma;
  6 controllo DOPO su un file con una riga NON attesa ricolorata: NON OK;
  7 controllo DOPO su un file con il testo cambiato: NON OK;
  8 controllo DOPO su un file con una riga attesa rimasta evidenziata: NON OK;
  9 lo strumento non sovrascrive un file esistente.
Uso: python3 strumenti/prova_togli_evidenziatura_allegato_a.py   (uscita 0 = tutti i casi superati)
"""
import json, os, sys, tempfile
import docx
from docx.enum.text import WD_COLOR_INDEX as W

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import confronto_allegato_a as c
import togli_evidenziatura_allegato_a as t


def riga(cella, testo, colore=None, primo=False):
    p = cella.paragraphs[0] if primo else cella.add_paragraph()
    r = p.add_run(testo)
    if colore == "giallo":
        r.font.highlight_color = W.YELLOW
    elif colore == "verde":
        r.font.highlight_color = W.BRIGHT_GREEN
    return p


def crea(path):
    d = docx.Document()
    d.add_paragraph("Allegato A di prova")
    for comp, titolo in ((8, "Utilizzare le tecnologie"), (13, "Preparare postazioni")):
        tab = d.add_table(rows=3, cols=1)
        riga(tab.rows[0].cells[0], "%d. %s" % (comp, titolo), primo=True)
        # anno scorso: righe verdi
        riga(tab.rows[1].cells[0], "I Anno", primo=True)
        riga(tab.rows[1].cells[0], "Regge", "verde")
        riga(tab.rows[1].cells[0], "   – Voce vecchia %d-A" % comp, "verde")
        riga(tab.rows[1].cells[0], "   – Voce vecchia %d-B" % comp, "verde")
        # anno in corso
        cella = tab.rows[2].cells[0]
        riga(cella, "II Anno", primo=True)
        riga(cella, "Regge", "giallo")
        riga(cella, "Modulo uno %d" % comp, "giallo")
        riga(cella, "   – Voce svolta %d-A" % comp, "giallo")
        riga(cella, "   – Voce svolta %d-B" % comp, "verde")       # verde nell'anno in corso: equivale al giallo
        riga(cella, "   – Voce non svolta %d-C" % comp, "giallo")
        riga(cella, "   – Voce già bianca %d-D" % comp)
        riga(cella, "Modulo due %d" % comp, "giallo")
        riga(cella, "   – Voce svolta %d-E" % comp, "giallo")
        riga(cella, "Meles", "giallo")
        riga(cella, "   – Voce dell'altro docente %d-X" % comp, "giallo")
        riga(cella, "   – Voce dell'altro docente %d-Y" % comp, "verde")
    d.save(path)


def attese(righe, anno="II"):
    return {"versione": "1.0", "classe": "PROVA", "anno": anno,
            "righe": [{"comp": cp, "testo": tx, "classe_riga": "A"} for cp, tx in righe]}


def main():
    esiti = []

    def verifica(nome, ok):
        esiti.append(ok)
        print("%s  %s" % ("PASSA" if ok else "FALLISCE", nome))

    with tempfile.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "PRIMA.docx")
        crea(base)
        righe_ok = [(8, "– Voce svolta 8-A"), (8, "– Voce svolta 8-B"), (8, "– Voce svolta 8-E"), (13, "– Voce svolta 13-A"), (13, "Modulo due 13")]
        ap = os.path.join(tmp, "att.json")
        json.dump(attese(righe_ok), open(ap, "w", encoding="utf-8"), ensure_ascii=False)
        out = os.path.join(tmp, "DOPO.docx")
        r = t.elabora(base, ap, out)
        verifica("1 righe attese tolte (giallo e verde), controllo DOPO OK, 5 righe cambiate", r["ok"] and r["controllo"]["righe_attese_cambiate"] == 5 and os.path.exists(out))
        a, b = c.leggi(base), c.leggi(out)
        diff = [(x["testo"].strip(), x["colore"], y["colore"]) for x, y in zip(a, b) if x["colore"] != y["colore"]]
        verifica("2 cambiate solo le 5 righe attese; verde dell'anno scorso e altro docente identici", len(diff) == 5 and all(n == "nessuno" for _, _, n in diff)
                 and [x["colore"] for x in a if "vecchia" in x["testo"] or "altro docente" in x["testo"] or x["testo"].strip() == "Meles"]
                 == [x["colore"] for x in b if "vecchia" in x["testo"] or "altro docente" in x["testo"] or x["testo"].strip() == "Meles"])
        for nome, rr, anno in (("3 riga dell'altro docente: stop", [(8, "– Voce dell'altro docente 8-X")], "II"),
                               ("4 riga dell'anno scorso: stop", [(8, "– Voce vecchia 8-A")], "II"),
                               ("5 riga inesistente: stop", [(8, "– Voce che non c'è")], "II")):
            json.dump(attese(rr, anno), open(ap, "w", encoding="utf-8"), ensure_ascii=False)
            o2 = os.path.join(tmp, "stop_%s.docx" % nome[0])
            r = t.elabora(base, ap, o2)
            verifica(nome, (not r["ok"]) and r["errori_elenco"] and not os.path.exists(o2))
        json.dump(attese(righe_ok), open(ap, "w", encoding="utf-8"), ensure_ascii=False)
        # 6 una riga non attesa ricolorata
        d = docx.Document(out)
        for p in d.paragraphs:
            pass
        for tab in d.tables:
            for cella in tab.rows[2].cells:
                for p in cella.paragraphs:
                    if p.text.strip() == "– Voce non svolta 8-C":
                        for rr in p.runs:
                            rr.font.highlight_color = None
        f6 = os.path.join(tmp, "f6.docx"); d.save(f6)
        verifica("6 riga NON attesa ricolorata: NON OK", not c.confronta_attese(base, f6, c.carica_attese(ap))["ok"])
        # 7 testo cambiato
        d = docx.Document(out)
        d.tables[0].rows[2].cells[0].paragraphs[3].runs[0].text = "   – Voce svolta 8-A (modificata)"
        f7 = os.path.join(tmp, "f7.docx"); d.save(f7)
        verifica("7 testo cambiato: NON OK", not c.confronta_attese(base, f7, c.carica_attese(ap))["ok"])
        # 8 riga attesa rimasta evidenziata: parto dal PRIMA senza toccare nulla
        verifica("8 riga attesa rimasta evidenziata (file non elaborato): NON OK", not c.confronta_attese(base, base, c.carica_attese(ap))["ok"])
        # 9 non sovrascrive
        r = t.elabora(base, ap, out)
        verifica("9 non sovrascrive un file esistente", (not r["ok"]) and any("esiste già" in e for e in r["errori_elenco"]))
    print("ESITO: %d prove su %d superate" % (sum(esiti), len(esiti)))
    return 0 if all(esiti) else 1


if __name__ == "__main__":
    sys.exit(main())
